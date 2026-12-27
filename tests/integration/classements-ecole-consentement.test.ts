/**
 * Classements d'école des jeux : fermés à un élève sans consentement parental valide
 * =================================================================================
 *
 * Question d'accès tranchée par David le 2026-12-27 : les classements des Comptes, des Épures, des
 * Péages, des énigmes, de 2048, de Mathémo et du Démineur rendent des prénoms ; seul un compte à l'accès complet (`has_full_access`, copie de
 * `hasValidConsent`) les lit. Personne ne gagne d'accès.
 *
 * Sans les migrations `classements_ecole_consentement`, `classement_enigmes_consentement` et
 * `classements_jeux_consentement`, les cas « sans consentement » et « grâce dépassée » sont rouges ; les autres sont des témoins, verts avant comme après.
 *
 * @vitest-environment node
 */
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const NOM_ECOLE = 'zz-école classements consentement';

const JEUX = [
	['comptes_school_leaderboard', 'comptes_daily_wins'],
	['epures_school_leaderboard', 'epures_daily_wins'],
	['peages_school_leaderboard', 'peages_daily_wins']
] as const;

/** Colonnes de consentement de chaque lecteur (dates en SQL) */
const LECTEURS = {
	sansConsentement: { role: 'student', requis: true, accorde: 'null', grace: 'null' },
	graceDepassee: {
		role: 'student',
		requis: true,
		accorde: 'null',
		grace: "now() - interval '1 day'"
	},
	graceEnCours: {
		role: 'student',
		requis: true,
		accorde: 'null',
		grace: "now() + interval '1 day'"
	},
	accorde: { role: 'student', requis: true, accorde: 'now()', grace: 'null' },
	nonRequis: { role: 'student', requis: false, accorde: 'null', grace: 'null' },
	prof: { role: 'teacher', requis: false, accorde: 'null', grace: 'null' }
} as const;
type Lecteur = keyof typeof LECTEURS;

type Client = SupabaseClient<Database>;

/** Chaque classement, appelé comme le ferait un élève sans passer par la page */
const CLASSEMENTS: [
	string,
	(c: Client) => PromiseLike<{ data: unknown[] | null; error: unknown }>
][] = [
	...JEUX.map(([fonction]): (typeof CLASSEMENTS)[number] => [fonction, (c) => c.rpc(fonction, {})]),
	['riddle_school_leaderboard', (c) => c.rpc('riddle_school_leaderboard', {})],
	...(['2048', 'mathemo', 'minesweeper'] as const).map((jeu): (typeof CLASSEMENTS)[number] => [
		`game_leaderboard, ${jeu}`,
		(c) => c.rpc('game_leaderboard', { p_game: jeu, p_scope: 'school' })
	]),
	[
		'minesweeper_scoped_leaderboard',
		(c) => c.rpc('minesweeper_scoped_leaderboard', { p_scope: 'school' })
	]
];

// ============================================================================
// TESTS
// ============================================================================

describe('Classements d’école et consentement parental', () => {
	let ecole: string;
	let enigme: string;
	const clients = {} as Record<Lecteur, SupabaseClient<Database>>;

	beforeAll(async () => {
		await cleanupAllTestData();
		const pg = await getPostgresClient();
		await pg.query('delete from schools where name = $1', [NOM_ECOLE]);
		const { rows } = await pg.query<{ id: string }>(
			`insert into schools (name, city, country) values ($1, 'zz', 'zz') returning id`,
			[NOM_ECOLE]
		);
		ecole = rows[0].id;
		const auteur = await TestData.profile().withRole('admin').create();
		const enigmes = await pg.query<{ id: string }>(
			`insert into riddles (title, difficulty, statement, created_by, status)
			 values ('zz-énigme consentement', 1, 'zz', $1, 'published') returning id`,
			[auteur.id]
		);
		enigme = enigmes.rows[0].id;

		for (const nom of Object.keys(LECTEURS) as Lecteur[]) {
			const { role, requis, accorde, grace } = LECTEURS[nom];
			const compte = await TestData.profile().withRole(role).create();
			const { rowCount } = await pg.query(
				`update profiles set school_id = $1, consent_required = $2,
				        consent_granted_at = ${accorde}, consent_grace_period_ends = ${grace}
				  where id = $3`,
				[ecole, requis, compte.id]
			);
			if (rowCount !== 1) throw new Error(`profil ${nom} non réglé`);
			// Une seule réussite au classement : celle de l'élève au consentement accordé
			if (nom === 'accorde') {
				for (const [, table] of JEUX) {
					await pg.query(
						`insert into ${table} (student_id, played_on)
						 values ($1, (now() at time zone 'Europe/Paris')::date)`,
						[compte.id]
					);
				}
				await pg.query(
					`insert into riddle_attempts
					   (riddle_id, student_id, attempt_number, submitted_answer, is_correct, gidouilles_awarded)
					 values ($1, $2, 1, '{}', true, 10)`,
					[enigme, compte.id]
				);
				await pg.query('insert into game_2048_scores (user_id, best_score) values ($1, 100)', [
					compte.id
				]);
				await pg.query('insert into mathemo_scores (user_id, total_score) values ($1, 100)', [
					compte.id
				]);
				await pg.query(
					`insert into minesweeper_games
					   (student_id, status, points_earned, time_seconds, completed_at, difficulty, mines_count, grid_state)
					 values ($1, 'won', 100, 60, now(), 'beginner', 10, '{}')`,
					[compte.id]
				);
			}
			const c = createClient<Database>(SUPABASE_URL, ANON_KEY, {
				auth: { persistSession: false, autoRefreshToken: false }
			});
			const { error } = await c.auth.signInWithPassword({
				email: compte.email,
				password: DEFAULT_TEST_PASSWORD
			});
			if (error) throw new Error(`connexion ${nom} : ${error.message}`);
			clients[nom] = c;
		}
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from riddle_attempts where riddle_id = $1', [enigme]);
		await pg.query('delete from riddles where id = $1', [enigme]);
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [ecole]);
	});

	describe.each(CLASSEMENTS)('%s', (_nom, appeler) => {
		it.each<[Lecteur, number]>([
			['sansConsentement', 0],
			['graceDepassee', 0],
			['graceEnCours', 1],
			['accorde', 1],
			['nonRequis', 1],
			['prof', 1]
		])('%s : %i ligne(s)', async (lecteur, attendu) => {
			const { data, error } = await appeler(clients[lecteur]);
			expect(error).toBeNull();
			expect(data).toHaveLength(attendu);
		});
	});
});
