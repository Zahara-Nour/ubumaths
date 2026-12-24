/**
 * Versions d'une fiche : les affectations — (Supabase local requis)
 * =================================================================
 *
 * ADR 0050, chantier versions-fiches, PR 1c. Migration `20261204055137_versions_fiche_affectations`.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire retire les règles ; la migration rejouée les remet.
 * 2. Une affectation ne désigne qu'une version PRÊTE de sa fiche (VF006), à la création comme au
 *    changement de version, par PostgREST direct aussi.
 * 3. Changement de version : les réglages « correction visible » suivent la référence fixe ; la
 *    version quittée garde les siens (L242) ; les signalements restent sur
 *    la ligne de l'ancienne version (A10) ; l'élève lit la nouvelle version, plus l'ancienne.
 * 4. Référence fixe et version d'une ligne ou d'une section ne changent plus (VF007).
 * 5. Routes : POST et PATCH d'une affectation choisissent la version (prête, de la fiche, sinon
 *    400) ; le total d'une version prête d'une fiche publiée ne se modifie plus (Q12).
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
import { PUT as putWorksheet } from '../../src/routes/api/worksheets/[id]/+server';
import { POST as postAssignment } from '../../src/routes/api/worksheets/[id]/assignments/+server';
import { PATCH as patchAssignment } from '../../src/routes/api/worksheets/assignments/[assignmentId]/+server';

// ============================================================================
// TYPES
// ============================================================================

interface Fiche {
	id: string;
	v1: string;
	section: string;
	ligneA: string;
	ligneB: string;
}

interface Reponse {
	status: number;
	body: Record<string, unknown>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204055137_versions_fiche_affectations.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-versions-affectations-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let eleveId: string;
let prof: SupabaseClient;
let eleve: SupabaseClient;
let admin: SupabaseClient;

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

/** Joue `query` dans une transaction annulée ; rend le code d'erreur Postgres, ou « accepté » */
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
		 values ($1, 'technique', $2, false) returning id`,
		[RUN, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	return { id: e.id, version: v.id };
}

/** Une fiche publiée : une section, deux lignes A et B */
async function nouvelleFiche(): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'published', $2) returning id`,
		[RUN, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const section = await un<{ id: string }>(
		`insert into public.worksheet_sections (worksheet_id, title, position)
		 values ($1, 'Partie A', 0) returning id`,
		[fiche.id]
	);
	const ligne = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, $5, 2) returning id`,
				[fiche.id, section.id, exo.id, exo.version, position]
			)
		).id;
	return {
		id: fiche.id,
		v1: v1.id,
		section: section.id,
		ligneA: await ligne(0),
		ligneB: await ligne(1)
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

/** « Nouvelle version » par le prof connecté ; `prete` la marque prête */
async function nouvelleVersion(ficheId: string, prete: boolean): Promise<string> {
	const { data, error } = await prof
		.rpc('create_worksheet_version', { p_worksheet_id: ficheId })
		.single();
	if (error || !data) throw new Error(`nouvelle version impossible : ${error?.message}`);
	const id = (data as { id: string }).id;
	if (prete) {
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [id]);
	}
	return id;
}

/** La ligne de la version `versionId` qui porte la référence fixe de `ligne` */
async function ligneDansVersion(ligne: string, versionId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`select n.id from public.worksheet_exercises n
			 join public.worksheet_exercises o on o.line_id = n.line_id
			 where o.id = $1 and n.worksheet_version_id = $2`,
			[ligne, versionId]
		)
	).id;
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

async function versionDe(affectation: string): Promise<string> {
	return (
		await un<{ worksheet_version_id: string }>(
			'select worksheet_version_id from public.worksheet_assignments where id = $1',
			[affectation]
		)
	).worksheet_version_id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const s = await TestData.profile().withRole('student').create();
	const a = await TestData.profile().withRole('admin').create();
	profId = p.id;
	eleveId = s.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		s.id
	]);
	exo = await nouvelExercice();

	prof = await connecte(p.email);
	eleve = await connecte(s.email);
	admin = await connecte(a.email);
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
	it('sans la migration, une version en préparation s’affecte ; rejouée, plus', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await nouvelleVersion(fiche.id, false);
		const affectation = await affecter(fiche.id, fiche.v1);
		const versAv2 = `update public.worksheet_assignments set worksheet_version_id = '${v2}' where id = '${affectation}'`;

		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			await pg.query('savepoint avant');
			await pg.query(versAv2);
			await pg.query('rollback to savepoint avant');

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const issue = await pg.query(versAv2).then(
				() => 'accepté',
				(e: unknown) => (e as { code?: string }).code
			);
			expect(issue).toBe('VF006');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. UNE VERSION PRÊTE
// ============================================================================

describe('une affectation ne désigne qu’une version prête de sa fiche (VF006)', () => {
	it('création : version en préparation refusée ; prête, acceptée ; sans version, la dernière prête', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await nouvelleVersion(fiche.id, false);
		const inserer = `insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status)
			 values ($1, $2, $3, 'active')`;
		expect(await essayer(inserer, [fiche.id, v2, profId])).toBe('VF006');
		expect(await essayer(inserer, [fiche.id, fiche.v1, profId])).toBe('accepté');

		const sansVersion = await un<{ worksheet_version_id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, created_by, status)
			 values ($1, $2, 'active') returning worksheet_version_id`,
			[fiche.id, profId]
		);
		expect(sansVersion.worksheet_version_id).toBe(fiche.v1);
	});

	it('changement : vers une version en préparation refusé ; vers une prête accepté', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		const v2 = await nouvelleVersion(fiche.id, false);
		const changer =
			'update public.worksheet_assignments set worksheet_version_id = $1 where id = $2';
		expect(await essayer(changer, [v2, affectation])).toBe('VF006');
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);
		expect(await essayer(changer, [v2, affectation])).toBe('accepté');
	});

	it('PostgREST direct : le prof ne fait pas pointer son affectation vers une version en préparation', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		const v2 = await nouvelleVersion(fiche.id, false);
		const { error } = await prof
			.from('worksheet_assignments')
			.update({ worksheet_version_id: v2 })
			.eq('id', affectation)
			.select('id');
		expect(error?.code).toBe('VF006');
		expect(await versionDe(affectation)).toBe(fiche.v1);
	});
});

