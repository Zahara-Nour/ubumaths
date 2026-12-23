/**
 * Versions d'une fiche : l'ancien membre garde sa version — (Supabase local requis)
 * ===============================================================================
 *
 * ADR 0050, chantier versions-fiches, PR 2c-1 (point 3 et Q30, validés par David le 2026-12-04).
 * Migration `20261204230956_versions_fiche_ancien_membre`.
 *
 * Léa est partie de la classe quand l'affectation était en v1, sur la Principale. Le prof passe
 * ensuite l'affectation en v2, puis sur la déclinaison « Soutien ». Léa relit la v1 et la
 * Principale : celles du jour de son départ. Tom, toujours dans la classe, lit la v2 et Soutien.
 *
 * Ce que le test prouve :
 * 1. Reprise : sans la migration, Léa lit la v2 ; rejouée, la v1.
 * 2. Historique d'une affectation : une ligne à la création, une à chaque changement de version
 *    ou de déclinaison, aucune autre ; ni le prof ni l'élève ne le lisent ni ne l'écrivent.
 * 3. Lectures de Léa : lignes, sections, version, numéros, vue de l'affectation : la v1 et la
 *    Principale ; rien de la v2 ni de la ligne réservée à Soutien.
 * 4. Départ après le changement : la nouvelle version. Départ de date inconnue : la première.
 * 5. Tom (membre actif) lit la version et la déclinaison actuelles ; un inconnu ne lit rien.
 * 6. Route élève : la copie de Léa est celle de la v1.
 *
 * Décor par `pg` (superutilisateur) ; lectures de l'élève par des clients CONNECTÉS.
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
import { fetchCopyNumbering } from '../../src/lib/server/worksheets/display-number';
import { getCorrectionVisibilityMap } from '../../src/lib/server/worksheets/correction-visibility';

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

interface Vue {
	assignment_id: string;
	worksheet_version_id: string;
	worksheet_track_id: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204230956_versions_fiche_ancien_membre.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-versions-ancien-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let comptes: { lea: Compte; tom: Compte; inconnu: Compte };
let prof: SupabaseClient;
let lea: SupabaseClient;
let tom: SupabaseClient;
let inconnu: SupabaseClient;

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

/**
 * Le décor d'un cas : une fiche publiée (v1 : lignes A et B ; v2 : copie, plus une ligne C),
 * une déclinaison « Soutien » qui exclut B, une affectation à la classe en v1 sur la Principale,
 * distribuée il y a deux jours. Léa entre dans la classe ; Tom aussi.
 */
