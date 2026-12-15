/**
 * Versions et déclinaisons d'une fiche : correctifs d'avant la 2b — (Supabase local requis)
 * ========================================================================================
 *
 * ADR 0050, chantier versions-fiches. Migration `20261204101645_versions_fiche_correctifs`.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire remet la policy et les deux gardes d'avant ; la
 *    migration rejouée les corrige.
 * 2. F1 : un élève ne crée un signalement, même par PostgREST direct, que sur une ligne de la
 *    version et de la déclinaison de l'affectation citée (lisible par une autre de ses affectations
 *    ne suffit pas) ; sur sa ligne, il le peut toujours ; ses signalements existants restent
 *    lisibles.
 * 3. Course 1c : « Passer à la v2 » et « repasser la v2 en préparation » écrits en même temps ne
 *    laissent jamais une affectation sur une version en préparation, dans un ordre comme dans
 *    l'autre (VF004 ou VF006 refuse la seconde).
 *
 * Décor par `pg` (superutilisateur) ; appels de l'élève par un client CONNECTÉ.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { connectPostgresClient, getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Une fiche publiée, une affectation à la classe de l'élève (principale) :
 * ligne A (toutes les déclinaisons), ligne B (exclue de la principale, « 3+ »).
 */
interface Fiche {
	id: string;
	v1: string;
	principale: string;
	autonomes: string;
	ligneA: string;
	ligneB: string;
	affectation: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204101645_versions_fiche_correctifs.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-versions-correctifs-${Date.now().toString(36)}`;

const CHANGER_VERSION =
	'update public.worksheet_assignments set worksheet_version_id = $1 where id = $2';
const EN_PREPARATION = `update public.worksheet_versions set status = 'preparing' where id = $1`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let eleveId: string;
let prof: SupabaseClient;
let eleve: SupabaseClient;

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

async function nouvelleFiche(): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[RUN, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const principale = await un<{ id: string }>(
		'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
		[fiche.id]
	);
	const autonomes = await un<{ id: string }>(
		`insert into public.worksheet_tracks (worksheet_id, name, position)
		 values ($1, 'Autonomes', 1) returning id`,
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
	const ligneA = await ligne(0);
	const ligneB = await ligne(1);
	await sql(
		`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
		 values ($1, $2)`,
		[ligneB, principale.id]
	);
	// Exclusions écrites au brouillon, puis la fiche est publiée : une version prête d'une fiche
	// publiée ne change plus de composition (VF011, 2b-1)
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
	const affectation = await un<{ id: string }>(
		`insert into public.worksheet_assignments (worksheet_id, created_by, status)
		 values ($1, $2, 'active') returning id`,
		[fiche.id, profId]
	);
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation.id, classeId]
	);
	return {
		id: fiche.id,
		v1: v1.id,
		principale: principale.id,
		autonomes: autonomes.id,
		ligneA,
		ligneB,
		affectation: affectation.id
	};
}

/** « Nouvelle version » par le prof connecté, marquée prête */
async function v2Prete(ficheId: string): Promise<string> {
	const { data, error } = await prof
		.rpc('create_worksheet_version', { p_worksheet_id: ficheId })
		.single();
	if (error || !data) throw new Error(`nouvelle version impossible : ${error?.message}`);
	const id = (data as { id: string }).id;
	await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [id]);
	return id;
}

/** Signalement posé par l'élève connecté, par PostgREST direct ; rend le code d'erreur ou « accepté » */
async function signaler(affectation: string, ligne: string): Promise<string> {
	const { error } = await eleve.from('worksheet_error_reports').insert({
		assignment_id: affectation,
		worksheet_exercise_id: ligne,
		student_id: eleveId,
		description: `${RUN} une coquille dans l'énoncé`
	});
	return error ? (error.code ?? error.message) : 'accepté';
}

/** Vrai dès que la session `pid` attend un verrou consultatif (2 s au plus) */
async function attendVerrou(pid: number): Promise<boolean> {
	for (let i = 0; i < 40; i++) {
		const rows = await sql(
			`select 1 from pg_stat_activity
			 where pid = $1 and wait_event_type = 'Lock' and wait_event = 'advisory'`,
			[pid]
		);
		if (rows.length > 0) return true;
		await new Promise((r) => setTimeout(r, 50));
	}
	return false;
}

/** Deux écritures dans deux transactions : la première tient son verrou, la seconde attend */
async function course(
	premiere: [string, unknown[]],
	seconde: [string, unknown[]]
): Promise<string> {
	const t1 = await connectPostgresClient();
	const t2 = await connectPostgresClient();
	try {
		await t1.query('begin');
		await t1.query(...premiere);
		const pid2 = (await t2.query<{ pid: number }>('select pg_backend_pid() as pid')).rows[0].pid;
		await t2.query('begin');
		let finie = false;
		const issue = t2.query(...seconde).then(
			(): string => {
				finie = true;
				return 'accepté';
			},
			(e: unknown): string => {
				finie = true;
				return (e as { code?: string }).code ?? String(e);
			}
		);
		// La seconde doit ATTENDRE le verrou de la première (sinon le test passerait même sans
		// verrou, la première validée avant que la seconde ne lise) : 2 s au plus
		expect(await attendVerrou(pid2)).toBe(true);
		expect(finie).toBe(false);
		await t1.query('commit');
		const resultat = await issue;
		await t2.query(resultat === 'accepté' ? 'commit' : 'rollback');
		return resultat;
	} finally {
		await t1.end();
		await t2.end();
	}
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const s = await TestData.profile().withRole('student').create();
	profId = p.id;
	eleveId = s.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		s.id
	]);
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
	exo = { id: e.id, version: v.id };

	prof = await connecte(p.email);
	eleve = await connecte(s.email);
});