// ============================================================================
// 3. CHANGEMENT DE VERSION
// ============================================================================

describe('changement de version d’une affectation', () => {
	it('les réglages suivent la référence fixe ; la version quittée garde les siens (L242)', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		await sql(
			`insert into public.worksheet_assignment_exercise_settings (assignment_id, worksheet_exercise_id, show_correction)
			 values ($1, $2, false), ($1, $3, false)`,
			[affectation, fiche.ligneA, fiche.ligneB]
		);
		const v2 = await nouvelleVersion(fiche.id, false);
		// La v2 retire l'exercice B
		await sql('delete from public.worksheet_exercises where id = $1', [
			await ligneDansVersion(fiche.ligneB, v2)
		]);
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);

		const { error } = await prof
			.from('worksheet_assignments')
			.update({ worksheet_version_id: v2 })
			.eq('id', affectation)
			.select('id');
		expect(error).toBeNull();

		const reglages = await sql<{ worksheet_exercise_id: string; show_correction: boolean }>(
			`select worksheet_exercise_id, show_correction
			 from public.worksheet_assignment_exercise_settings where assignment_id = $1`,
			[affectation]
		);
		// A suit en v2 ; B, retiré de la v2, n'y a pas de réglage (Q14) ; la v1 est intacte
		const attendus = [fiche.ligneA, fiche.ligneB, await ligneDansVersion(fiche.ligneA, v2)];
		expect(reglages.map((r) => r.worksheet_exercise_id).sort()).toEqual(attendus.sort());
		expect(reglages.map((r) => r.show_correction)).toEqual([false, false, false]);

		// Retour à la v1 : B, absent entre-temps, reste masqué ; aucun réglage en double
		const { error: retour } = await prof
			.from('worksheet_assignments')
			.update({ worksheet_version_id: fiche.v1 })
			.eq('id', affectation)
			.select('id');
		expect(retour).toBeNull();
		const apres = await sql<{ worksheet_exercise_id: string; show_correction: boolean }>(
			`select worksheet_exercise_id, show_correction
			 from public.worksheet_assignment_exercise_settings where assignment_id = $1`,
			[affectation]
		);
		expect(apres.map((r) => r.worksheet_exercise_id).sort()).toEqual(attendus);
		expect(apres.map((r) => r.show_correction)).toEqual([false, false, false]);
	});

	it('l’admin passe l’affectation d’un prof à la v2 : les réglages suivent aussi', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		await sql(
			`insert into public.worksheet_assignment_exercise_settings (assignment_id, worksheet_exercise_id, show_correction)
			 values ($1, $2, true)`,
			[affectation, fiche.ligneA]
		);
		const v2 = await nouvelleVersion(fiche.id, true);
		const { data, error } = await admin
			.from('worksheet_assignments')
			.update({ worksheet_version_id: v2 })
			.eq('id', affectation)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		await un(
			`select 1 from public.worksheet_assignment_exercise_settings
			 where assignment_id = $1 and worksheet_exercise_id = $2`,
			[affectation, await ligneDansVersion(fiche.ligneA, v2)]
		);
	});

	it('un signalement reste sur la ligne de l’ancienne version ; l’élève lit la nouvelle (A10)', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		await sql(
			`insert into public.worksheet_error_reports (assignment_id, student_id, worksheet_exercise_id, description)
			 values ($1, $2, $3, 'Il manque une donnée dans l’énoncé')`,
			[affectation, eleveId, fiche.ligneB]
		);
		const v2 = await nouvelleVersion(fiche.id, true);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			v2,
			affectation
		]);

		const signalement = await un<{ worksheet_exercise_id: string }>(
			'select worksheet_exercise_id from public.worksheet_error_reports where assignment_id = $1',
			[affectation]
		);
		expect(signalement.worksheet_exercise_id).toBe(fiche.ligneB);

		const { data, error } = await eleve
			.from('worksheet_exercises')
			.select('worksheet_version_id')
			.eq('worksheet_id', fiche.id);
		expect(error).toBeNull();
		expect(new Set((data ?? []).map((l) => l.worksheet_version_id))).toEqual(new Set([v2]));
	});
});