async function decor(): Promise<{
	fiche: string;
	v1: string;
	v2: string;
	principale: string;
	soutien: string;
	affectation: string;
	ligneA: string;
	ligneB: string;
	ligneAv2: string;
	ligneBv2: string;
	ligneCv2: string;
	sectionV1: string;
	sectionV2: string;
}> {
	// Brouillon le temps d'écrire la composition (VF011, VF012), publiée ensuite
	const fiche = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, 'worksheet', 'draft', $2) returning id`,
			[RUN, profId]
		)
	).id;
	const v1 = (
		await un<{ id: string }>('select id from public.worksheet_versions where worksheet_id = $1', [
			fiche
		])
	).id;
	const principale = (
		await un<{ id: string }>(
			'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
			[fiche]
		)
	).id;
	const soutien = (
		await un<{ id: string }>(
			`insert into public.worksheet_tracks (worksheet_id, name, position)
			 values ($1, 'Soutien', 1) returning id`,
			[fiche]
		)
	).id;
	const sectionV1 = (
		await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Partie A', 0) returning id`,
			[fiche]
		)
	).id;
	const ligne = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, $5, 2) returning id`,
				[fiche, sectionV1, exo.id, exo.version, position]
			)
		).id;
	const ligneA = await ligne(0);
	const ligneB = await ligne(1);
	// B n'est pas pour Soutien (B est le 2e exercice : jamais de « + » en tête, VF013)
	await sql(
		'insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id) values ($1, $2)',
		[ligneB, soutien]
	);
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche]);

	const affectation = (
		await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status, available_from)
			 values ($1, $2, $3, 'active', now() - interval '2 days') returning id`,
			[fiche, v1, profId]
		)
	).id;
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation, classeId]
	);

	// La v2 : copie de la v1 par « Nouvelle version », plus une ligne C, puis prête
	const { data, error } = await prof
		.rpc('create_worksheet_version', { p_worksheet_id: fiche })
		.single();
	if (error || !data) throw new Error(`nouvelle version impossible : ${error?.message}`);
	const v2 = (data as { id: string }).id;
	const sectionV2 = (
		await un<{ id: string }>(
			'select id from public.worksheet_sections where worksheet_version_id = $1',
			[v2]
		)
	).id;
	const dansV2 = async (l: string): Promise<string> =>
		(
			await un<{ id: string }>(
				`select n.id from public.worksheet_exercises n
				 join public.worksheet_exercises o on o.line_id = n.line_id
				 where o.id = $1 and n.worksheet_version_id = $2`,
				[l, v2]
			)
		).id;
	const ligneCv2 = (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, worksheet_version_id, section_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, $5, 2, 2) returning id`,
			[fiche, v2, sectionV2, exo.id, exo.version]
		)
	).id;
	await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);

	return {
		fiche,
		v1,
		v2,
		principale,
		soutien,
		affectation,
		ligneA,
		ligneB,
		ligneAv2: await dansV2(ligneA),
		ligneBv2: await dansV2(ligneB),
		ligneCv2,
		sectionV1,
		sectionV2
	};
}

/** Léa entre dans la classe il y a dix jours et en sort à `depart` (SQL) */
async function leaPartie(depart: string): Promise<void> {
	await sql('delete from public.class_members where class_id = $1 and student_id = $2', [
		classeId,
		comptes.lea.id
	]);
	await sql(
		`insert into public.class_members (class_id, student_id, status, joined_at)
		 values ($1, $2, 'active', now() - interval '10 days')`,
		[classeId, comptes.lea.id]
	);
	await sql(
		`update public.class_members set status = 'archived' where class_id = $1 and student_id = $2`,
		[classeId, comptes.lea.id]
	);
	// Le déclencheur date le départ à maintenant ; il permet de l'avancer ou de l'effacer
	await sql(
		`update public.class_members set left_at = ${depart} where class_id = $1 and student_id = $2`,
		[classeId, comptes.lea.id]
	);
}

/** Le prof passe l'affectation en v2 sur Soutien ; `quand` date le changement (SQL) */
async function passerEnV2Soutien(
	d: { affectation: string; v2: string; soutien: string },
	quand: string
): Promise<void> {
	await sql(
		'update public.worksheet_assignments set worksheet_version_id = $1, worksheet_track_id = $2 where id = $3',
		[d.v2, d.soutien, d.affectation]
	);
	await sql(
		`update public.worksheet_assignment_history set valid_from = ${quand}
		 where assignment_id = $1 and valid_from > '-infinity'`,
		[d.affectation]
	);
}

async function lignesLues(client: SupabaseClient, fiche: string): Promise<string[]> {
	const { data, error } = await client
		.from('worksheet_exercises')
		.select('id')
		.eq('worksheet_id', fiche);
	expect(error).toBeNull();
	return (data ?? []).map((r) => r.id as string).sort();
}

async function sectionsLues(client: SupabaseClient, fiche: string): Promise<string[]> {
	const { data, error } = await client
		.from('worksheet_sections')
		.select('id')
		.eq('worksheet_id', fiche);
	expect(error).toBeNull();
	return (data ?? []).map((r) => r.id as string).sort();
}

async function vues(client: SupabaseClient, ids: string[]): Promise<Vue[]> {
	const { data, error } = await client.rpc('student_assignment_views', {
		p_assignment_ids: ids
	});
	expect(error).toBeNull();
	// Version et déclinaison seulement : le guidage (ADR 0054) a son test,
	// groupes-de-la-distribution.test.ts
	return ((data ?? []) as Vue[]).map((v) => ({
		assignment_id: v.assignment_id,
		worksheet_version_id: v.worksheet_version_id,
		worksheet_track_id: v.worksheet_track_id
	}));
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

/** Les lignes que rend la route de copie de l'élève */
async function copie(
	compte: Compte,
	client: SupabaseClient,
	assignmentId: string
): Promise<string[]> {
	const response = await studentWorksheetRoute({
		locals: await localsOf(compte, client),
		params: { assignmentId },
		url: new URL(`http://localhost/test/${assignmentId}`)
	} as never);
	expect(response.status).toBe(200);
	const body = (await response.json()) as
		{ exercises: { id: string }[] } | { assignment: { exercises: { id: string }[] } };
	const exercises = 'exercises' in body ? body.exercises : body.assignment.exercises;
	return exercises.map((e) => e.id).sort();
}

