/**
 * « Mon travail » : la fiche citée par un travail à faire (base locale)
 * =====================================================================
 *
 * Migration : 20261212071817_mon_travail_fiche_citee.sql
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 2 (points 1 à 15).
 *
 * Question d'accès tranchée par David (2026-12-11) :
 *   - l'élève apprend seulement quelle distribution de SA classe retient une
 *     ligne qu'il voit déjà ; la fiche reste derrière les droits d'aujourd'hui ;
 *   - le prof relie une ligne à une distribution de la classe de la séance,
 *     jamais d'une autre classe ni d'une autre fiche (point 15) ;
 *   - personne d'autre (autre classe, anonyme, camarade arrivé après).
 *
 * ⚠️ Aucun refus ne se contente d'un `error !== null` : un code attendu, ou une
 * liste vide À CÔTÉ d'un témoin lu par le superutilisateur.
 *
 * Décor par `pg` (superutilisateur) ; lectures et écritures par des clients CONNECTÉS.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// TYPES
// ============================================================================

interface FicheCitee {
	homework_id: string;
	worksheet_id: string;
	assignment_id: string | null;
	exercise_ids: string[] | null;
}

interface FicheEnvoyee {
	worksheet_id: string;
	assignment_id: string | null;
	exercise_ids: string[] | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-fiche-citee-${Date.now().toString(36)}`;

const DONNEE_REFUSEE = '22023';
const PRIVILEGE_INSUFFISANT = '42501';

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let lea: SupabaseClient;
let hugo: SupabaseClient;
let arrive: SupabaseClient;
let anon: SupabaseClient;

let classeId: string;
let autreClasseId: string;
let seanceId: string;
let seanceFutureId: string;
let seanceAutreId: string;

let fiche: string;
let ficheVersion: string;
let autreFiche: string;
let exoA: string;
let exoEtranger: string;
/** Distributions de `fiche` : à la classe (ancienne, récente), à l'autre classe */
let distAncienne: string;
let distRecente: string;
let distAutreClasse: string;

// ============================================================================
// FUNCTIONS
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

/** Une fiche publiée de deux exercices ; rend son id et sa version */
async function nouvelleFiche(
	exos: { id: string; version: string }[]
): Promise<{ id: string; version: string }> {
	const id = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, 'worksheet', 'draft', $2) returning id`,
			[RUN, profId]
		)
	).id;
	const version = (
		await un<{ id: string }>('select id from public.worksheet_versions where worksheet_id = $1', [
			id
		])
	).id;
	for (const [position, exo] of exos.entries()) {
		await sql(
			`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, 2)`,
			[id, exo.id, exo.version, position]
		);
	}
	await sql(`update public.worksheets set status = 'published' where id = $1`, [id]);
	return { id, version };
}

/** Une distribution active de la fiche à une classe, ouverte depuis `jours` jours */
async function distribuer(
	worksheet: { id: string; version: string },
	classe: string,
	jours: number
): Promise<string> {
	const affectation = (
		await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status, available_from)
			 values ($1, $2, $3, 'active', now() - make_interval(days => $4)) returning id`,
			[worksheet.id, worksheet.version, profId, jours]
		)
	).id;
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation, classe]
	);
	return affectation;
}

function cite(worksheetId: string, texte = ''): string {
	return `${texte}[[worksheet:${worksheetId}|Fiche ${RUN}]]`;
}

/** Le prof enregistre une seule ligne sur la séance ; rend l'erreur éventuelle */
async function enregistrer(
	client: SupabaseClient,
	entryId: string,
	content: string,
	worksheets: FicheEnvoyee[]
): Promise<{ code?: string } | null> {
	const { error } = await client.rpc('set_journal_entry_homework', {
		p_entry_id: entryId,
		p_items: [{ content, due_date: '', worksheets }]
	});
	return error;
}

async function lignesDe(entryId: string): Promise<{ id: string; content: string }[]> {
	return sql('select id, content from public.journal_entry_homework where entry_id = $1', [
		entryId
	]);
}

async function liensEnBase(entryId: string): Promise<FicheEnvoyee[]> {
	return sql<FicheEnvoyee>(
		`select l.worksheet_id, l.assignment_id, l.exercise_ids
		 from public.journal_homework_worksheets l
		 join public.journal_entry_homework h on h.id = l.homework_id
		 where h.entry_id = $1`,
		[entryId]
	);
}

