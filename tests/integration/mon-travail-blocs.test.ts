/**
 * « Mon travail » : l'exercice Blocs cité par un travail à faire (base locale)
 * ===========================================================================
 *
 * Modules : src/lib/server/journal-homework-blockly.ts, journal-add-blockly.ts,
 * student-inbox.ts (source `blockly`), journal-homework-worksheets.ts (compte du prof).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 4 (points 1 à 13, Q19 à Q21).
 *
 * Aucun accès nouveau (question d'accès tranchée par David, 2026-12-13) : tout passe par les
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
	openBlocklyToClass,
	readClassBlocklyStates
} from '#lib/server/journal-homework-blockly.ts';
import { countAutoDoneStudents } from '#lib/server/journal-homework-worksheets.ts';
import { addBlocklyToJournal, readAddBlocklyForm } from '#lib/server/journal-add-blockly.ts';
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

const RUN = `itest-blocs-cites-${Date.now().toString(36)}`;
const DEPART = { blocks: { languageVersion: 0, blocks: [] } };
const VERDICT = { reussi: true, etape: 'cas', cas: [{ reussi: true, cache: false }] };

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
	options: { auteur?: string; public?: boolean; archive?: boolean } = {}
): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.blockly_exercises (author_id, title, is_public, starter, archived_at)
			 values ($1, $2, $3, $4, case when $5 then now() else null end) returning id`,
			[
				options.auteur ?? profId,
				`Blocs ${RUN}`,
				options.public ?? false,
				DEPART,
				options.archive ?? false
			]
		)
	).id;
}

async function ouvrirALaClasse(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.blockly_exercise_assignments (exercise_id, class_id, assigned_by)
			 values ($1, $2, $3) returning id`,
			[exerciceId, classeId, profId]
		)
	).id;
}

async function reussir(exerciceId: string, eleveId: string, affectationId: string): Promise<void> {
	await sql(
		`insert into public.blockly_exercise_attempts
		   (assignment_id, attempt_number, exercise_id, exercise_updated_at, is_correct, is_late, program, student_id, verdict)
		 values ($1, 1, $2, now(), true, false, $3, $4, $5)`,
		[affectationId, exerciceId, DEPART, eleveId, VERDICT]
	);
}

function cite(exerciceId: string, texte = ''): string {
	return `${texte}[[blockly_exercise:${exerciceId}|Blocs ${RUN}]]`;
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

async function affectationsDe(exerciceId: string): Promise<{ class_id: string | null }[]> {
	return sql('select class_id from public.blockly_exercise_assignments where exercise_id = $1', [
		exerciceId
	]);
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
	await sql('delete from public.blockly_exercise_attempts where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
	await sql('delete from public.blockly_exercise_assignments where assigned_by = $1', [profId]);
	await sql('delete from public.blockly_exercises where author_id = any($1::uuid[])', [
		[profId, adminId]
	]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, classeInactiveId]
	]);
});

// ============================================================================
// TESTS — « Mon travail » de l'élève
// ============================================================================

describe('« Mon travail » de l’élève', () => {
	it('Q20 : l’affectation à la classe n’y entre pas, celle à son nom oui', async () => {
		const aLaClasse = await nouvelExercice();
		const aSonNom = await nouvelExercice();
		await ouvrirALaClasse(aLaClasse);
		await sql(
			`insert into public.blockly_exercise_assignments (exercise_id, student_id, assigned_by)
			 values ($1, $2, $3)`,
			[aSonNom, leaId, profId]
		);

		const blocs = (await cartes(lea, leaId)).filter((c) => c.source === 'blockly');
		expect(blocs.map((c) => c.itemId)).toEqual([aSonNom]);
	});

	it('point 2 : ligne qui ne fait que citer un exercice ouvert : lien, pas de case, à faire', async () => {
		const exo = await nouvelExercice();
		await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedBlocks: {
				automatic: true,
				notOpen: false,
				solved: 0,
				total: 1,
				links: { [exo]: `/blocs/exercices/${exo}` }
			}
		});
	});

	it('point 2 : un essai réussi la rend « faite », sans coche', async () => {
		const exo = await nouvelExercice();
		const affectation = await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo));
		await reussir(exo, leaId, affectation);

		const carte = await carteDe(id);
		expect(carte).toMatchObject({ status: 'done', citedBlocks: { solved: 1, total: 1 } });
		expect(carte?.doneAt).not.toBeNull();
	});

	it('point 9 : exercice pas encore ouvert : lien inerte, « pas encore ouvert »', async () => {
		const exo = await nouvelExercice({ public: true });
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			citedBlocks: { notOpen: true, links: { [exo]: null } }
		});
	});

	it('point 3 : ligne mixte : la coche décide, la carte dit « réussi »', async () => {
		const exo = await nouvelExercice();
		const affectation = await ouvrirALaClasse(exo);
		const { id } = await ligne(cite(exo, 'Faire puis l’adapter pour la table de 9 : '));
		await reussir(exo, leaId, affectation);

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedBlocks: { automatic: false, solved: 1, total: 1 }
		});
	});

	it('point 10 : réussi avant la ligne (à son nom) : « fait » tout de suite', async () => {
		const exo = await nouvelExercice();
		const aSonNom = (
			await un<{ id: string }>(
				`insert into public.blockly_exercise_assignments (exercise_id, student_id, assigned_by)
				 values ($1, $2, $3) returning id`,
				[exo, leaId, profId]
			)
		).id;
		await reussir(exo, leaId, aSonNom);
		const { id } = await ligne(cite(exo));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({ status: 'done', citedBlocks: { notOpen: false } });
	});
});

// ============================================================================
// TESTS — prof
// ============================================================================

describe('Prof : compte et état dans l’éditeur', () => {
	it('point 5 : « 1 / 2 » : seuls les élèves qui ont réussi sont comptés', async () => {
		const exo = await nouvelExercice();
		const affectation = await ouvrirALaClasse(exo);
		const { id, entryDate } = await ligne(cite(exo));
		await reussir(exo, hugoId, affectation);

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(exo), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({ [id]: 1 });
	});

	it('points 6 et 11 : ouvert, pas encore ouvert, archivé, illisible', async () => {
		const ouvert = await nouvelExercice();
		await ouvrirALaClasse(ouvert);
		const ferme = await nouvelExercice();
		const archive = await nouvelExercice({ archive: true });
		const privéAdmin = await nouvelExercice({ auteur: adminId });

		const etats = await readClassBlocklyStates(prof as never, classeId, [
			ouvert,
			ferme,
			archive,
			privéAdmin
		]);
		expect(etats).toEqual({
			[ouvert]: 'open',
			[ferme]: 'closed',
			[archive]: 'archived',
			[privéAdmin]: 'unknown'
		});
	});

	it('« L’ouvrir à la classe » : affectation sans date ni essais, idempotente', async () => {
		const exo = await nouvelExercice({ auteur: adminId, public: true });

		expect(await openBlocklyToClass(prof as never, profId, classeId, exo)).toEqual({
			ok: true,
			created: true
		});
		expect(await openBlocklyToClass(prof as never, profId, classeId, exo)).toEqual({
			ok: true,
			created: false
		});
		const lignes = await sql<{ due_date: string | null; max_attempts: number | null }>(
			'select due_date, max_attempts from public.blockly_exercise_assignments where exercise_id = $1',
			[exo]
		);
		expect(lignes).toEqual([{ due_date: null, max_attempts: null }]);
	});

	it('point 11 et 13 : archivé, privé d’un autre, classe inactive : refusés, rien d’écrit', async () => {
		const archive = await nouvelExercice({ archive: true });
		const privéAdmin = await nouvelExercice({ auteur: adminId });
		const exo = await nouvelExercice();

		expect(await openBlocklyToClass(prof as never, profId, classeId, archive)).toMatchObject({
			ok: false,
			status: 409
		});
		expect(await openBlocklyToClass(prof as never, profId, classeId, privéAdmin)).toMatchObject({
			ok: false,
			status: 404
		});
		expect(await openBlocklyToClass(prof as never, profId, classeInactiveId, exo)).toMatchObject({
			ok: false,
			status: 404
		});
		for (const id of [archive, privéAdmin, exo]) expect(await affectationsDe(id)).toEqual([]);
	});
});

// ============================================================================
// TESTS — « Ajouter au cahier de texte » depuis l'exercice (point 7)
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	it('séance créée, ligne qui ne fait que citer, exercice ouvert à la classe', async () => {
		const exo = await nouvelExercice();

		const form = await readAddBlocklyForm(prof as never, {
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(form).toMatchObject({ entryDate: today, open: false, alreadyCited: [] });

		const result = await addBlocklyToJournal(prof as never, profId, {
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
		expect(lignes).toEqual([{ content: `[[blockly_exercise:${exo}|Blocs ${RUN}]]` }]);
		expect(await affectationsDe(exo)).toEqual([{ class_id: classeId }]);

		const again = await readAddBlocklyForm(prof as never, {
			classId: classeId,
			exerciseId: exo,
			today
		});
		expect(again).toMatchObject({ open: true, alreadyCited: [{ dueDate: isoPlus(3) }] });
	});

	it('point 13 : exercice privé d’un autre : refusé, ni séance ni ligne', async () => {
		const privéAdmin = await nouvelExercice({ auteur: adminId });
		const result = await addBlocklyToJournal(prof as never, profId, {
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

	it('point 11 et 12 : archivé à ouvrir : refusé, ni séance ni ligne ni affectation', async () => {
		const archive = await nouvelExercice({ archive: true });
		const result = await addBlocklyToJournal(prof as never, profId, {
			classId: classeId,
			exerciseId: archive,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: '',
			openToClass: true
		});
		expect(result).toMatchObject({ ok: false, status: 409 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
		expect(await affectationsDe(archive)).toEqual([]);
	});
});
