/**
 * Les Comptes de Mère Ubu : gidouille du jour, Comptes du jour réussis, classement de l'école
 * =========================================================================================
 *
 * Chantier `comptes-mere-ubu`, étape 3 (phase 0 et question d'accès validées par David le
 * 2026-12-19). Le jeu de récréation rapporte comme les autres (type `comptes` de
 * `record_game_reward`) ; les Comptes du jour réussis sont gardés par le serveur et
 * comptés, dans le mois, par un classement borné à l'école.
 *
 * Ce que le fichier prouve :
 *   1. le client service enregistre une récompense de type `comptes`, avec son libellé au
 *      journal de l'élève ;
 *   2. un élève lit ses propres Comptes du jour réussis, pas ceux d'un autre, et n'en écrit
 *      aucun lui-même ;
 *   3. le classement : les élèves de SON école seulement, ni comptes de test, ni mois
 *      d'avant ; rang, prénom, nombre et `is_me`, rien d'autre ; rien sans école ;
 *      anon refusé ;
 *   4. une grille validée, juste ou fausse, laisse une trace au lieu `recreation` et une fiche
 *      de révision (ADR 0060) ; l'élève n'écrit pas ce lieu lui-même ; un autre élève
 *      n'en lit rien. DOIT échouer sans `…_trace_recreation.sql`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { connectPostgresClient, getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { rendreGrille } from '#lib/server/games/comptes.ts';
import { dateDuJour, grilleDe, type GrilleComptes } from '#lib/games/comptes/comptes.ts';
import { MODELES_RAYER } from '#lib/server/games/comptes-modele.ts';
import { casesRayees } from '#lib/ubumark/utils/rayer-answer.ts';

// ============================================================================
// TYPES
// ============================================================================

type LigneClassement = {
	rank: number;
	firstname: string | null;
	wins: number;
	is_me: boolean;
};

type Eleve = { id: string; email: string };

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TABLE = 'comptes_daily_wins';
const CLASSEMENT = 'comptes_school_leaderboard';

const ECOLE_A = 'zz-école comptes A';
const ECOLE_B = 'zz-école comptes B';

// ============================================================================
// HELPERS
// ============================================================================

function anonClient(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = anonClient();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function ecole(nom: string): Promise<string> {
	const pg = await getPostgresClient();
	// Reste d'une exécution interrompue : le nom d'école est unique
	await pg.query('delete from schools where name = $1', [nom]);
	const { rows } = await pg.query<{ id: string }>(
		`insert into schools (name, city, country) values ($1, 'zz', 'zz') returning id`,
		[nom]
	);
	return rows[0].id;
}

async function eleve(schoolId: string | null, isTest = false): Promise<Eleve> {
	const e = await TestData.profile().withRole('student').create();
	const pg = await getPostgresClient();
	await pg.query('update profiles set school_id = $1, is_test = $2 where id = $3', [
		schoolId,
		isTest,
		e.id
	]);
	return e;
}

/** Jours réussis, écrits comme le serveur (sous postgres) ; décalage en jours depuis aujourd'hui (Paris) */
async function reussis(e: Eleve, joursAvant: number[]) {
	const pg = await getPostgresClient();
	for (const j of joursAvant) {
		await pg.query(
			`insert into ${TABLE} (student_id, played_on)
			 values ($1, (now() at time zone 'Europe/Paris')::date - $2::int)`,
			[e.id, j]
		);
	}
}

async function classement(client: SupabaseClient<Database>): Promise<LigneClassement[]> {
	const { data, error } = await client.rpc(CLASSEMENT as never);
	expect(error).toBeNull();
	return (data ?? []) as LigneClassement[];
}