const tri = (ids: string[]): string[] => [...ids].sort();

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const sLea = await TestData.profile().withRole('student').create();
	const sTom = await TestData.profile().withRole('student').create();
	const sInconnu = await TestData.profile().withRole('student').create();
	profId = p.id;
	comptes = { lea: sLea, tom: sTom, inconnu: sInconnu };

	classeId = ((await TestData.class().create()) as { id: string }).id;
	// L'ancien membre relit dans l'année de la classe : une année en cours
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
	await sql('update public.classes set school_year_id = $1 where id = $2', [annee, classeId]);
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '10 days')`,
		[classeId, sTom.id]
	);
	exo = await nouvelExercice();

	prof = await connecte(p.email);
	lea = await connecte(sLea.email);
	tom = await connecte(sTom.email);
	inconnu = await connecte(sInconnu.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await sql('update public.classes set school_year_id = null where id = $1', [classeId]);
	await sql('delete from public.school_years where name = $1', [`Année ${RUN}`]);
	await sql('delete from public.schools where name = $1', [`École ${RUN}`]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('sans la migration, Léa lit la v2 ; rejouée, la v1', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);

		// Lectures de Léa jouées dans la transaction : `set local` de son identité
		const lectureDeLea = async (): Promise<string[]> => {
			await pg.query('savepoint lecture');
			await pg.query(`set local role authenticated`);
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: comptes.lea.id, role: 'authenticated' })
			]);
			const rows = (
				await pg.query('select id from public.worksheet_exercises where worksheet_id = $1', [
					d.fiche
				])
			).rows as { id: string }[];
			await pg.query('rollback to savepoint lecture');
			return rows.map((r) => r.id).sort();
		};

		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			expect(await lectureDeLea()).toEqual(tri([d.ligneAv2, d.ligneCv2]));

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			// Reprise : l'historique repart de la version actuelle (aucune trace d'avant) ; le
			// changement est rejoué pour dater la v1 d'avant le départ
			await pg.query(
				'update public.worksheet_assignments set worksheet_version_id = $1, worksheet_track_id = $2 where id = $3',
				[d.v1, d.principale, d.affectation]
			);
			await pg.query(
				`delete from public.worksheet_assignment_history where assignment_id = $1 and valid_from > '-infinity'`,
				[d.affectation]
			);
			await pg.query(
				`update public.worksheet_assignment_history set worksheet_version_id = $1, worksheet_track_id = $2
				 where assignment_id = $3`,
				[d.v1, d.principale, d.affectation]
			);
			await pg.query(
				'update public.worksheet_assignments set worksheet_version_id = $1, worksheet_track_id = $2 where id = $3',
				[d.v2, d.soutien, d.affectation]
			);
			await pg.query(
				`update public.worksheet_assignment_history set valid_from = now() - interval '1 hour'
				 where assignment_id = $1 and valid_from > '-infinity'`,
				[d.affectation]
			);
			expect(await lectureDeLea()).toEqual(tri([d.ligneA, d.ligneB]));
		} finally {
			await pg.query('rollback');
		}
	});

	it('reprise : chaque affectation existante a une ligne d’historique, sa version et sa déclinaison', async () => {
		const sansHistorique = await sql(
			`select wa.id from public.worksheet_assignments wa
			 where not exists (
				select 1 from public.worksheet_assignment_history h
				where h.assignment_id = wa.id and h.valid_from = '-infinity'
			 )`
		);
		expect(sansHistorique).toEqual([]);
	});
});

// ============================================================================
// 2. L'HISTORIQUE
// ============================================================================

describe('historique d’une affectation', () => {
	it('une ligne à la création, une par changement de version ou de déclinaison, aucune autre', async () => {
		const d = await decor();
		const lignes = async (): Promise<
			{ worksheet_version_id: string; worksheet_track_id: string }[]
		> =>
			sql(
				`select worksheet_version_id, worksheet_track_id from public.worksheet_assignment_history
				 where assignment_id = $1 order by valid_from`,
				[d.affectation]
			);
		expect(await lignes()).toEqual([
			{ worksheet_version_id: d.v1, worksheet_track_id: d.principale }
		]);

		await sql('update public.worksheet_assignments set title = $1 where id = $2', [
			`${RUN}-titre`,
			d.affectation
		]);
		expect(await lignes()).toHaveLength(1);

		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			d.v2,
			d.affectation
		]);
		await sql('update public.worksheet_assignments set worksheet_track_id = $1 where id = $2', [
			d.soutien,
			d.affectation
		]);
		expect(await lignes()).toEqual([
			{ worksheet_version_id: d.v1, worksheet_track_id: d.principale },
			{ worksheet_version_id: d.v2, worksheet_track_id: d.principale },
			{ worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
		]);
	});

	it('ni le prof ni l’élève ne lisent ni n’écrivent l’historique', async () => {
		const d = await decor();
		for (const client of [prof, tom]) {
			const lu = await client
				.from('worksheet_assignment_history')
				.select('assignment_id')
				.eq('assignment_id', d.affectation);
			expect(lu.data ?? []).toEqual([]);
			const ecrit = await client.from('worksheet_assignment_history').insert({
				assignment_id: d.affectation,
				worksheet_version_id: d.v2,
				worksheet_track_id: d.soutien
			});
			expect(ecrit.error).not.toBeNull();
		}
		expect(
			await sql('select 1 from public.worksheet_assignment_history where assignment_id = $1', [
				d.affectation
			])
		).toHaveLength(1);
	});

	it('la suppression de l’affectation emporte son historique', async () => {
		const d = await decor();
		await sql('delete from public.worksheet_assignments where id = $1', [d.affectation]);
		expect(
			await sql('select 1 from public.worksheet_assignment_history where assignment_id = $1', [
				d.affectation
			])
		).toEqual([]);
	});
});

// ============================================================================
// 3. LÉA, PARTIE AVANT LE CHANGEMENT
// ============================================================================

describe('Léa, partie avant le changement, relit la v1 et la Principale', () => {
	let d: Awaited<ReturnType<typeof decor>>;

	beforeAll(async () => {
		d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
	});

	it('lignes : A et B de la v1 (B est pourtant exclu de Soutien) ; rien de la v2', async () => {
		expect(await lignesLues(lea, d.fiche)).toEqual(tri([d.ligneA, d.ligneB]));
	});

	it('sections : celle de la v1', async () => {
		expect(await sectionsLues(lea, d.fiche)).toEqual([d.sectionV1]);
	});

	it('vue de l’affectation : la v1 et la Principale', async () => {
		expect(await vues(lea, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v1, worksheet_track_id: d.principale }
		]);
	});

	it('numéros de sa copie : ceux des lignes de la v1', async () => {
		const { data, error } = await lea.rpc('student_worksheet_line_labels', {
			p_assignment_id: d.affectation
		});
		expect(error).toBeNull();
		expect(
			((data ?? []) as { worksheet_exercise_id: string; label: string }[])
				.map((r) => r.worksheet_exercise_id)
				.sort()
		).toEqual(tri([d.ligneA, d.ligneB]));
	});

	it('total de la version : la v1 oui, la v2 non', async () => {
		await sql('update public.worksheet_versions set total_points = 20 where id in ($1, $2)', [
			d.v1,
			d.v2
		]);
		const v1 = await lea.rpc('student_worksheet_version_total_points', { p_version_id: d.v1 });
		const v2 = await lea.rpc('student_worksheet_version_total_points', { p_version_id: d.v2 });
		expect(Number(v1.data)).toBe(20);
		expect(v2.data).toBeNull();
	});

	it('Tom (membre actif) : la v2 sans B (Soutien) ; sa vue, la v2 et Soutien', async () => {
		expect(await lignesLues(tom, d.fiche)).toEqual(tri([d.ligneAv2, d.ligneCv2]));
		expect(await sectionsLues(tom, d.fiche)).toEqual([d.sectionV2]);
		expect(await vues(tom, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
		]);
	});

	it('un élève étranger à l’affectation : rien', async () => {
		expect(await lignesLues(inconnu, d.fiche)).toEqual([]);
		expect(await vues(inconnu, [d.affectation])).toEqual([]);
	});

	it('route de la copie : celle de la v1 pour Léa, de la v2 pour Tom', async () => {
		expect(await copie(comptes.lea, lea, d.affectation)).toEqual(tri([d.ligneA, d.ligneB]));
		expect(await copie(comptes.tom, tom, d.affectation)).toEqual(tri([d.ligneAv2, d.ligneCv2]));
	});
});

// ============================================================================
// 4. AUTRES DÉPARTS
// ============================================================================

describe('autres dates de départ', () => {
	it('départ après le changement : la v2 et Soutien', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 hour'`);
		await passerEnV2Soutien(d, `now() - interval '1 day'`);
		expect(await vues(lea, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
		]);
		expect(await lignesLues(lea, d.fiche)).toEqual(tri([d.ligneAv2, d.ligneCv2]));
	});

	it('départ de date inconnue : la première version de l’affectation', async () => {
		const d = await decor();
		await leaPartie('null');
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		expect(await vues(lea, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v1, worksheet_track_id: d.principale }
		]);
		expect(await lignesLues(lea, d.fiche)).toEqual(tri([d.ligneA, d.ligneB]));
	});

	it('Léa revenue dans la classe : la version actuelle', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		await sql(
			`update public.class_members set status = 'active' where class_id = $1 and student_id = $2`,
			[classeId, comptes.lea.id]
		);
		expect(await vues(lea, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
		]);
	});

	it('trois versions (v1 → v2, départ, → v3) : la v2, pas la première ni la dernière', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			d.v2,
			d.affectation
		]);
		await sql(
			`update public.worksheet_assignment_history set valid_from = now() - interval '2 days'
			 where assignment_id = $1 and worksheet_version_id = $2`,
			[d.affectation, d.v2]
		);
		const { data, error } = await prof
			.rpc('create_worksheet_version', { p_worksheet_id: d.fiche })
			.single();
		if (error || !data) throw new Error(`nouvelle version impossible : ${error?.message}`);
		const v3 = (data as { id: string }).id;
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v3]);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			v3,
			d.affectation
		]);
		expect(await vues(lea, [d.affectation])).toEqual([
			{ assignment_id: d.affectation, worksheet_version_id: d.v2, worksheet_track_id: d.principale }
		]);
	});

	it('ancienne membre ET élève nommée (distribution à part) : la version actuelle', async () => {
		// Une distribution vise UNE classe OU des élèves choisis (ADR 0054) : la nomination
		// de Léa passe par une seconde distribution, que sa sortie de la classe ne touche pas.
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		const nominale = (
			await un<{ id: string }>(
				`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, worksheet_track_id, created_by, status, available_from)
				 values ($1, $2, $3, (select created_by from public.worksheet_assignments where id = $4), 'active', now() - interval '2 days') returning id`,
				[d.fiche, d.v2, d.soutien, d.affectation]
			)
		).id;
		await sql(
			'insert into public.worksheet_assignment_students (assignment_id, student_id) values ($1, $2)',
			[nominale, comptes.lea.id]
		);
		expect(await vues(lea, [nominale])).toEqual([
			{ assignment_id: nominale, worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
		]);
	});

	it('nommer une élève sur la distribution d’une classe : écriture refusée (DG001)', async () => {
		const d = await decor();
		await expect(
			sql(
				'insert into public.worksheet_assignment_students (assignment_id, student_id) values ($1, $2)',
				[d.affectation, comptes.lea.id]
			)
		).rejects.toMatchObject({ code: 'DG001' });
	});

	it('déclinaison du départ supprimée ensuite : plus rien, jamais celle d’après le départ', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		// Affectation créée sur Soutien (son historique ne connaît que Soutien) ; après le départ,
		// elle passe sur la Principale et Soutien, devenue inutilisée, est supprimée
		await sql('update public.worksheet_assignments set worksheet_track_id = $1 where id = $2', [
			d.soutien,
			d.affectation
		]);
		await sql('delete from public.worksheet_assignment_history where assignment_id = $1', [
			d.affectation
		]);
		await sql(
			`insert into public.worksheet_assignment_history (assignment_id, worksheet_version_id, worksheet_track_id, valid_from)
			 values ($1, $2, $3, '-infinity')`,
			[d.affectation, d.v1, d.soutien]
		);
		await sql('update public.worksheet_assignments set worksheet_track_id = $1 where id = $2', [
			d.principale,
			d.affectation
		]);
		await sql('delete from public.worksheet_tracks where id = $1', [d.soutien]);
		expect(await vues(lea, [d.affectation])).toEqual([]);
		expect(await lignesLues(lea, d.fiche)).toEqual([]);
	});

	it('numéros des signalements (fetchCopyNumbering, élève) : ceux de la v1 pour Léa', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		const numeros = await fetchCopyNumbering(
			lea as unknown as App.Locals['supabase'],
			d.fiche,
			[d.affectation],
			'student'
		);
		expect(numeros.numberOf(d.affectation, comptes.lea.id, d.ligneA)).toBe('1');
		expect(numeros.numberOf(d.affectation, comptes.lea.id, d.ligneB)).toBe('2');
	});

	it('classe fermée, élève resté inscrit : la version actuelle (Q34)', async () => {
		const d = await decor();
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		// Tom n'est jamais parti ; l'admin ferme la classe
		await sql('update public.classes set is_active = false where id = $1', [classeId]);
		try {
			expect(await vues(tom, [d.affectation])).toEqual([
				{ assignment_id: d.affectation, worksheet_version_id: d.v2, worksheet_track_id: d.soutien }
			]);
			expect(await lignesLues(tom, d.fiche)).toEqual(tri([d.ligneAv2, d.ligneCv2]));
		} finally {
			await sql('update public.classes set is_active = true where id = $1', [classeId]);
		}
	});

	it('classe fermée, élève parti avant le changement : la version de son départ', async () => {
		const d = await decor();
		await leaPartie(`now() - interval '1 day'`);
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		await sql('update public.classes set is_active = false where id = $1', [classeId]);
		try {
			expect(await vues(lea, [d.affectation])).toEqual([
				{
					assignment_id: d.affectation,
					worksheet_version_id: d.v1,
					worksheet_track_id: d.principale
				}
			]);
		} finally {
			await sql('update public.classes set is_active = true where id = $1', [classeId]);
		}
	});

	it('trop d’affectations demandées d’un coup : refus', async () => {
		const ids = Array.from({ length: 501 }, () => crypto.randomUUID());
		const { error } = await lea.rpc('student_assignment_views', { p_assignment_ids: ids });
		expect(error).not.toBeNull();
	});
});

