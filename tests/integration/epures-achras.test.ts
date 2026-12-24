/**
 * Les Épures d'Achras : une construction vérifiée, de bout en bout en base
 * ========================================================================
 *
 * Chantier `epures-achras`, étape 4 (phase 0 et question d'accès validées par David le
 * 2026-12-23). Migration `20261223215719_epures_achras_gidouilles.sql` : sans elle,
 * `record_game_reward` refuse le type `epures` et les libellés manquent.
 *
 * Ce que le fichier prouve :
 *   1. le modèle publié se lit au client anonyme, un brouillon non ;
 *   2. fausse, trop longue, gagnée : trois traces en récréation (fausse, juste, juste), une
 *      seule gidouille, même gagnée deux fois ; la valeur suit l'épure ;
 *   3. un élève ne se verse pas la récompense lui-même ;
 *   4. libellés du journal ;
 *   5. l'épure du jour (phase 0 du 2026-12-24, migration `20261224015157_epures_du_jour.sql`) :
 *      gagnée deux fois, une ligne ; l'élève lit ses lignes seules et n'écrit rien ; le
 *      classement est borné à l'école et au mois, hors comptes de test, fermé à anon.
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
import { constructionShapes } from '#lib/questions/construction/positions.ts';
import { serializeConstructionAnswer } from '#lib/questions/construction/answer.ts';
import { rendreEpure } from '#lib/server/games/epures.ts';
import { lireEpure, lireEpureDuJour, lireEpures } from '#lib/server/games/epures-modeles.ts';
import { dateDuJour } from '#lib/games/comptes/comptes.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();
const NOM_ECOLE = 'zz-école épures';
/** Bissectrice : épures 10 à 12, valeur 3 */
const NUMERO = 10;
const MODELE = JSON.parse(
	readFileSync('scripts/questions/epures-lot1/04-epure-bissectrice.json', 'utf8')
);

const client = () =>
	createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});