async function fichesCitees(client: SupabaseClient, ids: string[]): Promise<FicheCitee[]> {
	const { data, error } = await client.rpc('get_my_journal_homework_worksheets', {
		p_homework_ids: ids
	});
	expect(error).toBeNull();
	return (data ?? []) as FicheCitee[];
}

/** Ligne posée par le superutilisateur, avec son lien (décor des lectures élève) */
async function poserLigne(
	entryId: string,
	worksheetId: string,
	assignmentId: string | null
): Promise<string> {
	const ligne = (
		await un<{ id: string }>(
			`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
			 values ($1, $2, current_date + 3, 0) returning id`,
			[entryId, cite(worksheetId)]
		)
	).id;
	await sql(
		`insert into public.journal_homework_worksheets (homework_id, worksheet_id, assignment_id)
		 values ($1, $2, $3)`,
		[ligne, worksheetId, assignmentId]
	);
	return ligne;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const sLea = await TestData.profile().withRole('student').create();
	const sHugo = await TestData.profile().withRole('student').create();
	const sArrive = await TestData.profile().withRole('student').create();
	profId = p.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($3, $4, now() - interval '30 days'),
		        ($1, $5, now() + interval '10 days')`,
		[classeId, sLea.id, autreClasseId, sHugo.id, sArrive.id]
	);

	seanceId = (
		await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
			 values ($1, current_date - 1, 'Brouillon', false) returning id`,
			[classeId]
		)
	).id;
	seanceFutureId = (
		await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
			 values ($1, current_date + 4, 'Préparée', false) returning id`,
			[classeId]
		)
	).id;
	seanceAutreId = (
		await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
			 values ($1, current_date - 1, 'Autre classe', true) returning id`,
			[autreClasseId]
		)
	).id;

	const a = await nouvelExercice();
	const b = await nouvelExercice();
	const c = await nouvelExercice();
	exoA = a.id;
	exoEtranger = c.id;
	const f = await nouvelleFiche([a, b]);
	const g = await nouvelleFiche([c]);
	fiche = f.id;
	ficheVersion = f.version;
	autreFiche = g.id;
	distAncienne = await distribuer(f, classeId, 20);
	distRecente = await distribuer(f, classeId, 2);
	distAutreClasse = await distribuer(f, autreClasseId, 1);

	prof = await connecte(p.email);
	lea = await connecte(sLea.email);
	hugo = await connecte(sHugo.email);
	arrive = await connecte(sArrive.email);
	anon = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where id = any($1::uuid[])', [
		[seanceId, seanceFutureId, seanceAutreId]
	]);
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.journal_entry_homework where entry_id = any($1::uuid[])', [
		[seanceId, seanceFutureId, seanceAutreId]
	]);
});

// ============================================================================
// TESTS
// ============================================================================

