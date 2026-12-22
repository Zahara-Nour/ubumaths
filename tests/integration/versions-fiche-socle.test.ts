/**
 * Versions d'une fiche : le socle — (Supabase local requis)
 * ==========================================================
 *
 * ADR 0050, chantier versions-fiches, PR 1a. Migration `20261203192014_versions_fiche_socle`.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire remet l'état d'avant ; la migration rejouée fait de
 *    chaque fiche sa v1 prête, range sections et lignes dans la v1 avec une référence fixe égale à
 *    leur id (copies des élèves inchangées), pointe chaque affectation vers la v1.
 * 2. Valeurs par défaut posées par la base (le code d'avant continue de marcher) : fiche neuve =
 *    v1 prête ; ligne sans version = version de sa section, sinon la dernière ; affectation sans
 *    version = dernière version PRÊTE (Q1).
 * 3. Clés : une affectation ne pointe pas la version d'une autre fiche (A13) ; une version utilisée
 *    ne se supprime pas (A11) ; une ligne ne se range pas dans la section d'une autre version ;
 *    supprimer la fiche emporte tout.
 * 4. Accès (Q4) : l'élève lit les lignes et sections de la version de SON affectation, aucune autre,
 *    ni l'exercice qui n'est que dans l'autre version ; il ne lit aucune version (la note peut
 *    nommer une classe) ni n'en écrit ; le prof auteur lit tout ; `anon` rien.
 * 5. Lien de partage : la dernière version prête (Q7), avec la référence fixe de chaque ligne.
 *
 * Écritures du décor par `pg` (superutilisateur) ; chaque lecture d'élève par un client CONNECTÉ
 * (la RLS échoue en silence : chaque refus est vérifié sur les lignes rendues).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';
import { GET as studentWorksheetRoute } from '../../src/routes/api/student/worksheets/[assignmentId]/+server';
import { GET as previewRoute } from '../../src/routes/api/worksheets/assignments/[assignmentId]/preview/+server';

// Le serveur lit le contenu des lignes avec le client service : celui de la base de test
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

// ============================================================================
// TYPES
// ============================================================================

interface Compte {
	id: string;
	email: string;
}

interface LignePartagee {
	id: string;
	line_id: string;
	exercise_id: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261203192014_versions_fiche_socle.sql';
const MIGRATION_EDITEUR = 'supabase/migrations/20261203221052_versions_fiche_editeur.sql';
const MIGRATION_AFFECTATIONS = 'supabase/migrations/20261204055137_versions_fiche_affectations.sql';
/** Les déclinaisons (2a), après la 1c : leur rollback en premier, rejouées en dernier */
const MIGRATION_DECLINAISONS = 'supabase/migrations/20261204063208_declinaisons_fiche_socle.sql';
/** Les correctifs d'avant la 2b, après la 2a : leur rollback tout en premier, rejoués en dernier */
const MIGRATION_CORRECTIFS = 'supabase/migrations/20261204101645_versions_fiche_correctifs.sql';
/** La 2b-1 (exclusions figées), après les correctifs : son rollback avant le leur, rejouée en dernier */
const MIGRATION_2B1 = 'supabase/migrations/20261204110232_declinaisons_fiche_2b1.sql';
/** Composition figée (VF012), après la 2b-1 : son rollback tout en premier, rejouée en dernier */
const MIGRATION_LIGNES_FIGEES =
	'supabase/migrations/20261204133101_versions_fiche_lignes_figees.sql';
/** Pas de « + » en tête (VF013), après la 2b-1 : son rollback tout en premier, rejouée en dernier */
const MIGRATION_TETE = 'supabase/migrations/20261204155155_declinaisons_fiche_tete.sql';
/** L'ancien membre garde sa version (Q30), après VF013 : son rollback tout en premier, rejouée en dernier */
const MIGRATION_ANCIEN_MEMBRE =
	'supabase/migrations/20261204230956_versions_fiche_ancien_membre.sql';