describe('Épures d’Achras', () => {
	const anonyme = client();
	let ecole: string;
	let eleve: { id: string; email: string };
	let connecte: SupabaseClient<Database>;
	let traits: ReturnType<typeof solutionDe>;

	function solutionDe(source: string) {
		return constructionShapes(source).epure!.solution;
	}

	async function publier(status: 'published' | 'draft') {
		const { error } = await service.from('question_templates').upsert({
			id: MODELE.id,
			title: 'zz-bissectrice',
			type: 'fill_in_blanks',
			level: MODELE.level,
			grades: MODELE.grades,
			status,
			variations: MODELE.variations
		});
		if (error) throw new Error(`modèle de test : ${error.message}`);
	}

	const rendre = (objets: typeof traits) =>
		rendreEpure(
			{ service, eleve: connecte, modeles: anonyme, studentId: eleve.id, schoolId: ecole },
			{ numero: NUMERO, construction: serializeConstructionAnswer(objets), renvoi: false }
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
		await publier('published');
		traits = solutionDe((await lireEpure(anonyme, NUMERO))!.source);
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		for (const table of [
			'daily_game_rewards',
			'weekly_best_rewards',
			'gidouilles_activity',
			'skill_attempts'
		]) {
			await pg.query(`delete from ${table} where student_id = $1`, [eleve.id]);
		}
		await pg.query('delete from srs_card_stats where user_id = $1', [eleve.id]);
		await pg.query('delete from question_templates where id = $1', [MODELE.id]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [ecole]);
	});

	it('un visiteur lit les épures d’un modèle publié, pas d’un brouillon', async () => {
		expect((await lireEpures(anonyme)).map((e) => e.numero)).toEqual([10, 11, 12]);
		await publier('draft');
		expect(await lireEpures(anonyme)).toEqual([]);
		expect(await lireEpure(anonyme, NUMERO)).toBeNull();
		await publier('published');
	});

	it('fausse, trop longue, gagnée deux fois : quatre réponses, une gidouille', async () => {
		expect(await rendre(traits.slice(0, 2))).toEqual({ verdict: 'fausse', recompense: null });
		expect(await rendre([...traits, traits[0]])).toEqual({
			verdict: 'trop_longue',
			recompense: null
		});
		expect(await rendre([...traits])).toEqual({ verdict: 'gagnee', recompense: 'versee' });
		expect(await rendre([...traits])).toEqual({ verdict: 'gagnee', recompense: 'deja_gagnee' });

		const pg = await getPostgresClient();
		const traces = await pg.query(
			`select success, source, place, template_id::text from skill_attempts
			  where student_id = $1 order by created_at`,
			[eleve.id]
		);
		expect(traces.rows).toEqual(
			[false, true, true, true].map((success) => ({
				success,
				source: 'auto',
				place: 'recreation',
				template_id: MODELE.id
			}))
		);
		const gains = await pg.query(
			`select theoretical_reward::float as valeur, actual_reward::float as verse
			   from daily_game_rewards where student_id = $1 and game_type = 'epures' order by created_at`,
			[eleve.id]
		);
		expect(gains.rows).toEqual([
			{ valeur: 3, verse: 1 },
			{ valeur: 3, verse: 0 }
		]);
		const profil = await pg.query('select gidouilles::int as g from profiles where id = $1', [
			eleve.id
		]);
		expect(profil.rows).toEqual([{ g: 1 }]);
	});

	it('un élève ne se verse pas la récompense lui-même', async () => {
		const { error } = await connecte.rpc('record_game_reward', {
			p_student_id: eleve.id,
			p_game_type: 'epures',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: 5,
			p_school_id: ecole
		});
		expect(error?.code).toBe('42501');
	});

	it('libellés du journal', async () => {
		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select generate_reward_event_description('gidouilles_activity', 'daily_game_reward:epures') as jour,
			        generate_reward_event_description('gidouilles_activity', 'weekly_best_game_bonus:epures') as semaine`
		);
		expect(rows).toEqual([
			{
				jour: 'Épures d’Achras : récompense quotidienne',
				semaine: 'Épures d’Achras : récompense hebdomadaire'
			}
		]);
	});
});

describe('Épure du jour et classement de l’école', () => {
	const ECOLES = ['zz-école épures A', 'zz-école épures B'];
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
			`insert into epures_daily_wins (student_id, played_on)
			 select $1, (now() at time zone 'Europe/Paris')::date - j from unnest($2::int[]) j`,
			[e.id, jours]
		);
	}

	const jourDuMois = Number(dateDuJour().slice(8));

	async function classement(c: SupabaseClient<Database>) {
		const { data, error } = await c.rpc('epures_school_leaderboard', {});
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
			.from('epures_daily_wins')
			.select('student_id');
		expect(error).toBeNull();
		expect(data).toEqual([{ student_id: a1.id }]);
		expect((await client().from('epures_daily_wins').select('student_id')).data ?? []).toEqual([]);
	});

	it('un élève n’écrit, ne modifie ni n’efface rien', async () => {
		const c = await connexion(a1);
		const ajout = await c
			.from('epures_daily_wins')
			.insert({ student_id: a1.id, played_on: '2020-01-01' });
		expect(ajout.error?.code).toBe('42501');
		const change = await c
			.from('epures_daily_wins')
			.update({ played_on: '2020-01-02' })
			.eq('student_id', a1.id);
		expect(change.error?.code).toBe('42501');
		const efface = await c.from('epures_daily_wins').delete().eq('student_id', a1.id);
		expect(efface.error?.code).toBe('42501');
		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select (played_on = (now() at time zone 'Europe/Paris')::date) as du_jour
			   from epures_daily_wins where student_id = $1`,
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

	it('une autre école ne voit que la sienne ; sans école, rien ; anon, refusé', async () => {
		const deB = await classement(await connexion(b1));
		expect(deB.map((l) => l.is_me)).toEqual([true]);
		expect(await classement(await connexion(sansEcole))).toEqual([]);
		const { error } = await client().rpc('epures_school_leaderboard', {});
		expect(error?.code).toBe('42501');
	});

	it('gagnée deux fois le même jour : une seule réussite, une seule gidouille', async () => {
		const { error } = await service.from('question_templates').upsert({
			id: MODELE.id,
			title: 'zz-bissectrice',
			type: 'fill_in_blanks',
			level: MODELE.level,
			grades: MODELE.grades,
			status: 'published',
			variations: MODELE.variations
		});
		if (error) throw new Error(error.message);
		const joueur = await creer(ecoles[1]);
		const pg = await getPostgresClient();
		try {
			const maintenant = new Date();
			const date = dateDuJour(maintenant);
			const { source, empreinte } = (await lireEpureDuJour(client(), date))!;
			const construction = serializeConstructionAnswer(constructionShapes(source).epure!.solution);
			const deps = {
				service,
				eleve: await connexion(joueur),
				modeles: client(),
				studentId: joueur.id,
				schoolId: ecoles[1],
				maintenant
			};
			const gains = [];
			for (let i = 0; i < 2; i++) {
				gains.push(
					(await rendreEpure(deps, { date, empreinte, construction, renvoi: false })).recompense
				);
			}
			expect(gains).toEqual(['versee', 'deja_gagnee']);
			const { rows } = await pg.query(
				'select played_on::text from epures_daily_wins where student_id = $1',
				[joueur.id]
			);
			expect(rows).toEqual([{ played_on: date }]);
		} finally {
			for (const table of [
				'daily_game_rewards',
				'weekly_best_rewards',
				'gidouilles_activity',
				'skill_attempts'
			]) {
				await pg.query(`delete from ${table} where student_id = $1`, [joueur.id]);
			}
			await pg.query('delete from srs_card_stats where user_id = $1', [joueur.id]);
			await pg.query('delete from question_templates where id = $1', [MODELE.id]);
		}
	});
});
