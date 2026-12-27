/**
 * Classements d'école des jeux : fermés à un élève sans consentement parental valide
 * =================================================================================
 *
 * Question d'accès tranchée par David le 2026-12-27 : les classements des Comptes, des Épures et
 * des Péages rendent des prénoms ; seul un compte à l'accès complet (`has_full_access`, copie de
 * `hasValidConsent`) les lit. Personne ne gagne d'accès.
 *
 * Sans la migration `classements_ecole_consentement`, les cas « sans consentement » et « grâce
 * dépassée » sont rouges ; les autres sont des témoins, verts avant comme après.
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

// ============================================================================
// TESTS
// ============================================================================

describe('Classements d’école et consentement parental', () => {
	let ecole: string;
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
		await cleanupAllTestData();
		await pg.query('delete from schools where id = $1', [ecole]);
	});

	describe.each(JEUX)('%s', (fonction) => {
		it.each<[Lecteur, number]>([
			['sansConsentement', 0],
			['graceDepassee', 0],
			['graceEnCours', 1],
			['accorde', 1],
			['nonRequis', 1],
			['prof', 1]
		])('%s : %i ligne(s)', async (lecteur, attendu) => {
			const { data, error } = await clients[lecteur].rpc(fonction, {});
			expect(error).toBeNull();
			expect(data).toHaveLength(attendu);
		});
	});
});