describe('Le prof relie une ligne à la distribution de la fiche citée (points 1, 15)', () => {
	it('enregistre la distribution retenue et les exercices désignés', async () => {
		const error = await enregistrer(prof, seanceId, cite(fiche, 'Pour jeudi : '), [
			{ worksheet_id: fiche, assignment_id: distAncienne, exercise_ids: [exoA] }
		]);
		expect(error).toBeNull();
		expect(await liensEnBase(seanceId)).toEqual([
			{ worksheet_id: fiche, assignment_id: distAncienne, exercise_ids: [exoA] }
		]);
	});

	it('garde la ligne (et ses coches) et réécrit ses liens au nouvel enregistrement', async () => {
		expect(
			await enregistrer(prof, seanceId, cite(fiche), [
				{ worksheet_id: fiche, assignment_id: distAncienne, exercise_ids: null }
			])
		).toBeNull();
		const [ligne] = await lignesDe(seanceId);
		const { error } = await prof.rpc('set_journal_entry_homework', {
			p_entry_id: seanceId,
			p_items: [
				{
					id: ligne.id,
					content: cite(fiche),
					due_date: '',
					worksheets: [{ worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null }]
				}
			]
		});
		expect(error).toBeNull();
		expect((await lignesDe(seanceId)).map((l) => l.id)).toEqual([ligne.id]);
		expect(await liensEnBase(seanceId)).toEqual([
			{ worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null }
		]);
	});

	it('accepte une fiche citée sans distribution (pas encore ouverte)', async () => {
		expect(
			await enregistrer(prof, seanceId, cite(autreFiche), [
				{ worksheet_id: autreFiche, assignment_id: null, exercise_ids: null }
			])
		).toBeNull();
		expect(await liensEnBase(seanceId)).toEqual([
			{ worksheet_id: autreFiche, assignment_id: null, exercise_ids: null }
		]);
	});

	it('refuse la distribution d’une autre classe, et n’écrit rien', async () => {
		const error = await enregistrer(prof, seanceId, cite(fiche), [
			{ worksheet_id: fiche, assignment_id: distAutreClasse, exercise_ids: null }
		]);
		expect(error?.code).toBe(DONNEE_REFUSEE);
		expect(await lignesDe(seanceId)).toEqual([]);
	});

	it('refuse une distribution d’une autre fiche', async () => {
		const error = await enregistrer(prof, seanceId, cite(autreFiche), [
			{ worksheet_id: autreFiche, assignment_id: distRecente, exercise_ids: null }
		]);
		expect(error?.code).toBe(DONNEE_REFUSEE);
		expect(await lignesDe(seanceId)).toEqual([]);
	});

	it('refuse une fiche que le texte de la ligne ne cite pas', async () => {
		const error = await enregistrer(prof, seanceId, 'Exercices 12 et 13 p. 45', [
			{ worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null }
		]);
		expect(error?.code).toBe(DONNEE_REFUSEE);
		expect(await lignesDe(seanceId)).toEqual([]);
	});

	it('refuse un exercice étranger à la fiche', async () => {
		const error = await enregistrer(prof, seanceId, cite(fiche), [
			{ worksheet_id: fiche, assignment_id: distRecente, exercise_ids: [exoEtranger] }
		]);
		expect(error?.code).toBe(DONNEE_REFUSEE);
		expect(await lignesDe(seanceId)).toEqual([]);
	});

	it('efface les liens avec la ligne', async () => {
		expect(
			await enregistrer(prof, seanceId, cite(fiche), [
				{ worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null }
			])
		).toBeNull();
		const { error } = await prof.rpc('set_journal_entry_homework', {
			p_entry_id: seanceId,
			p_items: []
		});
		expect(error).toBeNull();
		expect(await liensEnBase(seanceId)).toEqual([]);
	});
});

