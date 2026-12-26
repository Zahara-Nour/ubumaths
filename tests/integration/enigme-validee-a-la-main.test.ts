/**
 * Énigme validée à la main : même récompense qu'en automatique (écart L203)
 * ========================================================================
 *
 * `validate_riddle_attempt` (le prof valide une réponse à la main) versait toute la
 * valeur théorique (difficulté × 3/2/1, jusqu'à 9) par `update_student_gidouilles` à
 * deux arguments : ni plafond « 1 par jour et par jeu » de `record_game_reward`, ni
 * ligne au journal de l'élève (`gidouilles_activity`).
 *
 * Décision de David (2026-12-19) : même règle qu'en automatique. Le cœur de
 * `record_game_reward` passe dans une fonction interne qu'aucun compte ne peut appeler
 * par l'API ; `record_game_reward` (client service) et `validate_riddle_attempt`
 * (prof) l'appellent.
 *
 * Écart L216 (2026-12-21) : deux validations simultanées de la même tentative passaient
 * toutes les deux, la seconde écrasant le verdict de la première. La lecture de la
 * tentative la verrouille : la seconde attend, puis voit la tentative déjà validée.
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

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Fonction interne : aucun rôle d'API ne l'exécute. */
const FONCTION_INTERNE = 'credit_daily_game_reward';

// ============================================================================
// HELPERS
// ============================================================================

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

// ============================================================================
// TESTS
// ============================================================================

