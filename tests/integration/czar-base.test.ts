/**
 * Bataille contre le Czar — la base et son canal privé (PR 2 du chantier `boss`)
 * ============================================================================
 *
 * Migration `20261213113628_czar_base.sql`. ADR 0056 ; phase 0 validée par
 * David le 2026-12-13 (docs/wip/boss-progress.md § Phase 0 de la PR 2).
 *
 * Question d'accès (ADR 0056, tranchée par David le 2026-12-13) :
 *   · l'élève voit la bataille de sa classe (PV, temps) et son propre bilan,
 *     jamais qui d'autre joue ni les coups d'un autre ;
 *   · le prof de la bataille voit qui a rejoint (par le serveur, pas par la
 *     base) et, par question, justes et fausses sans nom ; PAS les coups de
 *     chaque élève : il ne lit pas `czar_fighters` ;
 *   · personne d'autre (autre prof, admin, anon) : rien.
 *
 * Ce que le fichier prouve :
 *   1. Le prof de la bataille la lit ; il ne lit AUCUNE ligne d'élève inscrit.
 *   2. Un élève inscrit lit sa bataille et SA seule ligne.
 *   3. Élève non inscrit, admin, anon : rien (mono-professeur : pas d'autre
 *      prof à tester).
 *   4. Questions tirées et signalements : service_role seul (42501).
 *   5. Aucune écriture par un client (prof compris).
 *   6. Contraintes : code, état cohérent (PV, dates, issue).
 *   7. Supprimer la bataille emporte inscrits, questions, signalements.
 *   8. Canal privé `czar:<id>` : prof et inscrits reçoivent ; personne
 *      d'autre ne s'abonne ; aucun client n'y diffuse.
 *
 * Les TÉMOINS positifs (1, 2, 8) échouent sans la migration.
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
const TOPIC_GARDE_SOCKET = 'test-garde-socket-czar';

/** Au-delà, on conclut que le broadcast n'arrivera pas. */
const ATTENTE_MS = 2_500;

