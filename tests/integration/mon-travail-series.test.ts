/**
 * « Mon travail » : la série citée par un travail à faire (base locale)
 * ====================================================================
 *
 * Modules : src/lib/server/journal-homework-series.ts, journal-add-series.ts, student-inbox.ts
 * (lignes du cahier), journal-homework-worksheets.ts (compte du prof).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 10 (points 1 à 6, Q43 à Q45).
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
import { addSeriesToJournal, readAddSeriesForm } from '#lib/server/journal-add-series.ts';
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

const RUN = `itest-series-cites-${Date.now().toString(36)}`;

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
const modeles: string[] = [];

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

/** Un modèle de questions publié, posé par `pg` (décor) */
async function nouveauModele(): Promise<string> {
	const id = (
		await un<{ id: string }>(
			`insert into public.question_templates (type, title, level, grades, status, variations, created_by)
			 values ('numerical_exact', $1, 1, '{6}', 'published', '[{}]'::jsonb, $2) returning id`,
			[`Modèle ${RUN}`, profId]
		)
	).id;
	modeles.push(id);
	return id;
}

async function nouvelleSerie(templateIds: string[], auteur = profId): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.series (title, grade, items, created_by) values ($1, '6', $2::jsonb, $3)
			 returning id`,
			[
				`Série ${RUN}`,
				JSON.stringify(templateIds.map((templateId) => ({ templateId, quantity: 2, delay: 30 }))),
				auteur
			]
		)
	).id;
}

/** Une réponse à un modèle, posée par `pg` (décor) ; `quand` : instant SQL */
async function reponse(
	eleveId: string,
	modeleId: string,
	juste: boolean,
	quand = 'now()'
): Promise<void> {
	await sql(
		`insert into public.skill_attempts (student_id, source, template_id, success, created_at)
		 values ($1, 'auto', $2, $3, ${quand})`,
		[eleveId, modeleId, juste]
	);
}

function cite(serieId: string, texte = ''): string {
	return `${texte}[[series:${serieId}|Série ${RUN}]]`;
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
	await sql('delete from public.skill_attempts where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
	await sql('delete from public.series where created_by = any($1::uuid[])', [[profId, adminId]]);
	await sql('delete from public.question_templates where id = any($1::uuid[])', [modeles]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
	await sql('delete from public.skill_attempts where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
});

// ============================================================================
// TESTS — « Mon travail » de l'élève
// ============================================================================

describe('« Mon travail » de l’élève', () => {
	it('point 1 : ligne qui ne fait que citer une série : citation gardée, pas de case, à faire', async () => {
		const serie = await nouvelleSerie([await nouveauModele(), await nouveauModele()]);
		const { id } = await ligne(cite(serie));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: true,
			citedSeries: { automatic: true, missing: false, mastered: 0, total: 2 }
		});
		expect(carte?.content).toContain(`[[series:${serie}|`);
	});

	it('Q43 : chaque modèle réussi depuis la séance fait la ligne ; une réponse fausse ne compte pas', async () => {
		const m1 = await nouveauModele();
		const m2 = await nouveauModele();
		const serie = await nouvelleSerie([m1, m2]);
		const { id } = await ligne(cite(serie));

		await reponse(leaId, m1, true);
		await reponse(leaId, m2, false);
		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			citedSeries: { mastered: 1, total: 2 }
		});

		await reponse(leaId, m2, true);
		const carte = await carteDe(id);
		expect(carte).toMatchObject({ status: 'done', citedSeries: { mastered: 2, total: 2 } });
		expect(carte?.doneAt).not.toBeNull();
	});

	it('Q43 : une réponse juste d’avant la séance ne compte pas', async () => {
		const m1 = await nouveauModele();
		const serie = await nouvelleSerie([m1]);
		const { id } = await ligne(cite(serie));
		// Séance d'hier : une réponse d'il y a 3 jours est antérieure
		await reponse(leaId, m1, true, "now() - interval '3 days'");

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			citedSeries: { mastered: 0, total: 1 }
		});
	});

	it('Q44 : les réponses d’un autre élève ne comptent pas pour Léa', async () => {
		const m1 = await nouveauModele();
		const serie = await nouvelleSerie([m1]);
		const { id } = await ligne(cite(serie));
		await reponse(hugoId, m1, true);

		expect(await carteDe(id)).toMatchObject({ status: 'todo', citedSeries: { mastered: 0 } });
	});

	it('point 6 : série modifiée après la citation : on juge sa composition du jour', async () => {
		const m1 = await nouveauModele();
		const m2 = await nouveauModele();
		const serie = await nouvelleSerie([m1]);
		const { id } = await ligne(cite(serie));
		await reponse(leaId, m1, true);
		expect(await carteDe(id)).toMatchObject({ status: 'done' });

		await sql(`update public.series set items = $2::jsonb where id = $1`, [
			serie,
			JSON.stringify([
				{ templateId: m1, quantity: 2, delay: 30 },
				{ templateId: m2, quantity: 2, delay: 30 }
			])
		]);
		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			citedSeries: { mastered: 1, total: 2 }
		});
	});

	it('point 6 : série supprimée : « introuvable », la ligne rend sa case, la coche décide', async () => {
		const serie = await nouvelleSerie([await nouveauModele()]);
		await sql('delete from public.series where id = $1', [serie]);
		const { id } = await ligne(cite(serie));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedSeries: { automatic: false, missing: true }
		});

		await sql(
			`insert into public.journal_homework_completions (homework_id, student_id) values ($1, $2)`,
			[id, leaId]
		);
		expect(await carteDe(id)).toMatchObject({ status: 'done' });
	});

	it('point 6 : deux séries citées dont une effacée : « introuvable » pour la ligne, la case revient', async () => {
		const m1 = await nouveauModele();
		const gardee = await nouvelleSerie([m1]);
		const effacee = await nouvelleSerie([await nouveauModele()]);
		await sql('delete from public.series where id = $1', [effacee]);
		const { id } = await ligne(`${cite(gardee)} ${cite(effacee)}`);
		await reponse(leaId, m1, true);

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedSeries: { automatic: false, missing: true }
		});
	});

	it('ligne mixte : la coche décide, la carte montre l’avancement', async () => {
		const m1 = await nouveauModele();
		const serie = await nouvelleSerie([m1]);
		const { id } = await ligne(cite(serie, 'À refaire : '));
		await reponse(leaId, m1, true);

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedSeries: { automatic: false, mastered: 1, total: 1 }
		});
	});
});

// ============================================================================
// TESTS — prof
// ============================================================================

describe('Prof : compte de la ligne', () => {
	it('point 3 : « 1 / 2 » : seuls les élèves qui ont tout réussi depuis la séance', async () => {
		const m1 = await nouveauModele();
		const m2 = await nouveauModele();
		const serie = await nouvelleSerie([m1, m2]);
		const { id, entryDate } = await ligne(cite(serie));
		await reponse(hugoId, m1, true);
		await reponse(hugoId, m2, true);
		await reponse(leaId, m1, true);

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(serie), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({ [id]: 1 });
	});

	it('point 6 : série introuvable : pas de compte automatique (le prof voit les coches)', async () => {
		const serie = await nouvelleSerie([await nouveauModele()]);
		await sql('delete from public.series where id = $1', [serie]);
		const { id, entryDate } = await ligne(cite(serie));

		const compte = await countAutoDoneStudents(prof as never, { classId: classeId, entryDate }, [
			{ id, content: cite(serie), dueDate: isoPlus(3) }
		]);
		expect(compte).toEqual({});
	});
});

// ============================================================================
// TESTS — raccourci « Ajouter au cahier de texte »
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	it('séance créée, ligne qui ne fait que citer la série', async () => {
		const serie = await nouvelleSerie([await nouveauModele()]);

		const form = await readAddSeriesForm(prof as never, profId, {
			classId: classeId,
			seriesId: serie,
			today
		});
		expect(form).toMatchObject({ entryDate: today, alreadyCited: [] });

		const result = await addSeriesToJournal(prof as never, profId, {
			classId: classeId,
			seriesId: serie,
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
		expect(lignes).toEqual([{ content: `[[series:${serie}|Série ${RUN}]]` }]);

		const again = await readAddSeriesForm(prof as never, profId, {
			classId: classeId,
			seriesId: serie,
			today
		});
		expect(again?.alreadyCited).toEqual([{ entryDate: today, dueDate: isoPlus(3) }]);
	});

	it('série d’un autre : refusée, ni séance ni ligne', async () => {
		const serieAdmin = await nouvelleSerie([await nouveauModele()], adminId);
		expect(
			await readAddSeriesForm(prof as never, profId, {
				classId: classeId,
				seriesId: serieAdmin,
				today
			})
		).toBeNull();
		const result = await addSeriesToJournal(prof as never, profId, {
			classId: classeId,
			seriesId: serieAdmin,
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
