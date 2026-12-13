/**
 * « Ajouter au cahier de texte » depuis la page d'une fiche (base locale)
 * ======================================================================
 *
 * Module : src/lib/server/journal-add-worksheet.ts (aucune migration).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md (Q5, Q5 bis)
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 3 (points 1 à 14, Q18 tout ou rien).
 *
 * Aucun accès nouveau : le prof écrit dans le cahier de SA classe et distribue à SA classe,
 * par ses propres droits (client CONNECTÉ, RLS). Le décor est posé par `pg` (superutilisateur),
 * les vérifications aussi : un refus RLS rendrait zéro ligne sans erreur.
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
import {
	addWorksheetToJournal,
	readAddWorksheetForm,
	type AddWorksheetInput
} from '#lib/server/journal-add-worksheet.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-raccourci-${Date.now().toString(36)}`;

const MS_PER_DAY = 86_400_000;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let eleveId: string;
let eleve: SupabaseClient<Database>;

/** Classe sans emploi du temps */
let classeId: string;
/** Classe qui a cours le jour d'aujourd'hui + 2 seulement */
let classeEdtId: string;
let classeInactiveId: string;

let today: string;

// ============================================================================
// FUNCTIONS
// ============================================================================

function isoPlus(days: number): string {
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * MS_PER_DAY).toISOString().slice(0, 10);
}

function weekdayOf(iso: string): number {
	return new Date(`${iso}T00:00:00Z`).getUTCDay();
}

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

/** Une fiche publiée d'un exercice (type au choix) */
async function nouvelleFiche(type = 'worksheet', titre = `Fiche ${RUN}`): Promise<string> {
	const exo = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[RUN, profId]
	);
	const exoVersion = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[exo.id, profId]
	);
	const id = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, $2, 'draft', $3) returning id`,
			[titre, type, profId]
		)
	).id;
	await sql(
		`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, 0, 2)`,
		[id, exo.id, exoVersion.id]
	);
	await sql(`update public.worksheets set status = 'published' where id = $1`, [id]);
	return id;
}

/** Une distribution active de la fiche à la classe */
async function distribuer(worksheetId: string, classe: string, jours: number): Promise<string> {
	const version = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1 order by number desc limit 1',
		[worksheetId]
	);
	const affectation = (
		await un<{ id: string }>(
			`insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, created_by, status, available_from)
			 values ($1, $2, $3, 'active', now() - make_interval(days => $4)) returning id`,
			[worksheetId, version.id, profId, jours]
		)
	).id;
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation, classe]
	);
	return affectation;
}

async function distributionsDe(worksheetId: string, classe: string): Promise<string[]> {
	const rows = await sql<{ id: string }>(
		`select a.id from public.worksheet_assignments a
		 join public.worksheet_assignment_classes c on c.assignment_id = a.id
		 where a.worksheet_id = $1 and c.class_id = $2 and a.status = 'active'`,
		[worksheetId, classe]
	);
	return rows.map((r) => r.id);
}

async function seancesDe(
	classe: string
): Promise<
	{ id: string; entry_date: string; is_published: boolean; lesson_content: string | null }[]
> {
	return sql(
		`select id, to_char(entry_date, 'YYYY-MM-DD') as entry_date, is_published, lesson_content
		 from public.class_journal_entries where class_id = $1 order by entry_date`,
		[classe]
	);
}

async function lignesDe(
	entryId: string
): Promise<{ id: string; content: string; due_date: string | null; display_order: number }[]> {
	return sql(
		`select id, content, to_char(due_date, 'YYYY-MM-DD') as due_date, display_order
		 from public.journal_entry_homework where entry_id = $1 order by display_order`,
		[entryId]
	);
}

async function liensDe(
	homeworkId: string
): Promise<{ worksheet_id: string; assignment_id: string | null }[]> {
	return sql(
		'select worksheet_id, assignment_id from public.journal_homework_worksheets where homework_id = $1',
		[homeworkId]
	);
}

function entree(
	overrides: Partial<AddWorksheetInput> & { worksheetId: string }
): AddWorksheetInput {
	return {
		classId: classeId,
		entryDate: today,
		dueDate: isoPlus(3),
		extraText: '',
		assignmentId: null,
		openToClass: false,
		...overrides
	};
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	today = (await un<{ d: string }>(`select to_char(current_date, 'YYYY-MM-DD') as d`)).d;

	const p = await TestData.profile().withRole('teacher').create();
	const e = await TestData.profile().withRole('student').create();
	profId = p.id;
	eleveId = e.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	classeEdtId = ((await TestData.class().create()) as { id: string }).id;
	classeInactiveId = ((await TestData.class().create()) as { id: string }).id;
	await sql('update public.classes set is_active = false where id = $1', [classeInactiveId]);
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days')`,
		[classeId, eleveId]
	);
	await sql(
		'insert into public.class_schedules (class_id, day_of_week, start_time, end_time) values ($1, $2, $3, $4)',
		[classeEdtId, weekdayOf(isoPlus(2)), '08:00', '09:00']
	);

	prof = await connecte(p.email);
	eleve = await connecte(e.email);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, classeEdtId, classeInactiveId]
	]);
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = any($1::uuid[])', [
		[classeId, classeEdtId, classeInactiveId]
	]);
});

