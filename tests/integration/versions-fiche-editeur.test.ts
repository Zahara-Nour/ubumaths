/**
 * Versions d'une fiche : l'éditeur — (Supabase local requis)
 * ==========================================================
 *
 * ADR 0050, chantier versions-fiches, PR 1b. Migration `20261203221052_versions_fiche_editeur`.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire remet l'état d'avant ; la migration rejouée porte
 *    le total fixé à la main de la fiche sur sa version (Q6).
 * 2. « Nouvelle version » (`create_worksheet_version`) : recopie la dernière (sections, lignes, même
 *    référence fixe, section recopiée, total), en préparation ; refus tant que la dernière est en
 *    préparation (Q10) ; refus pour un élève (mono-professeur : pas d'autre prof).
 * 3. Gardes : la seule version ne se supprime pas ; une version citée par un signalement non plus
 *    (la cascade l'effacerait) ; la fiche entière, si ; une version prête utilisée ne redevient pas
 *    « en préparation » (Q11) ; numéro fixe.
 * 5. Routes : une écriture vise la version affichée ; une version en préparation se modifie dans
 *    une fiche publiée, une version prête non ; refus lisibles de l'API des versions.
 * 4. Total (Q9) : l'élève lit celui de la version de SON affectation, rien d'autre ; le lien de
 *    partage montre celui de la dernière version prête ; le code d'avant, qui écrit le total sur
 *    la fiche, l'écrit dans la dernière version.
 *
 * Décor par `pg` (superutilisateur) ; appels du prof et de l'élève par des clients CONNECTÉS.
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
import { PUT as putLine } from '../../src/routes/api/worksheets/[id]/exercises/[exerciseId]/+server';
import {
	GET as getWorksheet,
	PUT as putWorksheet
} from '../../src/routes/api/worksheets/[id]/+server';
import { PUT as reorderLines } from '../../src/routes/api/worksheets/[id]/exercises/+server';
import { PUT as reorderSections } from '../../src/routes/api/worksheets/[id]/sections/+server';
import {
	GET as getVersions,
	POST as postVersion
} from '../../src/routes/api/worksheets/[id]/versions/+server';
import {
	DELETE as deleteVersion,
	PATCH as patchVersion
} from '../../src/routes/api/worksheets/[id]/versions/[versionId]/+server';

// ============================================================================
// TYPES
// ============================================================================

interface Version {
	id: string;
	number: number;
	status: string;
	note: string | null;
	total_points: number | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261203221052_versions_fiche_editeur.sql';
/** La 1c, après celle-ci : son rollback d'abord, rejouée après */
const MIGRATION_AFFECTATIONS = 'supabase/migrations/20261204055137_versions_fiche_affectations.sql';
/** Les déclinaisons (2a), après la 1c : leur rollback en premier, rejouées en dernier */
const MIGRATION_DECLINAISONS = 'supabase/migrations/20261204063208_declinaisons_fiche_socle.sql';
/** Les correctifs d'avant la 2b, après la 2a : leur rollback tout en premier, rejoués en dernier */
const MIGRATION_CORRECTIFS = 'supabase/migrations/20261204101645_versions_fiche_correctifs.sql';
/** La 2b-1 (exclusions figées), après les correctifs : son rollback avant le leur, rejouée en dernier */
const MIGRATION_2B1 = 'supabase/migrations/20261204110232_declinaisons_fiche_2b1.sql';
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

const RUN = `itest-versions-editeur-${Date.now().toString(36)}`;
const JOURNAL_TOKEN = `versionsediteur${Date.now().toString(36)}abcdefghij`.slice(0, 32);

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let adminId: string;
let eleveId: string;
let prof: SupabaseClient;
let eleve: SupabaseClient;
let autreEleve: SupabaseClient;
let visiteur: SupabaseClient;

let classeId: string;
let exo: { id: string; version: string };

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
	await pg.query('begin');
	const issue = await pg.query(query, params).then(
		() => 'accepté',
		(e: unknown) => (e as { code?: string }).code ?? String(e)
	);
	await pg.query('rollback');
	return issue;
}

async function nouvelExercice(): Promise<{ id: string; version: string }> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[RUN, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	return { id: e.id, version: v.id };
}

