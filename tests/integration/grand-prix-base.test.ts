/**
 * Grand Prix de Phynances — la base (PR 1 du chantier `course-chevaux`)
 * =====================================================================
 *
 * Migration `20261210044659_grand_prix_base.sql`. Question d'accès tranchée
 * par David (ADR 0052, point 5) : « pendant la course, un élève voit les noms
 * de course et l'avancée des écuries, jamais un prénom ni la réponse d'un autre
 * élève ; le prof voit qui est qui ».
 *
 * Ce que le fichier prouve :
 *   1. Le prof de la course lit la course, ses écuries et TOUS ses cavaliers.
 *   2. Un cavalier lit sa course, ses écuries et SA SEULE ligne de cavalier.
 *   3. Personne d'autre (élève de la classe non inscrit, admin, anon) ne lit
 *      rien. (Mono-professeur : un seul compte prof existe, pas d'« autre prof ».)
 *   4. Les questions tirées (graines) : lecture refusée à tout client (42501).
 *   5. Aucune écriture par un client, prof compris.
 *   6. La copie de teacher_id sur écuries et cavaliers ne peut pas mentir.
 *   7. Un code ne désigne qu'une course ouverte ; une course finie le libère.
 *   8. Effacement : la course emporte écuries, cavaliers et questions ;
 *      un modèle tiré dans une course ne se supprime pas.
 *   9. Canal privé `grand-prix:<id>` : le prof et les cavaliers reçoivent les
 *      annonces du serveur ; personne d'autre ne s'abonne ; aucun client
 *      n'y diffuse, pas même un cavalier ; le canal PUBLIC de même nom ne
 *      reçoit rien des annonces privées.
 *
 * Les TÉMOINS positifs (1, 2, 9) échouent sans la migration.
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
const TOPIC_GARDE_SOCKET = 'test-garde-socket-grand-prix';

/** Au-delà, on conclut que le broadcast n'arrivera pas. */
const ATTENTE_MS = 2_500;

const EVENEMENT = 'strides';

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