// ============================================================================
// TESTS
// ============================================================================

describe('Nominal (points 1 à 7)', () => {
	it('séance absente : créée non publiée et vide, la ligne ne fait que citer la fiche', async () => {
		const fiche = await nouvelleFiche();
		const dist = await distribuer(fiche, classeId, 2);

		const result = await addWorksheetToJournal(prof, profId, entree({ worksheetId: fiche }));
		expect(result).toMatchObject({
			ok: true,
			entryDate: today,
			dueDate: isoPlus(3),
			opened: false
		});

		const seances = await seancesDe(classeId);
		expect(seances).toHaveLength(1);
		expect(seances[0]).toMatchObject({
			entry_date: today,
			is_published: false,
			lesson_content: null
		});
		const lignes = await lignesDe(seances[0].id);
		expect(lignes).toHaveLength(1);
		expect(lignes[0].content).toBe(`[[worksheet:${fiche}|Fiche ${RUN}]]`);
		expect(lignes[0].due_date).toBe(isoPlus(3));
		expect(await liensDe(lignes[0].id)).toEqual([{ worksheet_id: fiche, assignment_id: dist }]);
	});

	it('séance existante : la ligne s’ajoute à la fin, l’ancienne garde son id et sa coche', async () => {
		const fiche = await nouvelleFiche();
		const seance = await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
			 values ($1, $2, 'Cours fait', true) returning id`,
			[classeId, today]
		);
		const ancienne = await un<{ id: string }>(
			`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
			 values ($1, 'Exercices 12 et 13 p. 45', $2, 0) returning id`,
			[seance.id, isoPlus(1)]
		);
		await sql(
			'insert into public.journal_homework_completions (homework_id, student_id) values ($1, $2)',
			[ancienne.id, eleveId]
		);

		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, extraText: 'Faire les ex. 1 à 3' })
		);
		expect(result).toMatchObject({ ok: true, entryId: seance.id });

		const lignes = await lignesDe(seance.id);
		expect(lignes.map((l) => [l.display_order, l.content])).toEqual([
			[0, 'Exercices 12 et 13 p. 45'],
			[1, `[[worksheet:${fiche}|Fiche ${RUN}]]\nFaire les ex. 1 à 3`]
		]);
		expect(lignes[0].id).toBe(ancienne.id);
		expect(
			await sql('select 1 from public.journal_homework_completions where homework_id = $1', [
				ancienne.id
			])
		).toHaveLength(1);
		const seanceApres = await un<{ lesson_content: string; is_published: boolean }>(
			'select lesson_content, is_published from public.class_journal_entries where id = $1',
			[seance.id]
		);
		expect(seanceApres).toEqual({ lesson_content: 'Cours fait', is_published: true });
	});

	it('plusieurs distributions : celle choisie par le prof est retenue', async () => {
		const fiche = await nouvelleFiche();
		const ancienne = await distribuer(fiche, classeId, 20);
		await distribuer(fiche, classeId, 2);

		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, assignmentId: ancienne })
		);
		expect(result.ok).toBe(true);
		const [seance] = await seancesDe(classeId);
		const [ligne] = await lignesDe(seance.id);
		expect(await liensDe(ligne.id)).toEqual([{ worksheet_id: fiche, assignment_id: ancienne }]);
	});

	it('« L’ouvrir à la classe » : distribution créée, retenue par la ligne', async () => {
		const fiche = await nouvelleFiche();
		expect(await distributionsDe(fiche, classeId)).toEqual([]);

		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, openToClass: true })
		);
		expect(result).toMatchObject({ ok: true, opened: true });

		const dists = await distributionsDe(fiche, classeId);
		expect(dists).toHaveLength(1);
		const [seance] = await seancesDe(classeId);
		const [ligne] = await lignesDe(seance.id);
		expect(await liensDe(ligne.id)).toEqual([{ worksheet_id: fiche, assignment_id: dists[0] }]);
	});

	it('case décochée : la ligne est écrite, la fiche n’est pas ouverte', async () => {
		const fiche = await nouvelleFiche();
		const result = await addWorksheetToJournal(prof, profId, entree({ worksheetId: fiche }));
		expect(result).toMatchObject({ ok: true, opened: false });
		expect(await distributionsDe(fiche, classeId)).toEqual([]);
		const [seance] = await seancesDe(classeId);
		const [ligne] = await lignesDe(seance.id);
		expect(await liensDe(ligne.id)).toEqual([{ worksheet_id: fiche, assignment_id: null }]);
	});
});

describe('Emploi du temps (points 2, 3, 11, 14)', () => {
	it('échéance vide : le prochain cours', async () => {
		const fiche = await nouvelleFiche();
		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, classId: classeEdtId, dueDate: null })
		);
		expect(result).toMatchObject({ ok: true, dueDate: isoPlus(2) });
	});

	it('échéance hors des jours de cours : refusée, rien n’est écrit', async () => {
		const fiche = await nouvelleFiche();
		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, classId: classeEdtId, dueDate: isoPlus(3) })
		);
		expect(result).toMatchObject({ ok: false, status: 400 });
		expect(await seancesDe(classeEdtId)).toEqual([]);
	});

	it('sans emploi du temps, échéance vide : refusée (point 11)', async () => {
		const fiche = await nouvelleFiche();
		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, dueDate: null })
		);
		expect(result).toMatchObject({ ok: false, status: 400 });
		expect(await seancesDe(classeId)).toEqual([]);
	});

	it('séance par défaut : le dernier cours passé, et les échéances proposées', async () => {
		const fiche = await nouvelleFiche();
		// La classe a cours à J+2 (même jour de semaine qu'à J-5) : dernier cours passé = J-5
		const form = await readAddWorksheetForm(prof, {
			classId: classeEdtId,
			worksheetId: fiche,
			today
		});
		expect(form.entryDate).toBe(isoPlus(-5));
		expect(form.hasSchedule).toBe(true);
		expect(form.defaultDueDate).toBe(isoPlus(2));
		expect(form.dueDates.slice(0, 2)).toEqual([isoPlus(2), isoPlus(9)]);

		const sansEdt = await readAddWorksheetForm(prof, {
			classId: classeId,
			worksheetId: fiche,
			today
		});
		expect(sansEdt).toMatchObject({
			entryDate: today,
			hasSchedule: false,
			defaultDueDate: null,
			dueDates: []
		});
	});
});

describe('Limites (points 9, 12)', () => {
	it('fiche déjà citée, échéance non passée : signalée', async () => {
		const fiche = await nouvelleFiche();
		await addWorksheetToJournal(prof, profId, entree({ worksheetId: fiche, dueDate: isoPlus(4) }));

		const form = await readAddWorksheetForm(prof, { classId: classeId, worksheetId: fiche, today });
		expect(form.alreadyCited).toEqual([{ entryDate: today, dueDate: isoPlus(4) }]);

		// Ajout encore possible (simple avertissement)
		const again = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, dueDate: isoPlus(6) })
		);
		expect(again.ok).toBe(true);
	});

	it('sujet d’évaluation, fiche en brouillon : refusés, rien n’est écrit', async () => {
		const sujet = await nouvelleFiche('assessment');
		expect(await addWorksheetToJournal(prof, profId, entree({ worksheetId: sujet }))).toMatchObject(
			{
				ok: false,
				status: 400
			}
		);
		const brouillon = await nouvelleFiche();
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [brouillon]);
		expect(
			await addWorksheetToJournal(prof, profId, entree({ worksheetId: brouillon }))
		).toMatchObject({ ok: false, status: 400 });
		expect(await seancesDe(classeId)).toEqual([]);
	});

	it('fiche ordinaire, sujet d’un encadré Évaluation pas encore passé : refusée (L188)', async () => {
		const sujet = await nouvelleFiche();
		// Une AUTRE classe l'a pour sujet dans 5 jours.
		await sql(
			`insert into public.class_journal_entries (class_id, entry_date, is_published, assessment_worksheet_ids)
			 values ($1, $2, false, array[$3::uuid])`,
			[classeEdtId, isoPlus(5), sujet]
		);

		expect(
			await addWorksheetToJournal(prof, profId, entree({ worksheetId: sujet, openToClass: true }))
		).toMatchObject({ ok: false, status: 400 });
		expect(await seancesDe(classeId)).toEqual([]);
		expect(await distributionsDe(sujet, classeId)).toEqual([]);
	});

	it('sujet d’une évaluation déjà passée : accepté (L188)', async () => {
		const sujet = await nouvelleFiche();
		await sql(
			`insert into public.class_journal_entries (class_id, entry_date, is_published, assessment_worksheet_ids)
			 values ($1, $2, true, array[$3::uuid])`,
			[classeEdtId, isoPlus(-3), sujet]
		);

		expect(
			await addWorksheetToJournal(prof, profId, entree({ worksheetId: sujet, openToClass: true }))
		).toMatchObject({ ok: true, opened: true });
	});
});

describe('Erreurs : tout ou rien (points 13, 14, Q18)', () => {
	it('ouverture impossible : ni séance créée, ni ligne, ni distribution', async () => {
		const fiche = await nouvelleFiche();
		// Plus aucune version prête : la distribution échoue
		await sql(`update public.worksheet_versions set status = 'preparing' where worksheet_id = $1`, [
			fiche
		]);

		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, openToClass: true })
		);
		expect(result).toMatchObject({ ok: false, status: 500 });
		expect(await seancesDe(classeId)).toEqual([]);
		expect(await distributionsDe(fiche, classeId)).toEqual([]);
	});

	it('activation refusée : le brouillon de distribution ne reste pas non plus', async () => {
		const fiche = await nouvelleFiche();
		// Trigger de test : l'activation de CETTE fiche échoue, après l'insertion du brouillon
		await sql(`create or replace function public.itest_refuse_activation() returns trigger
			language plpgsql as $$ begin raise exception 'activation refusee (test)'; end $$`);
		await sql(`create trigger itest_refuse_activation before update on public.worksheet_assignments
			for each row when (new.status = 'active' and new.worksheet_id = '${fiche}'::uuid)
			execute function public.itest_refuse_activation()`);
		try {
			const result = await addWorksheetToJournal(
				prof,
				profId,
				entree({ worksheetId: fiche, openToClass: true })
			);
			expect(result).toMatchObject({ ok: false, status: 500 });
		} finally {
			await sql('drop trigger if exists itest_refuse_activation on public.worksheet_assignments');
			await sql('drop function if exists public.itest_refuse_activation()');
		}
		expect(await seancesDe(classeId)).toEqual([]);
		expect(
			await sql('select id from public.worksheet_assignments where worksheet_id = $1', [fiche])
		).toEqual([]);
	});

	it('ouverture impossible sur une séance existante : sa liste est remise telle quelle', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const distAutre = await distribuer(autre, classeId, 3);
		await sql(`update public.worksheet_versions set status = 'preparing' where worksheet_id = $1`, [
			fiche
		]);
		const seance = await un<{ id: string }>(
			`insert into public.class_journal_entries (class_id, entry_date, is_published)
			 values ($1, $2, false) returning id`,
			[classeId, today]
		);
		const ancienne = await un<{ id: string }>(
			`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
			 values ($1, $2, $3, 0) returning id`,
			[seance.id, `[[worksheet:${autre}|Autre]]`, isoPlus(1)]
		);
		await sql(
			`insert into public.journal_homework_worksheets (homework_id, worksheet_id, assignment_id)
			 values ($1, $2, $3)`,
			[ancienne.id, autre, distAutre]
		);

		const result = await addWorksheetToJournal(
			prof,
			profId,
			entree({ worksheetId: fiche, openToClass: true })
		);
		expect(result).toMatchObject({ ok: false, status: 500 });
		const lignes = await lignesDe(seance.id);
		expect(lignes.map((l) => l.id)).toEqual([ancienne.id]);
		expect(await liensDe(ancienne.id)).toEqual([{ worksheet_id: autre, assignment_id: distAutre }]);
		expect(await seancesDe(classeId)).toHaveLength(1);
	});

	it('un élève qui appelle le module : rien n’est écrit', async () => {
		const fiche = await nouvelleFiche();
		await distribuer(fiche, classeId, 2);
		const result = await addWorksheetToJournal(eleve, eleveId, entree({ worksheetId: fiche }));
		expect(result.ok).toBe(false);
		expect(await seancesDe(classeId)).toEqual([]);
	});

	it('classe inactive : 404 ; distribution d’une autre classe : refusée', async () => {
		const fiche = await nouvelleFiche();
		expect(
			await addWorksheetToJournal(
				prof,
				profId,
				entree({ worksheetId: fiche, classId: classeInactiveId })
			)
		).toMatchObject({ ok: false, status: 404 });

		const ailleurs = await distribuer(fiche, classeEdtId, 1);
		expect(
			await addWorksheetToJournal(
				prof,
				profId,
				entree({ worksheetId: fiche, assignmentId: ailleurs })
			)
		).toMatchObject({ ok: false, status: 400 });
		expect(await seancesDe(classeId)).toEqual([]);
	});
});