/** Une fiche publiée : une section, deux lignes (une dans la section, une hors section) */
async function nouvelleFiche(total: number | null = null): Promise<{
	id: string;
	v1: string;
	section: string;
	ligneSection: string;
	ligneHors: string;
}> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by, total_points)
		 values ($1, 'worksheet', 'published', $2, $3) returning id`,
		[RUN, profId, total]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const section = await un<{ id: string }>(
		`insert into public.worksheet_sections (worksheet_id, title, instructions, position, points_total)
		 values ($1, 'Partie A', 'Consigne A', 0, 6) returning id`,
		[fiche.id]
	);
	const ligneSection = await un<{ id: string }>(
		`insert into public.worksheet_exercises
		   (worksheet_id, section_id, exercise_id, exercise_version_id, position, points, custom_instructions, answer_frame_lines)
		 values ($1, $2, $3, $4, 0, 4, 'Sans calculatrice', '{"exercise": 3}') returning id`,
		[fiche.id, section.id, exo.id, exo.version]
	);
	const ligneHors = await un<{ id: string }>(
		`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, 0, 2) returning id`,
		[fiche.id, exo.id, exo.version]
	);
	return {
		id: fiche.id,
		v1: v1.id,
		section: section.id,
		ligneSection: ligneSection.id,
		ligneHors: ligneHors.id
	};
}

async function affecter(ficheId: string, versionId: string): Promise<string> {
	const a = await un<{ id: string }>(
		`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
		 values ($1, $2, $3, 'active') returning id`,
		[ficheId, versionId, profId]
	);
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[a.id, classeId]
	);
	return a.id;
}

async function nouvelleVersion(
	client: SupabaseClient,
	ficheId: string,
	note: string | null = null
): Promise<{ data: Version | null; code: string | null }> {
	const { data, error } = await client
		.rpc('create_worksheet_version', { p_worksheet_id: ficheId, ...(note ? { p_note: note } : {}) })
		.single();
	return { data: (data as Version | null) ?? null, code: error?.code ?? null };
}

interface Reponse {
	status: number;
	body: Record<string, unknown>;
}

/** Appelle une route en prof connecté ; une erreur levée (`error(…)`) devient sa réponse */
async function appel(
	route: (event: never) => Response | Promise<Response>,
	params: Record<string, string>,
	options: { query?: string; body?: unknown; method?: string } = {}
): Promise<Reponse> {
	const user = { id: profId } as User;
	const locals = {
		supabase: prof as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
	const url = new URL(`http://localhost/test${options.query ?? ''}`);
	const request = new Request(url, {
		method: options.method ?? (options.body === undefined ? 'GET' : 'POST'),
		...(options.body === undefined ? {} : { body: JSON.stringify(options.body) })
	});
	try {
		const response = await route({ locals, params, url, request } as never);
		return { status: response.status, body: (await response.json()) as Record<string, unknown> };
	} catch (thrown) {
		const e = thrown as { status?: number; body?: { message?: string } };
		if (typeof e.status !== 'number') throw thrown;
		return { status: e.status, body: { message: e.body?.message ?? '' } };
	}
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	visiteur = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);

	const p = await TestData.profile().withRole('teacher').create();
	const s = await TestData.profile().withRole('student').create();
	const s2 = await TestData.profile().withRole('student').create();
	profId = p.id;
	eleveId = s.id;
	adminId = (await TestData.profile().withRole('admin').create()).id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		s.id
	]);
	exo = await nouvelExercice();

	await sql(
		`insert into public.class_journal_share_tokens (class_id, token, created_by, is_active)
		 values ($1, $2, $3, true)`,
		[classeId, JOURNAL_TOKEN, profId]
	);

	prof = await connecte(p.email);
	eleve = await connecte(s.email);
	autreEleve = await connecte(s2.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('le total fixé à la main de la fiche passe sur sa version', async () => {
		const fiche = await nouvelleFiche(20);

		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION_GROUPES));
			await pg.query(extractRollback(MIGRATION_ANCIEN_MEMBRE));
			await pg.query(extractRollback(MIGRATION_TETE));
			await pg.query(extractRollback(MIGRATION_2B1));
			await pg.query(extractRollback(MIGRATION_CORRECTIFS));
			await pg.query(extractRollback(MIGRATION_DECLINAISONS));
			await pg.query(extractRollback(MIGRATION_AFFECTATIONS));
			await pg.query(extractRollback(MIGRATION));
			const colonnes = await sql(
				`select 1 from information_schema.columns
				 where table_schema = 'public' and table_name = 'worksheet_versions' and column_name = 'total_points'`
			);
			expect(colonnes).toHaveLength(0);
			const fonctions = await sql(
				`select 1 from pg_proc where proname in ('create_worksheet_version', 'student_worksheet_version_total_points')`
			);
			expect(fonctions).toHaveLength(0);

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_AFFECTATIONS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_DECLINAISONS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_CORRECTIFS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_2B1, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_TETE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_ANCIEN_MEMBRE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_GROUPES, 'utf-8'));
			const v = await un<{ total_points: string | null }>(
				'select total_points from public.worksheet_versions where id = $1',
				[fiche.v1]
			);
			expect(Number(v.total_points)).toBe(20);
		} finally {
			await pg.query('rollback');
		}
	});

	it('une fiche neuve passe son total à sa v1', async () => {
		const fiche = await nouvelleFiche(15);
		const v = await un<{ total_points: string }>(
			'select total_points from public.worksheet_versions where id = $1',
			[fiche.v1]
		);
		expect(Number(v.total_points)).toBe(15);
	});

	it('le code d’avant écrit le total sur la fiche : il va dans la dernière version', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data;
		expect(v2).not.toBeNull();
		await sql('update public.worksheets set total_points = 12 where id = $1', [fiche.id]);
		const lignes = await sql<{ id: string; total_points: string | null }>(
			'select id, total_points from public.worksheet_versions where worksheet_id = $1',
			[fiche.id]
		);
		expect(
			Object.fromEntries(lignes.map((l) => [l.id, l.total_points && Number(l.total_points)]))
		).toEqual({ [fiche.v1]: null, [v2!.id]: 12 });
	});
});

