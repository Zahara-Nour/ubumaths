/**
 * « Mon travail » : l'exercice Python cité par un travail à faire (base locale)
 * ============================================================================
 *
 * Modules : src/lib/server/journal-homework-python.ts, journal-add-python.ts, student-inbox.ts
 * (source `python`, lignes du cahier), journal-homework-worksheets.ts (compte du prof).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 9 (points 1 à 6, Q39 à Q42).
 *
 * Aucun accès nouveau (question d'accès tranchée par David, 2026-12-14) : tout passe par les
 * clients CONNECTÉS (RLS). Le décor est posé par `pg` (superutilisateur).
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
import { getStudentWorkInbox } from '#lib/server/student-inbox.ts';
import { countAutoDoneStudents } from '#lib/server/journal-homework-worksheets.ts';
import {
	addPythonExerciseToJournal,
	readAddPythonExerciseForm
} from '#lib/server/journal-add-python.ts';
import type { Database } from '#lib/types/database.ts';
import type { WorkItem } from '#lib/types/student-inbox.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-python-cites-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let adminId: string;
let leaId: string;
let lea: SupabaseClient<Database>;
let hugoId: string;

/** Classe de Léa et Hugo, sans emploi du temps */
let classeId: string;
let today: string;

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

async function connecte(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

function isoPlus(days: number): string {
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * 86_400_000).toISOString().slice(0, 10);
}

async function nouvelExercice(
	options: { auteur?: string; public?: boolean } = {}
): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.python_exercises (title, solution_code, validation_config, author_id, is_public)
			 values ($1, 'print(1)', '{}'::jsonb, $2, $3) returning id`,
			[`Python ${RUN}`, options.auteur ?? profId, options.public ?? true]
		)
	).id;
}

/** Un essai, posé par `pg` (décor) */
async function essai(exerciceId: string, eleveId: string, juste: boolean): Promise<void> {
	await sql(
		`insert into public.python_exercise_submissions
		   (exercise_id, student_id, code, validation_result, is_correct, attempt_number)
		 values ($1, $2, 'print(1)', '{}'::jsonb, $3, 1)`,
		[exerciceId, eleveId, juste]
	);
}

function cite(exerciceId: string, texte = ''): string {
	return `${texte}[[python_exercise:${exerciceId}|Python ${RUN}]]`;
}

/** Une ligne du cahier, séance d'hier non publiée, échéance dans 3 jours */
async function ligne(content: string): Promise<{ id: string; entryDate: string }> {
	const entry = await un<{ id: string; entry_date: string }>(
		`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
		 values ($1, current_date - 1, 'Brouillon', false)
		 returning id, to_char(entry_date, 'YYYY-MM-DD') as entry_date`,
		[classeId]
	);
	const hw = await un<{ id: string }>(
		`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
		 values ($1, $2, current_date + 3, 0) returning id`,
		[entry.id, content]
	);
	return { id: hw.id, entryDate: entry.entry_date };
}

/** Toutes les cartes de « Mon travail » de Léa */
async function cartes(): Promise<WorkItem[]> {
	const inbox = await getStudentWorkInbox(lea as never, leaId);
	return [
		...inbox.late,
		...inbox.thisWeek,
		...inbox.later,
		...inbox.noDeadline,
		...inbox.doneRecently
	];
}

async function carteDe(homeworkId: string): Promise<WorkItem | undefined> {
	return (await cartes()).find((c) => c.source === 'homework' && c.itemId === homeworkId);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	today = (await un<{ d: string }>(`select to_char(current_date, 'YYYY-MM-DD') as d`)).d;

	const p = await TestData.profile().withRole('teacher').create();
	const a = await TestData.profile().withRole('admin').create();
	const l = await TestData.profile().withRole('student').create();
	const h = await TestData.profile().withRole('student').create();
	profId = p.id;
	adminId = a.id;
	leaId = l.id;
	hugoId = h.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($1, $3, now() - interval '30 days')`,
		[classeId, leaId, hugoId]
	);

	prof = await connecte(p.email);
	lea = await connecte(l.email);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
	await sql('delete from public.python_exercise_submissions where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
	await sql('delete from public.python_exercise_assignments where assigned_by = any($1::uuid[])', [
		[profId, adminId]
	]);
	await sql('delete from public.python_exercises where author_id = any($1::uuid[])', [
		[profId, adminId]
	]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
});

// ============================================================================
// TESTS — « Mon travail » de l'élève
// ============================================================================

