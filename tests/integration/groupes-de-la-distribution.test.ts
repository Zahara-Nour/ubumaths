/**
 * Groupes d'une distribution de fiche — (Supabase local requis)
 * ==============================================================
 *
 * ADR 0054, points 6 à 9 ; chantier groupes-eleves, PR 3. Migration
 * `20261211125342_groupes_de_la_distribution`.
 *
 * Question d'accès (David, 2026-12-11) : personne ne lit rien de nouveau. Le professeur fixe les
 * groupes de sa distribution ; un élève ne lit AUCUNE ligne de groupe, pas même la sienne ; il lit
 * la déclinaison et le guidage de son groupe par `student_assignment_views`, sans nom de groupe.
 *
 * Décor : une fiche publiée (lignes A et B), une déclinaison « Soutien » qui exclut B, une
 * distribution à la classe sur la Principale, guidée. Léa, Tom et Zoé dans la classe ; Hugo dans
 * une autre classe.
 *
 * Ce que le test prouve :
 * 1. Le professeur fixe, remplace et retire les groupes ; les règles sont tenues en base.
 * 2. L'élève ne lit ni n'écrit aucun groupe ; `anon` rien.
 * 3. L'élève lit la déclinaison et le guidage de SON groupe ; le reste de la classe, ceux de la
 *    distribution ; déplacé, il lit ceux de son nouveau groupe.
 * 4. Ancien élève (Q8) : le réglage de son groupe au jour de son départ.
 * 5. Preuve rouge : sans la migration, Léa lit la Principale ; rejouée, Soutien.
 * 6. Route du prof : un élève qui a commencé et change de déclinaison demande confirmation (409).
 *
 * Décor par `pg` (superutilisateur) ; lectures et écritures par des clients CONNECTÉS.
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
import { PUT as putGroupsRoute } from '../../src/routes/api/worksheets/assignments/[assignmentId]/groups/+server';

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
	guidance_level: string;
}

interface GroupeDonne {
	name: string;
	worksheet_track_id: string;
	guidance_level: string;
	student_ids: string[];
}

interface Decor {
	fiche: string;
	v1: string;
	principale: string;
	soutien: string;
	affectation: string;
	ligneA: string;
	ligneB: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261211125342_groupes_de_la_distribution.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-groupes-distribution-${Date.now().toString(36)}`;

const CODE_DECLINAISON_ETRANGERE = 'WG001';
const CODE_PAS_UNE_CLASSE = 'WG002';
const CODE_TROP_DE_GROUPES = 'WG003';
const CODE_ELEVE_HORS_CLASSE = 'WG004';
const CODE_DISTRIBUTION_INTROUVABLE = 'WG005';
const CODE_UNIQUE = '23505';

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let comptes: { lea: Compte; tom: Compte; zoe: Compte; hugo: Compte };
let prof: SupabaseClient;
let lea: SupabaseClient;
let tom: SupabaseClient;
let anon: SupabaseClient;

let classeId: string;
let autreClasseId: string;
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

/** Une fiche publiée (A, B), « Soutien » sans B, une distribution guidée à la classe */
async function decor(cible: 'classe' | 'eleves' = 'classe'): Promise<Decor> {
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
	const ligne = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, 2) returning id`,
				[fiche, exo.id, exo.version, position]
			)
		).id;
	const ligneA = await ligne(0);
	const ligneB = await ligne(1);
	await sql(
		'insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id) values ($1, $2)',
		[ligneB, soutien]
	);
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche]);

	const affectation = (
		await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status, available_from, guidance_level)
			 values ($1, $2, $3, 'active', now() - interval '2 days', 'guided') returning id`,
			[fiche, v1, profId]
		)
	).id;
	if (cible === 'classe') {
		await sql(
			'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
			[affectation, classeId]
		);
	} else {
		await sql(
			'insert into public.worksheet_assignment_students (assignment_id, student_id) values ($1, $2)',
			[affectation, comptes.lea.id]
		);
	}
	return { fiche, v1, principale, soutien, affectation, ligneA, ligneB };
}