// ============================================================================
// CORRECTION MASQUÉE, PUIS CHANGEMENT DE VERSION (L242)
// ============================================================================

describe('correction masquée avant un changement de version (L242)', () => {
	const MIGRATION_L242 =
		'supabase/migrations/20261223213441_reglages_correction_version_quittee.sql';

	/** Corrections publiées, celle de A masquée ; Léa part ensuite */
	async function decorMasque(): Promise<Awaited<ReturnType<typeof decor>>> {
		const d = await decor();
		await sql(
			`update public.worksheet_assignments
			 set show_corrections = true, correction_release_mode = 'immediate' where id = $1`,
			[d.affectation]
		);
		await regler(d.affectation, d.ligneA, false);
		await leaPartie(`now() - interval '1 day'`);
		return d;
	}

	async function regler(affectation: string, ligne: string, visible: boolean): Promise<void> {
		await sql(
			`insert into public.worksheet_assignment_exercise_settings (assignment_id, worksheet_exercise_id, show_correction)
			 values ($1, $2, $3)
			 on conflict (assignment_id, worksheet_exercise_id) do update set show_correction = excluded.show_correction`,
			[affectation, ligne, visible]
		);
	}

	async function visibles(
		client: SupabaseClient,
		affectation: string,
		ids: string[]
	): Promise<(boolean | undefined)[]> {
		const map = await getCorrectionVisibilityMap(client, affectation, ids);
		return ids.map((id) => map.get(id));
	}

	it('reste masquée pour l’ancien membre, comme pour la classe', async () => {
		const d = await decorMasque();
		expect(await visibles(lea, d.affectation, [d.ligneA, d.ligneB])).toEqual([false, true]);

		await passerEnV2Soutien(d, `now() - interval '1 hour'`);

		expect(await visibles(tom, d.affectation, [d.ligneAv2])).toEqual([false]);
		expect(await visibles(lea, d.affectation, [d.ligneA, d.ligneB])).toEqual([false, true]);
	});

	it('ce que le prof change ensuite ne vaut que pour la nouvelle version', async () => {
		const d = await decorMasque();
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		await regler(d.affectation, d.ligneAv2, true);
		await regler(d.affectation, d.ligneBv2, false);

		expect(await visibles(tom, d.affectation, [d.ligneAv2, d.ligneBv2])).toEqual([true, false]);
		expect(await visibles(lea, d.affectation, [d.ligneA, d.ligneB])).toEqual([false, true]);
	});

	it('retour à la v1 : les réglages actuels s’y appliquent, sans doublon', async () => {
		const d = await decorMasque();
		await passerEnV2Soutien(d, `now() - interval '1 hour'`);
		await regler(d.affectation, d.ligneAv2, true);
		await regler(d.affectation, d.ligneBv2, false);
		await sql('update public.worksheet_assignments set worksheet_version_id = $1 where id = $2', [
			d.v1,
			d.affectation
		]);
		expect(await visibles(tom, d.affectation, [d.ligneA, d.ligneB])).toEqual([true, false]);
	});

	it('rollback documenté : le défaut revient ; migration rejouée : corrigé', async () => {
		const passage = async (d: Awaited<ReturnType<typeof decor>>): Promise<string[]> => {
			await pg.query(
				'update public.worksheet_assignments set worksheet_version_id = $1 where id = $2',
				[d.v2, d.affectation]
			);
			return (
				await sql<{ id: string }>(
					'select worksheet_exercise_id as id from public.worksheet_assignment_exercise_settings where assignment_id = $1',
					[d.affectation]
				)
			).map((r) => r.id);
		};
		const d = await decorMasque();
		await pg.query('begin');
		try {
			// Un réglage gardé sur une version quittée est retiré par le rollback
			await passage(d);
			await pg.query(extractRollback(MIGRATION_L242));
			expect(
				await sql(
					'select 1 from public.worksheet_assignment_exercise_settings where worksheet_exercise_id = $1',
					[d.ligneA]
				)
			).toHaveLength(0);
			await pg.query('rollback');
			await pg.query('begin');
			await pg.query(extractRollback(MIGRATION_L242));
			expect(await passage(d)).toEqual([d.ligneAv2]);
			await pg.query('rollback');
			await pg.query('begin');
			await pg.query(extractRollback(MIGRATION_L242));
			await pg.query(readFileSync(MIGRATION_L242, 'utf-8'));
			expect(tri(await passage(d))).toEqual(tri([d.ligneA, d.ligneAv2]));
		} finally {
			await pg.query('rollback');
		}
	});
});
