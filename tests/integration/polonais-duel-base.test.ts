/**
 * Le Polonais masqué — la base du duel par lien (lot 3a du chantier `qui-est-ce`)
 * ============================================================================
 *
 * Migration `20261219143731_polonais_duel_base.sql`. Décisions D8 et D12 à D19
 * de David (docs/wip/qui-est-ce-progress.md, 2026-12-19).
 *
 * Question d'accès (D8, D16, D18, tranchées par David le 2026-12-19) :
 *   · chaque joueur voit la partie (grille, questions, réponses) et SA trappe,
 *     jamais celle de l'autre ;
 *   · personne ne lit les Polonais en base, pas même le prof : le serveur seul
 *     (l'API rend à chacun le sien, et les deux à la fin) ;
 *   · un élève ne voit que les parties où il joue, et ne rejoint qu'une partie
 *     de SON école ;
 *   · le prof et l'admin lisent toutes les parties et toutes les trappes.
 *
 * Ce que le fichier prouve :
 *   1. Un joueur lit sa partie et SA seule ligne de joueur.
 *   2. Le prof et l'admin lisent tout (parties et joueurs).
 *   3. Élève qui ne joue pas : rien ; anon : aucun droit (42501).
 *   4. Polonais : lecture refusée (42501) aux joueurs, au prof, à l'admin.
 *   5. Aucune écriture par un client.
 *   6. Garde d'inscription : même école, élève seulement, invitation ouverte
 *      et non expirée, une invitation à la fois (D13), 3 parties en cours (D13).
 *   7. Délai de 5 minutes (D12) : `polonais_duels_settle` termine la partie et
 *      fait gagner l'autre ; une partie terminée ainsi ne compte plus.
 *   8. Effacement (D15) : `polonais_duels_purge` efface les parties finies
 *      depuis 30 jours et les invitations expirées, avec joueurs et Polonais.
 *   9. Contraintes d'état cohérent.
 *  10. Canal privé `polonais:<id>` : les deux joueurs reçoivent ; personne
 *      d'autre ne s'abonne ; aucun client n'y diffuse.
 *
 * Les TÉMOINS positifs (1, 2, 6, 7, 8, 10) échouent sans la migration.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, afterEach } from 'vitest';
import { createClient, type RealtimeChannel, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData,
	TEST_SERVICE_ROLE_KEY
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

interface ResultatAbonnement {
	status: string;
	message: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();

const URL_LOCALE = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const CLE_ANON =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Canal public sans rapport, ouvert tout le long : maintient la socket. */
const TOPIC_GARDE_SOCKET = 'test-garde-socket-polonais';

/** Au-delà, on conclut que le broadcast n'arrivera pas. */
const ATTENTE_MS = 2_500;

const EVENEMENT = 'moved';

/** 24 entiers distincts de 2 à 99, dans l'ordre croissant. */
const GRILLE = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 36, 41, 45, 50, 54, 60, 63, 70, 72, 80, 81, 88, 90, 97
];

const TABLES = ['polonais_duels', 'polonais_duel_players', 'polonais_duel_secrets'] as const;

// ============================================================================
// HELPERS
// ============================================================================

function abonner(channel: RealtimeChannel): Promise<ResultatAbonnement> {
	return new Promise((resolve) => {
		const garde = setTimeout(() => resolve({ status: 'ATTENTE_DEPASSEE', message: '' }), 15_000);
		channel.subscribe((status, err) => {
			if (status === 'SUBSCRIBED' || status === 'CHANNEL_ERROR' || status === 'TIMED_OUT') {
				clearTimeout(garde);
				// Un canal refusé retente sa jonction en boucle : on le ferme aussitôt.
				if (status !== 'SUBSCRIBED') void channel.unsubscribe();
				resolve({ status, message: err?.message ?? '' });
			}
		});
	});
}

async function recepteur(
	client: Client,
	topic: string
): Promise<{ channel: RealtimeChannel; recus: unknown[]; abonnement: ResultatAbonnement }> {
	const recus: unknown[] = [];
	const channel = client.channel(topic, {
		config: { private: true, broadcast: { self: false } }
	});
	channel.on('broadcast', { event: EVENEMENT }, ({ payload }) => recus.push(payload));
	const abonnement = await abonner(channel);
	return { channel, recus, abonnement };
}

async function attendre(ms: number): Promise<void> {
	await new Promise((r) => setTimeout(r, ms));
}

async function attendreReception(recus: unknown[], n = 1): Promise<void> {
	const fin = Date.now() + ATTENTE_MS;
	while (recus.length < n && Date.now() < fin) await attendre(50);
}