// ============================================================================
// 2. NOUVELLE VERSION
// ============================================================================

describe('« Nouvelle version » : recopie de la dernière', () => {
	it('recopie sections et lignes avec leur référence fixe, en préparation, avec la note', async () => {
		const fiche = await nouvelleFiche(18);
		const { data: v2, code } = await nouvelleVersion(prof, fiche.id, '  v2 : après la 2de 3  ');
		expect(code).toBeNull();
		expect(v2).toMatchObject({
			number: 2,
			status: 'preparing',
			note: 'v2 : après la 2de 3',
			total_points: 18
		});

		const sections = await sql<Record<string, unknown>>(
			`select id, line_id, title, instructions, position, points_total
			 from public.worksheet_sections where worksheet_version_id = $1`,
			[v2!.id]
		);
		expect(sections).toHaveLength(1);
		expect(sections[0]).toMatchObject({
			line_id: fiche.section,
			title: 'Partie A',
			instructions: 'Consigne A',
			position: 0
		});
		expect(sections[0].id).not.toBe(fiche.section);

		const lignes = await sql<Record<string, unknown>>(
			`select id, line_id, section_id, points, custom_instructions, answer_frame_lines, exercise_version_id
			 from public.worksheet_exercises where worksheet_version_id = $1 order by points desc`,
			[v2!.id]
		);
		expect(lignes).toHaveLength(2);
		expect(lignes[0]).toMatchObject({
			line_id: fiche.ligneSection,
			// La section de la copie, pas celle de la v1
			section_id: sections[0].id,
			custom_instructions: 'Sans calculatrice',
			answer_frame_lines: { exercise: 3 },
			exercise_version_id: exo.version
		});
		expect(Number(lignes[0].points)).toBe(4);
		expect(lignes[1]).toMatchObject({ line_id: fiche.ligneHors, section_id: null });

		// La v1 n'a pas bougé
		const v1Lignes = await sql(
			'select 1 from public.worksheet_exercises where worksheet_version_id = $1',
			[fiche.v1]
		);
		expect(v1Lignes).toHaveLength(2);
	});

	it('refusée tant que la dernière est en préparation (Q10) ; acceptée une fois prête', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		expect((await nouvelleVersion(prof, fiche.id)).code).toBe('VF001');

		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		const v3 = await nouvelleVersion(prof, fiche.id);
		expect(v3.code).toBeNull();
		expect(v3.data?.number).toBe(3);
	});

	it('un élève : refusé, rien n’est créé', async () => {
		const fiche = await nouvelleFiche();
		expect((await nouvelleVersion(eleve, fiche.id)).code).not.toBeNull();
		const versions = await sql('select 1 from public.worksheet_versions where worksheet_id = $1', [
			fiche.id
		]);
		expect(versions).toHaveLength(1);
	});

	it('anon : la fonction n’est pas exécutable', async () => {
		const fiche = await nouvelleFiche();
		expect((await nouvelleVersion(visiteur, fiche.id)).code).not.toBeNull();
	});
});