/** Jours du mois en cours déjà passés (aujourd'hui compris), à Paris */
async function joursDuMois(): Promise<number> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ n: number }>(
		`select extract(day from (now() at time zone 'Europe/Paris'))::int as n`
	);
	return rows[0].n;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Comptes de Mère Ubu : récompense du jour', () => {
	let schoolId: string;
	let e: Eleve;

	beforeAll(async () => {
		await cleanupAllTestData();
		schoolId = await ecole('zz-école comptes récompense');
		e = await eleve(schoolId);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		for (const table of ['daily_game_rewards', 'weekly_best_rewards', 'gidouilles_activity']) {
			await pg.query(`delete from ${table} where student_id = $1`, [e.id]);
		}
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [schoolId]);
	});

	it('le client service enregistre une récompense de type comptes', async () => {
		const { data, error } = await createServiceRoleClient().rpc('record_game_reward', {
			p_student_id: e.id,
			p_game_type: 'comptes',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: 4,
			p_school_id: schoolId
		});
		expect(error).toBeNull();
		expect(data?.[0]).toMatchObject({ is_first_win: true, actual_reward: 1 });
	});

	it('des envois simultanés ne versent qu’une gidouille par jour (course mesurée par l’audit)', async () => {
		const pg = await getPostgresClient();
		const autre = await eleve(schoolId);
		try {
			// Douze connexions distinctes, appels lancés ensemble : de vraies transactions
			// simultanées (par l'API, la file de connexions les sérialise et masque la course)
			const connexions = await Promise.all(
				Array.from({ length: 12 }, () => connectPostgresClient())
			);
			try {
				await Promise.all(
					connexions.map((c) =>
						c.query(
							`select * from credit_daily_game_reward($1, 'comptes', gen_random_uuid(), 1, $2)`,
							[autre.id, schoolId]
						)
					)
				);
			} finally {
				await Promise.all(connexions.map((c) => c.end()));
			}
			const { rows } = await pg.query<{ premieres: number; gidouilles: number }>(
				`select (select count(*) from daily_game_rewards
				          where student_id = $1 and is_first_win_of_day)::int as premieres,
				        (select gidouilles from profiles where id = $1)::int as gidouilles`,
				[autre.id]
			);
			expect(rows[0].premieres).toBe(1);
			expect(rows[0].gidouilles).toBe(1);
		} finally {
			for (const table of ['daily_game_rewards', 'weekly_best_rewards', 'gidouilles_activity']) {
				await pg.query(`delete from ${table} where student_id = $1`, [autre.id]);
			}
		}
	});

	it('Compte du jour réussi deux fois : gardé une fois, une seule gidouille (vrai client service)', async () => {
		const pg = await getPostgresClient();
		const joueur = await eleve(schoolId);
		const date = dateDuJour();
		const partie = { kind: 'jour', date } as const;
		const rayees = casesRayees((grilleDe(partie) as GrilleComptes).rayees);
		const deps = {
			service: createServiceRoleClient(),
			eleve: await clientFor(joueur.email),
			studentId: joueur.id,
			schoolId
		};
		try {
			expect(await rendreGrille(deps, { partie, rayees, renvoi: false })).toEqual({
				juste: true,
				recompense: 'versee',
				compte_du_jour_nouveau: true
			});
			expect(await rendreGrille(deps, { partie, rayees, renvoi: false })).toEqual({
				juste: true,
				recompense: 'deja_gagnee',
				compte_du_jour_nouveau: false
			});
			const { rows } = await pg.query<{ n: number }>(
				`select count(*)::int as n from comptes_daily_wins where student_id = $1`,
				[joueur.id]
			);
			expect(rows[0].n).toBe(1);
		} finally {
			await pg.query('delete from comptes_daily_wins where student_id = $1', [joueur.id]);
			for (const table of ['daily_game_rewards', 'weekly_best_rewards', 'gidouilles_activity']) {
				await pg.query(`delete from ${table} where student_id = $1`, [joueur.id]);
			}
		}
	});

	it('récompense impossible (école inconnue) : le Compte du jour reste gardé, échec annoncé', async () => {
		const pg = await getPostgresClient();
		const joueur = await eleve(schoolId);
		const partie = { kind: 'jour', date: dateDuJour() } as const;
		const rayees = casesRayees((grilleDe(partie) as GrilleComptes).rayees);
		try {
			const r = await rendreGrille(
				{
					service: createServiceRoleClient(),
					eleve: await clientFor(joueur.email),
					studentId: joueur.id,
					schoolId: '00000000-0000-4000-8000-00000000dead'
				},
				{ partie, rayees, renvoi: false }
			);
			expect(r).toEqual({ juste: true, recompense: 'echec', compte_du_jour_nouveau: true });
			const { rows } = await pg.query<{ n: number }>(
				`select count(*)::int as n from comptes_daily_wins where student_id = $1`,
				[joueur.id]
			);
			expect(rows[0].n).toBe(1);
		} finally {
			await pg.query('delete from comptes_daily_wins where student_id = $1', [joueur.id]);
		}
	});

	it('un élève n’appelle pas lui-même la récompense des Comptes', async () => {
		const client = await clientFor(e.email);
		const { error } = await client.rpc('record_game_reward', {
			p_student_id: e.id,
			p_game_type: 'comptes',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: 6,
			p_school_id: schoolId
		});
		expect(error?.code).toBe('42501');
	});

	it('libellés du journal : récompense du jour et de la semaine', async () => {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ jour: string; semaine: string }>(
			`select generate_reward_event_description('gidouilles_activity', 'daily_game_reward:comptes') as jour,
			        generate_reward_event_description('gidouilles_activity', 'weekly_best_game_bonus:comptes') as semaine`
		);
		expect(rows[0]).toEqual({
			jour: 'Comptes de Mère Ubu : récompense quotidienne',
			semaine: 'Comptes de Mère Ubu : récompense hebdomadaire'
		});
	});
});

