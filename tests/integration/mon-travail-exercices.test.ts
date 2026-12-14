/**
 * « Mon travail » : l'exercice cité par un travail à faire, ou publié dans un chapitre (base locale)
 * ==================================================================================================
 *
 * Modules : src/lib/server/journal-homework-exercises.ts, journal-add-exercise.ts,
 * student-inbox.ts (source `exercise`, lignes du cahier), journal-homework-worksheets.ts (compte du
 * prof), chapters-publication.ts (publier = ouvrir).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 8 (points 1 à 6, Q34 à Q38).
 *
 * Aucun accès nouveau (question d'accès tranchée par David, 2026-12-14) : tout passe par les
 * clients CONNECTÉS (RLS). Le décor est posé par `pg` (superutilisateur), les vérifications
 * d'écriture aussi : un refus RLS rendrait zéro ligne sans erreur.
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
import {
	openExerciseToClass,
	readClassExerciseStates
} from '#lib/server/journal-homework-exercises.ts';
import { countAutoDoneStudents } from '#lib/server/journal-homework-worksheets.ts';
import { addExerciseToJournal, readAddExerciseForm } from '#lib/server/journal-add-exercise.ts';
import { markExerciseAsComplete, studentHasAccess } from '#lib/server/exercise-assignments.ts';
import { setContentPublication } from '#lib/server/chapters-publication.ts';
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

const RUN = `itest-exercices-cites-${Date.now().toString(36)}`;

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
let classeInactiveId: string;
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
	const auteur = options.auteur ?? profId;
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, $3) returning id`,
		[`Exercice ${RUN}`, auteur, options.public ?? false]
	);
	await sql(
		`insert into public.exercise_versions (exercise_id, number, created_by) values ($1, 1, $2)`,
		[e.id, auteur]
	);
	return e.id;
}

async function ouvrirALaClasse(exerciceId: string, actif = true): Promise<void> {
	await sql(
		`insert into public.exercise_assignments
		   (exercise_id, assigned_to_type, class_id, assigned_by, is_active)
		 values ($1, 'class', $2, $3, $4)`,
		[exerciceId, classeId, profId, actif]
	);
}

async function completer(exerciceId: string, eleveId: string): Promise<void> {
	await sql(
		`insert into public.exercise_completions (exercise_id, student_id, completed_at)
		 values ($1, $2, now())`,
		[exerciceId, eleveId]
	);
}

function cite(exerciceId: string, texte = ''): string {
	return `${texte}[[exercise:${exerciceId}|Exercice ${RUN}]]`;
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

/** Toutes les cartes de « Mon travail » de l'élève */
async function cartes(client: SupabaseClient<Database>, eleveId: string): Promise<WorkItem[]> {
	const inbox = await getStudentWorkInbox(client as never, eleveId);
	return [
		...inbox.late,
		...inbox.thisWeek,
		...inbox.later,
		...inbox.noDeadline,
		...inbox.doneRecently
	];
}

async function carteDe(homeworkId: string): Promise<WorkItem | undefined> {
	return (await cartes(lea, leaId)).find((c) => c.source === 'homework' && c.itemId === homeworkId);
}

async function affectationsDe(
	exerciceId: string
): Promise<{ class_id: string | null; is_active: boolean; optional_deadline: string | null }[]> {
	return sql(
		'select class_id, is_active, optional_deadline from public.exercise_assignments where exercise_id = $1',
		[exerciceId]
	);
}