// ============================================================================
// 3. GARDES
// ============================================================================

describe('gardes : suppression et retour en préparation', () => {
	it('la seule version ne se supprime pas (VF002) ; la fiche entière, si', async () => {
		const fiche = await nouvelleFiche();
		expect(await essayer('delete from public.worksheet_versions where id = $1', [fiche.v1])).toBe(
			'VF002'
		);
		expect(await essayer('delete from public.worksheets where id = $1', [fiche.id])).toBe(
			'accepté'
		);
	});

	it('une version sans affectation ni signalement se supprime, avec ses lignes', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const { data, error } = await prof
			.from('worksheet_versions')
			.delete()
			.eq('id', v2.id)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		const lignes = await sql(
			'select 1 from public.worksheet_exercises where worksheet_version_id = $1',
			[v2.id]
		);
		expect(lignes).toHaveLength(0);
	});

	it('une version citée par un signalement ne se supprime pas (VF003) ; la fiche, si', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		await nouvelleVersion(prof, fiche.id);
		await sql(
			`insert into public.worksheet_error_reports (assignment_id, student_id, worksheet_exercise_id, description)
			 values ($1, $2, $3, 'Il manque une donnée dans l’énoncé')`,
			[affectation, eleveId, fiche.ligneSection]
		);
		// L'affectation passe à la v2 (1c) : la v1 n'a plus d'affectation, mais un signalement
		const v2 = await un<{ id: string }>(
			'select id from public.worksheet_versions where worksheet_id = $1 and number = 2',
			[fiche.id]
		);
		// Une affectation ne désigne qu'une version prête (1c, VF006)
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			v2.id,
			affectation
		]);
		expect(await essayer('delete from public.worksheet_versions where id = $1', [fiche.v1])).toBe(
			'VF003'
		);
		expect(await essayer('delete from public.worksheets where id = $1', [fiche.id])).toBe(
			'accepté'
		);
	});

	it('une version utilisée par une affectation ne se supprime pas (clé)', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		await affecter(fiche.id, v2.id);
		expect(await essayer('delete from public.worksheet_versions where id = $1', [v2.id])).toBe(
			'23503'
		);
	});

	it('prête et utilisée : ne redevient pas « en préparation » (VF004, Q11) ; inutilisée, si', async () => {
		const fiche = await nouvelleFiche();
		await affecter(fiche.id, fiche.v1);
		expect(
			await essayer(`update public.worksheet_versions set status = 'preparing' where id = $1`, [
				fiche.v1
			])
		).toBe('VF004');

		const autre = await nouvelleFiche();
		const { data, error } = await prof
			.from('worksheet_versions')
			.update({ status: 'preparing' })
			.eq('id', autre.v1)
			.select('status');
		expect(error).toBeNull();
		expect(data).toEqual([{ status: 'preparing' }]);
	});

	it('affectation créée par l’admin, invisible au prof : la garde la voit quand même (VF004)', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
			 values ($1, $2, $3, 'active') returning id`,
			[fiche.id, fiche.v1, adminId]
		);
		const vue = await prof.from('worksheet_assignments').select('id').eq('id', affectation.id);
		expect(vue.data).toEqual([]);
		const { data, error } = await prof
			.from('worksheet_versions')
			.update({ status: 'preparing' })
			.eq('id', fiche.v1)
			.select('id');
		expect(error?.code).toBe('VF004');
		expect(data).toBeNull();
	});

	it('signalement sur une affectation de l’admin : le prof ne supprime pas la version (VF003)', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
			 values ($1, $2, $3, 'active') returning id`,
			[fiche.id, fiche.v1, adminId]
		);
		await sql(
			`insert into public.worksheet_error_reports (assignment_id, student_id, worksheet_exercise_id, description)
			 values ($1, $2, $3, 'Il manque une donnée dans l’énoncé')`,
			[affectation.id, eleveId, fiche.ligneHors]
		);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			v2.id,
			affectation.id
		]);
		const { error } = await prof
			.from('worksheet_versions')
			.delete()
			.eq('id', fiche.v1)
			.select('id');
		expect(error?.code).toBe('VF003');
		const reste = await sql(
			'select 1 from public.worksheet_error_reports where assignment_id = $1',
			[affectation.id]
		);
		expect(reste).toHaveLength(1);
	});

	it('le numéro d’une version ne change pas (VF005)', async () => {
		const fiche = await nouvelleFiche();
		expect(
			await essayer('update public.worksheet_versions set number = 7 where id = $1', [fiche.v1])
		).toBe('VF005');
	});
});

