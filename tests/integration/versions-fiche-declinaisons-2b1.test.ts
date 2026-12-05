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
 * 4. Numéros d'une déclinaison (point 10, Q27) : la principale numérotée partout (trous), un
 *    exercice en plus d'après le dernier principal qui le précède, « + » comptés dans CETTE
 *    déclinaison ; ordre de la fiche identique à `orderExercisesForDisplay`.
 * 5. L'élève reçoit les numéros de SA copie, et rien d'une affectation qui n'est pas la sienne.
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
import { orderExercisesForDisplay } from '../../src/lib/worksheets/exercise-numbering';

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
	const el = await TestData.profile().withRole('student').create();
	profId = p.id;
	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		el.id
	]);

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
	eleve = await connecte(el.email);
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

// ============================================================================
// 4. NUMÉROS D'UNE DÉCLINAISON
// ============================================================================

/**
 * Fiche de numérotation (brouillon, v1) :
 * - section 1 : L1 (toutes), L2 (pas chez Soutien) ;
 * - section 2 : L3 (en plus, Autonomes seuls), L4 (en plus, Soutien seuls), L5 (toutes) ;
 * - hors section : L6 (en plus, Autonomes et Soutien), L7 (toutes).
 * Sections et lignes écrites dans le désordre : l'ordre vient des positions.
 */
/** Une ligne rendue par les fonctions de numéros */
interface LigneNumerotee {
	worksheet_exercise_id: string;
	label: string;
}

interface FicheNumeros {
	id: string;
	v1: string;
	principale: string;
	autonomes: string;
	soutien: string;
	l: Record<'L1' | 'L2' | 'L3' | 'L4' | 'L5' | 'L6' | 'L7', string>;
}

async function ficheNumeros(): Promise<FicheNumeros> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[`${RUN}-numeros`, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const principale = await un<{ id: string }>(
		'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
		[fiche.id]
	);
	const declinaison = async (name: string, position: number) =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_tracks (worksheet_id, name, position)
				 values ($1, $2, $3) returning id`,
				[fiche.id, name, position]
			)
		).id;
	const autonomes = await declinaison('Autonomes', 1);
	const soutien = await declinaison('Soutien', 2);
	const section = async (position: number) =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_sections (worksheet_id, title, position)
				 values ($1, $2, $3) returning id`,
				[fiche.id, `Partie ${position}`, position]
			)
		).id;
	const s2 = await section(5);
	const s1 = await section(2);
	const ligne = async (sectionId: string | null, position: number) =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, $5, 1) returning id`,
				[fiche.id, sectionId, exo.id, exo.version, position]
			)
		).id;
	const L7 = await ligne(null, 9);
	const L6 = await ligne(null, 4);
	const L5 = await ligne(s2, 7);
	const L4 = await ligne(s2, 3);
	const L3 = await ligne(s2, 1);
	const L2 = await ligne(s1, 8);
	const L1 = await ligne(s1, 0);
	const exclure = (ligneId: string, ...tracks: string[]) =>
		Promise.all(
			tracks.map((t) =>
				sql(
					`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
					 values ($1, $2)`,
					[ligneId, t]
				)
			)
		);
	await exclure(L2, soutien);
	await exclure(L3, principale.id, soutien);
	await exclure(L4, principale.id, autonomes);
	await exclure(L6, principale.id);
	return {
		id: fiche.id,
		v1: v1.id,
		principale: principale.id,
		autonomes,
		soutien,
		l: { L1, L2, L3, L4, L5, L6, L7 }
	};
}

/** Les numéros rendus, par nom de ligne, dans l'ordre rendu */
async function numerosDe(
	client: SupabaseClient,
	fiche: FicheNumeros,
	track: string
): Promise<[string, string][]> {
	const { data, error } = await client.rpc('worksheet_track_line_labels', {
		p_version_id: fiche.v1,
		p_track_id: track
	});
	expect(error).toBeNull();
	const nom = (id: string) => Object.entries(fiche.l).find(([, v]) => v === id)?.[0] ?? id;
	return ((data ?? []) as LigneNumerotee[]).map((r) => [nom(r.worksheet_exercise_id), r.label]);
}

describe('numéros d’une déclinaison (point 10, Q27)', () => {
	it('principale : 1 à 4 sans trou ni « + »', async () => {
		const fiche = await ficheNumeros();
		expect(await numerosDe(prof, fiche, fiche.principale)).toEqual([
			['L1', '1'],
			['L2', '2'],
			['L5', '3'],
			['L7', '4']
		]);
	});

	it('Autonomes : les « + » d’après le dernier principal qui précède', async () => {
		const fiche = await ficheNumeros();
		expect(await numerosDe(prof, fiche, fiche.autonomes)).toEqual([
			['L1', '1'],
			['L2', '2'],
			['L3', '2+'],
			['L5', '3'],
			['L6', '3+'],
			['L7', '4']
		]);
	});

	it('Soutien : trou au 2, son exercice en plus est « 2+ » (compté dans Soutien seul)', async () => {
		const fiche = await ficheNumeros();
		expect(await numerosDe(prof, fiche, fiche.soutien)).toEqual([
			['L1', '1'],
			['L4', '2+'],
			['L5', '3'],
			['L6', '3+'],
			['L7', '4']
		]);
	});

	it('deux exercices en plus à la suite : « 3+ », « 3++ » ; avant le premier principal : « + »', async () => {
		const fiche = await ficheNumeros();
		const premiere = await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Avant', 0) returning id`,
			[fiche.id]
		);
		const enPlus = async (sectionId: string | null, position: number) => {
			const id = (
				await un<{ id: string }>(
					`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
					 values ($1, $2, $3, $4, $5, 1) returning id`,
					[fiche.id, sectionId, exo.id, exo.version, position]
				)
			).id;
			await sql(
				`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
				 values ($1, $2)`,
				[id, fiche.principale]
			);
			return id;
		};
		const avant = await enPlus(premiere.id, 0);
		const suite = await enPlus(null, 5);
		const { data } = await prof.rpc('worksheet_track_line_labels', {
			p_version_id: fiche.v1,
			p_track_id: fiche.autonomes
		});
		const label = (id: string) =>
			((data ?? []) as LigneNumerotee[]).find((r) => r.worksheet_exercise_id === id)?.label;
		expect(label(avant)).toBe('+');
		expect(label(fiche.l.L6)).toBe('3+');
		expect(label(suite)).toBe('3++');
	});

	it('la principale suit l’ordre de `orderExercisesForDisplay`', async () => {
		const fiche = await ficheNumeros();
		const lignes = await sql<{ id: string; section_id: string | null; position: number }>(
			'select id, section_id, position from public.worksheet_exercises where worksheet_version_id = $1',
			[fiche.v1]
		);
		const sections = await sql<{ id: string; position: number }>(
			'select id, position from public.worksheet_sections where worksheet_version_id = $1',
			[fiche.v1]
		);
		const enPlus = new Set([fiche.l.L3, fiche.l.L4, fiche.l.L6]);
		const attendu = orderExercisesForDisplay(
			lignes.filter((l) => !enPlus.has(l.id)),
			sections
		).map(({ exercise, number }) => [exercise.id, String(number)]);
		const { data } = await prof.rpc('worksheet_track_line_labels', {
			p_version_id: fiche.v1,
			p_track_id: fiche.principale
		});
		expect(
			((data ?? []) as LigneNumerotee[]).map((r) => [r.worksheet_exercise_id, r.label])
		).toEqual(attendu);
	});

	it('déclinaison d’une autre fiche : aucun numéro', async () => {
		const fiche = await ficheNumeros();
		const autre = await ficheNumeros();
		expect(await numerosDe(prof, fiche, autre.soutien)).toEqual([]);
	});
});