async function fixerGroupes(
	client: SupabaseClient,
	affectation: string,
	groupes: GroupeDonne[]
): Promise<{ code?: string } | null> {
	const { error } = await client.rpc('set_worksheet_assignment_groups', {
		p_assignment_id: affectation,
		p_groups: groupes
	});
	return error;
}

/** Les groupes de la distribution, lus par le superutilisateur : « nom:membres triés » */
async function groupesEnBase(affectation: string): Promise<string[]> {
	const rows = await sql<{ name: string; membres: string[] | null }>(
		`select g.name, array_agg(m.student_id::text order by m.student_id) filter (where m.student_id is not null) as membres
		 from public.worksheet_assignment_groups g
		 left join public.worksheet_assignment_group_members m on m.group_id = g.id
		 where g.assignment_id = $1
		 group by g.name, g.position
		 order by g.position`,
		[affectation]
	);
	return rows.map((r) => `${r.name}:${(r.membres ?? []).join(',')}`);
}

/** Le groupe « Soutien », autonome, avec ces élèves */
function soutienAvec(d: Decor, ...eleves: Compte[]): GroupeDonne {
	return {
		name: 'Soutien',
		worksheet_track_id: d.soutien,
		guidance_level: 'autonomous',
		student_ids: eleves.map((e) => e.id)
	};
}

async function vues(client: SupabaseClient, ids: string[]): Promise<Vue[]> {
	const { data, error } = await client.rpc('student_assignment_views', {
		p_assignment_ids: ids
	});
	expect(error).toBeNull();
	return (data ?? []) as Vue[];
}