/** Un chapitre visible de la classe, avec une ligne qui range l'exercice (non publiée) */
async function rangeDansUnChapitre(
	exerciceId: string,
	options: { masque?: boolean } = {}
): Promise<string> {
	const chapitre = await un<{ id: string }>(
		`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, true) returning id`,
		[classeId, `Chapitre ${RUN}`]
	);
	return (
		await un<{ id: string }>(
			`insert into public.chapter_exercises (chapter_id, exercise_id, hidden) values ($1, $2, $3) returning id`,
			[chapitre.id, exerciceId, options.masque ?? false]
		)
	).id;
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
	classeInactiveId = ((await TestData.class().create()) as { id: string }).id;
	await sql('update public.classes set is_active = false where id = $1', [classeInactiveId]);
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($1, $3, now() - interval '30 days')`,
		[classeId, leaId, hugoId]
	);

	prof = await connecte(p.email);
	lea = await connecte(l.email);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, classeInactiveId]
	]);
	await sql('delete from public.class_chapters where class_id = any($1::uuid[])', [
		[classeId, classeInactiveId]
	]);
	await sql('delete from public.exercise_completions where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
	await sql('delete from public.exercise_assignments where assigned_by = any($1::uuid[])', [
		[profId, adminId]
	]);
	await sql('delete from public.exercises where created_by = any($1::uuid[])', [[profId, adminId]]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, classeInactiveId]
	]);
	await sql('delete from public.class_chapters where class_id = any($1::uuid[])', [
		[classeId, classeInactiveId]
	]);
});

// ============================================================================
// TESTS — « Mon travail » de l'élève
// ============================================================================

describe('« Mon travail » de l’élève', () => {
	it('Q36 : l’affectation à la classe n’y entre pas, celle à son nom oui', async () => {
		const aLaClasse = await nouvelExercice();
		const aSonNom = await nouvelExercice();
		await ouvrirALaClasse(aLaClasse);
		await sql(
			`insert into public.exercise_assignments (exercise_id, assigned_to_type, student_id, assigned_by)
			 values ($1, 'student', $2, $3)`,
			[aSonNom, leaId, profId]
		);

		const exercices = (await cartes(lea, leaId)).filter((c) => c.source === 'exercise');
		expect(exercices.map((c) => c.itemId)).toEqual([aSonNom]);
		// Ouvert quand même : l'élève l'atteint
		expect(await studentHasAccess(lea as never, aLaClasse, leaId)).toBe(true);
	});

	it('point 1 : ligne qui ne fait que citer un exercice ouvert : lien, pas de case, à faire', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedExercises: {
				automatic: true,
				notOpen: false,
				done: 0,
				total: 1,
				links: { [exo]: `/dashboard/student/exercises/${exo}` }
			}
		});
	});

	it('Q34 : marqué « complété » par l’élève (sous sa session) : la ligne est « faite », sans coche', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo));

		const marque = await markExerciseAsComplete(lea as never, exo, leaId);
		expect(marque.error).toBeNull();

		const carte = await carteDe(id);
		expect(carte).toMatchObject({ status: 'done', citedExercises: { done: 1, total: 1 } });
		expect(carte?.doneAt).not.toBeNull();
	});

	it('point 1 : exercice pas encore ouvert : lien inerte, « pas encore ouvert », jamais « fait »', async () => {
		const exo = await nouvelExercice();
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			citedExercises: { notOpen: true, links: { [exo]: null } }
		});
	});

	it('point 6 : exercice public d’un autre : ouvert à tous, lien direct', async () => {
		const exo = await nouvelExercice({ auteur: adminId, public: true });
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({ citedExercises: { notOpen: false } });
	});

	it('affectation de classe désactivée : pas ouvert', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo, false);
		const { id } = await ligne(cite(exo));

		expect(await carteDe(id)).toMatchObject({ citedExercises: { notOpen: true } });
	});

	it('Q34 : ligne mixte : la coche décide, la carte dit « 1 / 1 »', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo, 'Questions 1 et 2 : '));
		await completer(exo, leaId);

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedExercises: { automatic: false, done: 1, total: 1 }
		});
	});
});

// ============================================================================
// TESTS — prof
// ============================================================================

describe('Prof : compte et état dans l’éditeur', () => {
	it('point 3 : « 1 / 2 » : seuls les élèves qui l’ont complété sont comptés', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo);
		const { id, entryDate } = await ligne(cite(exo));
		await completer(exo, hugoId);

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(exo), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({ [id]: 1 });
	});

	it('point 3 : ouvert, pas encore ouvert (même public, Q35), public d’un autre, illisible', async () => {
		const ouvert = await nouvelExercice();
		await ouvrirALaClasse(ouvert);
		const ferme = await nouvelExercice();
		const sienPublic = await nouvelExercice({ public: true });
		const publicAdmin = await nouvelExercice({ auteur: adminId, public: true });
		const privéAdmin = await nouvelExercice({ auteur: adminId });

		const etats = await readClassExerciseStates(prof as never, profId, classeId, [
			ouvert,
			ferme,
			sienPublic,
			publicAdmin,
			privéAdmin
		]);
		expect(etats).toEqual({
			[ouvert]: 'open',
			[ferme]: 'closed',
			[sienPublic]: 'closed',
			[publicAdmin]: 'public',
			[privéAdmin]: 'unknown'
		});
	});

	it('Q35 : « L’ouvrir à la classe » : affectation à la classe sans date, idempotente', async () => {
		const exo = await nouvelExercice({ public: true });

		expect(await openExerciseToClass(prof as never, profId, classeId, exo)).toEqual({
			ok: true,
			created: true
		});
		expect(await openExerciseToClass(prof as never, profId, classeId, exo)).toEqual({
			ok: true,
			created: false
		});
		expect(await affectationsDe(exo)).toEqual([
			{ class_id: classeId, is_active: true, optional_deadline: null }
		]);
	});

	it('affectation de la classe posée par un autre compte : pas « ouvert » à tort (audit)', async () => {
		const exo = await nouvelExercice();
		await sql(
			`insert into public.exercise_assignments (exercise_id, assigned_to_type, class_id, assigned_by)
			 values ($1, 'class', $2, $3)`,
			[exo, classeId, adminId]
		);

		expect(await openExerciseToClass(prof as never, profId, classeId, exo)).toMatchObject({
			ok: false,
			status: 500
		});
	});

	it('affectation de la classe désactivée : rouverte, pas doublée', async () => {
		const exo = await nouvelExercice();
		// La forme réelle : posée avec une date et des notes (ancien onglet « Classes »), puis retirée
		await sql(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, class_id, assigned_by, is_active, optional_deadline, notes)
			 values ($1, 'class', $2, $3, false, now() - interval '20 days', 'Ancienne consigne')`,
			[exo, classeId, profId]
		);

		expect(await openExerciseToClass(prof as never, profId, classeId, exo)).toEqual({
			ok: true,
			created: true
		});
		expect(await affectationsDe(exo)).toEqual([
			{ class_id: classeId, is_active: true, optional_deadline: null }
		]);
	});

	it('point 6 : privé d’un autre, classe inactive : refusés ; public d’un autre : rien à écrire', async () => {
		const privéAdmin = await nouvelExercice({ auteur: adminId });
		const publicAdmin = await nouvelExercice({ auteur: adminId, public: true });
		const exo = await nouvelExercice();

		expect(await openExerciseToClass(prof as never, profId, classeId, privéAdmin)).toMatchObject({
			ok: false,
			status: 404
		});
		expect(await openExerciseToClass(prof as never, profId, classeInactiveId, exo)).toMatchObject({
			ok: false,
			status: 404
		});
		expect(await openExerciseToClass(prof as never, profId, classeId, publicAdmin)).toEqual({
			ok: true,
			created: false
		});
		for (const id of [privéAdmin, publicAdmin, exo]) expect(await affectationsDe(id)).toEqual([]);
	});
});