/** Groupes d'une distribution (ADR 0054), après Q30 : leurs clés visent `worksheet_tracks` */
const MIGRATION_GROUPES = 'supabase/migrations/20261211125342_groupes_de_la_distribution.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-versions-fiche-${Date.now().toString(36)}`;
const JOURNAL_TOKEN = `versionsfiche${Date.now().toString(36)}abcdefghijkl`.slice(0, 32);

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let eleveA: SupabaseClient;
let eleveB: SupabaseClient;
/** Ancien membre de la classe A (adhésion archivée) : relit ce qui lui a été distribué */
let ancienA: SupabaseClient;
let visiteur: SupabaseClient;

let ficheId: string;
let autreFicheId: string;
let v1: string;
let v2: string;
let autreV1: string;
/** Section et ligne de la v1, puis leurs copies dans la v2 (même référence fixe) */
let sectionV1: string;
let ligneV1: string;
let sectionV2: string;
let ligneV2: string;
/** Ligne ajoutée dans la v2 seulement, son exercice n'est dans aucune autre fiche */
let ligneNeuveV2: string;
let exoCommun: string;
let exoV2Seul: string;
/** Affectation de la classe A (v1), de la classe B (v2) */
let affectationA: string;
let affectationB: string;
/** Pour appeler les routes : comptes et clients connectés */
let comptes: { prof: Compte; eleveA: Compte; eleveB: Compte };

// ============================================================================
// FONCTIONS
// ============================================================================

async function sql<T = Record<string, unknown>>(
	query: string,
	params: unknown[] = []
): Promise<T[]> {
	return (await pg.query(query, params)).rows as T[];
}

async function un<T = Record<string, unknown>>(query: string, params: unknown[] = []): Promise<T> {
	const rows = await sql<T>(query, params);
	expect(rows).toHaveLength(1);
	return rows[0];
}

async function connecte(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

/** Joue `query` dans un savepoint annulé ; rend le code d'erreur Postgres, ou « accepté » */
async function essayer(query: string, params: unknown[] = []): Promise<string> {
	await pg.query('savepoint essai');
	const issue = await pg.query(query, params).then(
		() => 'accepté',
		(e: unknown) => (e as { code?: string }).code ?? String(e)
	);
	await pg.query('rollback to savepoint essai');
	return issue;
}

async function idsLus(client: SupabaseClient, table: string, ids: string[]): Promise<string[]> {
	const { data, error } = await client.from(table).select('id').in('id', ids);
	expect(error).toBeNull();
	return ((data ?? []) as { id: string }[]).map((r) => r.id).sort();
}

async function nouvelExercice(): Promise<{ id: string; version: string }> {
	const exo = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'technique', $2, false) returning id`,
		[RUN, profId]
	);
	const version = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[exo.id, profId]
	);
	return { id: exo.id, version: version.id };
}

async function localsOf(compte: Compte, client: SupabaseClient): Promise<App.Locals> {
	const user = { id: compte.id } as User;
	return {
		supabase: client as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

/** Les lignes (`worksheet_exercises.id`) que rend une route de copie, dans l'ordre */
async function lignesRendues(
	// Deux routes, deux types d'événement : seul compte qu'elles rendent une réponse
	route: (event: never) => Response | Promise<Response>,
	locals: App.Locals,
	assignmentId: string
): Promise<string[]> {
	const response = await route({
		locals,
		params: { assignmentId },
		url: new URL(`http://localhost/test/${assignmentId}`)
	} as never);
	expect(response.status).toBe(200);
	const body = (await response.json()) as
		{ exercises: { id: string }[] } | { assignment: { exercises: { id: string }[] } };
	const exercises = 'exercises' in body ? body.exercises : body.assignment.exercises;
	return exercises.map((e) => e.id);
}