// ============================================================================
// 5. L'ÉLÈVE : LES NUMÉROS DE SA COPIE
// ============================================================================

describe('élève : les numéros de SA copie (Q22)', () => {
	it('affectation de sa classe sur Soutien : les numéros de Soutien ; directement, rien', async () => {
		const fiche = await ficheNumeros();
		const affectation = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, created_by, status, worksheet_track_id)
			 values ($1, $2, 'active', $3) returning id`,
			[fiche.id, profId, fiche.soutien]
		);
		await sql(
			'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
			[affectation.id, classeId]
		);
		const { data, error } = await eleve.rpc('student_worksheet_line_labels', {
			p_assignment_id: affectation.id
		});
		expect(error).toBeNull();
		const lignes = (data ?? []) as LigneNumerotee[];
		expect(lignes.map((r) => r.label)).toEqual(['1', '2+', '3', '3+', '4']);
		expect(new Set(lignes.map((r) => r.worksheet_exercise_id))).not.toContain(fiche.l.L3);
		// La fonction de base, appelée par l'élève : la RLS lui cache les déclinaisons, rien
		expect(await numerosDe(eleve, fiche, fiche.soutien)).toEqual([]);
	});

	it('affectation qui n’est pas la sienne : rien', async () => {
		const fiche = await ficheNumeros();
		const affectation = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, created_by, status)
			 values ($1, $2, 'active') returning id`,
			[fiche.id, profId]
		);
		const { data, error } = await eleve.rpc('student_worksheet_line_labels', {
			p_assignment_id: affectation.id
		});
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it.each([
		['terminée', `'completed'`, 'null'],
		['pas encore ouverte', `'active'`, `now() + interval '1 day'`]
	])('affectation de sa classe %s : rien', async (_cas, statut, ouverture) => {
		const fiche = await ficheNumeros();
		const affectation = await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, created_by, status, available_from)
			 values ($1, $2, ${statut}, ${ouverture}) returning id`,
			[fiche.id, profId]
		);
		await sql(
			'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
			[affectation.id, classeId]
		);
		const { data, error } = await eleve.rpc('student_worksheet_line_labels', {
			p_assignment_id: affectation.id
		});
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});
});