// ============================================================================
// 4. TOTAL (Q9)
// ============================================================================

describe('total fixé à la main : celui de la version', () => {
	it('l’élève lit le total de la version de SON affectation ; un autre élève, rien', async () => {
		const fiche = await nouvelleFiche(20);
		await affecter(fiche.id, fiche.v1);
		const lu = await eleve.rpc('student_worksheet_version_total_points', {
			p_version_id: fiche.v1
		});
		expect(lu.error).toBeNull();
		expect(Number(lu.data)).toBe(20);

		const autre = await autreEleve.rpc('student_worksheet_version_total_points', {
			p_version_id: fiche.v1
		});
		expect(autre.error).toBeNull();
		expect(autre.data).toBeNull();
	});

	it('l’élève ne lit pas le total d’une autre version de sa fiche', async () => {
		const fiche = await nouvelleFiche(20);
		await affecter(fiche.id, fiche.v1);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const lu = await eleve.rpc('student_worksheet_version_total_points', { p_version_id: v2.id });
		expect(lu.error).toBeNull();
		expect(lu.data).toBeNull();
	});

	it('lien de partage : le total de la dernière version prête', async () => {
		const fiche = await nouvelleFiche(20);
		await sql(
			`insert into public.class_journal_entries (class_id, entry_date, is_published, lesson_content)
			 values ($1, current_date, true, $2)`,
			[classeId, `<p>[[worksheet:${fiche.id}|${RUN}]]</p>`]
		);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		await sql('update public.worksheet_versions set total_points = 30 where id = $1', [v2.id]);

		async function totalPartage(): Promise<number | null> {
			const { data, error } = await visiteur.rpc('get_worksheet_by_share_token', {
				p_token: JOURNAL_TOKEN,
				p_worksheet_id: fiche.id
			});
			expect(error).toBeNull();
			const t = (data as { total_points: number | null } | null)?.total_points;
			return t === null || t === undefined ? null : Number(t);
		}

		// v2 en préparation : la v1
		expect(await totalPartage()).toBe(20);
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		expect(await totalPartage()).toBe(30);
	});
});

// ============================================================================
// 5. ROUTES
// ============================================================================