describe('« Mon travail » de l’élève', () => {
	it('point 1 : ligne qui ne fait que citer un exercice public : lien, pas de case, à faire', async () => {
		const exo = await nouvelExercice();
		const { id } = await ligne(cite(exo));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedPython: {
				automatic: true,
				notOpen: false,
				solved: 0,
				total: 1,
				links: { [exo]: `/python-exercises/${exo}` }
			}
		});
	});

	it('Q39 : un essai faux ne fait rien ; un essai juste, rendu sous sa session sans affectation, fait la ligne', async () => {
		const exo = await nouvelExercice();
		const { id } = await ligne(cite(exo));
		await essai(exo, leaId, false);
		expect(await carteDe(id)).toMatchObject({ status: 'todo', citedPython: { solved: 0 } });

		// Sous la RLS de Léa : exercice public, pas d'affectation (policy « insert_public »)
		const { error } = await lea.from('python_exercise_submissions').insert({
			exercise_id: exo,
			assignment_id: null,
			student_id: leaId,
			code: 'print(1)',
			validation_result: {},
			is_correct: true,
			attempt_number: 2
		});
		expect(error).toBeNull();

		const carte = await carteDe(id);
		expect(carte).toMatchObject({ status: 'done', citedPython: { solved: 1, total: 1 } });
		expect(carte?.doneAt).not.toBeNull();
	});

	it('Q40 : exercice privé non donné : lien inerte, « pas encore ouvert »', async () => {
		const exo = await nouvelExercice({ public: false });
		const { id } = await ligne(cite(exo));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			citedPython: { notOpen: true, links: { [exo]: null } }
		});
	});

	it('exercice privé donné à la classe : ouvert, lien direct', async () => {
		const exo = await nouvelExercice({ public: false });
		await sql(
			`insert into public.python_exercise_assignments (exercise_id, class_id, assigned_by)
			 values ($1, $2, $3)`,
			[exo, classeId, profId]
		);
		const { id } = await ligne(cite(exo));

		expect(await carteDe(id)).toMatchObject({
			citedPython: { notOpen: false, links: { [exo]: `/python-exercises/${exo}` } }
		});
	});

	it('ligne mixte : la coche décide, la carte dit « réussi »', async () => {
		const exo = await nouvelExercice();
		const { id } = await ligne(cite(exo, 'Finir puis '));
		await essai(exo, leaId, true);

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedPython: { automatic: false, solved: 1, total: 1 }
		});
	});

	it('point 5 : affectation à la classe hors de « Mon travail » ; à son nom, « fait » au premier essai juste', async () => {
		const aLaClasse = await nouvelExercice({ public: false });
		const aSonNom = await nouvelExercice({ public: false });
		await sql(
			`insert into public.python_exercise_assignments (exercise_id, class_id, assigned_by)
			 values ($1, $2, $3)`,
			[aLaClasse, classeId, profId]
		);
		await sql(
			`insert into public.python_exercise_assignments (exercise_id, student_id, assigned_by)
			 values ($1, $2, $3)`,
			[aSonNom, leaId, profId]
		);
		await essai(aSonNom, leaId, false);

		let python = (await cartes()).filter((c) => c.source === 'python');
		expect(python.map((c) => [c.itemId, c.status])).toEqual([[aSonNom, 'todo']]);

		await essai(aSonNom, leaId, true);
		python = (await cartes()).filter((c) => c.source === 'python');
		expect(python.map((c) => [c.itemId, c.status])).toEqual([[aSonNom, 'done']]);
	});
});

// ============================================================================
// TESTS — prof
// ============================================================================

describe('Prof : compte de la ligne', () => {
	it('point 3 : « 1 / 2 » : seuls les élèves qui l’ont réussi sont comptés', async () => {
		const exo = await nouvelExercice();
		const { id, entryDate } = await ligne(cite(exo));
		await essai(exo, hugoId, true);
		await essai(exo, leaId, false);

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(exo), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({ [id]: 1 });
	});
});

// ============================================================================
// TESTS — raccourci « Ajouter au cahier de texte »
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	it('séance créée, ligne qui ne fait que citer, aucune affectation', async () => {
		const exo = await nouvelExercice();

		const form = await readAddPythonExerciseForm(prof as never, {
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(form).toMatchObject({ entryDate: today, open: true, alreadyCited: [] });
		if (!form) throw new Error('formulaire attendu');

		const result = await addPythonExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: exo,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: ''
		});
		expect(result).toMatchObject({ ok: true, entryDate: today });

		const lignes = await sql<{ content: string }>(
			`select h.content from public.journal_entry_homework h
			 join public.class_journal_entries e on e.id = h.entry_id
			 where e.class_id = $1`,
			[classeId]
		);
		expect(lignes).toEqual([{ content: `[[python_exercise:${exo}|Python ${RUN}]]` }]);
		expect(
			await sql('select id from public.python_exercise_assignments where exercise_id = $1', [exo])
		).toEqual([]);

		const again = await readAddPythonExerciseForm(prof as never, {
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(again?.alreadyCited).toEqual([{ entryDate: today, dueDate: isoPlus(3) }]);
	});

	it('Q40 : son exercice privé non donné : le dialogue le dit, la ligne s’écrit', async () => {
		const exo = await nouvelExercice({ public: false });
		const form = await readAddPythonExerciseForm(prof as never, {
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(form?.open).toBe(false);

		const result = await addPythonExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: exo,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: 'questions 1 et 2'
		});
		expect(result).toMatchObject({ ok: true });
	});

	it('exercice privé d’un autre : refusé, ni séance ni ligne', async () => {
		const priveAdmin = await nouvelExercice({ auteur: adminId, public: false });
		expect(
			await readAddPythonExerciseForm(prof as never, {
				classId: classeId,
				exerciseId: priveAdmin,
				today
			})
		).toBeNull();
		const result = await addPythonExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: priveAdmin,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: ''
		});
		expect(result).toMatchObject({ ok: false, status: 404 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
	});
});
