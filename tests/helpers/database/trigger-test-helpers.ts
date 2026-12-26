/**
 * Test Helpers for Database Trigger Tests
 *
 * Provides utilities for testing PostgreSQL triggers in Supabase with a local Docker instance.
 */

import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { deleteTestAuthUsers, closePostgresClient, getPostgresClient } from './postgres-client';
import { purgeTemplatesOf } from './purge-modeles';

/**
 * Creates a Supabase client for trigger testing
 *
 * Uses local Supabase instance running in Docker (port 54321)
 * Started with: supabase start
 */
export function createTestSupabaseClient(): SupabaseClient<Database> {
	const url = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
	const anonKey =
		process.env.SUPABASE_TEST_ANON_KEY ||
		'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

	return createClient<Database>(url, anonKey, {
		auth: {
			persistSession: false,
			autoRefreshToken: false
		}
	});
}

/**
 * Creates a service role client for operations requiring elevated permissions
 * (e.g., inserting into auth.users, bypassing RLS)
 */
/** URL de la base de test (Supabase local par défaut). */
export const TEST_SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';

/** Clé service-role de la base de test (clé de démo du Supabase local par défaut). */
export const TEST_SERVICE_ROLE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';

export function createServiceRoleClient(): SupabaseClient<Database> {
	return createClient<Database>(TEST_SUPABASE_URL, TEST_SERVICE_ROLE_KEY, {
		auth: {
			persistSession: false,
			autoRefreshToken: false
		}
	});
}

/**
 * Generates a unique test ID (valid UUID format)
 * Uses crypto.randomUUID() for PostgreSQL UUID column compatibility
 */
export function generateTestId(_prefix: string): string {
	// Generate a valid UUID v4 for PostgreSQL UUID columns
	// Note: prefix parameter kept for API compatibility but not used
	return crypto.randomUUID();
}

/**
 * Generates a unique test email
 */
export function generateTestEmail(prefix = 'test'): string {
	return `${generateTestId(prefix)}@test.com`;
}

/**
 * Clean up test data by deleting from specified tables
 *
 * IMPORTANT: Order matters due to foreign key constraints.
 * Delete children before parents.
 */
export async function cleanupTestData(
	supabase: SupabaseClient<Database>,
	tables: string[]
): Promise<void> {
	for (const table of tables) {
		// Use service role client to bypass RLS
		const serviceClient = createServiceRoleClient();
		await serviceClient
			.from(table as never)
			.delete()
			.like('email', '%@test.com%');
	}
}

/**
 * Cleanup all test data across all tables
 * Useful for afterAll/afterEach hooks
 */