/** Diffusion par l'API REST de Realtime ; `jeton` = celui d'un client ou la clé service. */
async function diffuserRest(
	jeton: string,
	cle: string,
	topic: string,
	version: number
): Promise<number> {
	const res = await fetch(`${URL_LOCALE}/realtime/v1/api/broadcast`, {
		method: 'POST',
		headers: { apikey: cle, Authorization: `Bearer ${jeton}`, 'Content-Type': 'application/json' },
		body: JSON.stringify({
			messages: [{ topic, event: EVENEMENT, payload: { version }, private: true }]
		})
	});
	return res.status;
}

async function jetonDe(client: Client): Promise<string> {
	const { data } = await client.auth.getSession();
	const jeton = data.session?.access_token;
	expect(jeton, 'session absente').toBeTruthy();
	return jeton as string;
}

/** Refus d'abonnement par la RLS : CHANNEL_ERROR avec une raison, pas une panne. */
function expectRefus(abonnement: ResultatAbonnement, contexte: string): void {
	expect(abonnement.status, contexte).toBe('CHANNEL_ERROR');
	expect(abonnement.message, contexte).not.toBe('');
}

async function connecter(email: string): Promise<Client> {
	const client = await createAuthenticatedClient(email);
	await client.realtime.setAuth(await jetonDe(client));
	return client;
}

function ilYA(minutes: number): string {
	return new Date(Date.now() - minutes * 60_000).toISOString();
}

// ============================================================================
// TESTS
// ============================================================================