describe('routes de l’éditeur : la version affichée', () => {
	it('une ligne de la v1 modifiée avec `?version=` de la v2 : 404, rien d’écrit', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const r = await appel(
			putLine,
			{ id: fiche.id, exerciseId: fiche.ligneHors },
			{ query: `?version=${v2.id}`, body: { points: 9 }, method: 'PUT' }
		);
		expect(r.status).toBe(404);
		const ligne = await un<{ points: string }>(
			'select points from public.worksheet_exercises where id = $1',
			[fiche.ligneHors]
		);
		expect(Number(ligne.points)).toBe(2);
	});

	it('fiche publiée : une ligne de la v2 en préparation se modifie ; une de la v1 prête, non', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const ligneV2 = await un<{ id: string }>(
			'select id from public.worksheet_exercises where worksheet_version_id = $1 and line_id = $2',
			[v2.id, fiche.ligneHors]
		);

		const ok = await appel(
			putLine,
			{ id: fiche.id, exerciseId: ligneV2.id },
			{ query: `?version=${v2.id}`, body: { points: 5 }, method: 'PUT' }
		);
		expect(ok.status).toBe(200);

		const refus = await appel(
			putLine,
			{ id: fiche.id, exerciseId: fiche.ligneHors },
			{ query: `?version=${fiche.v1}`, body: { points: 5 }, method: 'PUT' }
		);
		expect(refus.status).toBe(400);
		expect(refus.body.message).toContain('version en préparation');
	});

	it('GET de la fiche : la version demandée, avec son total', async () => {
		const fiche = await nouvelleFiche(20);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		await sql('update public.worksheet_versions set total_points = 25 where id = $1', [v2.id]);

		const v1Vue = await appel(getWorksheet, { id: fiche.id }, { query: `?version=${fiche.v1}` });
		expect(v1Vue.status).toBe(200);
		const w1 = v1Vue.body.worksheet as Record<string, unknown>;
		expect(w1.edited_version).toMatchObject({ id: fiche.v1, number: 1, status: 'ready' });
		expect(Number(w1.total_points)).toBe(20);
		expect((w1.exercises as unknown[]).length).toBe(2);

		const derniere = await appel(getWorksheet, { id: fiche.id });
		const w2 = derniere.body.worksheet as Record<string, unknown>;
		expect(w2.edited_version).toMatchObject({ id: v2.id, number: 2, status: 'preparing' });
		expect(Number(w2.total_points)).toBe(25);
	});
});

describe('réordonner : brouillon, ou version en préparation', () => {
	it('fiche publiée : la v2 en préparation se réordonne (lignes et sections), la v1 prête non', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const lignesV2 = await sql<{ id: string; line_id: string }>(
			'select id, line_id from public.worksheet_exercises where worksheet_version_id = $1',
			[v2.id]
		);
		const hors = lignesV2.find((l) => l.line_id === fiche.ligneHors)!;
		const dans = lignesV2.find((l) => l.line_id === fiche.ligneSection)!;
		const sectionV2 = await un<{ id: string }>(
			'select id from public.worksheet_sections where worksheet_version_id = $1',
			[v2.id]
		);

		const ok = await appel(
			reorderLines,
			{ id: fiche.id },
			{
				query: `?version=${v2.id}`,
				body: {
					exercises: [
						{ id: hors.id, position: 0, section_id: sectionV2.id },
						{ id: dans.id, position: 1, section_id: sectionV2.id }
					]
				},
				method: 'PUT'
			}
		);
		expect(ok.status).toBe(200);
		expect(
			await un('select position, section_id from public.worksheet_exercises where id = $1', [
				hors.id
			])
		).toEqual({ position: 0, section_id: sectionV2.id });

		const sections = await appel(
			reorderSections,
			{ id: fiche.id },
			{
				query: `?version=${v2.id}`,
				body: { sections: [{ id: sectionV2.id, position: 3 }] },
				method: 'PUT'
			}
		);
		expect(sections.status).toBe(200);

		const refus = await appel(
			reorderLines,
			{ id: fiche.id },
			{
				query: `?version=${fiche.v1}`,
				body: { exercises: [{ id: fiche.ligneHors, position: 5, section_id: null }] },
				method: 'PUT'
			}
		);
		expect(refus.status).toBe(400);
		// La base refuse aussi, même appelée en direct
		const direct = await prof.rpc('reorder_worksheet_exercises', {
			p_worksheet_id: fiche.id,
			p_exercises: [{ id: fiche.ligneHors, new_position: 5, new_section_id: null }]
		});
		expect(direct.error?.message).toContain('preparing versions');
		expect(
			await un('select position from public.worksheet_exercises where id = $1', [fiche.ligneHors])
		).toEqual({ position: 0 });
	});
});

describe('PUT de la fiche : le total rendu est celui de la version', () => {
	it('titre changé sans total : la réponse porte le total de la version affichée', async () => {
		const fiche = await nouvelleFiche(20);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		await sql('update public.worksheet_versions set total_points = 25 where id = $1', [v2.id]);
		const r = await appel(
			putWorksheet,
			{ id: fiche.id },
			{ query: `?version=${v2.id}`, body: { title: `${RUN} renommée` }, method: 'PUT' }
		);
		expect(r.status).toBe(200);
		expect(Number((r.body.worksheet as Record<string, unknown>).total_points)).toBe(25);
	});
});