export async function cleanupAllTestData(): Promise<void> {
	const serviceClient = createServiceRoleClient();

	await purgeTestSeriesAndEvaluations();
	await purgeTestTemplates();

	// Order matters - delete children before parents
	const tables = [
		// Game system
		'game_challenge_attempts',
		'game_combats',
		'game_player_achievements',
		'game_leaderboards',
		'game_spell_decks',
		'game_players',

		// Assessments & exercises
		'assessment_responses',
		'assessment_attempts',
		'exercise_completions',
		'exercise_assignments',
		'exercises',

		// SRS
		'srs_card_stats',
		'srs_cards',
		'srs_decks',

		// Messages
		'message_attachments_v2',
		'message_inbox',
		'private_messages',
		'message_drafts',
		'messages',

		// Chat
		'conversation_participants',
		'chat_conversations',

		// Kanban (children before parents)
		'kanban_cards',
		'kanban_columns',
		'kanban_boards',

		// Classes
		'class_members',
		'assignments',
		'classes',

		// User data
		'student_progress',
		'pending_students',
		'profiles'
	];

	for (const table of tables) {
		try {
			// Delete rows where email contains @test.com (test data marker)
			await serviceClient
				.from(table as never)
				.delete()
				.like('email', '%@test.com%');
		} catch (error) {
			// Some tables don't have email column, that's OK
			console.debug(`Cleanup ${table}:`, error);
		}
	}

	// Schools have no email marker: integration tests create them with the
	// 'Testville' city sentinel (see game-leaderboards.test.ts). The
	// unique_school (name, city, country) constraint makes leftover schools
	// collide across tests, so purge them here. FK-safe: profiles.school_id is
	// ON DELETE SET NULL and classes.school_id is ON DELETE CASCADE.
	// Marché, AVANT les écoles : `deleteTestAuthUsers` efface les profils sans cascade et peut
	// laisser échanges et verrous orphelins. L'école emporte alors l'annonce, l'échange de marché
	// perd son `listing_id`, et `valid_trade_relations` refuse la purge de TOUTES les écoles ; un
	// verrou resté fait échouer le passage suivant sur un doublon.
	for (const [table, cle] of [
		['marketplace_trades', 'initiator_id'],
		['marketplace_locked_cards', 'student_id']
	] as const) {
		const { error } = await serviceClient
			.from(table as never)
			.delete()
			.not(cle, 'is', null);
		if (error) {
			console.error(`[cleanupAllTestData] Purge de "${table}" impossible :`, error.message);
		}
	}
	{
		// Bruyant : une école restée fait échouer un AUTRE test, sur un doublon (CI, 2026-12-26)
		const { error } = await serviceClient.from('schools').delete().eq('city', 'Testville');
		if (error) {
			console.error('[cleanupAllTestData] Purge des écoles impossible :', error.message);
		}
	}

	// Mono-teacher: classes/evaluation_tasks no longer FK to profiles via teacher_id,
	// so they no longer cascade-delete with the test teacher's profile. Purge them
	// explicitly (test DB only; seed.sql creates no classes/tasks). Cascades clear
	// class_members, class_chapters, schedules, timeslots, evaluation_task_perimeter.
	//
	// ⚠️ `exercise_assignments` D'ABORD, et ce n'est pas cosmétique : sa clé
	// `class_id` est en NO ACTION, pas en CASCADE. Une seule affectation
	// suffisait donc à faire échouer le DELETE massif — qui est UNE seule
	// instruction, donc TOUTES les classes survivaient. Mesuré le 2026-09-15 :
	// 668 classes accumulées en base de test, et un test qui pose un `join_code`
	// fixe échouait une fois sur deux sur un doublon.
	//
	// ⚠️ Et l'erreur était PERDUE : `.delete()` ne lève pas, il REND `{ error }`,
	// que le `try/catch` ne pouvait donc pas voir. Le nettoyage était cassé
	// depuis des mois en annonçant le succès. C'est exactement la règle
	// `supabase/require-error-check` du dépôt, appliquée ici aux tests.
	// ⚠️ Les documents des chapitres AVANT les classes : supprimer un chapitre
	// archive ses fichiers téléversés dans `orphaned_documents`, au nom de
	// l'unique professeur — et sans professeur (profil déjà purgé, ou suite
	// lancée juste après `global-setup`), `teacher_id` NOT NULL fait échouer
	// TOUTE la purge des classes. Toutes les classes partent : leurs documents
	// aussi. Les lignes du modèle (`chapter_id` vide) ne sont pas touchées.
	{
		const { error } = await serviceClient
			.from('chapter_documents')
			.delete()
			.not('chapter_id', 'is', null);
		if (error) {
			console.error(
				'[cleanupAllTestData] Purge des documents de chapitre impossible :',
				error.message
			);
		}
	}

	for (const table of ['exercise_assignments', 'classes', 'evaluation_tasks']) {
		const { error } = await serviceClient
			.from(table as never)
			.delete()
			.not('id', 'is', null);

		if (error) {
			// Bruyant EXPRÈS : un nettoyage qui échoue en silence laisse la suite
			// suivante trébucher sur des données qu'elle n'a pas créées, et le
			// diagnostic coûte alors bien plus cher que ce message.
			console.error(`[cleanupAllTestData] Purge de "${table}" impossible :`, error.message);
		}
	}

	// Clean up auth.users table using direct PostgreSQL client
	// (Supabase client cannot access auth schema)
	await deleteTestAuthUsers();
}