// ============================================================================
// TESTS — « Ajouter au cahier de texte » depuis l'exercice (point 4)
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	it('séance créée, ligne qui ne fait que citer, exercice ouvert à la classe', async () => {
		const exo = await nouvelExercice();

		const form = await readAddExerciseForm(prof as never, {
			teacherId: profId,
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(form).toMatchObject({ entryDate: today, open: false, alreadyCited: [] });

		const result = await addExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: exo,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: '',
			openToClass: true
		});
		expect(result).toMatchObject({ ok: true, entryDate: today, opened: true });

		const lignes = await sql<{ content: string }>(
			`select h.content from public.journal_entry_homework h
			 join public.class_journal_entries e on e.id = h.entry_id
			 where e.class_id = $1`,
			[classeId]
		);
		expect(lignes).toEqual([{ content: `[[exercise:${exo}|Exercice ${RUN}]]` }]);
		expect(await affectationsDe(exo)).toEqual([
			{ class_id: classeId, is_active: true, optional_deadline: null }
		]);

		const again = await readAddExerciseForm(prof as never, {
			teacherId: profId,
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(again).toMatchObject({ open: true, alreadyCited: [{ dueDate: isoPlus(3) }] });
	});

	it('exercice public d’un autre : déjà ouvert, la ligne s’écrit sans affectation', async () => {
		const publicAdmin = await nouvelExercice({ auteur: adminId, public: true });
		const form = await readAddExerciseForm(prof as never, {
			teacherId: profId,
			classId: classeId,
			exerciseId: publicAdmin,
			today
		});
		expect(form.open).toBe(true);

		const result = await addExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: publicAdmin,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: 'questions 1 et 2',
			openToClass: true
		});
		expect(result).toMatchObject({ ok: true, opened: false });
		expect(await affectationsDe(publicAdmin)).toEqual([]);
	});

	it('point 6 : exercice privé d’un autre : refusé, ni séance ni ligne', async () => {
		const privéAdmin = await nouvelExercice({ auteur: adminId });
		const result = await addExerciseToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: privéAdmin,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: '',
			openToClass: true
		});
		expect(result).toMatchObject({ ok: false, status: 404 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
	});
});

