/**
 * Les Péages d'Empoche-les-Bains : une grille vérifiée, de bout en bout en base
 * =============================================================================
 *
 * Chantier `peages`, PR 3 (phase 0 et question d'accès validées par David le 2026-12-27).
 * Migration `20261227083736_peages_recreation.sql` : sans elle, `record_game_reward` refuse le
 * type `peages`, les libellés manquent, la table et le classement n'existent pas.
 *
 * Ce que le fichier prouve :
 *   1. fausse puis juste : deux traces en récréation sur le modèle de même sorte ;
 *   2. Péage puis Écluse du jour, le même jour : une seule ligne, une seule gidouille ;
 *   3. un élève ne se verse pas la récompense lui-même ;
 *   4. libellés du journal et du message de fin de semaine ;
 *   5. l'élève lit ses jours seuls et n'écrit rien ; le classement est borné à l'école et au
 *      mois, hors comptes de test, fermé à anon.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { dateDuJour } from '#lib/games/comptes/comptes.ts';
import { grilleDe, type Partie } from '#lib/games/peages/peages.ts';
import { rendrePeage } from '#lib/server/games/peages.ts';
import type { Case } from '#lib/ubumark/types/traverser.ts';
import { caseDuRang, cheminsDeLaGrille } from '#lib/ubumark/utils/traverser-moteur.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();
const NOM_ECOLE = 'zz-école péages';
/** Écluse 8 : distances, grande grille, valeur 6 */
const ECLUSE_8: Partie = { kind: 'grille', campagne: 'ecluses', numero: 8 };
const MODELES = ['04-traverser-produits-grande', '06-traverser-distances-grande'].map((nom) =>
	JSON.parse(readFileSync(`scripts/questions/traverser-modeles/${nom}.json`, 'utf8'))
);
const [PRODUITS, DISTANCES]: string[] = MODELES.map((m) => m.id);

const client = () =>
	createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});

const solution = (p: Partie): Case[] => grilleDe(p)!.chemin;

/** Un chemin complet qui n'est pas le bon */
function mauvais(p: Partie): Case[] {
	const g = grilleDe(p)!;
	const bon = JSON.stringify(g.chemin);
	return cheminsDeLaGrille(g.colonnes, g.lignes)
		.map((rangs) => rangs.map((r) => caseDuRang(r, g.colonnes)))
		.find((c) => JSON.stringify(c) !== bon)!;
}