describe('Un élève ne lit ni n’écrit les liens directement', () => {
	it('lecture directe : rien, alors que le lien existe', async () => {
		const ligne = await poserLigne(seanceId, fiche, distRecente);
		expect(await liensEnBase(seanceId)).toHaveLength(1);
		const { data, error } = await lea
			.from('journal_homework_worksheets')
			.select('homework_id')
			.eq('homework_id', ligne);
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('écriture directe : refusée par la policy', async () => {
		const ligne = (
			await un<{ id: string }>(
				`insert into public.journal_entry_homework (entry_id, content, display_order)
				 values ($1, $2, 0) returning id`,
				[seanceId, cite(fiche)]
			)
		).id;
		const { error } = await lea
			.from('journal_homework_worksheets')
			.insert({ homework_id: ligne, worksheet_id: fiche, assignment_id: distRecente });
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		expect(await liensEnBase(seanceId)).toEqual([]);
	});
});

describe('Ce que l’élève apprend des fiches citées (points 3, 10, 11)', () => {
	it('la distribution retenue par la ligne, même si une plus récente existe', async () => {
		const ligne = await poserLigne(seanceId, fiche, distAncienne);
		expect(await fichesCitees(lea, [ligne])).toEqual([
			{ homework_id: ligne, worksheet_id: fiche, assignment_id: distAncienne, exercise_ids: null }
		]);
	});

	it('sans distribution retenue : la plus récente active de SA classe', async () => {
		const ligne = await poserLigne(seanceId, fiche, null);
		expect(await fichesCitees(lea, [ligne])).toEqual([
			{ homework_id: ligne, worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null }
		]);
	});

	it('ligne sans lien enregistré (écrite avant la PR 2) : fiches lues dans son texte', async () => {
		const ligne = (
			await un<{ id: string }>(
				`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
				 values ($1, $2, current_date + 3, 0) returning id`,
				[seanceId, cite(fiche, 'Finir ') + ' ' + cite(autreFiche)]
			)
		).id;
		const lues = await fichesCitees(lea, [ligne]);
		expect(lues.sort((a, b) => a.worksheet_id.localeCompare(b.worksheet_id))).toEqual(
			[
				{ homework_id: ligne, worksheet_id: fiche, assignment_id: distRecente, exercise_ids: null },
				{ homework_id: ligne, worksheet_id: autreFiche, assignment_id: null, exercise_ids: null }
			].sort((a, b) => a.worksheet_id.localeCompare(b.worksheet_id))
		);
	});

	it('fiche jamais ouverte à la classe : la ligne, sans distribution', async () => {
		const ligne = await poserLigne(seanceId, autreFiche, null);
		expect(await fichesCitees(lea, [ligne])).toEqual([
			{ homework_id: ligne, worksheet_id: autreFiche, assignment_id: null, exercise_ids: null }
		]);
	});

	it('rien pour la ligne d’une autre classe', async () => {
		const ligne = await poserLigne(seanceAutreId, fiche, distAutreClasse);
		expect(await fichesCitees(hugo, [ligne])).toHaveLength(1);
		expect(await fichesCitees(lea, [ligne])).toEqual([]);
	});

	it('rien pour une séance future, même de sa classe', async () => {
		const ligne = await poserLigne(seanceFutureId, fiche, distRecente);
		expect(await fichesCitees(lea, [ligne])).toEqual([]);
	});

	it('rien pour un élève arrivé après l’échéance', async () => {
		const ligne = await poserLigne(seanceId, fiche, distRecente);
		expect(await fichesCitees(lea, [ligne])).toHaveLength(1);
		expect(await fichesCitees(arrive, [ligne])).toEqual([]);
	});

	it('repli : jamais une distribution future', async () => {
		const future = await distribuer({ id: fiche, version: ficheVersion }, classeId, -5);
		try {
			const ligne = await poserLigne(seanceId, fiche, null);
			expect((await fichesCitees(lea, [ligne]))[0].assignment_id).toBe(distRecente);
		} finally {
			await sql('delete from public.worksheet_assignments where id = $1', [future]);
		}
	});

	it('distribution retenue qui ne vise plus la classe : le repli, pas son identifiant', async () => {
		const sortie = await distribuer({ id: fiche, version: ficheVersion }, classeId, 1);
		try {
			const ligne = await poserLigne(seanceId, fiche, sortie);
			await sql('delete from public.worksheet_assignment_classes where assignment_id = $1', [
				sortie
			]);
			expect((await fichesCitees(lea, [ligne]))[0].assignment_id).toBe(distRecente);
		} finally {
			await sql('delete from public.worksheet_assignments where id = $1', [sortie]);
		}
	});

	it('sujet d’évaluation encore caché : rien, ni fiche ni distribution', async () => {
		// Le sujet est évalué dans la séance FUTURE de la classe : caché jusqu'à elle.
		await sql(
			'update public.class_journal_entries set assessment_worksheet_ids = $2 where id = $1',
			[seanceFutureId, [fiche]]
		);
		try {
			const ligne = await poserLigne(seanceId, fiche, distRecente);
			expect(await fichesCitees(lea, [ligne])).toEqual([]);
		} finally {
			await sql(
				"update public.class_journal_entries set assessment_worksheet_ids = '{}' where id = $1",
				[seanceFutureId]
			);
		}
	});

	it('plus de 500 lignes demandées : refus', async () => {
		const ids = Array.from({ length: 501 }, () => crypto.randomUUID());
		const { error } = await lea.rpc('get_my_journal_homework_worksheets', { p_homework_ids: ids });
		expect(error?.code).toBe(DONNEE_REFUSEE);
	});

	it('rien pour un anonyme', async () => {
		const ligne = await poserLigne(seanceId, fiche, distRecente);
		const { data, error } = await anon.rpc('get_my_journal_homework_worksheets', {
			p_homework_ids: [ligne]
		});
		// Exécution révoquée pour anon : refus explicite
		expect(data).toBeNull();
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
	});
});