/**
 * Séries et évaluations des profils de test (20260930130000).
 *
 * ⚠️ À purger AVANT les profils, et dans cet ordre : une évaluation passée
 * (séance rattachée) ne se supprime pas (clé en NO ACTION), et une série
 * verrouillée refuse le DELETE (trigger, SQLSTATE UBS01). Sans cela, le DELETE
 * massif des profils échoue en entier — et sa `{ error }` n'est pas levée.
 * En SQL direct (connexion postgres), hors `session_replication_role = replica`
 * pour que les contraintes jouent. Tables absentes (base sans la migration) :
 * rien à purger.
 */
async function purgeTestSeriesAndEvaluations(): Promise<void> {
	const client = await getPostgresClient();
	try {
		await client.query(`
			delete from public.test_sessions
			where evaluation_id in (
				select e.id from public.evaluations e
				join public.profiles p on p.id = e.created_by
				where p.email like '%@test.com%'
			)`);
		await client.query(`
			delete from public.evaluations
			where created_by in (select id from public.profiles where email like '%@test.com%')`);
		await client.query(`
			delete from public.series
			where created_by in (select id from public.profiles where email like '%@test.com%')`);
	} catch (error) {
		const code = (error as { code?: string }).code;
		// 42P01 = table absente : base locale sans la migration, rien à purger
		if (code !== '42P01' && code !== '42703') {
			console.error('[cleanupAllTestData] Purge séries/évaluations impossible :', error);
		}
	}
}

/**
 * Modèles de chapitre des profils de test (ADR 0029).
 *
 * ⚠️ À purger AVANT les profils : une ligne de lien (`source_id` en RESTRICT)
 * fait échouer la cascade profil → modèle → éléments, et le DELETE massif des
 * profils échoue en entier, sans lever. La suppression de secours en mode
 * `replica` laissait alors le modèle orphelin. Voir `purge-modeles.ts`.
 */
async function purgeTestTemplates(): Promise<void> {
	const client = await getPostgresClient();
	try {
		await purgeTemplatesOf(client, `select id from public.profiles where email like '%@test.com%'`);
	} catch (error) {
		// Bruyant EXPRÈS, comme la purge des classes : un échec ici fait échouer
		// la purge des profils, et la suite suivante trébuche dessus.
		console.error('[cleanupAllTestData] Purge des modèles impossible :', error);
	}
}

/**
 * Wait for a condition to be true (useful for async triggers)
 *
 * @param condition - Function that returns true when condition is met
 * @param timeout - Maximum time to wait in ms (default: 5000)
 * @param interval - Polling interval in ms (default: 100)
 */
export async function waitForCondition(
	condition: () => Promise<boolean>,
	timeout = 5000,
	interval = 100
): Promise<void> {
	const startTime = Date.now();

	while (Date.now() - startTime < timeout) {
		if (await condition()) {
			return;
		}
		await new Promise((resolve) => setTimeout(resolve, interval));
	}

	throw new Error(`Condition not met within ${timeout}ms`);
}

/**
 * Insert a test profile with specified role
 */
export async function insertTestProfile(params: {
	id?: string;
	email?: string;
	role: 'student' | 'teacher' | 'admin';
	fullName?: string;
}): Promise<Database['public']['Tables']['profiles']['Row']> {
	const serviceClient = createServiceRoleClient();

	const profile = {
		id: params.id || generateTestId('user'),
		email: params.email || generateTestEmail(),
		role: params.role,
		full_name: params.fullName || `Test ${params.role}`,
		created_at: new Date().toISOString()
	};

	const { data, error } = await serviceClient.from('profiles').insert(profile).select().single();

	if (error) throw error;
	return data;
}

/**
 * Insert a test class
 */
export async function insertTestClass(params: {
	teacherId: string;
	name?: string;
}): Promise<Database['public']['Tables']['classes']['Row']> {
	const serviceClient = createServiceRoleClient();

	// Mono-teacher: classes are no longer assigned to a teacher (teacher_id dropped).
	void params.teacherId;
	const classData = {
		id: generateTestId('class'),
		name: params.name || 'Test Class',
		join_code: `TEST${Math.random().toString(36).substring(2, 8).toUpperCase()}`,
		created_at: new Date().toISOString()
	};

	const { data, error } = await serviceClient.from('classes').insert(classData).select().single();

	if (error) throw error;
	return data;
}