describe('Péages d’Empoche-les-Bains', () => {
	let ecole: string;
	let eleve: { id: string; email: string };
	let connecte: SupabaseClient<Database>;

	const rendre = (partie: Partie, chemin = solution(partie)) =>
		rendrePeage(
			{ service, eleve: connecte, studentId: eleve.id, schoolId: ecole },
			{ partie, chemin, renvoi: false }
		);

	beforeAll(async () => {
		await cleanupAllTestData();
		const pg = await getPostgresClient();
		await pg.query('delete from schools where name = $1', [NOM_ECOLE]);
		const { rows } = await pg.query<{ id: string }>(
			`insert into schools (name, city, country) values ($1, 'zz', 'zz') returning id`,
			[NOM_ECOLE]
		);
		ecole = rows[0].id;
		eleve = await TestData.profile().withRole('student').create();
		await pg.query('update profiles set school_id = $1, gidouilles = 0 where id = $2', [
			ecole,
			eleve.id
		]);
		connecte = client();
		const { error } = await connecte.auth.signInWithPassword({
			email: eleve.email,
			password: DEFAULT_TEST_PASSWORD
		});
		if (error) throw new Error(`connexion : ${error.message}`);
		for (const m of MODELES) {
			const pose = await service.from('question_templates').upsert({
				id: m.id,
				title: `zz-${m.title}`,
				type: 'fill_in_blanks',
				level: m.level,
				grades: m.grades,
				status: 'published',
				variations: m.variations
			});
			if (pose.error) throw new Error(`modèle de test : ${pose.error.message}`);
		}
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		for (const table of [
			'peages_daily_wins',
			'daily_game_rewards',
			'weekly_best_rewards',
			'gidouilles_activity',
			'skill_attempts'
		]) {
			await pg.query(`delete from ${table} where student_id = $1`, [eleve.id]);
		}
		await pg.query('delete from srs_card_stats where user_id = $1', [eleve.id]);
		await pg.query('delete from question_templates where id = any($1)', [[PRODUITS, DISTANCES]]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [ecole]);
	});

	it('fausse, juste, puis les deux grilles du jour : quatre réponses, un jour, une gidouille', async () => {
		const date = dateDuJour();
		expect(await rendre(ECLUSE_8, mauvais(ECLUSE_8))).toEqual({ juste: false, recompense: null });
		expect(await rendre(ECLUSE_8)).toEqual({ juste: true, recompense: 'versee' });
		for (const campagne of ['peages', 'ecluses'] as const) {
			expect(await rendre({ kind: 'jour', campagne, date })).toEqual({
				juste: true,
				recompense: 'deja_gagnee'
			});
		}

		const pg = await getPostgresClient();
		const traces = await pg.query(
			`select success, place, template_id::text from skill_attempts
			  where student_id = $1 order by created_at`,
			[eleve.id]
		);
		expect(traces.rows).toEqual([
			{ success: false, place: 'recreation', template_id: DISTANCES },
			{ success: true, place: 'recreation', template_id: DISTANCES },
			{ success: true, place: 'recreation', template_id: PRODUITS },
			{ success: true, place: 'recreation', template_id: DISTANCES }
		]);
		const jours = await pg.query(
			'select played_on::text from peages_daily_wins where student_id = $1',
			[eleve.id]
		);
		expect(jours.rows).toEqual([{ played_on: date }]);
		const gains = await pg.query(
			`select theoretical_reward::float as valeur, actual_reward::float as verse
			   from daily_game_rewards where student_id = $1 and game_type = 'peages' order by created_at`,
			[eleve.id]
		);
		expect(gains.rows).toEqual([
			{ valeur: 6, verse: 1 },
			{ valeur: 4, verse: 0 },
			{ valeur: 4, verse: 0 }
		]);
		const semaine = await pg.query(
			`select best_theoretical_reward::float as v from weekly_best_rewards
			  where student_id = $1 and best_reward_game_type = 'peages'`,
			[eleve.id]
		);
		expect(semaine.rows).toEqual([{ v: 6 }]);
		const profil = await pg.query('select gidouilles::int as g from profiles where id = $1', [
			eleve.id
		]);
		expect(profil.rows).toEqual([{ g: 1 }]);
	});

	it('un élève ne se verse pas la récompense lui-même', async () => {
		const { error } = await connecte.rpc('record_game_reward', {
			p_student_id: eleve.id,
			p_game_type: 'peages',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: 6,
			p_school_id: ecole
		});
		expect(error?.code).toBe('42501');
	});

	it('libellés du journal et du message de fin de semaine', async () => {
		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select generate_reward_event_description('gidouilles_activity', 'daily_game_reward:peages') as jour,
			        generate_reward_event_description('gidouilles_activity', 'weekly_best_game_bonus:peages') as semaine,
			        pg_get_functiondef('award_weekly_best_bonuses(date, date)'::regprocedure) as bonus`
		);
		expect(rows[0].jour).toBe('Péages d’Empoche-les-Bains : récompense quotidienne');
		expect(rows[0].semaine).toBe('Péages d’Empoche-les-Bains : récompense hebdomadaire');
		expect(rows[0].bonus).toContain("WHEN 'peages' THEN 'Péages d’Empoche-les-Bains'");
		// La garde de 20261225153130 n'est pas perdue par la réécriture
		expect(rows[0].bonus).toContain("v_caller_role IS DISTINCT FROM 'admin'");
	});
});

describe('Grilles du jour et classement de l’école', () => {
	const ECOLES = ['zz-école péages A', 'zz-école péages B'];
	type Eleve = { id: string; email: string };
	let ecoles: string[];
	let a1: Eleve, a2: Eleve, aTest: Eleve, aMoisDernier: Eleve, b1: Eleve, sansEcole: Eleve;

	async function connexion(e: Eleve) {
		const c = client();
		const { error } = await c.auth.signInWithPassword({
			email: e.email,
			password: DEFAULT_TEST_PASSWORD
		});
		if (error) throw new Error(`connexion : ${error.message}`);
		return c;
	}

	async function creer(ecole: string | null, isTest = false): Promise<Eleve> {
		const e = await TestData.profile().withRole('student').create();
		const pg = await getPostgresClient();
		await pg.query('update profiles set school_id = $1, is_test = $2 where id = $3', [
			ecole,
			isTest,
			e.id
		]);
		return e;
	}

	/** Réussites posées à `jours` jours d'aujourd'hui (Paris) */
	async function gagnees(e: Eleve, jours: number[]) {
		const pg = await getPostgresClient();
		await pg.query(
			`insert into peages_daily_wins (student_id, played_on)
			 select $1, (now() at time zone 'Europe/Paris')::date - j from unnest($2::int[]) j`,
			[e.id, jours]
		);
	}

	const jourDuMois = Number(dateDuJour().slice(8));

	async function classement(c: SupabaseClient<Database>) {
		const { data, error } = await c.rpc('peages_school_leaderboard', {});
		if (error) throw new Error(error.message);
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const pg = await getPostgresClient();
		await pg.query('delete from schools where name = any($1)', [ECOLES]);
		ecoles = [];
		for (const nom of ECOLES) {
			const { rows } = await pg.query<{ id: string }>(
				`insert into schools (name, city, country) values ($1, 'zz', 'zz') returning id`,
				[nom]
			);
			ecoles.push(rows[0].id);
		}
		a1 = await creer(ecoles[0]);
		a2 = await creer(ecoles[0]);
		aTest = await creer(ecoles[0], true);
		aMoisDernier = await creer(ecoles[0]);
		b1 = await creer(ecoles[1]);
		sansEcole = await creer(null);
		await gagnees(a1, [0]);
		await gagnees(a2, jourDuMois >= 2 ? [0, 1] : [0]);
		await gagnees(aTest, [0]);
		await gagnees(aMoisDernier, [jourDuMois]); // le dernier jour du mois d'avant
		await gagnees(b1, [0]);
		await gagnees(sansEcole, [0]);
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		await cleanupAllTestData();
		await pg.query('delete from schools where id = any($1)', [ecoles]);
	});

	it('un élève lit ses réussites, pas celles d’un autre ; anon ne lit rien', async () => {
		const { data, error } = await (
			await connexion(a1)
		)
			.from('peages_daily_wins')
			.select('student_id');
		expect(error).toBeNull();
		expect(data).toEqual([{ student_id: a1.id }]);
		const anon = await client().from('peages_daily_wins').select('student_id');
		expect(anon.error?.code).toBe('42501');
	});

	it('un élève n’écrit, ne modifie ni n’efface rien', async () => {
		const c = await connexion(a1);
		const ajout = await c
			.from('peages_daily_wins')
			.insert({ student_id: a1.id, played_on: '2020-01-01' });
		expect(ajout.error?.code).toBe('42501');
		const change = await c
			.from('peages_daily_wins')
			.update({ played_on: '2020-01-02' })
			.eq('student_id', a1.id);
		expect(change.error?.code).toBe('42501');
		const efface = await c.from('peages_daily_wins').delete().eq('student_id', a1.id);
		expect(efface.error?.code).toBe('42501');
		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select (played_on = (now() at time zone 'Europe/Paris')::date) as du_jour
			   from peages_daily_wins where student_id = $1`,
			[a1.id]
		);
		expect(rows).toEqual([{ du_jour: true }]);
	});

	it('classement : son école, ce mois-ci, hors comptes de test ; quatre colonnes', async () => {
		const lignes = await classement(await connexion(a1));
		expect(lignes).toHaveLength(2);
		expect(lignes.find((l) => l.is_me)?.wins).toBe(1);
		expect(lignes.find((l) => !l.is_me)?.wins).toBe(jourDuMois >= 2 ? 2 : 1);
		expect(lignes[0].rank).toBe(1);
		expect(Object.keys(lignes[0]).sort()).toEqual(['firstname', 'is_me', 'rank', 'wins']);
	});

	it('un prof lit le classement de son école, jamais la table', async () => {
		const prof = await TestData.profile().withRole('teacher').create();
		const pg = await getPostgresClient();
		await pg.query('update profiles set school_id = $1 where id = $2', [ecoles[0], prof.id]);
		const c = await connexion(prof);
		expect((await classement(c)).map((l) => l.is_me)).toEqual([false, false]);
		const table = await c.from('peages_daily_wins').select('student_id');
		expect(table.error).toBeNull();
		expect(table.data).toEqual([]);
	});

	it('une autre école ne voit que la sienne ; sans école, rien ; anon, refusé', async () => {
		const deB = await classement(await connexion(b1));
		expect(deB.map((l) => l.is_me)).toEqual([true]);
		expect(await classement(await connexion(sansEcole))).toEqual([]);
		const { error } = await client().rpc('peages_school_leaderboard', {});
		expect(error?.code).toBe('42501');
	});
});