async function lignesLues(client: SupabaseClient, fiche: string): Promise<string[]> {
	const { data, error } = await client
		.from('worksheet_exercises')
		.select('id')
		.eq('worksheet_id', fiche);
	expect(error).toBeNull();
	return (data ?? []).map((r) => r.id as string).sort();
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

/** Les lignes que rend la route de copie de l'élève, et la réponse brute */
async function copie(
	compte: Compte,
	client: SupabaseClient,
	assignmentId: string
): Promise<{ ids: string[]; texte: string }> {
	const response = await studentWorksheetRoute({
		locals: await localsOf(compte, client),
		params: { assignmentId },
		url: new URL(`http://localhost/test/${assignmentId}`)
	} as never);
	expect(response.status).toBe(200);
	const texte = await response.text();
	const body = JSON.parse(texte) as
		{ exercises: { id: string }[] } | { assignment: { exercises: { id: string }[] } };
	const exercises = 'exercises' in body ? body.exercises : body.assignment.exercises;
	return { ids: exercises.map((e) => e.id).sort(), texte };
}

/** Léa quitte la classe (adhésion archivée) ; elle y était depuis dix jours */
async function leaPartie(): Promise<void> {
	await sql(
		`update public.class_members set status = 'archived' where class_id = $1 and student_id = $2`,
		[classeId, comptes.lea.id]
	);
}

/** Léa revient (pour le cas suivant) */
async function leaRevenue(): Promise<void> {
	await sql('delete from public.class_members where class_id = $1 and student_id = $2', [
		classeId,
		comptes.lea.id
	]);
	await sql(
		`insert into public.class_members (class_id, student_id, status, joined_at)
		 values ($1, $2, 'active', now() - interval '10 days')`,
		[classeId, comptes.lea.id]
	);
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
	const sZoe = await TestData.profile().withRole('student').create();
	const sHugo = await TestData.profile().withRole('student').create();
	profId = p.id;
	comptes = { lea: sLea, tom: sTom, zoe: sZoe, hugo: sHugo };

	classeId = ((await TestData.class().create()) as { id: string }).id;
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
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
	await sql('update public.classes set school_year_id = $1 where id = any($2::uuid[])', [
		annee,
		[classeId, autreClasseId]
	]);
	for (const s of [sLea, sTom, sZoe]) {
		await sql(
			`insert into public.class_members (class_id, student_id, joined_at)
			 values ($1, $2, now() - interval '10 days')`,
			[classeId, s.id]
		);
	}
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '10 days')`,
		[autreClasseId, sHugo.id]
	);
	exo = await nouvelExercice();

	prof = await connecte(p.email);
	lea = await connecte(sLea.email);
	tom = await connecte(sTom.email);
	anon = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await sql('update public.classes set school_year_id = null where id = any($1::uuid[])', [
		[classeId, autreClasseId]
	]);
	await sql('delete from public.school_years where name = $1', [`Année ${RUN}`]);
	await sql('delete from public.schools where name = $1', [`École ${RUN}`]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. LE PROFESSEUR FIXE LES GROUPES
// ============================================================================

describe('le professeur fixe les groupes de sa distribution', () => {
	it('deux groupes, puis remplacés, puis retirés', async () => {
		const d = await decor();
		expect(
			await fixerGroupes(prof, d.affectation, [
				soutienAvec(d, comptes.lea),
				{
					name: 'Autonomes',
					worksheet_track_id: d.principale,
					guidance_level: 'intermediate',
					student_ids: [comptes.tom.id]
				}
			])
		).toBeNull();
		expect(await groupesEnBase(d.affectation)).toEqual([
			`Soutien:${comptes.lea.id}`,
			`Autonomes:${comptes.tom.id}`
		]);

		// Le prof relit ses groupes
		const { data: lus, error: luError } = await prof
			.from('worksheet_assignment_groups')
			.select('name, guidance_level')
			.eq('assignment_id', d.affectation)
			.order('position');
		expect(luError).toBeNull();
		expect(lus).toEqual([
			{ name: 'Soutien', guidance_level: 'autonomous' },
			{ name: 'Autonomes', guidance_level: 'intermediate' }
		]);

		// Remplacés : Léa et Zoé dans Soutien, plus d'Autonomes
		expect(
			await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea, comptes.zoe)])
		).toBeNull();
		expect(await groupesEnBase(d.affectation)).toEqual([
			`Soutien:${tri([comptes.lea.id, comptes.zoe.id]).join(',')}`
		]);

		// Ne plus différencier
		expect(await fixerGroupes(prof, d.affectation, [])).toBeNull();
		expect(await groupesEnBase(d.affectation)).toEqual([]);
	});

	it('un refus n’écrit rien : les groupes d’avant restent', async () => {
		const d = await decor();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
		const avant = await groupesEnBase(d.affectation);

		const autre = await decor();
		const refus: [string, GroupeDonne[]][] = [
			// Déclinaison d'une autre fiche
			[
				CODE_DECLINAISON_ETRANGERE,
				[{ ...soutienAvec(d, comptes.tom), worksheet_track_id: autre.soutien }]
			],
			// Élève d'une autre classe
			[CODE_ELEVE_HORS_CLASSE, [soutienAvec(d, comptes.hugo)]],
			// Un élève dans deux groupes
			[
				CODE_UNIQUE,
				[soutienAvec(d, comptes.tom), { ...soutienAvec(d, comptes.tom), name: 'Autre' }]
			],
			// Deux groupes du même nom, casse ignorée
			[CODE_UNIQUE, [soutienAvec(d), { ...soutienAvec(d), name: 'soutien' }]],
			// 13 groupes
			[
				CODE_TROP_DE_GROUPES,
				Array.from({ length: 13 }, (_, i) => ({ ...soutienAvec(d), name: `G${i}` }))
			]
		];
		for (const [code, groupes] of refus) {
			const error = await fixerGroupes(prof, d.affectation, groupes);
			expect(error?.code, JSON.stringify(groupes.map((g) => g.name))).toBe(code);
			expect(await groupesEnBase(d.affectation)).toEqual(avant);
		}
	});

	it('nom vide, trop long ou avec des espaces en bord, guidage inconnu : refusé', async () => {
		const d = await decor();
		for (const groupe of [
			{ ...soutienAvec(d), name: '' },
			{ ...soutienAvec(d), name: 'x'.repeat(41) },
			{ ...soutienAvec(d), name: ' Soutien' },
			{ ...soutienAvec(d), guidance_level: 'expert' }
		]) {
			const error = await fixerGroupes(prof, d.affectation, [groupe]);
			expect(error, JSON.stringify(groupe)).not.toBeNull();
		}
		expect(await groupesEnBase(d.affectation)).toEqual([]);
	});

	it('une distribution à des élèves choisis n’a pas de groupes (WG002)', async () => {
		const d = await decor('eleves');
		const error = await fixerGroupes(prof, d.affectation, [soutienAvec(d)]);
		expect(error?.code).toBe(CODE_PAS_UNE_CLASSE);
	});

	it('la classe retirée de la distribution emporte ses groupes', async () => {
		const d = await decor();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
		const { data, error } = await prof
			.from('worksheet_assignment_classes')
			.delete()
			.eq('assignment_id', d.affectation)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await groupesEnBase(d.affectation)).toEqual([]);
	});

	it('un élève retiré de la classe (adhésion supprimée) sort du groupe ; le prof réenregistre', async () => {
		const d = await decor();
		const retire = await TestData.profile().withRole('student').create();
		await sql(
			`insert into public.class_members (class_id, student_id, joined_at)
			 values ($1, $2, now() - interval '1 day')`,
			[classeId, retire.id]
		);
		expect(
			await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea, retire)])
		).toBeNull();
		await sql('delete from public.class_members where class_id = $1 and student_id = $2', [
			classeId,
			retire.id
		]);
		expect(await groupesEnBase(d.affectation)).toEqual([`Soutien:${comptes.lea.id}`]);
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
	});

	it('une déclinaison utilisée par un groupe ne se supprime pas', async () => {
		const d = await decor();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d)])).toBeNull();
		const { error } = await prof.from('worksheet_tracks').delete().eq('id', d.soutien);
		expect(error?.code).toBe('23503');
	});

	it('un élève quitte la classe : la suppression de son compte efface ses lignes', async () => {
		const d = await decor();
		const passager = await TestData.profile().withRole('student').create();
		await sql(
			`insert into public.class_members (class_id, student_id, joined_at)
			 values ($1, $2, now() - interval '1 day')`,
			[classeId, passager.id]
		);
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, passager)])).toBeNull();
		await sql(`update public.class_members set status = 'archived' where student_id = $1`, [
			passager.id
		]);
		// Compte supprimé (cascade sous supabase_auth_admin) : aucune erreur, plus rien de lui
		await sql('delete from auth.users where id = $1', [passager.id]);
		expect(
			await sql(
				`select 1 from public.worksheet_assignment_group_members where student_id = $1
				 union all
				 select 1 from public.worksheet_assignment_departure_groups where student_id = $1`,
				[passager.id]
			)
		).toEqual([]);
	});
});

// ============================================================================
// 2. L'ÉLÈVE NE LIT NI N'ÉCRIT AUCUN GROUPE
// ============================================================================

describe('l’élève et anon ne lisent ni n’écrivent aucun groupe', () => {
	let d: Decor;

	beforeAll(async () => {
		d = await decor();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
	});

	it('Léa ne lit pas son propre groupe ; anon non plus', async () => {
		for (const client of [lea, tom, anon]) {
			const groupes = await client
				.from('worksheet_assignment_groups')
				.select('id')
				.eq('assignment_id', d.affectation);
			expect(groupes.data ?? []).toEqual([]);
			const membres = await client
				.from('worksheet_assignment_group_members')
				.select('student_id')
				.eq('assignment_id', d.affectation);
			expect(membres.data ?? []).toEqual([]);
			const departs = await client
				.from('worksheet_assignment_departure_groups')
				.select('id')
				.eq('assignment_id', d.affectation);
			expect(departs.data ?? []).toEqual([]);
		}
	});

	it('Tom ne peut ni fixer les groupes ni s’y inscrire', async () => {
		const parRpc = await fixerGroupes(tom, d.affectation, [soutienAvec(d, comptes.tom)]);
		expect(parRpc?.code).toBe(CODE_DISTRIBUTION_INTROUVABLE);

		const groupeId = (
			await un<{ id: string }>(
				'select id from public.worksheet_assignment_groups where assignment_id = $1',
				[d.affectation]
			)
		).id;
		const direct = await tom.from('worksheet_assignment_group_members').insert({
			group_id: groupeId,
			assignment_id: d.affectation,
			student_id: comptes.tom.id
		});
		expect(direct.error).not.toBeNull();
		const renomme = await tom
			.from('worksheet_assignment_groups')
			.update({ name: 'Piraté' })
			.eq('id', groupeId)
			.select('id');
		expect(renomme.data ?? []).toEqual([]);

		expect(await groupesEnBase(d.affectation)).toEqual([`Soutien:${comptes.lea.id}`]);
	});

	it('anon ne peut pas appeler la fonction', async () => {
		const error = await fixerGroupes(anon, d.affectation, []);
		expect(error).not.toBeNull();
		expect(await groupesEnBase(d.affectation)).toEqual([`Soutien:${comptes.lea.id}`]);
	});
});

// ============================================================================
// 3. L'ÉLÈVE LIT LA FICHE DE SON GROUPE
// ============================================================================

describe('l’élève lit la déclinaison et le guidage de son groupe', () => {
	let d: Decor;

	beforeAll(async () => {
		d = await decor();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
	});

	it('Léa (Soutien) : Soutien, autonome, sans B ; Tom (le reste) : la Principale, guidé', async () => {
		expect(await vues(lea, [d.affectation])).toEqual([
			{
				assignment_id: d.affectation,
				worksheet_version_id: d.v1,
				worksheet_track_id: d.soutien,
				guidance_level: 'autonomous'
			}
		]);
		expect(await lignesLues(lea, d.fiche)).toEqual([d.ligneA]);

		expect(await vues(tom, [d.affectation])).toEqual([
			{
				assignment_id: d.affectation,
				worksheet_version_id: d.v1,
				worksheet_track_id: d.principale,
				guidance_level: 'guided'
			}
		]);
		expect(await lignesLues(tom, d.fiche)).toEqual(tri([d.ligneA, d.ligneB]));
	});

	it('route de la copie : A seule pour Léa, A et B pour Tom ; aucun nom de groupe', async () => {
		const copieLea = await copie(comptes.lea, lea, d.affectation);
		expect(copieLea.ids).toEqual([d.ligneA]);
		expect(copieLea.texte).not.toContain('Soutien');
		expect((await copie(comptes.tom, tom, d.affectation)).ids).toEqual(tri([d.ligneA, d.ligneB]));
	});

	it('Léa déplacée vers le reste de la classe : la Principale, guidé', async () => {
		const d2 = await decor();
		expect(await fixerGroupes(prof, d2.affectation, [soutienAvec(d2, comptes.lea)])).toBeNull();
		expect(await fixerGroupes(prof, d2.affectation, [soutienAvec(d2, comptes.zoe)])).toBeNull();
		expect(await vues(lea, [d2.affectation])).toEqual([
			{
				assignment_id: d2.affectation,
				worksheet_version_id: d2.v1,
				worksheet_track_id: d2.principale,
				guidance_level: 'guided'
			}
		]);
	});
});

// ============================================================================
// 4. ANCIEN ÉLÈVE (Q8)
// ============================================================================

describe('ancien élève : le réglage de son groupe au jour de son départ (Q8)', () => {
	it('le prof change ensuite le groupe, puis retire les groupes : Léa garde Soutien, autonome', async () => {
		const d = await decor();
		await leaRevenue();
		expect(
			await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea, comptes.tom)])
		).toBeNull();
		await leaPartie();
		// Elle sort du groupe de la distribution (le prof réenregistre sans refus WG004)
		expect(await groupesEnBase(d.affectation)).toEqual([`Soutien:${comptes.tom.id}`]);

		// Le groupe passe sur la Principale, guidé ; puis plus de groupes
		expect(
			await fixerGroupes(prof, d.affectation, [
				{
					...soutienAvec(d, comptes.tom),
					worksheet_track_id: d.principale,
					guidance_level: 'guided'
				}
			])
		).toBeNull();
		expect(await fixerGroupes(prof, d.affectation, [])).toBeNull();

		expect(await vues(lea, [d.affectation])).toEqual([
			{
				assignment_id: d.affectation,
				worksheet_version_id: d.v1,
				worksheet_track_id: d.soutien,
				guidance_level: 'autonomous'
			}
		]);
		expect(await lignesLues(lea, d.fiche)).toEqual([d.ligneA]);
		// Tom, resté : le reste de la classe
		expect((await vues(tom, [d.affectation]))[0]?.worksheet_track_id).toBe(d.principale);
		await leaRevenue();
	});

	it('partie sans groupe : la déclinaison de la distribution à son départ', async () => {
		const d = await decor();
		await leaRevenue();
		await leaPartie();
		// Après son départ, le prof met Tom dans Soutien : rien ne change pour Léa
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.tom)])).toBeNull();
		expect(await vues(lea, [d.affectation])).toEqual([
			{
				assignment_id: d.affectation,
				worksheet_version_id: d.v1,
				worksheet_track_id: d.principale,
				guidance_level: 'guided'
			}
		]);
		await leaRevenue();
	});

	it('revenue dans la classe : son groupe d’aujourd’hui, pas celui de son départ', async () => {
		const d = await decor();
		await leaRevenue();
		expect(await fixerGroupes(prof, d.affectation, [soutienAvec(d, comptes.lea)])).toBeNull();
		await leaPartie();
		await leaRevenue();
		expect(await fixerGroupes(prof, d.affectation, [])).toBeNull();
		expect((await vues(lea, [d.affectation]))[0]?.worksheet_track_id).toBe(d.principale);
	});
});

// ============================================================================
// 5. PREUVE ROUGE
// ============================================================================

describe('preuve rouge : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('sans la migration, Léa (Soutien) lit la Principale ; rejouée, Soutien', async () => {
		const d = await decor();
		await leaRevenue();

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
		const groupeDeLea = async (): Promise<void> => {
			const g = (
				await pg.query(
					`insert into public.worksheet_assignment_groups (assignment_id, name, worksheet_track_id, guidance_level)
					 values ($1, 'Soutien', $2, 'autonomous') returning id`,
					[d.affectation, d.soutien]
				)
			).rows[0] as { id: string };
			await pg.query(
				`insert into public.worksheet_assignment_group_members (group_id, assignment_id, student_id)
				 values ($1, $2, $3)`,
				[g.id, d.affectation, comptes.lea.id]
			);
		};

		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			expect(await lectureDeLea()).toEqual(tri([d.ligneA, d.ligneB]));

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await groupeDeLea();
			expect(await lectureDeLea()).toEqual([d.ligneA]);
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 6. ROUTE DU PROF : CONFIRMATION QUAND DES ÉLÈVES ONT COMMENCÉ (Q4)
// ============================================================================

describe('route PUT des groupes : confirmation si des élèves qui ont commencé changent de fiche', () => {
	async function put(
		affectation: string,
		groups: GroupeDonne[],
		confirm?: boolean,
		extra: { dry_run?: boolean; rest_track_id?: string } = {}
	): Promise<{ status: number; body: Record<string, unknown> }> {
		const user = { id: profId } as User;
		const locals = {
			supabase: prof as unknown as App.Locals['supabase'],
			safeGetSession: vi.fn().mockResolvedValue({ user }),
			user,
			requestId: crypto.randomUUID()
		} as unknown as App.Locals;
		try {
			const response = await putGroupsRoute({
				locals,
				params: { assignmentId: affectation },
				request: new Request('http://localhost/', {
					method: 'PUT',
					body: JSON.stringify({ groups, confirm, ...extra })
				})
			} as never);
			return { status: response.status, body: (await response.json()) as Record<string, unknown> };
		} catch (err) {
			const httpError = err as { status: number; body: Record<string, unknown> };
			return { status: httpError.status, body: httpError.body };
		}
	}

	it('Tom a commencé : le mettre dans Soutien demande confirmation ; Zoé non', async () => {
		const d = await decor();
		await leaRevenue();
		await sql(
			`insert into public.student_exercise_mastery (student_id, exercise_id, status) values ($1, $2, 'mastered')
			 on conflict do nothing`,
			[comptes.tom.id, exo.id]
		);

		// Zoé n'a rien fait : pas de confirmation
		expect((await put(d.affectation, [soutienAvec(d, comptes.zoe)])).status).toBe(200);

		const refus = await put(d.affectation, [soutienAvec(d, comptes.zoe, comptes.tom)]);
		expect(refus.status).toBe(409);
		expect(refus.body.startedCount).toBe(1);
		expect(String(refus.body.message)).toMatch(/^1 élève a commencé/);
		expect(await groupesEnBase(d.affectation)).toEqual([`Soutien:${comptes.zoe.id}`]);

		// Le guidage seul ne retire aucun exercice : pas de confirmation
		const memeDeclinaison = await put(d.affectation, [
			{ ...soutienAvec(d, comptes.zoe), guidance_level: 'intermediate' }
		]);
		expect(memeDeclinaison.status).toBe(200);

		const confirme = await put(d.affectation, [soutienAvec(d, comptes.zoe, comptes.tom)], true);
		expect(confirme.status).toBe(200);
		expect(await groupesEnBase(d.affectation)).toEqual([
			`Soutien:${tri([comptes.zoe.id, comptes.tom.id]).join(',')}`
		]);
	});

	it('vérification seule (dry_run) : la même réponse, rien n’est écrit', async () => {
		const d = await decor();
		await leaRevenue();
		await sql(
			`insert into public.student_exercise_mastery (student_id, exercise_id, status) values ($1, $2, 'mastered')
			 on conflict do nothing`,
			[comptes.tom.id, exo.id]
		);
		const verif = await put(d.affectation, [soutienAvec(d, comptes.tom)], false, { dry_run: true });
		expect(verif.status).toBe(409);
		expect(verif.body.startedCount).toBe(1);
		const sansRisque = await put(d.affectation, [soutienAvec(d, comptes.zoe)], false, {
			dry_run: true
		});
		expect(sansRisque.status).toBe(200);
		expect(await groupesEnBase(d.affectation)).toEqual([]);
	});

	it('« pas travaillé » ne compte pas comme commencé', async () => {
		const d = await decor();
		await leaRevenue();
		await sql(
			`insert into public.student_exercise_mastery (student_id, exercise_id, status) values ($1, $2, 'not_worked')
			 on conflict (student_id, exercise_id) do update set status = 'not_worked'`,
			[comptes.tom.id, exo.id]
		);
		expect((await put(d.affectation, [soutienAvec(d, comptes.tom)])).status).toBe(200);
	});

	it('le reste change de déclinaison dans le même enregistrement : pas de confirmation à tort', async () => {
		const d = await decor();
		await leaRevenue();
		await sql(
			`insert into public.student_exercise_mastery (student_id, exercise_id, status) values ($1, $2, 'mastered')
			 on conflict (student_id, exercise_id) do update set status = 'mastered'`,
			[comptes.tom.id, exo.id]
		);
		// Le reste passe à Soutien ; Tom, qui a commencé, reste sur la principale par un groupe
		const tomPrincipale: GroupeDonne = {
			name: 'Principale',
			worksheet_track_id: d.principale,
			guidance_level: 'guided',
			student_ids: [comptes.tom.id]
		};
		const r = await put(d.affectation, [tomPrincipale], false, {
			dry_run: true,
			rest_track_id: d.soutien
		});
		expect(r.status).toBe(200);
	});

	it('un élève d’une autre classe : 400, message lisible', async () => {
		const d = await decor();
		const hors = await put(d.affectation, [soutienAvec(d, comptes.hugo)]);
		expect(hors.status).toBe(400);
		expect(String(hors.body.message)).toMatch(/élèves de la classe/);
	});
});