const EVENEMENT = 'hit';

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
	topic: string,
	prive = true
): Promise<{ channel: RealtimeChannel; recus: unknown[]; abonnement: ResultatAbonnement }> {
	const recus: unknown[] = [];
	const channel = client.channel(topic, {
		config: { private: prive, broadcast: { self: false } }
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
	texte: string,
	prive = true
): Promise<number> {
	const res = await fetch(`${URL_LOCALE}/realtime/v1/api/broadcast`, {
		method: 'POST',
		headers: { apikey: cle, Authorization: `Bearer ${jeton}`, 'Content-Type': 'application/json' },
		body: JSON.stringify({
			messages: [{ topic, event: EVENEMENT, payload: { texte }, private: prive }]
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

// ============================================================================
// TESTS
// ============================================================================

describe('Bataille contre le Czar : la base et son canal privé', { timeout: 120_000 }, () => {
	let prof: Client;
	let admin: Client;
	let combattantA: Client;
	let combattantB: Client;
	let nonInscrit: Client;
	let anon: Client;
	let profId: string;
	let combattantAId: string;
	let combattantBId: string;
	let battleId: string;
	let autreBattleId: string;
	let modeleId: string;
	let tous: Client[];

	async function nouvelleClasse(): Promise<string> {
		return (await TestData.class().withName('Autre classe Czar').create()).id;
	}

	async function creerBataille(code: string, classe?: string): Promise<string> {
		const { data, error } = await service
			.from('czar_battles')
			.insert({
				teacher_id: profId,
				class_id: classe ?? (await nouvelleClasse()),
				title: 'Automatismes de la semaine',
				join_code: code,
				hits_per_student: 5,
				duration_seconds: 480,
				question_count: 20
			})
			.select('id')
			.single();
		expect(error, `décor : bataille ${error?.message}`).toBeNull();
		return (data as { id: string }).id;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		const ad = await TestData.profile().withRole('admin').create();
		const a = await TestData.profile().withRole('student').create();
		const b = await TestData.profile().withRole('student').create();
		const n = await TestData.profile().withRole('student').create();
		profId = p.id;
		combattantAId = a.id;
		combattantBId = b.id;

		const classId = (await TestData.class().withName('Classe Czar').create()).id;
		const membres = await service
			.from('class_members')
			.insert([a, b, n].map((e) => ({ class_id: classId, student_id: e.id, status: 'active' })));
		expect(membres.error).toBeNull();

		battleId = await creerBataille('K7RX', classId);
		// Seconde bataille du même prof, dont A n'est pas inscrit
		autreBattleId = await creerBataille('M3QZ');

		const inscrits = await service.from('czar_fighters').insert([
			{ battle_id: battleId, student_id: a.id, hit_count: 0 },
			{ battle_id: battleId, student_id: b.id, hit_count: 4 }
		]);
		expect(inscrits.error, `décor : inscrits ${inscrits.error?.message}`).toBeNull();

		const { data: modele, error } = await service
			.from('question_templates')
			.insert({
				type: 'fill_in_blanks',
				title: 'Czar base ZZ',
				level: 1,
				grades: ['6'],
				status: 'draft',
				variations: [
					{ statement: 'Combien font $$2+2$$ ? ____', blanks: [{ expectedAnswer: '4' }] }
				]
			})
			.select('id')
			.single();
		expect(error, 'décor : modèle').toBeNull();
		modeleId = (modele as { id: string }).id;
		const questions = await service
			.from('czar_questions')
			.insert([
				{ battle_id: battleId, position: 0, template_id: modeleId, seed: 7, category_key: 'k' }
			]);
		expect(questions.error, `décor : questions ${questions.error?.message}`).toBeNull();

		prof = await connecter(p.email);
		admin = await connecter(ad.email);
		combattantA = await connecter(a.email);
		combattantB = await connecter(b.email);
		nonInscrit = await connecter(n.email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		tous = [prof, admin, combattantA, combattantB, nonInscrit, anon];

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
		await service.from('czar_battles').delete().in('id', [battleId, autreBattleId]);
		if (modeleId) await service.from('question_templates').delete().eq('id', modeleId);
		await cleanupAllTestData();
	});

	// ===========================================================================
	// 1-3. Lectures
	// ===========================================================================

	it('le prof de la bataille la lit, mais aucune ligne d’élève inscrit', async () => {
		const batailles = await prof.from('czar_battles').select('id').order('id');
		expect(batailles.error).toBeNull();
		expect(batailles.data?.map((b) => b.id).sort()).toEqual([battleId, autreBattleId].sort());
		// Les coups de chaque élève ne lui sont pas montrés (ADR 0056)
		const inscrits = await prof.from('czar_fighters').select('*').eq('battle_id', battleId);
		expect(inscrits.error).toBeNull();
		expect(inscrits.data).toEqual([]);
	});

	it('un élève inscrit lit sa bataille et SA seule ligne', async () => {
		const bataille = await combattantA.from('czar_battles').select('id, hp, ends_at');
		expect(bataille.error).toBeNull();
		expect(bataille.data?.map((b) => b.id)).toEqual([battleId]);
		const lignes = await combattantA.from('czar_fighters').select('student_id, hit_count');
		expect(lignes.error).toBeNull();
		expect(lignes.data).toEqual([{ student_id: combattantAId, hit_count: 0 }]);
		const lignesB = await combattantB.from('czar_fighters').select('student_id, hit_count');
		expect(lignesB.data).toEqual([{ student_id: combattantBId, hit_count: 4 }]);
	});

	it('élève non inscrit, admin : rien', async () => {
		for (const [nom, cl] of [
			['non inscrit', nonInscrit],
			['admin', admin]
		] as const) {
			for (const table of ['czar_battles', 'czar_fighters'] as const) {
				const { data, error } = await cl.from(table).select('*');
				expect(error, `${nom} → ${table}`).toBeNull();
				expect(data, `${nom} → ${table}`).toEqual([]);
			}
		}
	});

	it('anon : aucun droit sur les tables', async () => {
		for (const table of ['czar_battles', 'czar_fighters', 'czar_questions', 'czar_flags']) {
			const { error } = await anon
				.from(table as never)
				.select('*')
				.limit(1);
			expect(error?.code, table).toBe('42501');
		}
	});

	it('questions tirées et signalements : lecture refusée (42501) au prof et à l’élève', async () => {
		for (const [nom, cl] of [
			['prof', prof],
			['élève', combattantA]
		] as const) {
			for (const table of ['czar_questions', 'czar_flags']) {
				const { error } = await cl
					.from(table as never)
					.select('*')
					.limit(1);
				expect(error?.code, `${nom} → ${table}`).toBe('42501');
			}
		}
	});

	// ===========================================================================
	// 5. Écritures : aucune par un client
	// ===========================================================================

	it('le prof ne crée ni ne modifie ni ne supprime une bataille lui-même', async () => {
		const creation = await prof.from('czar_battles').insert({
			teacher_id: profId,
			class_id: await nouvelleClasse(),
			title: 'Pirate',
			join_code: 'ZZZZ',
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 5
		});
		expect(creation.error?.code).toBe('42501');
		const maj = await prof.from('czar_battles').update({ title: 'X' }).eq('id', battleId).select();
		expect(maj.error?.code).toBe('42501');
		const sup = await prof.from('czar_battles').delete().eq('id', battleId).select();
		expect(sup.error?.code).toBe('42501');
	});

	it('un élève ne modifie ni son bilan, ni la bataille, et ne s’inscrit pas lui-même', async () => {
		const bilan = await combattantA
			.from('czar_fighters')
			.update({ hit_count: 99 })
			.eq('battle_id', battleId)
			.select();
		expect(bilan.error?.code).toBe('42501');
		const bataille = await combattantA
			.from('czar_battles')
			.update({ title: 'X' })
			.eq('id', battleId)
			.select();
		expect(bataille.error?.code).toBe('42501');
		const inscription = await nonInscrit
			.from('czar_fighters')
			.insert({ battle_id: battleId, student_id: combattantAId });
		expect(inscription.error?.code).toBe('42501');
		const { data } = await service
			.from('czar_fighters')
			.select('hit_count')
			.eq('battle_id', battleId)
			.eq('student_id', combattantAId)
			.single();
		expect(data?.hit_count).toBe(0);
	});

	// ===========================================================================
	// 6. Contraintes
	// ===========================================================================

	it('un code ne désigne qu’une bataille ouverte ; un code mal formé est refusé', async () => {
		const doublon = await service.from('czar_battles').insert({
			teacher_id: profId,
			class_id: await nouvelleClasse(),
			title: 'Doublon',
			join_code: 'K7RX',
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 5
		});
		expect(doublon.error?.code).toBe('23505');
		const malForme = await service.from('czar_battles').insert({
			teacher_id: profId,
			class_id: await nouvelleClasse(),
			title: 'Mal formé',
			join_code: 'AB1O',
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 5
		});
		expect(malForme.error?.code).toBe('23514');
	});

	it('état incohérent refusé (23514) : PV sans départ, victoire avec des PV, fin sans issue', async () => {
		const id = await creerBataille('P4WT');
		const maintenant = new Date().toISOString();
		const dans8 = new Date(Date.now() + 480_000).toISOString();
		const essais: Array<[string, Database['public']['Tables']['czar_battles']['Update']]> = [
			['PV au lobby', { max_hp: 10, hp: 10 }],
			[
				'PV au-dessus du max',
				{ status: 'running', started_at: maintenant, ends_at: dans8, max_hp: 10, hp: 11 }
			],
			[
				'en cours sans heure de fin',
				{ status: 'running', started_at: maintenant, max_hp: 10, hp: 10 }
			],
			[
				'victoire avec des PV',
				{
					status: 'finished',
					started_at: maintenant,
					ends_at: dans8,
					finished_at: maintenant,
					max_hp: 10,
					hp: 3,
					outcome: 'victory'
				}
			],
			[
				'défaite à 0 PV',
				{
					status: 'finished',
					started_at: maintenant,
					ends_at: dans8,
					finished_at: maintenant,
					max_hp: 10,
					hp: 0,
					outcome: 'defeat'
				}
			],
			[
				'finie sans issue',
				{
					status: 'finished',
					started_at: maintenant,
					ends_at: dans8,
					finished_at: maintenant,
					max_hp: 10,
					hp: 3
				}
			]
		];
		for (const [nom, valeurs] of essais) {
			const { error } = await service.from('czar_battles').update(valeurs).eq('id', id);
			expect(error?.code, nom).toBe('23514');
		}
		// Témoin : un état cohérent passe
		const ok = await service
			.from('czar_battles')
			.update({ status: 'running', started_at: maintenant, ends_at: dans8, max_hp: 10, hp: 10 })
			.eq('id', id)
			.select('id');
		expect(ok.error).toBeNull();
		expect(ok.data).toHaveLength(1);
		await service.from('czar_battles').delete().eq('id', id);
	});

	// ===========================================================================
	// 7. Suppression
	// ===========================================================================

	it('supprimer la bataille emporte inscrits, questions et signalements ; pas le modèle', async () => {
		const classe = await nouvelleClasse();
		const id = await creerBataille('R8TV', classe);
		await service.from('czar_fighters').insert({ battle_id: id, student_id: combattantAId });
		await service
			.from('czar_questions')
			.insert({ battle_id: id, position: 0, template_id: modeleId, seed: 1, category_key: 'k' });
		const signal = await service
			.from('czar_flags')
			.insert({ battle_id: id, question_position: 0, student_id: combattantAId });
		expect(signal.error, signal.error?.message).toBeNull();
		// Le modèle tiré ne se supprime pas tant que la bataille existe
		const tot = await service.from('question_templates').delete().eq('id', modeleId).select('id');
		expect(tot.error?.code).toBe('23503');

		const sup = await service.from('czar_battles').delete().eq('id', id).select('id');
		expect(sup.data).toHaveLength(1);
		for (const [table, colonne] of [
			['czar_fighters', 'battle_id'],
			['czar_questions', 'battle_id'],
			['czar_flags', 'battle_id']
		] as const) {
			const { data } = await service
				.from(table as never)
				.select('*')
				.eq(colonne, id);
			expect(data, table).toEqual([]);
		}
	});

	// ===========================================================================
	// 8. Canal privé czar:<id>
	// ===========================================================================

	it('le prof et les inscrits reçoivent les annonces du serveur', async () => {
		const topic = `czar:${battleId}`;
		const recs = [];
		for (const cl of [prof, combattantA, combattantB]) {
			const r = await recepteur(cl, topic);
			expect(r.abonnement.status, r.abonnement.message).toBe('SUBSCRIBED');
			recs.push(r);
		}
		expect(
			await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 'PV : 129')
		).toBe(202);
		for (const r of recs) {
			await attendreReception(r.recus);
			expect(r.recus).toEqual([{ texte: 'PV : 129' }]);
		}
	});

	it('élève non inscrit, admin, anon : abonnement refusé', async () => {
		const temoin = await recepteur(combattantA, `czar:${battleId}`);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		for (const [nom, cl] of [
			['non inscrit', nonInscrit],
			['admin', admin],
			['anon', anon]
		] as const) {
			expectRefus((await recepteur(cl, `czar:${battleId}`)).abonnement, nom);
		}
	});

	it("un inscrit ne s'abonne pas au canal d'une autre bataille ni à un topic mal formé", async () => {
		for (const topic of [
			`czar:${autreBattleId}`,
			'czar:',
			'czar:pas-un-uuid',
			`czar:${battleId}x`
		]) {
			expectRefus((await recepteur(combattantA, topic)).abonnement, topic);
		}
	});

	it("aucun client n'y diffuse : ni un inscrit, ni le prof (socket et REST)", async () => {
		const topic = `czar:${battleId}`;
		const temoin = await recepteur(combattantB, topic);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		const emetteurA = await recepteur(combattantA, topic);
		const emetteurProf = await recepteur(prof, topic);
		expect(emetteurA.abonnement.status).toBe('SUBSCRIBED');
		expect(emetteurProf.abonnement.status).toBe('SUBSCRIBED');

		await emetteurA.channel.send({ type: 'broadcast', event: EVENEMENT, payload: { texte: 'A' } });
		await emetteurProf.channel.send({
			type: 'broadcast',
			event: EVENEMENT,
			payload: { texte: 'prof' }
		});
		await diffuserRest(await jetonDe(combattantA), CLE_ANON, topic, 'rest A');
		await diffuserRest(await jetonDe(prof), CLE_ANON, topic, 'rest prof');
		await attendre(ATTENTE_MS);
		expect(temoin.recus).toEqual([]);
		// Témoin du GESTE : le serveur, lui, passe
		expect(await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 'serveur')).toBe(
			202
		);
		await attendreReception(temoin.recus);
		expect(temoin.recus).toEqual([{ texte: 'serveur' }]);
	});
});
