/**
 * Déclinaisons d'une fiche : exclusions figées d'une version prête — (Supabase local requis)
 * ==========================================================================================
 *
 * ADR 0050, chantier versions-fiches, PR 2b-1. Migration `20261204110232_declinaisons_fiche_2b1`.
 *
 * Ce que le test prouve (Q19, Q22) :
 * 1. Reprise : le rollback écrit en commentaire rend l'écriture d'avant ; la migration rejouée
 *    depuis son fichier la ferme.
 * 2. L'auteur, par PostgREST, n'ajoute ni ne retire une exclusion d'une version prête d'une fiche
 *    publiée (VF011) ; il le fait dans une version en préparation, ou au brouillon.
 * 3. Les cascades passent : déclinaison non utilisée supprimée, ligne supprimée, fiche supprimée ;
 *    « Nouvelle version » recopie les exclusions.
 *
 * Décor par `pg` (superutilisateur) ; écritures de l'auteur par un client CONNECTÉ.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Une fiche publiée, v1 prête : lignes A et B, B exclue de la principale (« en plus » des
 * Autonomes) ; une affectation à la principale.
 */
interface Fiche {
	id: string;
	v1: string;
	principale: string;
	autonomes: string;
	ligneA: string;
	ligneB: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204110232_declinaisons_fiche_2b1.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-declinaisons-2b1-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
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
	// Exclusion écrite au brouillon, puis publication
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
	const ligne = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, 2) returning id`,
				[fiche.id, exo.id, exo.version, position]
			)
		).id;
	const ligneA = await ligne(0);
	const ligneB = await ligne(1);
	await sql(
		`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
		 values ($1, $2)`,
		[ligneB, principale.id]
	);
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
		ligneB
	};
}

/** L'auteur exclut une ligne par PostgREST ; rend le code d'erreur, ou « accepté » */
async function exclureParLAuteur(fiche: string, ligne: string, track: string): Promise<string> {
	const { error } = await prof
		.from('worksheet_exercise_track_exclusions')
		.insert({ worksheet_exercise_id: ligne, track_id: track, worksheet_id: fiche })
		.select('track_id');
	return error ? (error.code ?? error.message) : 'accepté';
}

/** L'auteur retire une exclusion par PostgREST ; rend le code d'erreur, ou le nombre de lignes */
async function retirerParLAuteur(ligne: string, track: string): Promise<string> {
	const { data, error } = await prof
		.from('worksheet_exercise_track_exclusions')
		.delete()
		.eq('worksheet_exercise_id', ligne)
		.eq('track_id', track)
		.select('track_id');
	return error ? (error.code ?? error.message) : `${(data ?? []).length} retirée(s)`;
}

async function exclusionsDe(ligne: string): Promise<string[]> {
	return (
		await sql<{ track_id: string }>(
			'select track_id from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
			[ligne]
		)
	).map((r) => r.track_id);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	profId = p.id;
	classeId = ((await TestData.class().create()) as { id: string }).id;

	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-exo`, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	exo = { id: e.id, version: v.id };

	prof = await connecte(p.email);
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
	it('sans la migration, une exclusion d’une version prête s’écrit ; rejouée, elle est refusée (VF011)', async () => {
		const fiche = await nouvelleFiche();
		const exclure = `insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
			values ($1, $2)`;
		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			await pg.query('savepoint avant');
			await pg.query(exclure, [fiche.ligneA, fiche.autonomes]);
			await pg.query('rollback to savepoint avant');

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			const issue = await pg.query(exclure, [fiche.ligneA, fiche.autonomes]).then(
				() => 'accepté',
				(e: unknown) => (e as { code?: string }).code
			);
			expect(issue).toBe('VF011');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. L'AUTEUR, PAR POSTGREST
// ============================================================================

describe('l’auteur : exclusions d’une version prête figées hors brouillon (Q19)', () => {
	it('version prête d’une fiche publiée : ni ajout ni retrait (VF011), rien ne change', async () => {
		const fiche = await nouvelleFiche();
		expect(await exclureParLAuteur(fiche.id, fiche.ligneA, fiche.autonomes)).toBe('VF011');
		expect(await retirerParLAuteur(fiche.ligneB, fiche.principale)).toBe('VF011');
		expect(await exclusionsDe(fiche.ligneA)).toEqual([]);
		expect(await exclusionsDe(fiche.ligneB)).toEqual([fiche.principale]);
	});

	it('version en préparation de la même fiche : ajout et retrait acceptés', async () => {
		const fiche = await nouvelleFiche();
		const { data, error } = await prof
			.rpc('create_worksheet_version', { p_worksheet_id: fiche.id })
			.single();
		expect(error).toBeNull();
		const v2 = (data as { id: string }).id;
		const lignes = await sql<{ id: string; line_id: string }>(
			'select id, line_id from public.worksheet_exercises where worksheet_version_id = $1',
			[v2]
		);
		const copie = (ligne: string) => lignes.find((l) => l.line_id === ligne)!.id;
		// « Nouvelle version » a recopié l'exclusion de B (B7)
		expect(await exclusionsDe(copie(fiche.ligneB))).toEqual([fiche.principale]);

		expect(await exclureParLAuteur(fiche.id, copie(fiche.ligneA), fiche.autonomes)).toBe('accepté');
		expect(await retirerParLAuteur(copie(fiche.ligneB), fiche.principale)).toBe('1 retirée(s)');
		// La v1 distribuée n'a pas bougé
		expect(await exclusionsDe(fiche.ligneA)).toEqual([]);
		expect(await exclusionsDe(fiche.ligneB)).toEqual([fiche.principale]);
	});

	it('fiche au brouillon : la version prête se modifie, comme son contenu', async () => {
		const fiche = await nouvelleFiche();
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		expect(await exclureParLAuteur(fiche.id, fiche.ligneA, fiche.autonomes)).toBe('accepté');
		expect(await retirerParLAuteur(fiche.ligneB, fiche.principale)).toBe('1 retirée(s)');
	});
});

// ============================================================================
// 3. CASCADES
// ============================================================================

describe('cascades : elles passent sur une version prête', () => {
	it('une déclinaison qu’aucune affectation n’utilise se supprime ; ses exclusions partent avec elle', async () => {
		const fiche = await nouvelleFiche();
		// A exclue des Autonomes (écrite au brouillon)
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		await sql(
			`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
			 values ($1, $2)`,
			[fiche.ligneA, fiche.autonomes]
		);
		// B n'est que dans les Autonomes : remise dans la principale pour que la suppression passe
		// (VF010), toujours au brouillon
		await sql(
			'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
			[fiche.ligneB]
		);
		await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);

		const { data, error } = await prof
			.from('worksheet_tracks')
			.delete()
			.eq('id', fiche.autonomes)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await exclusionsDe(fiche.ligneA)).toEqual([]);
	});

	it('une ligne supprimée, une fiche supprimée emportent leurs exclusions', async () => {
		const fiche = await nouvelleFiche();
		await sql('delete from public.worksheet_exercises where id = $1', [fiche.ligneB]);
		expect(await exclusionsDe(fiche.ligneB)).toEqual([]);

		const autre = await nouvelleFiche();
		await sql('delete from public.worksheets where id = $1', [autre.id]);
		expect(await exclusionsDe(autre.ligneB)).toEqual([]);
	});
});