// ============================================================================
// TESTS — publier dans un chapitre = ouvrir (Q37)
// ============================================================================

describe('Publier un exercice dans un chapitre (Q37)', () => {
	it('publier l’ouvre à la classe (l’élève y accède), sans carte dans « Mon travail »', async () => {
		const exo = await nouvelExercice();
		const rowId = await rangeDansUnChapitre(exo);
		expect(await studentHasAccess(lea as never, exo, leaId)).toBe(false);

		const { error } = await setContentPublication(
			{ contentType: 'exercise', itemId: rowId, published: true, teacherId: profId },
			prof as never
		);
		expect(error).toBeNull();

		expect(await affectationsDe(exo)).toEqual([
			{ class_id: classeId, is_active: true, optional_deadline: null }
		]);
		expect(await studentHasAccess(lea as never, exo, leaId)).toBe(true);
		expect((await cartes(lea, leaId)).filter((c) => c.itemId === exo)).toEqual([]);
	});

	it('dépublier ne ferme rien : l’affectation reste', async () => {
		const exo = await nouvelExercice();
		const rowId = await rangeDansUnChapitre(exo);
		await setContentPublication(
			{ contentType: 'exercise', itemId: rowId, published: true, teacherId: profId },
			prof as never
		);

		const { error } = await setContentPublication(
			{ contentType: 'exercise', itemId: rowId, published: false, teacherId: profId },
			prof as never
		);
		expect(error).toBeNull();
		expect(await affectationsDe(exo)).toEqual([
			{ class_id: classeId, is_active: true, optional_deadline: null }
		]);
	});

	it('ligne masquée : refusée AVANT d’ouvrir, rien n’est publié ni ouvert', async () => {
		const exo = await nouvelExercice();
		const rowId = await rangeDansUnChapitre(exo, { masque: true });

		const { error } = await setContentPublication(
			{ contentType: 'exercise', itemId: rowId, published: true, teacherId: profId },
			prof as never
		);
		expect(error?.message).toMatch(/masqué/);
		expect(await affectationsDe(exo)).toEqual([]);
		expect(
			await sql('select published_at from public.chapter_exercises where id = $1', [rowId])
		).toEqual([{ published_at: null }]);
	});

	it('exercice public d’un autre : publié sans affectation (déjà ouvert à tous)', async () => {
		const publicAdmin = await nouvelExercice({ auteur: adminId, public: true });
		const rowId = await rangeDansUnChapitre(publicAdmin);

		const { error } = await setContentPublication(
			{ contentType: 'exercise', itemId: rowId, published: true, teacherId: profId },
			prof as never
		);
		expect(error).toBeNull();
		expect(await affectationsDe(publicAdmin)).toEqual([]);
	});
});