async function partage(): Promise<LignePartagee[]> {
	const { data, error } = await visiteur.rpc('get_worksheet_by_share_token', {
		p_token: JOURNAL_TOKEN,
		p_worksheet_id: ficheId
	});
	expect(error).toBeNull();
	return ((data as { exercises: LignePartagee[] } | null)?.exercises ?? []).map((l) => ({
		id: l.id,
		line_id: l.line_id,
		exercise_id: l.exercise_id
	}));
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	visiteur = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);

	const p = await TestData.profile().withRole('teacher').create();
	const sA = await TestData.profile().withRole('student').create();
	const sB = await TestData.profile().withRole('student').create();
	profId = p.id;

	const classeA = ((await TestData.class().create()) as { id: string }).id;
	const classeB = ((await TestData.class().create()) as { id: string }).id;
	const sAncien = await TestData.profile().withRole('student').create();
	// L'ancien membre relit dans l'année de la classe : une année en cours pour la classe A
	const ecole = (
		await un<{ id: string }>(
			`insert into public.schools (name, city, country) values ($1, 'Ville ZZ', 'France') returning id`,
			[`École ${RUN}`]
		)
	).id;
	const annee = (
		await un<{ id: string }>(
			`insert into public.school_years (school_id, name, start_date, end_date, is_active)
			 values ($1, $2, current_date - 30, current_date + 300, true) returning id`,
			[ecole, `Année ${RUN}`]
		)
	).id;
	await sql('update public.classes set school_year_id = $1 where id = $2', [annee, classeA]);
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2), ($3, $4)', [
		classeA,
		sA.id,
		classeB,
		sB.id
	]);

	const commun = await nouvelExercice();
	const seul = await nouvelExercice();
	exoCommun = commun.id;
	exoV2Seul = seul.id;

	// La fiche, écrite comme le code d'avant l'écrit : sans version
	ficheId = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, 'worksheet', 'published', $2) returning id`,
			[RUN, profId]
		)
	).id;
	v1 = (
		await un<{ id: string }>(
			'select id from public.worksheet_versions where worksheet_id = $1 and number = 1',
			[ficheId]
		)
	).id;
	sectionV1 = (
		await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Partie A', 0) returning id`,
			[ficheId]
		)
	).id;
	ligneV1 = (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position)
			 values ($1, $2, $3, $4, 0) returning id`,
			[ficheId, sectionV1, commun.id, commun.version]
		)
	).id;
	affectationA = (
		await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, created_by, status)
			 values ($1, $2, 'active') returning id`,
			[ficheId, profId]
		)
	).id;
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectationA, classeA]
	);

	// La v2, en préparation : copie de la v1 (mêmes positions, même référence fixe), plus une ligne
	v2 = (
		await un<{ id: string }>(
			`insert into public.worksheet_versions (worksheet_id, number, note)
			 values ($1, 2, 'v2 : exercice ajouté après la 2de 3') returning id`,
			[ficheId]
		)
	).id;
	sectionV2 = (
		await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, worksheet_version_id, line_id, title, position)
			 values ($1, $2, $3, 'Partie A', 0) returning id`,
			[ficheId, v2, sectionV1]
		)
	).id;
	ligneV2 = (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, worksheet_version_id, line_id, section_id, exercise_id, exercise_version_id, position)
			 values ($1, $2, $3, $4, $5, $6, 0) returning id`,
			[ficheId, v2, ligneV1, sectionV2, commun.id, commun.version]
		)
	).id;
	ligneNeuveV2 = (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position)
			 values ($1, $2, $3, $4, 1) returning id`,
			[ficheId, sectionV2, seul.id, seul.version]
		)
	).id;

	// L'affectation de la classe B désigne la v2 (choix explicite). La v2 reste en préparation pour
	// les tests de la dernière version prête, ce que la garde de la 1c (VF006) refuse : déclencheurs
	// coupés le temps de cette seule écriture
	await pg.query('begin');
	await pg.query(`set local session_replication_role = 'replica'`);
	affectationB = (
		await un<{ id: string }>(
			// Déclencheurs coupés : la déclinaison principale (2a) est donnée à la main
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, worksheet_track_id, created_by, status)
			 values ($1, $2, (select t.id from public.worksheet_tracks t where t.worksheet_id = $1 and t.is_main), $3, 'active')
			 returning id`,
			[ficheId, v2, profId]
		)
	).id;
	await pg.query('commit');
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectationB, classeB]
	);

	// Départ APRÈS la distribution (`trg_class_members_left_at` le date à l'écriture) : l'ancien
	// membre relit ce qu'il a reçu pendant qu'il était dans la classe
	await sql(
		`insert into public.class_members (class_id, student_id, status, joined_at)
		 values ($1, $2, 'archived', now() - interval '10 days')`,
		[classeA, sAncien.id]
	);

	autreFicheId = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, 'worksheet', 'draft', $2) returning id`,
			[`${RUN}-autre`, profId]
		)
	).id;
	autreV1 = (
		await un<{ id: string }>('select id from public.worksheet_versions where worksheet_id = $1', [
			autreFicheId
		])
	).id;

	// Lien de partage du cahier de textes de la classe A, qui cite la fiche
	await sql(
		`insert into public.class_journal_share_tokens (class_id, token, created_by, is_active)
		 values ($1, $2, $3, true)`,
		[classeA, JOURNAL_TOKEN, profId]
	);
	await sql(
		`insert into public.class_journal_entries (class_id, entry_date, is_published, lesson_content)
		 values ($1, current_date, true, $2)`,
		[classeA, `<p>[[worksheet:${ficheId}|${RUN}]]</p>`]
	);

	comptes = { prof: p, eleveA: sA, eleveB: sB };
	prof = await connecte(p.email);
	eleveA = await connecte(sA.email);
	eleveB = await connecte(sB.email);
	ancienA = await connecte(sAncien.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await sql(
		'update public.classes set school_year_id = null where school_year_id in (select id from public.school_years where name = $1)',
		[`Année ${RUN}`]
	);
	await sql('delete from public.school_years where name = $1', [`Année ${RUN}`]);
	await sql('delete from public.schools where name = $1', [`École ${RUN}`]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('chaque fiche devient sa v1 prête ; lignes, sections et affectations vont dans la v1', async () => {
		const rollback = extractRollback(MIGRATION);
		const migration = readFileSync(MIGRATION, 'utf-8');

		await pg.query('begin');
		try {
			// Les autres suites tournent en parallèle : le verrou fige les tables le temps de la
			// transaction (lectures permises, écritures en attente).
			await pg.query(
				`lock table public.worksheets, public.worksheet_sections, public.worksheet_exercises,
				 public.worksheet_assignments in share mode`
			);
			// La base de TEST garde des lignes orphelines : des nettoyages en mode `replica` effacent
			// des profils, des fiches ou des exercices sans cascade. Une ligne modifiée deux fois dans
			// la transaction voit ses clés étrangères revérifiées : elles sont retirées ici, dans la
			// transaction annulée. La prod n'en a pas (clés étrangères tenues).
			await pg.query(
				`delete from public.worksheet_assignments wa
				  where not exists (select 1 from public.profiles p where p.id = wa.created_by)
				     or not exists (select 1 from public.worksheets w where w.id = wa.worksheet_id)`
			);
			await pg.query(
				`delete from public.worksheet_exercises we
				  where not exists (select 1 from public.worksheets w where w.id = we.worksheet_id)
				     or not exists (select 1 from public.exercises e where e.id = we.exercise_id)`
			);
			await pg.query(
				`delete from public.worksheet_sections s
				  where not exists (select 1 from public.worksheets w where w.id = s.worksheet_id)`
			);
			// Les migrations de l'éditeur (1b) et des affectations (1c) dépendent de la table des
			// versions : leurs rollbacks d'abord, dans l'ordre inverse des migrations (déclinaisons, 2a,
			// en premier)
			await pg.query(extractRollback(MIGRATION_GROUPES));
			await pg.query(extractRollback(MIGRATION_ANCIEN_MEMBRE));
			await pg.query(extractRollback(MIGRATION_TETE));
			await pg.query(extractRollback(MIGRATION_LIGNES_FIGEES));
			await pg.query(extractRollback(MIGRATION_2B1));
			await pg.query(extractRollback(MIGRATION_CORRECTIFS));
			await pg.query(extractRollback(MIGRATION_DECLINAISONS));
			await pg.query(extractRollback(MIGRATION_AFFECTATIONS));
			await pg.query(extractRollback(MIGRATION_EDITEUR));
			// Le rollback ne se joue que sans v2 (en-tête de la migration) : le décor de cette suite et
			// d'autres en ont, retirées ici dans la transaction annulée.
			await pg.query(
				`update public.worksheet_assignments wa set worksheet_version_id = v.id
				 from public.worksheet_versions v
				 where v.worksheet_id = wa.worksheet_id and v.number = 1`
			);
			await pg.query('delete from public.worksheet_versions where number > 1');
			await pg.query(rollback);

			const table = await sql<{ t: string | null }>(
				`select to_regclass('public.worksheet_versions')::text as t`
			);
			expect(table[0].t).toBeNull();

			const fiche = (
				await un<{ id: string }>(
					`insert into public.worksheets (title, type, status, created_by)
					 values ($1, 'worksheet', 'draft', $2) returning id`,
					[`${RUN}-reprise`, profId]
				)
			).id;
			const section = (
				await un<{ id: string }>(
					`insert into public.worksheet_sections (worksheet_id, title, position)
					 values ($1, 'A', 0) returning id`,
					[fiche]
				)
			).id;
			const ligne = (
				await un<{ id: string }>(
					`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position)
					 select $1, $2, e.id, v.id, 0
					 from public.exercises e join public.exercise_versions v on v.exercise_id = e.id
					 where e.id = $3 returning id`,
					[fiche, section, exoCommun]
				)
			).id;
			const affectation = (
				await un<{ id: string }>(
					`insert into public.worksheet_assignments (worksheet_id, created_by, status)
					 values ($1, $2, 'active') returning id`,
					[fiche, profId]
				)
			).id;

			await pg.query(migration);
			await pg.query(readFileSync(MIGRATION_EDITEUR, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_AFFECTATIONS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_DECLINAISONS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_CORRECTIFS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_2B1, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_LIGNES_FIGEES, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_TETE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_ANCIEN_MEMBRE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_GROUPES, 'utf-8'));

			const versions = await sql<{ id: string; number: number; status: string }>(
				'select id, number, status from public.worksheet_versions where worksheet_id = $1',
				[fiche]
			);
			expect(versions.map((v) => [v.number, v.status])).toEqual([[1, 'ready']]);
			const v = versions[0].id;
			expect(
				await un(
					'select worksheet_version_id, line_id from public.worksheet_sections where id = $1',
					[section]
				)
			).toEqual({ worksheet_version_id: v, line_id: section });
			expect(
				await un(
					'select worksheet_version_id, line_id from public.worksheet_exercises where id = $1',
					[ligne]
				)
			).toEqual({ worksheet_version_id: v, line_id: ligne });
			expect(
				await un('select worksheet_version_id from public.worksheet_assignments where id = $1', [
					affectation
				])
			).toEqual({ worksheet_version_id: v });
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. VALEURS PAR DÉFAUT
// ============================================================================

describe('valeurs par défaut : le code d’avant continue de marcher', () => {
	it('une fiche neuve a une seule version, la v1, prête', async () => {
		const versions = await sql(
			'select number, status from public.worksheet_versions where worksheet_id = $1',
			[autreFicheId]
		);
		expect(versions).toEqual([{ number: 1, status: 'ready' }]);
	});

	it('une ligne sans version va dans la version de sa section ; sa référence fixe est son id', async () => {
		expect(
			await un(
				'select worksheet_version_id, line_id from public.worksheet_exercises where id = $1',
				[ligneNeuveV2]
			)
		).toEqual({ worksheet_version_id: v2, line_id: ligneNeuveV2 });
		expect(
			await un(
				'select worksheet_version_id, line_id from public.worksheet_exercises where id = $1',
				[ligneV1]
			)
		).toEqual({ worksheet_version_id: v1, line_id: ligneV1 });
	});

	it('une section sans version va dans la dernière version de la fiche', async () => {
		await pg.query('begin');
		try {
			const s = await un(
				`insert into public.worksheet_sections (worksheet_id, title, position)
				 values ($1, 'B', 5) returning worksheet_version_id`,
				[ficheId]
			);
			expect(s).toEqual({ worksheet_version_id: v2 });
		} finally {
			await pg.query('rollback');
		}
	});

	it('une affectation sans version prend la dernière version PRÊTE (la v2 en préparation, non)', async () => {
		await pg.query('begin');
		try {
			const avant = await un(
				`insert into public.worksheet_assignments (worksheet_id, created_by, status)
				 values ($1, $2, 'draft') returning worksheet_version_id`,
				[ficheId, profId]
			);
			expect(avant).toEqual({ worksheet_version_id: v1 });

			await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);
			const apres = await un(
				`insert into public.worksheet_assignments (worksheet_id, created_by, status)
				 values ($1, $2, 'draft') returning worksheet_version_id`,
				[ficheId, profId]
			);
			expect(apres).toEqual({ worksheet_version_id: v2 });
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 3. CLÉS
// ============================================================================

describe('clés : une version de LA fiche, une version utilisée reste', () => {
	it('affectation vers la version d’une autre fiche : refusée (A13)', async () => {
		await pg.query('begin');
		try {
			expect(
				await essayer(
					`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
					 values ($1, $2, $3, 'draft')`,
					[ficheId, autreV1, profId]
				)
			).toBe('VF006');
			// La garde de la 1c (VF006 : une version prête DE SA FICHE) refuse avant la clé étrangère
			expect(
				await essayer(
					'update public.worksheet_assignments set worksheet_version_id = $1 where id = $2',
					[autreV1, affectationA]
				)
			).toBe('VF006');
		} finally {
			await pg.query('rollback');
		}
	});

	it('version utilisée par une affectation : ne se supprime pas (A11) ; la fiche, si', async () => {
		await pg.query('begin');
		try {
			expect(await essayer('delete from public.worksheet_versions where id = $1', [v1])).toBe(
				'23503'
			);
			expect(await essayer('delete from public.worksheets where id = $1', [ficheId])).toBe(
				'accepté'
			);
		} finally {
			await pg.query('rollback');
		}
	});

	it('ligne rangée dans la section d’une autre version : refusée', async () => {
		await pg.query('begin');
		try {
			expect(
				await essayer('update public.worksheet_exercises set section_id = $1 where id = $2', [
					sectionV2,
					ligneV1
				])
			).toBe('23503');
		} finally {
			await pg.query('rollback');
		}
	});

	it('référence fixe : une seule fois par version', async () => {
		await pg.query('begin');
		try {
			// La référence ne se réécrit plus (1c, VF007) : l'unicité se prouve par une insertion
			const copie = `insert into public.worksheet_exercises
				 (worksheet_id, worksheet_version_id, line_id, section_id, exercise_id, exercise_version_id, position)
				 select worksheet_id, worksheet_version_id, $1, section_id, exercise_id, exercise_version_id, 9
				 from public.worksheet_exercises where id = $2`;
			expect(await essayer(copie, [crypto.randomUUID(), ligneNeuveV2])).toBe('accepté');
			expect(await essayer(copie, [ligneV1, ligneNeuveV2])).toBe('23505');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 4. ACCÈS
// ============================================================================

describe('accès (Q4) : l’élève ne lit que la version de son affectation', () => {
	const toutesLignes = () => [ligneV1, ligneV2, ligneNeuveV2].sort();
	const toutesSections = () => [sectionV1, sectionV2].sort();

	it('élève de la classe A (v1) : la ligne et la section de la v1, rien de la v2', async () => {
		expect(await idsLus(eleveA, 'worksheet_exercises', toutesLignes())).toEqual([ligneV1]);
		expect(await idsLus(eleveA, 'worksheet_sections', toutesSections())).toEqual([sectionV1]);
	});

	it('élève de la classe A : l’exercice ajouté en v2 seulement ne se lit pas', async () => {
		expect(await idsLus(eleveA, 'exercises', [exoCommun, exoV2Seul])).toEqual([exoCommun]);
	});

	it('élève de la classe B (v2) : les lignes et la section de la v2, rien de la v1', async () => {
		expect(await idsLus(eleveB, 'worksheet_exercises', toutesLignes())).toEqual(
			[ligneV2, ligneNeuveV2].sort()
		);
		expect(await idsLus(eleveB, 'worksheet_sections', toutesSections())).toEqual([sectionV2]);
		expect(await idsLus(eleveB, 'exercises', [exoCommun, exoV2Seul])).toEqual(
			[exoCommun, exoV2Seul].sort()
		);
	});

	it('ancien membre de la classe A : relit la ligne de la v1, rien de la v2', async () => {
		expect(await idsLus(ancienA, 'worksheet_exercises', toutesLignes())).toEqual([ligneV1]);
		expect(await idsLus(ancienA, 'worksheet_sections', toutesSections())).toEqual([sectionV1]);
		expect(await idsLus(ancienA, 'worksheet_versions', [v1, v2])).toEqual([]);
	});

	it('aucun élève ne lit une version (la note peut nommer une classe), ni anon', async () => {
		expect(await idsLus(eleveA, 'worksheet_versions', [v1, v2])).toEqual([]);
		expect(await idsLus(eleveB, 'worksheet_versions', [v1, v2])).toEqual([]);
		// anon n'a aucun droit sur la table : refus de droit, pas seulement zéro ligne
		const { data, error } = await visiteur.from('worksheet_versions').select('id');
		expect(error?.code).toBe('42501');
		expect(data).toBeNull();
	});

	it('un élève n’écrit aucune version', async () => {
		const { error: insertError } = await eleveA
			.from('worksheet_versions')
			.insert({ worksheet_id: ficheId, number: 3 });
		expect(insertError?.code).toBe('42501');
		const { data, error } = await eleveA
			.from('worksheet_versions')
			.update({ status: 'ready' })
			.eq('id', v2)
			.select('id');
		expect(error).toBeNull();
		expect(data ?? []).toEqual([]);
		expect(await un('select status from public.worksheet_versions where id = $1', [v2])).toEqual({
			status: 'preparing'
		});
	});

	it('le prof auteur lit les deux versions, toutes les lignes et sections', async () => {
		expect(await idsLus(prof, 'worksheet_versions', [v1, v2])).toEqual([v1, v2].sort());
		expect(await idsLus(prof, 'worksheet_exercises', toutesLignes())).toEqual(toutesLignes());
		expect(await idsLus(prof, 'worksheet_sections', toutesSections())).toEqual(toutesSections());
	});
});

// ============================================================================
// 5. LIEN DE PARTAGE
// ============================================================================

describe('lien de partage (Q7) : la dernière version prête', () => {
	it('v2 en préparation : la v1, avec la référence fixe de chaque ligne', async () => {
		expect(await partage()).toEqual([{ id: ligneV1, line_id: ligneV1, exercise_id: exoCommun }]);
	});

	it('v2 prête : la v2', async () => {
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);
		try {
			expect(await partage()).toEqual([
				{ id: ligneV2, line_id: ligneV1, exercise_id: exoCommun },
				{ id: ligneNeuveV2, line_id: ligneNeuveV2, exercise_id: exoV2Seul }
			]);
		} finally {
			// Retour du décor : l'affectation B désigne la v2, que la garde Q11 (1b) empêche de
			// remettre en préparation ; déclencheurs coupés le temps de cette seule écriture
			await pg.query('begin');
			await pg.query(`set local session_replication_role = 'replica'`);
			await sql(`update public.worksheet_versions set status = 'preparing' where id = $1`, [v2]);
			await pg.query('commit');
		}
	});
});

// ============================================================================
// 6. ROUTES : CHAQUE AFFECTATION MONTRE SA VERSION
// ============================================================================

describe('routes : chaque affectation montre la version qu’elle désigne', () => {
	it('API élève : l’élève A (v1) reçoit la ligne de la v1, l’élève B (v2) celles de la v2', async () => {
		expect(
			await lignesRendues(
				studentWorksheetRoute,
				await localsOf(comptes.eleveA, eleveA),
				affectationA
			)
		).toEqual([ligneV1]);
		expect(
			await lignesRendues(
				studentWorksheetRoute,
				await localsOf(comptes.eleveB, eleveB),
				affectationB
			)
		).toEqual([ligneV2, ligneNeuveV2]);
	});

	it('aperçu du prof : la version de l’affectation, pas les lignes de toutes les versions', async () => {
		const locals = await localsOf(comptes.prof, prof);
		expect(await lignesRendues(previewRoute, locals, affectationA)).toEqual([ligneV1]);
		expect(await lignesRendues(previewRoute, locals, affectationB)).toEqual([
			ligneV2,
			ligneNeuveV2
		]);
	});
});