// ============================================================================
// 4. RÉFÉRENCE FIXE
// ============================================================================

describe('référence fixe et version d’une ligne ou d’une section (VF007)', () => {
	it('line_id et version ne changent pas ; la position, si', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await nouvelleVersion(fiche.id, false);
		expect(
			await essayer(
				'update public.worksheet_exercises set line_id = gen_random_uuid() where id = $1',
				[fiche.ligneA]
			)
		).toBe('VF007');
		expect(
			await essayer(
				'update public.worksheet_exercises set worksheet_version_id = $1 where id = $2',
				[v2, fiche.ligneA]
			)
		).toBe('VF007');
		expect(
			await essayer(
				'update public.worksheet_sections set line_id = gen_random_uuid() where id = $1',
				[fiche.section]
			)
		).toBe('VF007');
		expect(
			await essayer('update public.worksheet_exercises set position = 5 where id = $1', [
				fiche.ligneA
			])
		).toBe('accepté');
	});

	it('PostgREST direct : le prof ne réécrit pas la référence fixe de sa ligne', async () => {
		const fiche = await nouvelleFiche();
		await nouvelleVersion(fiche.id, false);
		const { error } = await prof
			.from('worksheet_exercises')
			.update({ line_id: crypto.randomUUID() })
			.eq('id', fiche.ligneA)
			.select('id');
		expect(error?.code).toBe('VF007');
	});
});

// ============================================================================
// 5. ROUTES
// ============================================================================

describe('routes : choisir la version d’une affectation', () => {
	it('POST : la version demandée si elle est prête ; en préparation ou d’une autre fiche, 400', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const v2 = await nouvelleVersion(fiche.id, true);
		const v3 = await nouvelleVersion(fiche.id, false);
		const corps = (version?: string): Record<string, unknown> => ({
			class_ids: [classeId],
			...(version ? { worksheet_version_id: version } : {})
		});

		const parDefaut = await appel(postAssignment, { id: fiche.id }, { body: corps() });
		expect(parDefaut.status).toBe(200);
		expect(await versionDe((parDefaut.body.assignment as { id: string }).id)).toBe(v2);

		const v1 = await appel(postAssignment, { id: fiche.id }, { body: corps(fiche.v1) });
		expect(v1.status).toBe(200);
		expect(await versionDe((v1.body.assignment as { id: string }).id)).toBe(fiche.v1);

		expect((await appel(postAssignment, { id: fiche.id }, { body: corps(v3) })).status).toBe(400);
		expect((await appel(postAssignment, { id: fiche.id }, { body: corps(autre.v1) })).status).toBe(
			400
		);
	});

	it('PATCH : passer à la v2 ; vers une version en préparation ou d’une autre fiche, 400', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const affectation = await affecter(fiche.id, fiche.v1);
		const v2 = await nouvelleVersion(fiche.id, true);
		const v3 = await nouvelleVersion(fiche.id, false);
		const patch = (version: string): Promise<Reponse> =>
			appel(
				patchAssignment,
				{ assignmentId: affectation },
				{ body: { worksheet_version_id: version }, method: 'PATCH' }
			);

		expect((await patch(v3)).status).toBe(400);
		expect((await patch(autre.v1)).status).toBe(400);
		expect(await versionDe(affectation)).toBe(fiche.v1);

		const ok = await patch(v2);
		expect(ok.status).toBe(200);
		expect(await versionDe(affectation)).toBe(v2);
	});
});

describe('Q12 : total fixé à la main', () => {
	it('version prête d’une fiche publiée : refusé (400), rien d’écrit ; version en préparation : écrit', async () => {
		const fiche = await nouvelleFiche();
		await affecter(fiche.id, fiche.v1);
		const refus = await appel(
			putWorksheet,
			{ id: fiche.id },
			{ query: `?version=${fiche.v1}`, body: { total_points: 30 }, method: 'PUT' }
		);
		expect(refus.status).toBe(400);
		const v1 = await un<{ total_points: string | null }>(
			'select total_points from public.worksheet_versions where id = $1',
			[fiche.v1]
		);
		expect(v1.total_points).toBeNull();

		const v2 = await nouvelleVersion(fiche.id, false);
		const ok = await appel(
			putWorksheet,
			{ id: fiche.id },
			{ query: `?version=${v2}`, body: { total_points: 30 }, method: 'PUT' }
		);
		expect(ok.status).toBe(200);
		expect(Number((ok.body.worksheet as Record<string, unknown>).total_points)).toBe(30);
	});
});