describe('API des versions : refus lisibles', () => {
	it('une seule version en préparation, retour en préparation compris (Q10)', async () => {
		const fiche = await nouvelleFiche();
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;
		const retour = await appel(
			patchVersion,
			{ id: fiche.id, versionId: fiche.v1 },
			{ body: { status: 'preparing' }, method: 'PATCH' }
		);
		expect(retour.status).toBe(409);
		expect(retour.body.message).toContain('déjà en préparation');
		expect(
			await un('select status from public.worksheet_versions where id = $1', [fiche.v1])
		).toEqual({ status: 'ready' });
		// v2 prête : la v1, inutilisée, peut redevenir en préparation
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2.id]);
		const ok = await appel(
			patchVersion,
			{ id: fiche.id, versionId: fiche.v1 },
			{ body: { status: 'preparing' }, method: 'PATCH' }
		);
		expect(ok.status).toBe(200);
	});

	it('« Nouvelle version » quand la dernière est en préparation : 409 qui la nomme', async () => {
		const fiche = await nouvelleFiche();
		const cree = await appel(
			postVersion,
			{ id: fiche.id },
			{ body: { note: 'v2 : après la 2de 3' } }
		);
		expect(cree.status).toBe(201);
		const refus = await appel(postVersion, { id: fiche.id }, { body: {} });
		expect(refus.status).toBe(409);
		expect(refus.body.message).toContain('v2');
	});

	it('liste : chaque version avec ses affectations nommées et ses signalements', async () => {
		const fiche = await nouvelleFiche();
		await sql('update public.classes set name = $1 where id = $2', [`2de ${RUN}`, classeId]);
		const affectation = await affecter(fiche.id, fiche.v1);
		await sql(
			`insert into public.worksheet_error_reports (assignment_id, student_id, worksheet_exercise_id, description)
			 values ($1, $2, $3, 'Il manque une donnée dans l’énoncé')`,
			[affectation, eleveId, fiche.ligneHors]
		);
		await nouvelleVersion(prof, fiche.id);
		const r = await appel(getVersions, { id: fiche.id });
		expect(r.status).toBe(200);
		const versions = r.body.versions as Array<Record<string, unknown>>;
		expect(versions.map((v) => [v.number, v.status, v.reports])).toEqual([
			[1, 'ready', 1],
			[2, 'preparing', 0]
		]);
		expect(versions[0].assignments).toEqual([
			expect.objectContaining({ id: affectation, label: `2de ${RUN}` })
		]);
	});

	it('supprimer ou repasser en préparation une version utilisée : 409 qui nomme la classe', async () => {
		const fiche = await nouvelleFiche();
		await sql('update public.classes set name = $1 where id = $2', [`2de ${RUN}`, classeId]);
		await affecter(fiche.id, fiche.v1);
		const v2 = (await nouvelleVersion(prof, fiche.id)).data!;

		const suppression = await appel(
			deleteVersion,
			{ id: fiche.id, versionId: fiche.v1 },
			{ method: 'DELETE' }
		);
		expect(suppression.status).toBe(409);
		expect(suppression.body.message).toContain(`2de ${RUN}`);

		const retour = await appel(
			patchVersion,
			{ id: fiche.id, versionId: fiche.v1 },
			{ body: { status: 'preparing' }, method: 'PATCH' }
		);
		expect(retour.status).toBe(409);

		// La v2, inutilisée : se marque prête, change de note, se supprime
		const prete = await appel(
			patchVersion,
			{ id: fiche.id, versionId: v2.id },
			{ body: { status: 'ready', note: 'pour la 2de 4' }, method: 'PATCH' }
		);
		expect(prete.status).toBe(200);
		expect(
			await un('select status, note from public.worksheet_versions where id = $1', [v2.id])
		).toEqual({ status: 'ready', note: 'pour la 2de 4' });
		const supprimee = await appel(
			deleteVersion,
			{ id: fiche.id, versionId: v2.id },
			{ method: 'DELETE' }
		);
		expect(supprimee.status).toBe(200);
	});
});