describe('Grand Prix : la base et son canal privé', { timeout: 120_000 }, () => {
	let prof: Client;
	let admin: Client;
	let cavalierA: Client;
	let cavalierB: Client;
	let nonInscrit: Client;
	let anon: Client;
	let profId: string;
	let cavalierAId: string;
	let cavalierBId: string;
	let classId: string;
	let raceId: string;
	let autreRaceId: string;
	let tous: Client[];

	/** Une classe neuve par course : une seule course non finie par classe (PR 2) */
	async function nouvelleClasse(): Promise<string> {
		return (await TestData.class().withName('Autre classe Grand Prix').create()).id;
	}

	async function creerCourse(code: string, classe?: string): Promise<string> {
		const { data, error } = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: profId,
				class_id: classe ?? (await nouvelleClasse()),
				title: 'Automatismes de la semaine',
				join_code: code,
				team_count: 2,
				strides_per_rider: 5,
				question_count: 20
			})
			.select('id')
			.single();
		expect(error).toBeNull();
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
		cavalierAId = a.id;
		cavalierBId = b.id;

		classId = (await TestData.class().withName('Classe Grand Prix').create()).id;
		const membres = await service
			.from('class_members')
			.insert([a, b, n].map((e) => ({ class_id: classId, student_id: e.id, status: 'active' })));
		expect(membres.error).toBeNull();

		raceId = await creerCourse('K7RX', classId);
		// Seconde course du même prof, dont A n'est pas cavalier
		autreRaceId = await creerCourse('M3QZ');

		const ecuries = await service.from('grand_prix_teams').insert([
			// Même jeu de clés sur chaque ligne : PostgREST mettrait NULL aux absentes
			{ race_id: raceId, teacher_id: profId, team_index: 0, strides: 0 },
			{ race_id: raceId, teacher_id: profId, team_index: 1, strides: 4 },
			{ race_id: autreRaceId, teacher_id: profId, team_index: 0, strides: 0 }
		]);
		expect(ecuries.error).toBeNull();
		const cavaliers = await service.from('grand_prix_riders').insert([
			{
				race_id: raceId,
				teacher_id: profId,
				student_id: a.id,
				team_index: 0,
				race_name: 'Comète Pifométrique',
				correct_count: 0
			},
			{
				race_id: raceId,
				teacher_id: profId,
				student_id: b.id,
				team_index: 1,
				race_name: 'Gidouille Volante',
				correct_count: 4
			}
		]);
		expect(cavaliers.error).toBeNull();

		prof = await connecter(p.email);
		admin = await connecter(ad.email);
		cavalierA = await connecter(a.email);
		cavalierB = await connecter(b.email);
		nonInscrit = await connecter(n.email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		tous = [prof, admin, cavalierA, cavalierB, nonInscrit, anon];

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
		await service.from('grand_prix_races').delete().in('id', [raceId, autreRaceId]);
		await cleanupAllTestData();
	});

	// ===========================================================================
	// 1-3. Lectures
	// ===========================================================================

	it('le prof de la course lit la course, ses écuries et tous ses cavaliers', async () => {
		const course = await prof.from('grand_prix_races').select('id').eq('id', raceId);
		expect(course.error).toBeNull();
		expect(course.data).toHaveLength(1);

		const ecuries = await prof.from('grand_prix_teams').select('team_index').eq('race_id', raceId);
		expect(ecuries.data?.map((e) => e.team_index).sort()).toEqual([0, 1]);

		const cavaliers = await prof
			.from('grand_prix_riders')
			.select('student_id, race_name')
			.eq('race_id', raceId);
		expect(cavaliers.error).toBeNull();
		expect(cavaliers.data?.map((c) => c.student_id).sort()).toEqual(
			[cavalierAId, cavalierBId].sort()
		);
	});

	it('un cavalier lit sa course, ses écuries et sa SEULE ligne de cavalier', async () => {
		const course = await cavalierA
			.from('grand_prix_races')
			.select('id, join_code')
			.eq('id', raceId);
		expect(course.error).toBeNull();
		expect(course.data).toEqual([{ id: raceId, join_code: 'K7RX' }]);

		const ecuries = await cavalierA
			.from('grand_prix_teams')
			.select('team_index, strides')
			.eq('race_id', raceId)
			.order('team_index');
		expect(ecuries.data).toEqual([
			{ team_index: 0, strides: 0 },
			{ team_index: 1, strides: 4 }
		]);

		const cavaliers = await cavalierA.from('grand_prix_riders').select('student_id, race_name');
		expect(cavaliers.error).toBeNull();
		// Jamais la ligne de B : elle relierait B à son nom de course.
		expect(cavaliers.data).toEqual([{ student_id: cavalierAId, race_name: 'Comète Pifométrique' }]);
	});

	it("un cavalier ne lit rien d'une autre course", async () => {
		const course = await cavalierA.from('grand_prix_races').select('id').eq('id', autreRaceId);
		expect(course.error).toBeNull();
		expect(course.data).toEqual([]);
		const ecuries = await cavalierA
			.from('grand_prix_teams')
			.select('team_index')
			.eq('race_id', autreRaceId);
		expect(ecuries.error).toBeNull();
		expect(ecuries.data).toEqual([]);
	});

	it('élève de la classe non inscrit, admin : rien', async () => {
		for (const [nom, cl] of [
			['non inscrit', nonInscrit],
			['admin', admin]
		] as const) {
			const course = await cl.from('grand_prix_races').select('id').eq('id', raceId);
			expect(course.error, nom).toBeNull();
			expect(course.data, nom).toEqual([]);
			const ecuries = await cl.from('grand_prix_teams').select('team_index').eq('race_id', raceId);
			expect(ecuries.data, nom).toEqual([]);
			const cavaliers = await cl
				.from('grand_prix_riders')
				.select('student_id')
				.eq('race_id', raceId);
			expect(cavaliers.data, nom).toEqual([]);
		}
	});

	it('anon : aucun droit sur les tables', async () => {
		for (const table of ['grand_prix_races', 'grand_prix_teams', 'grand_prix_riders'] as const) {
			const { error } = await anon.from(table).select('*').limit(1);
			// Droits révoqués : 42501, pas seulement zéro ligne (un GRANT rendu à
			// anon passerait sinon inaperçu derrière la RLS).
			expect(error?.code, table).toBe('42501');
		}
	});

	// ===========================================================================
	// 4. Questions tirées : service_role seul
	// ===========================================================================

	it('les graines : lecture refusée (42501) au prof, au cavalier, à anon', async () => {
		for (const cl of [prof, cavalierA, anon]) {
			const { error } = await cl.from('grand_prix_questions').select('*').limit(1);
			expect(error?.code).toBe('42501');
		}
	});

	// ===========================================================================
	// 5. Aucune écriture par un client
	// ===========================================================================

	it('le prof ne crée pas de course lui-même', async () => {
		const { error } = await prof.from('grand_prix_races').insert({
			teacher_id: profId,
			class_id: classId,
			title: 'Course pirate',
			join_code: 'P1RT',
			team_count: 2,
			strides_per_rider: 5,
			question_count: 5
		});
		expect(error?.code).toBe('42501');
	});

	it("un cavalier ne modifie ni son bilan, ni les foulées, ni l'état de la course", async () => {
		const bilan = await cavalierA
			.from('grand_prix_riders')
			.update({ correct_count: 99 })
			.eq('race_id', raceId)
			.eq('student_id', cavalierAId)
			.select();
		expect(bilan.error?.code).toBe('42501');

		const foulees = await cavalierA
			.from('grand_prix_teams')
			.update({ strides: 999 })
			.eq('race_id', raceId)
			.select();
		expect(foulees.error?.code).toBe('42501');

		const etat = await prof
			.from('grand_prix_races')
			.update({ winner_team: 1 })
			.eq('id', raceId)
			.select();
		expect(etat.error?.code).toBe('42501');

		const lu = await service
			.from('grand_prix_teams')
			.select('team_index, strides')
			.eq('race_id', raceId)
			.order('team_index');
		expect(lu.data).toEqual([
			{ team_index: 0, strides: 0 },
			{ team_index: 1, strides: 4 }
		]);
	});

	it("un élève non inscrit ne s'ajoute pas comme cavalier", async () => {
		const { data: moi } = await nonInscrit.auth.getUser();
		const { error } = await nonInscrit.from('grand_prix_riders').insert({
			race_id: raceId,
			teacher_id: profId,
			student_id: moi.user?.id as string,
			team_index: 0,
			race_name: 'Passager clandestin'
		});
		expect(error?.code).toBe('42501');
	});

	it('ni le prof ni un cavalier ne suppriment rien', async () => {
		const a = await prof.from('grand_prix_races').delete().eq('id', raceId).select();
		expect(a.error?.code).toBe('42501');
		const b = await cavalierA.from('grand_prix_riders').delete().eq('race_id', raceId).select();
		expect(b.error?.code).toBe('42501');
	});

	// ===========================================================================
	// 6. teacher_id recopié : toujours exact
	// ===========================================================================

	it('une écurie ou un cavalier au prof inexact est refusé (23503)', async () => {
		const ecurie = await service
			.from('grand_prix_teams')
			.insert({ race_id: raceId, teacher_id: cavalierAId, team_index: 2 });
		expect(ecurie.error?.code).toBe('23503');

		// Seconde course : A n'y est pas encore (sinon la clé primaire refuserait d'abord)
		const cavalier = await service.from('grand_prix_riders').insert({
			race_id: autreRaceId,
			teacher_id: cavalierAId,
			student_id: cavalierAId,
			team_index: 0,
			race_name: 'Faux prof'
		});
		expect(cavalier.error?.code).toBe('23503');
	});

	it('un cavalier dans une écurie absente est refusé (23503)', async () => {
		const { error } = await service.from('grand_prix_riders').insert({
			race_id: autreRaceId,
			teacher_id: profId,
			student_id: cavalierAId,
			team_index: 3,
			race_name: 'Écurie fantôme'
		});
		expect(error?.code).toBe('23503');
	});

	// ===========================================================================
	// 7. Code de course
	// ===========================================================================

	it('un code ne désigne qu’une course ouverte ; une course finie le libère', async () => {
		const doublon = await service.from('grand_prix_races').insert({
			teacher_id: profId,
			class_id: await nouvelleClasse(),
			title: 'Doublon',
			join_code: 'K7RX',
			team_count: 2,
			strides_per_rider: 5,
			question_count: 5
		});
		expect(doublon.error?.code).toBe('23505');

		const finie = await creerCourse('W9TT');
		const fin = await service
			.from('grand_prix_races')
			.update({
				status: 'finished',
				started_at: new Date().toISOString(),
				finished_at: new Date().toISOString()
			})
			.eq('id', finie)
			.select('id');
		expect(fin.data).toHaveLength(1);
		const reprise = await creerCourse('W9TT');
		await service.from('grand_prix_races').delete().in('id', [finie, reprise]);
	});

	it('un code mal formé est refusé (23514)', async () => {
		for (const code of ['k7rx', 'K7R', 'K0RX', 'KIRX']) {
			const { error } = await service.from('grand_prix_races').insert({
				teacher_id: profId,
				class_id: classId,
				title: 'Code',
				join_code: code,
				team_count: 2,
				strides_per_rider: 5,
				question_count: 5
			});
			expect(error?.code, code).toBe('23514');
		}
	});

	it('vainqueur hors arrivée, arrivée avant le départ : refusés (23514)', async () => {
		const id = await creerCourse('S4TT');
		const vainqueurTot = await service
			.from('grand_prix_races')
			.update({ status: 'running', started_at: new Date().toISOString(), winner_team: 0 })
			.eq('id', id)
			.select('id');
		expect(vainqueurTot.error?.code).toBe('23514');
		const depart = new Date();
		const avant = new Date(depart.getTime() - 60_000);
		const arriveeAvant = await service
			.from('grand_prix_races')
			.update({
				status: 'finished',
				started_at: depart.toISOString(),
				finished_at: avant.toISOString()
			})
			.eq('id', id)
			.select('id');
		expect(arriveeAvant.error?.code).toBe('23514');
		await service.from('grand_prix_races').delete().eq('id', id);
	});

	// ===========================================================================
	// 8. Effacement
	// ===========================================================================

	it('supprimer la course emporte écuries, cavaliers et questions ; pas le modèle tiré', async () => {
		const { data: modele, error: modeleErreur } = await service
			.from('question_templates')
			.insert({
				type: 'fill_in_blanks',
				title: 'Grand Prix ZZ',
				level: 1,
				grades: ['6'],
				status: 'draft',
				variations: [
					{ statement: 'Combien font $$2+2$$ ? ____', blanks: [{ expectedAnswer: '4' }] }
				]
			})
			.select('id')
			.single();
		expect(modeleErreur, 'décor : modèle').toBeNull();
		const modeleId = (modele as { id: string }).id;
		const id = await creerCourse('E8FF');
		const question = await service
			.from('grand_prix_questions')
			.insert({ race_id: id, position: 0, template_id: modeleId, seed: 42, category_key: 'c' });
		expect(question.error).toBeNull();
		// NO ACTION : le modèle d'une course en cours ne disparaît pas
		const supModele = await service.from('question_templates').delete().eq('id', modeleId);
		expect(supModele.error?.code).toBe('23503');

		await service
			.from('grand_prix_teams')
			.insert({ race_id: id, teacher_id: profId, team_index: 0 });
		await service.from('grand_prix_riders').insert({
			race_id: id,
			teacher_id: profId,
			student_id: cavalierAId,
			team_index: 0,
			race_name: 'Éphémère'
		});
		const sup = await service.from('grand_prix_races').delete().eq('id', id).select('id');
		expect(sup.data).toHaveLength(1);
		const ecuries = await service.from('grand_prix_teams').select('race_id').eq('race_id', id);
		const cavaliers = await service.from('grand_prix_riders').select('race_id').eq('race_id', id);
		const questions = await service
			.from('grand_prix_questions')
			.select('race_id')
			.eq('race_id', id);
		expect(ecuries.data).toEqual([]);
		expect(cavaliers.data).toEqual([]);
		expect(questions.data).toEqual([]);
		// La course partie, le modèle se supprime
		const fin = await service.from('question_templates').delete().eq('id', modeleId).select('id');
		expect(fin.data).toHaveLength(1);
	});

	// ===========================================================================
	// 9. Canal privé grand-prix:<id>
	// ===========================================================================

	it('le prof et les cavaliers reçoivent les annonces du serveur', async () => {
		const topic = `grand-prix:${raceId}`;
		const recs = [];
		for (const cl of [prof, cavalierA, cavalierB]) {
			const r = await recepteur(cl, topic);
			expect(r.abonnement.status, r.abonnement.message).toBe('SUBSCRIBED');
			recs.push(r);
		}
		expect(await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 'B : 5')).toBe(
			202
		);
		for (const r of recs) {
			await attendreReception(r.recus);
			expect(r.recus).toEqual([{ texte: 'B : 5' }]);
		}
	});

	it('élève non inscrit, admin, anon : abonnement refusé', async () => {
		// Témoin dans le même test : le canal s'ouvre bien à un cavalier
		const temoin = await recepteur(cavalierA, `grand-prix:${raceId}`);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		for (const [nom, cl] of [
			['non inscrit', nonInscrit],
			['admin', admin],
			['anon', anon]
		] as const) {
			expectRefus((await recepteur(cl, `grand-prix:${raceId}`)).abonnement, nom);
		}
	});

	it("un cavalier ne s'abonne pas au canal d'une autre course ni à un topic mal formé", async () => {
		for (const topic of [
			`grand-prix:${autreRaceId}`,
			'grand-prix:',
			'grand-prix:pas-un-uuid',
			`grand-prix:${raceId}x`
		]) {
			expectRefus((await recepteur(cavalierA, topic)).abonnement, topic);
		}
	});

	it("aucun client n'y diffuse : ni un cavalier, ni le prof (socket et REST)", async () => {
		// Témoin du GESTE : les mêmes envois, sur un canal public sans rapport, arrivent.
		const neutre = `test-grand-prix-temoin-${raceId}`;
		const temoinPublic = await recepteur(cavalierB, neutre, false);
		const emetteurPublic = await recepteur(cavalierA, neutre, false);
		expect(temoinPublic.abonnement.status).toBe('SUBSCRIBED');
		expect(emetteurPublic.abonnement.status).toBe('SUBSCRIBED');
		await emetteurPublic.channel.send({
			type: 'broadcast',
			event: EVENEMENT,
			payload: { texte: 'socket' }
		});
		expect(await diffuserRest(await jetonDe(cavalierA), CLE_ANON, neutre, 'rest', false)).toBe(202);
		await attendreReception(temoinPublic.recus, 2);
		expect(temoinPublic.recus).toEqual([{ texte: 'socket' }, { texte: 'rest' }]);

		const topic = `grand-prix:${raceId}`;
		const temoin = await recepteur(cavalierB, topic);
		expect(temoin.abonnement.status).toBe('SUBSCRIBED');
		const emetteurA = await recepteur(cavalierA, topic);
		const emetteurProf = await recepteur(prof, topic);
		expect(emetteurA.abonnement.status).toBe('SUBSCRIBED');
		expect(emetteurProf.abonnement.status).toBe('SUBSCRIBED');

		await emetteurA.channel.send({ type: 'broadcast', event: EVENEMENT, payload: { texte: 'A' } });
		await emetteurProf.channel.send({
			type: 'broadcast',
			event: EVENEMENT,
			payload: { texte: 'prof' }
		});
		await diffuserRest(await jetonDe(cavalierA), CLE_ANON, topic, 'rest A');
		await diffuserRest(await jetonDe(prof), CLE_ANON, topic, 'rest prof');
		await attendre(ATTENTE_MS);
		expect(temoin.recus).toEqual([]);
	});

	it('le canal PUBLIC de même nom ne reçoit rien des annonces du serveur', async () => {
		// Realtime sépare canaux privés et publics de même nom : n'importe qui ouvre
		// le public, mais les annonces partent en privé (à garder côté serveur).
		const topic = `grand-prix:${raceId}`;
		const prive = await recepteur(cavalierA, topic);
		expect(prive.abonnement.status).toBe('SUBSCRIBED');
		const publics = [];
		for (const cl of [anon, nonInscrit]) {
			const r = await recepteur(cl, topic, false);
			expect(r.abonnement.status).toBe('SUBSCRIBED');
			publics.push(r);
		}
		expect(await diffuserRest(TEST_SERVICE_ROLE_KEY, TEST_SERVICE_ROLE_KEY, topic, 'C : 7')).toBe(
			202
		);
		await attendreReception(prive.recus);
		expect(prive.recus).toEqual([{ texte: 'C : 7' }]);
		for (const r of publics) expect(r.recus).toEqual([]);
	});
});