describe('Comptes du jour réussis et classement de l’école', () => {
	let a1: Eleve;
	let a2: Eleve;
	let aTest: Eleve;
	let aMoisDernier: Eleve;
	let b1: Eleve;
	let sansEcole: Eleve;
	let ecoles: string[];

	beforeAll(async () => {
		await cleanupAllTestData();
		const a = await ecole(ECOLE_A);
		const b = await ecole(ECOLE_B);
		ecoles = [a, b];
		a1 = await eleve(a);
		a2 = await eleve(a);
		aTest = await eleve(a, true);
		aMoisDernier = await eleve(a);
		b1 = await eleve(b);
		sansEcole = await eleve(null);
		const n = await joursDuMois();
		// a2 : deux Comptes ce mois-ci (aujourd'hui et hier si hier est dans le mois)
		await reussis(a1, [0]);
		await reussis(a2, n >= 2 ? [0, 1] : [0]);
		await reussis(aTest, [0]);
		await reussis(aMoisDernier, [n]); // le dernier jour du mois d'avant
		await reussis(b1, [0]);
		await reussis(sansEcole, [0]);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		const ids = [a1, a2, aTest, aMoisDernier, b1, sansEcole].filter(Boolean).map((x) => x.id);
		await pg.query(`delete from ${TABLE} where student_id = any($1)`, [ids]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = any($1)', [ecoles]);
	});

	it('un élève lit ses Comptes du jour réussis, pas ceux d’un autre', async () => {
		const client = await clientFor(a1.email);
		const { data, error } = await client.from(TABLE as never).select('student_id');
		expect(error).toBeNull();
		const ids = ((data ?? []) as { student_id: string }[]).map((l) => l.student_id);
		expect(ids).toEqual([a1.id]);
	});

	it('un élève n’écrit pas lui-même un Compte du jour réussi', async () => {
		const client = await clientFor(a1.email);
		const { error } = await client
			.from(TABLE as never)
			.insert({ student_id: a1.id, played_on: '2020-01-01' } as never);
		expect(error).not.toBeNull();
		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select 1 from ${TABLE} where student_id = $1 and played_on = '2020-01-01'`,
			[a1.id]
		);
		expect(rows).toHaveLength(0);
	});

	it('un élève ne modifie ni n’efface sa ligne ; anon ne lit rien', async () => {
		const client = await clientFor(a1.email);
		await client
			.from(TABLE as never)
			.update({ played_on: '2020-01-02' } as never)
			.eq('student_id', a1.id);
		await client
			.from(TABLE as never)
			.delete()
			.eq('student_id', a1.id);
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ n: number }>(
			`select count(*)::int as n from ${TABLE} where student_id = $1
			   and played_on = (now() at time zone 'Europe/Paris')::date`,
			[a1.id]
		);
		expect(rows[0].n).toBe(1);
		const { data } = await anonClient()
			.from(TABLE as never)
			.select('student_id');
		expect(data ?? []).toEqual([]);
	});

	it('classement : les élèves de son école qui ont réussi ce mois-ci', async () => {
		const n = await joursDuMois();
		const lignes = await classement(await clientFor(a1.email));
		expect(lignes).toHaveLength(2);
		const moi = lignes.find((l) => l.is_me);
		const camarade = lignes.find((l) => !l.is_me);
		expect(moi).toMatchObject({ wins: 1 });
		expect(camarade).toMatchObject({ wins: n >= 2 ? 2 : 1 });
	});

	it('rang, prénom, nombre et is_me : rien d’autre', async () => {
		const [ligne] = await classement(await clientFor(a1.email));
		expect(Object.keys(ligne).sort()).toEqual(['firstname', 'is_me', 'rank', 'wins']);
	});

	it('un élève d’une autre école ne voit que la sienne', async () => {
		const lignes = await classement(await clientFor(b1.email));
		expect(lignes).toHaveLength(1);
		expect(lignes[0].is_me).toBe(true);
	});

	it('un élève sans école ne voit rien', async () => {
		expect(await classement(await clientFor(sansEcole.email))).toEqual([]);
	});

	it('anon ne peut pas l’appeler', async () => {
		const { data, error } = await anonClient().rpc(CLASSEMENT as never);
		expect(data).toBeNull();
		expect(error).not.toBeNull();
	});
});

describe('Une grille validée est une réponse (ADR 0060)', () => {
	type Trace = { success: boolean; source: string; place: string; grade: number };
	const MODELE = MODELES_RAYER.relatifs.grande;
	const PARTIE = { kind: 'registre', numero: 13 } as const;
	const SOLUTION = casesRayees((grilleDe(PARTIE) as GrilleComptes).rayees);

	let joueur: Eleve;
	let client: SupabaseClient<Database>;

	const traces = async (): Promise<Trace[]> => {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<Trace>(
			`select success, source, place, grade from skill_attempts
			  where student_id = $1 and template_id = $2 order by created_at`,
			[joueur.id, MODELE]
		);
		return rows;
	};

	const rendre = (rayees: typeof SOLUTION) =>
		rendreGrille(
			{ service: createServiceRoleClient(), eleve: client, studentId: joueur.id, schoolId: null },
			{ partie: PARTIE, rayees, renvoi: false }
		);

	beforeAll(async () => {
		await cleanupAllTestData();
		joueur = await eleve(null);
		client = await clientFor(joueur.email);
		// Le modèle vit en prod (contenu), pas dans les migrations
		const { error } = await createServiceRoleClient()
			.from('question_templates')
			.upsert({
				id: MODELE,
				title: 'zz-grille à rayer',
				type: 'numerical_exact',
				level: 1,
				grades: ['5'],
				status: 'published',
				variations: [{}]
			});
		if (error) throw new Error(`modèle de test : ${error.message}`);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from skill_attempts where student_id = $1', [joueur.id]);
		await pg.query('delete from srs_card_stats where user_id = $1', [joueur.id]);
		await pg.query('delete from question_templates where id = $1', [MODELE]);
		await cleanupAllTestData();
	});

	it('fausse puis juste : deux traces en récréation, et la révision replanifiée', async () => {
		expect((await rendre(SOLUTION.slice(1))).juste).toBe(false);
		expect((await rendre(SOLUTION)).juste).toBe(true);
		expect(await traces()).toEqual([
			{ success: false, source: 'auto', place: 'recreation', grade: 1 },
			{ success: true, source: 'auto', place: 'recreation', grade: 3 }
		]);
		const { data: fiche } = await client
			.from('srs_card_stats')
			.select('*')
			.eq('user_id', joueur.id);
		expect(fiche).toHaveLength(1);
	});

	it('l’élève n’écrit pas lui-même une trace de récréation, mais lit les siennes', async () => {
		const { error } = await client.from('skill_attempts').insert({
			student_id: joueur.id,
			template_id: MODELE,
			success: true,
			source: 'auto',
			place: 'recreation'
		});
		expect(error?.code).toBe('42501');
		const { data } = await client.from('skill_attempts').select('place');
		expect(new Set((data ?? []).map((t) => t.place))).toEqual(new Set(['recreation']));
	});

	it('l’élève écrit toujours ses traces de série', async () => {
		const { error } = await client.from('skill_attempts').insert({
			student_id: joueur.id,
			template_id: MODELE,
			success: true,
			source: 'auto',
			place: 'typing'
		});
		expect(error).toBeNull();
	});

	it('un autre élève n’en lit rien', async () => {
		const autre = await eleve(null);
		const { data } = await (await clientFor(autre.email)).from('skill_attempts').select('id');
		expect(data).toEqual([]);
	});
});