describe('Polonais masqué : la base du duel et son canal privé', { timeout: 120_000 }, () => {
	let prof: Client;
	let admin: Client;
	let lea: Client;
	let tom: Client;
	let spectateur: Client;
	let anon: Client;
	let profId: string;
	let leaId: string;
	let tomId: string;
	let spectateurId: string;
	let etrangerId: string;
	let sansEcoleId: string;
	let ecoleId: string;
	let autreEcoleId: string;
	/** Partie en cours entre Léa (0) et Tom (1). */
	let duelId: string;
	let tous: Client[];
	const creees: string[] = [];

	async function ecole(nom: string): Promise<string> {
		const { data, error } = await service
			.from('schools')
			.insert({ name: nom, city: 'Ville ZZ', country: 'France' })
			.select('id')
			.single();
		expect(error, `décor : école ${error?.message}`).toBeNull();
		return (data as { id: string }).id;
	}

	async function eleve(ecoleDe: string | null): Promise<{ id: string; email: string }> {
		const p = await TestData.profile().withRole('student').create();
		const maj = await service.from('profiles').update({ school_id: ecoleDe }).eq('id', p.id);
		expect(maj.error, `décor : école de l'élève ${maj.error?.message}`).toBeNull();
		return { id: p.id, email: p.email };
	}

	/** Une partie en attente, créée comme le fera le serveur. */
	async function partie(ecoleDe: string, extra: Record<string, unknown> = {}): Promise<string> {
		const { data, error } = await service
			.from('polonais_duels')
			.insert({ school_id: ecoleDe, grid: GRILLE, ...extra })
			.select('id')
			.single();
		expect(error, `décor : partie ${error?.message}`).toBeNull();
		const id = (data as { id: string }).id;
		creees.push(id);
		return id;
	}

	async function joueur(duel: string, player: 0 | 1, studentId: string) {
		return service
			.from('polonais_duel_players')
			.insert({ duel_id: duel, player, student_id: studentId });
	}

	/** Passe la partie « en cours », comme le serveur après l'arrivée du joueur 1. */
	async function demarrer(duel: string, dernierCoup = ilYA(0)): Promise<void> {
		const { data, error } = await service
			.from('polonais_duels')
			.update({ status: 'playing', started_at: ilYA(10), last_move_at: dernierCoup })
			.eq('id', duel)
			.select('id');
		expect(error, `décor : départ ${error?.message}`).toBeNull();
		expect(data).toHaveLength(1);
	}

	/** Partie en cours entre deux élèves de l'école, sans passer par la garde des limites. */
	async function partieEnCours(a: string, b: string): Promise<string> {
		const id = await partie(ecoleId);
		expect((await joueur(id, 0, a)).error).toBeNull();
		expect((await joueur(id, 1, b)).error).toBeNull();
		await demarrer(id);
		return id;
	}

	/** L'invitation a été créée il y a 70 min : elle a expiré il y a 10 min. */
	async function expirer(id: string): Promise<void> {
		const { data, error } = await service
			.from('polonais_duels')
			.update({ created_at: ilYA(70), expires_at: ilYA(10) })
			.eq('id', id)
			.select('id');
		expect(error, `décor : expiration ${error?.message}`).toBeNull();
		expect(data).toHaveLength(1);
	}

	/** Date du dernier coup, posée après coup (la garde termine les parties en retard). */
	async function dernierCoup(id: string, minutes: number, extra: Record<string, unknown> = {}) {
		const { data, error } = await service
			.from('polonais_duels')
			.update({ last_move_at: ilYA(minutes), ...extra })
			.eq('id', id)
			.select('id');
		expect(error, `décor : dernier coup ${error?.message}`).toBeNull();
		expect(data).toHaveLength(1);
	}

	async function lire(id: string) {
		const { data, error } = await service.from('polonais_duels').select('*').eq('id', id).single();
		expect(error).toBeNull();
		return data as Database['public']['Tables']['polonais_duels']['Row'];
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		ecoleId = await ecole('Collège du Polonais ZZ');
		autreEcoleId = await ecole('Collège voisin ZZ');

		const p = await TestData.profile().withRole('teacher').create();
		const ad = await TestData.profile().withRole('admin').create();
		const l = await eleve(ecoleId);
		const t = await eleve(ecoleId);
		const s = await eleve(ecoleId);
		profId = p.id;
		leaId = l.id;
		tomId = t.id;
		spectateurId = s.id;
		etrangerId = (await eleve(autreEcoleId)).id;
		sansEcoleId = (await eleve(null)).id;

		duelId = await partie(ecoleId);
		expect((await joueur(duelId, 0, leaId)).error).toBeNull();
		expect((await joueur(duelId, 1, tomId)).error).toBeNull();
		await demarrer(duelId);
		const traps = await service
			.from('polonais_duel_players')
			.update({ trap: [{ card: 97, afterExchange: null }] })
			.eq('duel_id', duelId)
			.eq('player', 1)
			.select('player');
		expect(traps.data).toHaveLength(1);
		const secrets = await service.from('polonais_duel_secrets').insert([
			{ duel_id: duelId, player: 0, card: 21 },
			{ duel_id: duelId, player: 1, card: 54 }
		]);
		expect(secrets.error, `décor : Polonais ${secrets.error?.message}`).toBeNull();

		prof = await connecter(p.email);
		admin = await connecter(ad.email);
		lea = await connecter(l.email);
		tom = await connecter(t.email);
		spectateur = await connecter(s.email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		tous = [prof, admin, lea, tom, spectateur, anon];

		for (const cl of tous) {
			expect((await abonner(cl.channel(TOPIC_GARDE_SOCKET))).status).toBe('SUBSCRIBED');
		}
	}, 120_000);

	afterEach(async () => {
		for (const cl of tous ?? []) {
			for (const ch of cl.getChannels()) {
				if (!ch.topic.endsWith(TOPIC_GARDE_SOCKET)) await cl.removeChannel(ch);
			}
		}
	});

	afterAll(async () => {
		for (const cl of tous ?? []) cl.realtime.disconnect();
		if (creees.length) await service.from('polonais_duels').delete().in('id', creees);
		await cleanupAllTestData();
		const ecoles = [ecoleId, autreEcoleId].filter(Boolean);
		if (ecoles.length) await service.from('schools').delete().in('id', ecoles);
	});

	// ===========================================================================
	// 1-4. Lectures
	// ===========================================================================

	it('un joueur lit sa partie et SA seule ligne de joueur', async () => {
		for (const [cl, id, player] of [
			[lea, leaId, 0],
			[tom, tomId, 1]
		] as const) {
			const parties = await cl.from('polonais_duels').select('id, grid, status');
			expect(parties.error).toBeNull();
			expect(parties.data?.map((d) => d.id)).toEqual([duelId]);
			const lignes = await cl.from('polonais_duel_players').select('student_id, player');
			expect(lignes.error).toBeNull();
			expect(lignes.data).toEqual([{ student_id: id, player }]);
		}
		// La trappe de Tom n'est pas lisible par Léa
		const trappes = await lea.from('polonais_duel_players').select('trap').eq('player', 1);
		expect(trappes.data).toEqual([]);
	});

	it('le prof et l’admin lisent toutes les parties et toutes les trappes', async () => {
		for (const [nom, cl] of [
			['prof', prof],
			['admin', admin]
		] as const) {
			const parties = await cl.from('polonais_duels').select('id').eq('id', duelId);
			expect(parties.error, nom).toBeNull();
			expect(parties.data, nom).toHaveLength(1);
			const lignes = await cl
				.from('polonais_duel_players')
				.select('player, trap')
				.eq('duel_id', duelId)
				.order('player');
			expect(lignes.error, nom).toBeNull();
			expect(lignes.data, nom).toEqual([
				{ player: 0, trap: [] },
				{ player: 1, trap: [{ card: 97, afterExchange: null }] }
			]);
		}
	});

	it('un élève qui ne joue pas ne voit rien', async () => {
		for (const table of ['polonais_duels', 'polonais_duel_players'] as const) {
			const { data, error } = await spectateur.from(table).select('*');
			expect(error, table).toBeNull();
			expect(data, table).toEqual([]);
		}
	});

	it('anon : aucun droit sur les tables', async () => {
		for (const table of TABLES) {
			const { error } = await anon.from(table).select('*').limit(1);
			expect(error?.code, table).toBe('42501');
		}
	});

	it('les Polonais : lecture refusée (42501) aux joueurs, au prof, à l’admin', async () => {
		for (const [nom, cl] of [
			['Léa', lea],
			['Tom', tom],
			['prof', prof],
			['admin', admin]
		] as const) {
			const { error } = await cl.from('polonais_duel_secrets').select('*').limit(1);
			expect(error?.code, nom).toBe('42501');
		}
		// Témoin : les Polonais sont bien là, pour le serveur
		const { data } = await service
			.from('polonais_duel_secrets')
			.select('player, card')
			.eq('duel_id', duelId)
			.order('player');
		expect(data).toEqual([
			{ player: 0, card: 21 },
			{ player: 1, card: 54 }
		]);
	});

	// ===========================================================================
	// 5. Aucune écriture par un client
	// ===========================================================================

	it('aucun client n’écrit : ni un joueur, ni le prof, ni l’admin', async () => {
		for (const [nom, cl] of [
			['Léa', lea],
			['prof', prof],
			['admin', admin]
		] as const) {
			const creer = await cl.from('polonais_duels').insert({ school_id: ecoleId, grid: GRILLE });
			expect(creer.error?.code, `${nom} crée`).toBe('42501');
			const jouer = await cl.from('polonais_duels').update({ turn: 1 }).eq('id', duelId);
			expect(jouer.error?.code, `${nom} joue`).toBe('42501');
			const trappe = await cl
				.from('polonais_duel_players')
				.update({ trap: [] })
				.eq('duel_id', duelId);
			expect(trappe.error?.code, `${nom} touche une trappe`).toBe('42501');
			const rejoindre = await cl
				.from('polonais_duel_players')
				.insert({ duel_id: duelId, player: 1, student_id: spectateurId });
			expect(rejoindre.error?.code, `${nom} inscrit`).toBe('42501');
			const effacer = await cl.from('polonais_duels').delete().eq('id', duelId);
			expect(effacer.error?.code, `${nom} efface`).toBe('42501');
			const tricher = await cl
				.from('polonais_duel_secrets')
				.update({ card: 3 })
				.eq('duel_id', duelId);
			expect(tricher.error?.code, `${nom} change un Polonais`).toBe('42501');
		}
		const apres = await lire(duelId);
		expect(apres.turn).toBe(0);
	});

	it('les fonctions de la base sont réservées au serveur', async () => {
		for (const [nom, cl] of [
			['Léa', lea],
			['prof', prof],
			['admin', admin],
			['anon', anon]
		] as const) {
			const settle = await cl.rpc('polonais_duels_settle', { p_duel_ids: [duelId] });
			expect(settle.error?.code, `${nom} settle`).toBe('42501');
			const purge = await cl.rpc('polonais_duels_purge');
			expect(purge.error?.code, `${nom} purge`).toBe('42501');
		}
	});

	// ===========================================================================
	// 6. Garde d'inscription
	// ===========================================================================

	it('un élève d’une autre école ne rejoint pas, un élève sans école non plus', async () => {
		const id = await partie(ecoleId);
		expect((await joueur(id, 0, spectateurId)).error).toBeNull();
		for (const [nom, eleveId] of [
			['autre école', etrangerId],
			['sans école', sansEcoleId]
		] as const) {
			const { error } = await joueur(id, 1, eleveId);
			expect(error?.message, nom).toContain('polonais_other_school');
		}
		// Témoin du geste : un élève de l'école rejoint
		expect((await joueur(id, 1, tomId)).error).toBeNull();
		await service.from('polonais_duels').delete().eq('id', id);
	});

	it('un élève sans école ne crée pas de défi ; un prof ne joue pas', async () => {
		const id = await partie(ecoleId);
		const sansEcole = await joueur(id, 0, sansEcoleId);
		expect(sansEcole.error?.message).toContain('polonais_other_school');
		const unProf = await joueur(id, 0, profId);
		expect(unProf.error?.message).toContain('polonais_not_student');
		await service.from('polonais_duels').delete().eq('id', id);
	});

	it('une invitation expirée ou déjà commencée ne se rejoint plus', async () => {
		const expiree = await partie(ecoleId);
		expect((await joueur(expiree, 0, spectateurId)).error).toBeNull();
		await expirer(expiree);
		const { error } = await joueur(expiree, 1, tomId);
		expect(error?.message).toContain('polonais_invitation_closed');
		// Partie en cours (Léa contre Tom) : la place 1 est prise, et la partie n'attend plus
		const tard = await service
			.from('polonais_duel_players')
			.insert({ duel_id: duelId, player: 1, student_id: spectateurId });
		expect(tard.error?.message).toContain('polonais_invitation_closed');
		// Invitation sans créateur (créateur effacé entre-temps) : personne ne la rejoint seul
		const orpheline = await partie(ecoleId);
		const seul = await joueur(orpheline, 1, tomId);
		expect(seul.error?.message).toContain('polonais_invitation_closed');
		// Partie inconnue : même message, sans dire si elle existe
		const inconnue = await joueur('00000000-0000-4000-8000-000000000000', 1, tomId);
		expect(inconnue.error?.message).toContain('polonais_invitation_closed');
		await service.from('polonais_duels').delete().in('id', [expiree, orpheline]);
	});

	it('rejoindre démarre la partie, dans la même transaction', async () => {
		const a = (await eleve(ecoleId)).id;
		const b = (await eleve(ecoleId)).id;
		const id = await partie(ecoleId);
		expect((await joueur(id, 0, a)).error).toBeNull();
		expect((await lire(id)).status).toBe('waiting');
		expect((await joueur(id, 1, b)).error).toBeNull();
		const d = await lire(id);
		expect(d.status).toBe('playing');
		expect(d.started_at).not.toBeNull();
		expect(d.last_move_at).not.toBeNull();
		expect(d.version).toBe(1);
		await service.from('polonais_duels').delete().eq('id', id);
		await service.from('profiles').delete().in('id', [a, b]);
	});

	it('élève, partie, place et école ne changent plus, même par le serveur', async () => {
		const changements: [string, PromiseLike<{ error: { message: string } | null }>][] = [
			[
				'élève',
				service
					.from('polonais_duel_players')
					.update({ student_id: spectateurId })
					.eq('duel_id', duelId)
					.eq('player', 1)
			],
			[
				'place',
				service
					.from('polonais_duel_players')
					.update({ player: 1 })
					.eq('duel_id', duelId)
					.eq('player', 0)
			],
			['école', service.from('polonais_duels').update({ school_id: autreEcoleId }).eq('id', duelId)]
		];
		for (const [nom, requete] of changements) {
			const { error } = await requete;
			expect(error?.message, nom).toContain('polonais_identity_frozen');
		}
		// Témoin : la trappe, elle, se modifie
		const trappe = await service
			.from('polonais_duel_players')
			.update({ trap: [{ card: 97, afterExchange: null }] })
			.eq('duel_id', duelId)
			.eq('player', 1)
			.select('player');
		expect(trappe.data).toHaveLength(1);
	});

	it('une seule invitation ouverte à la fois par élève (D13)', async () => {
		const premiere = await partie(ecoleId);
		expect((await joueur(premiere, 0, spectateurId)).error).toBeNull();
		const seconde = await partie(ecoleId);
		const { error } = await joueur(seconde, 0, spectateurId);
		expect(error?.code).toBe('23P01');
		expect(error?.message).toContain('polonais_one_invitation');
		// Une invitation expirée ne compte plus
		await expirer(premiere);
		expect((await joueur(seconde, 0, spectateurId)).error).toBeNull();
		await service.from('polonais_duels').delete().in('id', [premiere, seconde]);
	});

	it('au plus 3 parties en cours par élève (D13) ; une partie sans coup depuis 5 min ne compte plus', async () => {
		// Le spectateur a déjà 3 parties en cours (contre trois élèves de l'école)
		const adversaires = [
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id
		];
		const enCours: string[] = [];
		for (const adv of adversaires) enCours.push(await partieEnCours(spectateurId, adv));

		// Il ne rejoint pas une 4e partie, ni n'en crée une
		const quatrieme = await partie(ecoleId);
		expect((await joueur(quatrieme, 0, tomId)).error).toBeNull();
		const rejoindre = await joueur(quatrieme, 1, spectateurId);
		expect(rejoindre.error?.code).toBe('23P01');
		expect(rejoindre.error?.message).toContain('polonais_too_many_duels');
		const autre = await partie(ecoleId);
		const creer = await joueur(autre, 0, spectateurId);
		expect(creer.error?.message).toContain('polonais_too_many_duels');

		// Une des trois n'a plus de coup depuis 6 min : la garde la termine, et il rejoint
		await dernierCoup(enCours[0], 6);
		expect((await joueur(quatrieme, 1, spectateurId)).error).toBeNull();
		const terminee = await lire(enCours[0]);
		expect(terminee.status).toBe('finished');
		expect(terminee.end_reason).toBe('timeout');

		await service
			.from('polonais_duels')
			.delete()
			.in('id', [...enCours, quatrieme, autre]);
		await service.from('profiles').delete().in('id', adversaires);
	});

	it('quatre invitations rejointes en même temps : trois passent, pas quatre (D13)', async () => {
		const joueurB = (await eleve(ecoleId)).id;
		const createurs = [
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id
		];
		const invitations: string[] = [];
		for (const c of createurs) {
			const id = await partie(ecoleId);
			expect((await joueur(id, 0, c)).error).toBeNull();
			invitations.push(id);
		}
		const resultats = await Promise.all(invitations.map((id) => joueur(id, 1, joueurB)));
		const refus = resultats.filter((r) => r.error);
		expect(refus).toHaveLength(1);
		expect(refus[0].error?.message).toContain('polonais_too_many_duels');
		const enCours = await service
			.from('polonais_duels')
			.select('id')
			.in('id', invitations)
			.eq('status', 'playing');
		expect(enCours.data).toHaveLength(3);
		await service.from('polonais_duels').delete().in('id', invitations);
		await service
			.from('profiles')
			.delete()
			.in('id', [joueurB, ...createurs]);
	});

	it('le créateur déjà à 3 parties en cours : personne ne rejoint son invitation (D13)', async () => {
		const createur = (await eleve(ecoleId)).id;
		const invite = (await eleve(ecoleId)).id;
		const autres = [
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id,
			(await eleve(ecoleId)).id
		];
		// Il ouvre son invitation, puis rejoint trois parties d'autres élèves
		const invitation = await partie(ecoleId);
		expect((await joueur(invitation, 0, createur)).error).toBeNull();
		const parties: string[] = [];
		for (const autre of autres) parties.push(await partieEnCours(autre, createur));
		const { error } = await joueur(invitation, 1, invite);
		expect(error?.code).toBe('23P01');
		expect(error?.message).toContain('polonais_too_many_duels');
		expect((await lire(invitation)).status).toBe('waiting');
		await service
			.from('polonais_duels')
			.delete()
			.in('id', [invitation, ...parties]);
		await service
			.from('profiles')
			.delete()
			.in('id', [createur, invite, ...autres]);
	});

	// ===========================================================================
	// 7. Délai de 5 minutes (D12)
	// ===========================================================================

	it('sans coup depuis 5 min, la partie est finie et gagne celui qui ne devait pas jouer', async () => {
		// [phase, tour, gagnant attendu] : en réponse, c'est l'autre que le
		// questionneur qui doit jouer ; sinon, le questionneur (referee.ts).
		const cas: ['asking' | 'answering' | 'trapping', 0 | 1, 0 | 1][] = [
			['asking', 0, 1],
			['asking', 1, 0],
			['answering', 0, 0],
			['answering', 1, 1],
			['trapping', 0, 1],
			['trapping', 1, 0]
		];
		const eleves: string[] = [];
		const ids: string[] = [];
		for (const [phase, turn] of cas) {
			const a = (await eleve(ecoleId)).id;
			const b = (await eleve(ecoleId)).id;
			eleves.push(a, b);
			const id = await partieEnCours(a, b);
			ids.push(id);
			await dernierCoup(id, 6, {
				phase,
				turn,
				pending_question: phase === 'answering' ? { kind: 'even' } : null
			});
		}
		// Partie encore vivante : 4 min
		const a = (await eleve(ecoleId)).id;
		const b = (await eleve(ecoleId)).id;
		eleves.push(a, b);
		const vivante = await partieEnCours(a, b);
		await dernierCoup(vivante, 4);

		const { data, error } = await service.rpc('polonais_duels_settle', {
			p_duel_ids: [...ids, vivante]
		});
		expect(error).toBeNull();
		expect(data).toBe(cas.length);

		for (const [i, [phase, turn, gagnant]] of cas.entries()) {
			const d = await lire(ids[i]);
			const nom = `${phase}, tour ${turn}`;
			expect(d, nom).toMatchObject({
				status: 'finished',
				phase: 'finished',
				winner: gagnant,
				end_reason: 'timeout'
			});
			expect(d.pending_question, nom).toBeNull();
			expect(new Date(d.finished_at as string).getTime(), nom).toBe(
				new Date(d.last_move_at as string).getTime() + 5 * 60_000
			);
		}
		expect((await lire(vivante)).status).toBe('playing');

		// Rejouée, elle ne change rien
		expect((await service.rpc('polonais_duels_settle', { p_duel_ids: ids })).data).toBe(0);

		await service
			.from('polonais_duels')
			.delete()
			.in('id', [...ids, vivante]);
		await service.from('profiles').delete().in('id', eleves);
	});

	// ===========================================================================
	// 8. Effacement (D15)
	// ===========================================================================

	it('la purge efface les parties finies depuis 30 jours et les invitations expirées', async () => {
		const a = (await eleve(ecoleId)).id;
		const b = (await eleve(ecoleId)).id;
		const fin = {
			status: 'finished',
			phase: 'finished',
			winner: 0,
			end_reason: 'found',
			started_at: ilYA(32 * 24 * 60)
		};
		const vieille = await partieEnCours(a, b);
		const v = await service
			.from('polonais_duels')
			.update({ ...fin, finished_at: ilYA(31 * 24 * 60) })
			.eq('id', vieille)
			.select('id');
		expect(v.data, v.error?.message).toHaveLength(1);
		await service.from('polonais_duel_secrets').insert({ duel_id: vieille, player: 0, card: 21 });
		const recente = await partieEnCours(a, b);
		const r = await service
			.from('polonais_duels')
			.update({ ...fin, finished_at: ilYA(29 * 24 * 60) })
			.eq('id', recente)
			.select('id');
		expect(r.data, r.error?.message).toHaveLength(1);
		const expiree = await partie(ecoleId);
		await expirer(expiree);
		const ouverte = await partie(ecoleId);

		const { data, error } = await service.rpc('polonais_duels_purge');
		expect(error).toBeNull();
		expect(data).toBeGreaterThanOrEqual(2);

		const restantes = await service
			.from('polonais_duels')
			.select('id')
			.in('id', [vieille, recente, expiree, ouverte, duelId]);
		expect(restantes.data?.map((d) => d.id).sort()).toEqual([recente, ouverte, duelId].sort());
		// Joueurs et Polonais partis avec la partie
		const joueurs = await service
			.from('polonais_duel_players')
			.select('player')
			.eq('duel_id', vieille);
		expect(joueurs.data).toEqual([]);
		const secrets = await service
			.from('polonais_duel_secrets')
			.select('player')
			.eq('duel_id', vieille);
		expect(secrets.data).toEqual([]);

		await service.from('polonais_duels').delete().in('id', [recente, ouverte]);
		await service.from('profiles').delete().in('id', [a, b]);
	});

	// ===========================================================================
	// 9. Contraintes
	// ===========================================================================

	it('état incohérent refusé (23514)', async () => {
		const cas: [string, Record<string, unknown>][] = [
			['grille de 23 cartes', { grid: GRILLE.slice(1) }],
			['tour 2', { turn: 2 }],
			['en cours sans départ', { status: 'playing' }],
			['finie sans gagnant', { status: 'finished', phase: 'finished', finished_at: ilYA(0) }],
			['question en attente hors réponse', { pending_question: { kind: 'even' } }],
			['réponse attendue sans question', { phase: 'answering' }],
			['échanges qui ne sont pas une liste', { exchanges: {} }],
			['pack inconnu', { pack: 'geometrie' }],
			['pack écrit comme dans le code', { pack: 'entiers-2-99' }]
		];
		for (const [nom, champs] of cas) {
			const { error } = await service
				.from('polonais_duels')
				.insert({ school_id: ecoleId, grid: GRILLE, ...champs });
			expect(error?.code, nom).toBe('23514');
		}
		const joueur2 = await service
			.from('polonais_duel_players')
			.insert({ duel_id: duelId, player: 2, student_id: spectateurId });
		expect(joueur2.error?.code).toBe('23514');
	});

	it('les deux packs sont acceptés ; sans pack, la partie est des entiers (lot 4c, D29)', async () => {
		const fractions = await service
			.from('polonais_duels')
			.insert({ school_id: ecoleId, grid: GRILLE, pack: 'fractions' })
			.select('id, pack')
			.single();
		expect(fractions.error).toBeNull();
		expect(fractions.data?.pack).toBe('fractions');
		const sansPack = await service
			.from('polonais_duels')
			.insert({ school_id: ecoleId, grid: GRILLE })
			.select('id, pack')
			.single();
		expect(sansPack.error).toBeNull();
		expect(sansPack.data?.pack).toBe('integers_2_99');
		await service
			.from('polonais_duels')
			.delete()
			.in('id', [fractions.data?.id ?? '', sansPack.data?.id ?? '']);
	});

	it('effacer le compte d’un joueur emporte sa ligne et sa trappe (RGPD)', async () => {
		const a = await eleve(ecoleId);
		const b = (await eleve(ecoleId)).id;
		const id = await partieEnCours(a.id, b);
		await service
			.from('polonais_duel_players')
			.update({ trap: [{ card: 3, afterExchange: null }] })
			.eq('duel_id', id)
			.eq('player', 0);
		const { error } = await service.auth.admin.deleteUser(a.id);
		expect(error).toBeNull();
		const restes = await service
			.from('polonais_duel_players')
			.select('player, student_id')
			.eq('duel_id', id);
		expect(restes.data).toEqual([{ player: 1, student_id: b }]);
		await service.from('polonais_duels').delete().eq('id', id);
		await service.from('profiles').delete().eq('id', b);
	});

	it('supprimer la partie emporte joueurs et Polonais', async () => {
		const a = (await eleve(ecoleId)).id;
		const b = (await eleve(ecoleId)).id;
		const id = await partieEnCours(a, b);
		await service.from('polonais_duel_secrets').insert({ duel_id: id, player: 1, card: 7 });
		const { data } = await service.from('polonais_duels').delete().eq('id', id).select('id');
		expect(data).toHaveLength(1);
		for (const table of ['polonais_duel_players', 'polonais_duel_secrets'] as const) {
			const restes = await service.from(table).select('player').eq('duel_id', id);
			expect(restes.data, table).toEqual([]);
		}
		await service.from('profiles').delete().in('id', [a, b]);
	});

	// ===========================================================================
	// 10. Canal privé `polonais:<id>`
	// ===========================================================================

	it('les deux joueurs reçoivent les annonces du serveur', async () => {
		const topic = `polonais:${duelId}`;
		const recs = [];
		for (const cl of [lea, tom]) {
			const r = await recepteur(cl, topic);
			expect(r.abonnement.status, r.abonnement.message).toBe('SUBSCRIBED');
			recs.push(r);
		}
		expect(await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 3)).toBe(202);
		for (const r of recs) {
			await attendreReception(r.recus);
			expect(r.recus).toEqual([{ version: 3 }]);
		}
	});

	it('élève qui ne joue pas, prof, admin, anon : abonnement refusé', async () => {
		const temoin = await recepteur(lea, `polonais:${duelId}`);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		for (const [nom, cl] of [
			['spectateur', spectateur],
			['prof', prof],
			['admin', admin],
			['anon', anon]
		] as const) {
			expectRefus((await recepteur(cl, `polonais:${duelId}`)).abonnement, nom);
		}
	});

	it('un joueur ne s’abonne pas à un topic mal formé', async () => {
		for (const topic of [
			'polonais:',
			'polonais:pas-un-uuid',
			`polonais:${duelId}x`,
			`czar:${duelId}`
		]) {
			expectRefus((await recepteur(lea, topic)).abonnement, topic);
		}
	});

	it('aucun client n’y diffuse (socket et REST)', async () => {
		const topic = `polonais:${duelId}`;
		const temoin = await recepteur(tom, topic);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		const emetteur = await recepteur(lea, topic);
		expect(emetteur.abonnement.status).toBe('SUBSCRIBED');

		await emetteur.channel.send({ type: 'broadcast', event: EVENEMENT, payload: { version: 99 } });
		await diffuserRest(await jetonDe(lea), CLE_ANON, topic, 98);
		await attendre(ATTENTE_MS);
		expect(temoin.recus).toEqual([]);
		// Témoin du GESTE : le serveur, lui, passe
		expect(await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 4)).toBe(202);
		await attendreReception(temoin.recus);
		expect(temoin.recus).toEqual([{ version: 4 }]);
	});
});