describe('énigme validée à la main : 1 gidouille par jour au plus, au journal', () => {
	let schoolId: string;
	let classId: string;
	let prof: { id: string; email: string };
	let eleve: { id: string; email: string };
	const riddleIds: string[] = [];

	/** Une énigme publiée de difficulté 3 (9 gidouilles théoriques au 1er essai). */
	async function enigme(titre: string): Promise<string> {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ id: string }>(
			`insert into riddles (title, difficulty, statement, created_by, status)
			 values ($1, 3, 'zz', $2, 'published') returning id`,
			[titre, prof.id]
		);
		riddleIds.push(rows[0].id);
		return rows[0].id;
	}

	/** Une tentative en attente de validation (chemin de la route, client service). */
	async function tentativeEnAttente(riddleId: string): Promise<string> {
		const { data, error } = await createServiceRoleClient().rpc('submit_riddle_attempt', {
			p_riddle_id: riddleId,
			p_student_id: eleve.id,
			p_submitted_answer: { value: 'zz' }
		});
		if (error) throw new Error(error.message);
		return data![0].attempt_id;
	}

	async function gidouilles(): Promise<number> {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ gidouilles: number }>(
			'select gidouilles from profiles where id = $1',
			[eleve.id]
		);
		return Number(rows[0].gidouilles);
	}

	async function lignesDuJournal(): Promise<number> {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ n: number }>(
			'select count(*)::int as n from gidouilles_activity where student_id = $1',
			[eleve.id]
		);
		return rows[0].n;
	}

	async function valider(attemptId: string) {
		const client = await clientFor(prof.email);
		const { data, error } = await client.rpc('validate_riddle_attempt', {
			p_attempt_id: attemptId,
			p_is_correct: true
		});
		if (error) throw new Error(error.message);
		return data![0];
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const pg = await getPostgresClient();
		prof = await TestData.profile().withRole('teacher').create();
		eleve = await TestData.profile().withRole('student').create();
		const ecole = await pg.query<{ id: string }>(
			`insert into schools (name, city, country) values ('zz-école énigme à la main', 'zz', 'zz') returning id`
		);
		schoolId = ecole.rows[0].id;
		const classe = await TestData.class().withName('zz-classe énigme').create();
		classId = classe.id;
		await pg.query('update classes set school_id = $1 where id = $2', [schoolId, classId]);
		await pg.query(
			`insert into class_members (class_id, student_id, status) values ($1, $2, 'active')`,
			[classId, eleve.id]
		);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		for (const table of ['daily_game_rewards', 'weekly_best_rewards', 'gidouilles_activity']) {
			await pg.query(`delete from ${table} where student_id = $1`, [eleve.id]);
		}
		await pg.query('delete from riddle_attempts where riddle_id = any($1)', [riddleIds]);
		await pg.query('delete from riddles where id = any($1)', [riddleIds]);
		await pg.query('delete from class_members where class_id = $1', [classId]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [schoolId]);
	});

	it('première énigme du jour : 1 gidouille (pas 9), au journal ; 9 pour le record', async () => {
		const avant = await gidouilles();
		const resultat = await valider(await tentativeEnAttente(await enigme('zz-énigme 1')));

		expect(Number(resultat.theoretical_reward)).toBe(9);
		expect(Number(resultat.actual_reward)).toBe(1);
		expect(Number(resultat.week_best_reward)).toBe(9);
		expect((await gidouilles()) - avant).toBe(1);

		const pg = await getPostgresClient();
		const { rows } = await pg.query(
			`select delta::int as delta, reason from gidouilles_activity where student_id = $1`,
			[eleve.id]
		);
		expect(rows).toEqual([{ delta: 1, reason: 'daily_game_reward:riddle' }]);
	});

	it('deuxième énigme le même jour : rien de plus, aucune ligne au journal', async () => {
		const avant = await gidouilles();
		const lignesAvant = await lignesDuJournal();
		const resultat = await valider(await tentativeEnAttente(await enigme('zz-énigme 2')));

		expect(Number(resultat.actual_reward)).toBe(0);
		expect(await gidouilles()).toBe(avant);
		expect(await lignesDuJournal()).toBe(lignesAvant);
	});

	it('réponse d’hier validée aujourd’hui : comptée pour hier, sa gidouille est versée', async () => {
		// L'élève a déjà gagné l'énigme d'aujourd'hui (premier test) ; sa réponse d'hier,
		// validée aujourd'hui, compte pour le jour de la réponse (décision de David).
		const attemptId = await tentativeEnAttente(await enigme('zz-énigme d’hier'));
		const pg = await getPostgresClient();
		await pg.query(
			`update riddle_attempts set created_at = now() - interval '1 day' where id = $1`,
			[attemptId]
		);
		const avant = await gidouilles();
		const resultat = await valider(attemptId);

		expect(Number(resultat.actual_reward)).toBe(1);
		expect((await gidouilles()) - avant).toBe(1);
		const { rows } = await pg.query<{ jour: string }>(
			`select (game_date = (now() at time zone s.timezone)::date - 1) as jour
			 from daily_game_rewards d join schools s on s.id = $2
			 where d.game_id = $1`,
			[attemptId, schoolId]
		);
		expect(rows).toEqual([{ jour: true }]);
	});

	it('élève sans classe active : validée, rien de versé, aucune ligne au journal', async () => {
		const pg = await getPostgresClient();
		await pg.query(`update class_members set status = 'archived' where student_id = $1`, [
			eleve.id
		]);
		try {
			const avant = await gidouilles();
			const lignesAvant = await lignesDuJournal();
			const resultat = await valider(await tentativeEnAttente(await enigme('zz-énigme 3')));

			expect(resultat.success).toBe(true);
			expect(Number(resultat.actual_reward)).toBe(0);
			expect(await gidouilles()).toBe(avant);
			expect(await lignesDuJournal()).toBe(lignesAvant);
		} finally {
			await pg.query(`update class_members set status = 'active' where student_id = $1`, [
				eleve.id
			]);
		}
	});

	it('deux validations simultanées de la même tentative : la seconde est refusée (L216)', async () => {
		const attemptId = await tentativeEnAttente(await enigme('zz-énigme double clic'));
		const premiere = await connectPostgresClient();
		const seconde = await connectPostgresClient();
		const commeLeProf = async (c: typeof premiere) => {
			await c.query('begin');
			await c.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: prof.id, role: 'authenticated' })
			]);
			await c.query('set local role authenticated');
		};
		try {
			// La première validation (« Juste ») tient la tentative, pas encore validée
			await commeLeProf(premiere);
			await premiere.query('select * from validate_riddle_attempt($1, true)', [attemptId]);
			// La seconde (« Faux ») part pendant ce temps
			await commeLeProf(seconde);
			const pidSeconde = (await seconde.query<{ pid: number }>('select pg_backend_pid() as pid'))
				.rows[0].pid;
			const resultat = seconde
				.query('select * from validate_riddle_attempt($1, false)', [attemptId])
				.then(
					() => 'passée',
					(e: unknown) => (e as { message?: string }).message ?? 'erreur'
				);
			// Attendre que la seconde soit vraiment bloquée par la première (pas un délai fixe :
			// partie après le commit, elle échouerait même sans verrou, faux vert)
			const observateur = await getPostgresClient();
			const bloquee = async () =>
				(
					await observateur.query<{ n: number }>(
						`select count(*)::int as n from pg_stat_activity
						  where pid = $1 and wait_event_type = 'Lock'`,
						[pidSeconde]
					)
				).rows[0].n === 1;
			for (let essai = 0; essai < 100 && !(await bloquee()); essai++) {
				await new Promise((r) => setTimeout(r, 50));
			}
			expect(await bloquee()).toBe(true);
			await premiere.query('commit');
			expect(await resultat).toBe('Attempt not found or already validated');
		} finally {
			// La première d'abord : la seconde, peut-être encore bloquée, attend son verrou
			await premiere.query('rollback').catch(() => undefined);
			await seconde.query('rollback').catch(() => undefined);
			await seconde.end();
			await premiere.end();
		}
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ is_correct: boolean }>(
			'select is_correct from riddle_attempts where id = $1',
			[attemptId]
		);
		expect(rows).toEqual([{ is_correct: true }]);
	});

	it('la fonction interne ne s’appelle pas par l’API (élève, prof, client service)', async () => {
		const appel = {
			p_student_id: eleve.id,
			p_game_type: 'riddle',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: 9,
			p_school_id: schoolId
		};
		for (const client of [
			await clientFor(eleve.email),
			await clientFor(prof.email),
			createServiceRoleClient()
		]) {
			const { error } = await client.rpc(FONCTION_INTERNE as never, appel as never);
			// Refus de droit (EXECUTE retiré), pas « fonction introuvable »
			expect(error?.code).toBe('42501');
		}
	});
});