/**
 * Insert a test exercise
 */
export async function insertTestExercise(params: { createdBy: string; type?: string }): Promise<
	Database['public']['Tables']['exercises']['Row'] & {
		variations: Database['public']['Tables']['exercise_versions']['Row']['variations'];
	}
> {
	const serviceClient = createServiceRoleClient();

	const exercise = {
		id: generateTestId('exercise'),
		created_by: params.createdBy,
		category: 'technique',
		// L'énoncé et la solution vivent dans `variations` : `statement_md` /
		// `solution_md` ne sont pas des colonnes d'`exercises`.
		variations: [{ label: 'default', statement_md: 'Test question?', solution_md: '42' }],
		created_at: new Date().toISOString()
	};

	const { variations, ...identity } = exercise;
	const { data, error } = await serviceClient.from('exercises').insert(identity).select().single();

	if (error) throw error;
	// La version 1 porte le contenu (ADR 0044), comme `createExercise`
	const { error: versionError } = await serviceClient
		.from('exercise_versions')
		.insert({ exercise_id: data.id, number: 1, created_by: data.created_by, variations });
	if (versionError) throw versionError;
	return { ...data, variations };
}

/**
 * La dernière version d'un exercice : une ligne de fiche de test la prend (ADR 0044), comme
 * `POST /api/worksheets/[id]/exercises`.
 */
export async function latestTestVersionId(exerciseId: string): Promise<string> {
	const { data, error } = await createServiceRoleClient()
		.from('exercise_versions')
		.select('id')
		.eq('exercise_id', exerciseId)
		.order('number', { ascending: false })
		.limit(1)
		.single();
	if (error) throw new Error(`version de ${exerciseId} : ${error.message}`);
	return data.id;
}

/**
 * La version d'une fiche de test où ranger une ligne, une section (la dernière, comme l'éditeur)
 * ou une affectation (la dernière prête), et une référence fixe neuve (ADR 0050) — comme les routes.
 */
export async function testWorksheetVersionId(
	worksheetId: string,
	{ ready = false }: { ready?: boolean } = {}
): Promise<string> {
	let query = createServiceRoleClient()
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId);
	if (ready) query = query.eq('status', 'ready');
	const { data, error } = await query.order('number', { ascending: false }).limit(1).single();
	if (error) throw new Error(`version de la fiche ${worksheetId} : ${error.message}`);
	return data.id;
}

/** Une ligne ou section neuve d'une fiche de test : son id est sa référence fixe (ADR 0050) */
export async function newTestLine(
	worksheetId: string,
	id: string = crypto.randomUUID()
): Promise<{ id: string; line_id: string; worksheet_version_id: string }> {
	return { id, line_id: id, worksheet_version_id: await testWorksheetVersionId(worksheetId) };
}

/** La déclinaison principale d'une fiche de test (ADR 0050) */
export async function testMainTrackId(worksheetId: string): Promise<string> {
	const { data, error } = await createServiceRoleClient()
		.from('worksheet_tracks')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.eq('is_main', true)
		.single();
	if (error)
		throw new Error(`déclinaison principale de la fiche ${worksheetId} : ${error.message}`);
	return data.id;
}

/** Une affectation de test : la dernière version prête de sa fiche et sa principale (ADR 0050) */
export async function testAssignmentVersion(
	worksheetId: string
): Promise<{ worksheet_version_id: string; worksheet_track_id: string }> {
	return {
		worksheet_version_id: await testWorksheetVersionId(worksheetId, { ready: true }),
		worksheet_track_id: await testMainTrackId(worksheetId)
	};
}

/**
 * Close all database connections
 * Call this in afterAll hooks to prevent connection leaks
 */
export async function closeConnections(): Promise<void> {
	await closePostgresClient();
}