afterAll(async () => {
	await sql('delete from public.worksheet_error_reports where student_id = $1', [eleveId]);
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('le rollback remet la policy et les gardes d’avant ; rejouée, la migration les corrige', async () => {
		const policy = `select with_check from pg_policies
			where tablename = 'worksheet_error_reports' and policyname = 'Students can create error reports'`;
		const verrous = `select count(*)::int as n from pg_proc
			where proname in ('worksheet_version_guard_update', 'worksheet_assignment_guard_version')
				and prosrc like '%pg_advisory_xact_lock%'`;

		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			expect((await un<{ with_check: string }>(policy)).with_check).not.toContain(
				'student_can_report_worksheet_line'
			);
			expect((await un<{ n: number }>(verrous)).n).toBe(0);

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect((await un<{ with_check: string }>(policy)).with_check).toContain(
				'student_can_report_worksheet_line'
			);
			expect((await un<{ n: number }>(verrous)).n).toBe(2);
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. F1 : SIGNALER UNE LIGNE QU'ON PEUT LIRE
// ============================================================================

describe('F1 : un élève ne signale qu’une ligne qu’il peut lire', () => {
	it('sa ligne : accepté ; ligne réservée à une autre déclinaison : refusé', async () => {
		const fiche = await nouvelleFiche();
		expect(await signaler(fiche.affectation, fiche.ligneA)).toBe('accepté');
		expect(await signaler(fiche.affectation, fiche.ligneB)).toBe('42501');
	});

	it('ligne lisible par une AUTRE de ses affectations : refusée dans celle-ci, acceptée dans l’autre', async () => {
		const fiche = await nouvelleFiche();
		// Seconde affectation, même version, sur les « Autonomes » : la ligne B (« 3+ ») y est
		const autre = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_track_id, created_by, status)
			 values ($1, $2, $3, 'active') returning id`,
			[fiche.id, fiche.autonomes, profId]
		);
		await sql(
			'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
			[autre.id, classeId]
		);
		expect(await signaler(fiche.affectation, fiche.ligneB)).toBe('42501');
		expect(await signaler(autre.id, fiche.ligneB)).toBe('accepté');
	});

	it('ligne d’une autre version de la fiche que celle de son affectation : refusé', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await v2Prete(fiche.id);
		const ligneV2 = await un<{ id: string }>(
			`select n.id from public.worksheet_exercises n
			 join public.worksheet_exercises o on o.line_id = n.line_id
			 where o.id = $1 and n.worksheet_version_id = $2`,
			[fiche.ligneA, v2]
		);
		expect(await signaler(fiche.affectation, ligneV2.id)).toBe('42501');
	});

	it('un signalement existant sur une ligne devenue hors de sa portée reste lisible', async () => {
		const fiche = await nouvelleFiche();
		expect(await signaler(fiche.affectation, fiche.ligneA)).toBe('accepté');
		// L'affectation passe en v2 : la ligne A de la v1 n'est plus lisible par l'élève
		const v2 = await v2Prete(fiche.id);
		await sql(CHANGER_VERSION, [v2, fiche.affectation]);

		const { data, error } = await eleve
			.from('worksheet_error_reports')
			.select('worksheet_exercise_id')
			.eq('assignment_id', fiche.affectation);
		expect(error).toBeNull();
		expect((data ?? []).map((r) => r.worksheet_exercise_id)).toEqual([fiche.ligneA]);
	});
});

// ============================================================================
// 3. COURSE 1C : « PASSER À LA V2 » CONTRE « REPASSER EN PRÉPARATION »
// ============================================================================

describe('course : jamais une affectation sur une version en préparation', () => {
	it('« Passer à la v2 » d’abord : repasser la v2 en préparation est refusé (VF004)', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await v2Prete(fiche.id);
		expect(await course([CHANGER_VERSION, [v2, fiche.affectation]], [EN_PREPARATION, [v2]])).toBe(
			'VF004'
		);
		const a = await un<{ worksheet_version_id: string }>(
			'select worksheet_version_id from public.worksheet_assignments where id = $1',
			[fiche.affectation]
		);
		expect(a.worksheet_version_id).toBe(v2);
	});

	it('« repasser en préparation » d’abord : passer à la v2 est refusé (VF006)', async () => {
		const fiche = await nouvelleFiche();
		const v2 = await v2Prete(fiche.id);
		expect(await course([EN_PREPARATION, [v2]], [CHANGER_VERSION, [v2, fiche.affectation]])).toBe(
			'VF006'
		);
		const a = await un<{ worksheet_version_id: string }>(
			'select worksheet_version_id from public.worksheet_assignments where id = $1',
			[fiche.affectation]
		);
		expect(a.worksheet_version_id).toBe(fiche.v1);
	});

	it('aucune affectation ne désigne une version en préparation', async () => {
		const rows = await sql(
			`select wa.id from public.worksheet_assignments wa
			 join public.worksheet_versions v on v.id = wa.worksheet_version_id
			 where v.status <> 'ready' and wa.created_by = $1`,
			[profId]
		);
		expect(rows).toHaveLength(0);
	});
});
