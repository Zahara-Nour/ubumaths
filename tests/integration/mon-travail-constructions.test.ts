/**
 * « Mon travail » : la construction citée par un travail à faire (base locale)
 * ============================================================================
 *
 * Modules : src/lib/server/journal-homework-constructions.ts, journal-add-construction.ts,
 * student-inbox.ts (lignes du cahier).
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 11 (constructions, points 1 à 4).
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
import {
	addConstructionToJournal,
	readAddConstructionForm
} from '#lib/server/journal-add-construction.ts';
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

const RUN = `itest-construction-citee-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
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

async function nouvelleConstruction(options: { public?: boolean } = {}): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.constructions (title, format, dsl_script, script, is_public)
			 values ($1, 'dsl', 'A = point(0, 0)', '{}'::jsonb, $2) returning id`,
			[`Construction ${RUN}`, options.public ?? true]
		)
	).id;
}

function cite(constructionId: string, texte = ''): string {
	return `${texte}[[construction:${constructionId}|Construction ${RUN}]]`;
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
	const l = await TestData.profile().withRole('student').create();
	const h = await TestData.profile().withRole('student').create();
	profId = p.id;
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
	await sql(`delete from public.constructions where title = $1`, [`Construction ${RUN}`]);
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
	it('point 2 : construction publiée : lien, la coche reste (ligne non automatique)', async () => {
		const construction = await nouvelleConstruction();
		const { id } = await ligne(cite(construction));

		const carte = await carteDe(id);
		expect(carte).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedConstructions: {
				notOpen: false,
				links: { [construction]: `/constructions/${construction}` }
			}
		});
	});

	it('point 2 : brouillon : titre sans lien, « pas encore disponible », la coche reste', async () => {
		const construction = await nouvelleConstruction({ public: false });
		const { id } = await ligne(cite(construction));

		expect(await carteDe(id)).toMatchObject({
			status: 'todo',
			homeworkAutomatic: false,
			citedConstructions: { notOpen: true, links: { [construction]: null } }
		});
	});

	it('point 2 : construction effacée : même sort que le brouillon', async () => {
		const construction = await nouvelleConstruction();
		const { id } = await ligne(cite(construction));
		await sql('delete from public.constructions where id = $1', [construction]);

		expect(await carteDe(id)).toMatchObject({
			citedConstructions: { notOpen: true, links: { [construction]: null } }
		});
	});

	it('ligne mixte (publiée + brouillon) : un lien, un titre inerte', async () => {
		const publiee = await nouvelleConstruction();
		const brouillon = await nouvelleConstruction({ public: false });
		const { id } = await ligne(`${cite(publiee)} puis ${cite(brouillon, 'Finir ')}`);

		expect(await carteDe(id)).toMatchObject({
			homeworkAutomatic: false,
			citedConstructions: {
				notOpen: true,
				links: { [publiee]: `/constructions/${publiee}`, [brouillon]: null }
			}
		});
	});
});

// ============================================================================
// TESTS — raccourci « Ajouter au cahier de texte »
// ============================================================================

describe('Raccourci « Ajouter au cahier de texte »', () => {
	it('point 1 : construction publiée : séance créée, ligne écrite, déjà citée ensuite', async () => {
		const construction = await nouvelleConstruction();

		const form = await readAddConstructionForm(prof as never, {
			classId: classeId,
			constructionId: construction,
			today
		});
		expect(form).toMatchObject({ entryDate: today, isPublic: true, alreadyCited: [] });

		const result = await addConstructionToJournal(prof as never, profId, {
			classId: classeId,
			constructionId: construction,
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
		expect(lignes).toEqual([{ content: `[[construction:${construction}|Construction ${RUN}]]` }]);

		const again = await readAddConstructionForm(prof as never, {
			classId: classeId,
			constructionId: construction,
			today
		});
		expect(again?.alreadyCited).toEqual([{ entryDate: today, dueDate: isoPlus(3) }]);
	});

	it('point 1 : brouillon : le dialogue le dit (isPublic faux), la ligne s’écrit', async () => {
		const construction = await nouvelleConstruction({ public: false });
		const form = await readAddConstructionForm(prof as never, {
			classId: classeId,
			constructionId: construction,
			today
		});
		expect(form?.isPublic).toBe(false);

		const result = await addConstructionToJournal(prof as never, profId, {
			classId: classeId,
			constructionId: construction,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: 'étapes 1 à 3'
		});
		expect(result).toMatchObject({ ok: true });
		const lignes = await sql<{ content: string }>(
			`select h.content from public.journal_entry_homework h
			 join public.class_journal_entries e on e.id = h.entry_id
			 where e.class_id = $1`,
			[classeId]
		);
		expect(lignes).toHaveLength(1);
		expect(lignes[0].content).toContain(`[[construction:${construction}|`);
		expect(lignes[0].content).toContain('étapes 1 à 3');
	});

	it('construction illisible : formulaire nul, écriture refusée 404, ni séance ni ligne', async () => {
		const absente = '00000000-0000-4000-8000-00000000c0c0';
		expect(
			await readAddConstructionForm(prof as never, {
				classId: classeId,
				constructionId: absente,
				today
			})
		).toBeNull();
		const result = await addConstructionToJournal(prof as never, profId, {
			classId: classeId,
			constructionId: absente,
			entryDate: today,
			dueDate: isoPlus(3),
			extraText: ''
		});
		expect(result).toMatchObject({ ok: false, status: 404 });
		expect(
			await sql('select id from public.class_journal_entries where class_id = $1', [classeId])
		).toEqual([]);
	});

	it('classe inexistante : 404, ni séance ni ligne', async () => {
		const construction = await nouvelleConstruction();
		const result = await addConstructionToJournal(prof as never, profId, {
			classId: '00000000-0000-4000-8000-00000000c1a5',
			constructionId: construction,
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
