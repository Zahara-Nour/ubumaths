/**
 * Publier en lot les éléments préparés d'un chapitre (base locale)
 * ================================================================
 *
 * Module : src/lib/server/chapters-publication-bulk.ts
 * Comportements validés : « Tout publier » d'une section (David, 2026-12-29).
 *
 * Le client CONNECTÉ passe par la RLS ; le décor et les vérifications passent par `pg`.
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
import { publishChapterContents } from '#lib/server/chapters-publication-bulk.ts';
import type { Database } from '#lib/types/database.ts';

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

// Variables
let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let eleve: SupabaseClient<Database>;
let classeId: string;
let chapitreId: string;
let autreChapitreId: string;

// Functions
async function un<T>(query: string, params: unknown[] = []): Promise<T> {
	const { rows } = await pg.query(query, params);
	expect(rows).toHaveLength(1);
	return rows[0] as T;
}

async function connecte(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return client;
}

async function chapitre(): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.class_chapters (class_id, title, is_visible)
			 values ($1, 'Chapitre lot', true) returning id`,
			[classeId]
		)
	).id;
}

async function objectif(content: string, chapter = chapitreId, publie = false): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.chapter_checklist_items (chapter_id, content, published_at)
			 values ($1, $2, case when $3 then now() - interval '2 days' else null end) returning id`,
			[chapter, content, publie]
		)
	).id;
}

/** Un exercice Blocs rangé dans le chapitre. */
async function blocs(archive = false): Promise<{ ligne: string; exercice: string }> {
	const exercice = (
		await un<{ id: string }>(
			`insert into public.blockly_exercises (author_id, title, is_public, starter, archived_at)
			 values ($1, 'Blocs lot', false, $2, case when $3 then now() else null end) returning id`,
			[profId, { blocks: { languageVersion: 0, blocks: [] } }, archive]
		)
	).id;
	const ligne = (
		await un<{ id: string }>(
			`insert into public.chapter_blockly_exercises (chapter_id, blockly_exercise_id)
			 values ($1, $2) returning id`,
			[chapitreId, exercice]
		)
	).id;
	return { ligne, exercice };
}

async function publieLe(table: string, id: string): Promise<string | null> {
	const r = await un<{ p: string | null }>(
		`select published_at::text as p from public.${table} where id = $1`,
		[id]
	);
	return r.p;
}

const TABLE_OBJECTIFS = 'chapter_checklist_items';

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	const p = await TestData.profile().withRole('teacher').create();
	const e = await TestData.profile().withRole('student').create();
	profId = p.id;
	classeId = ((await TestData.class().create()) as { id: string }).id;
	await pg.query(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days')`,
		[classeId, e.id]
	);
	prof = await connecte(p.email);
	eleve = await connecte(e.email);
});

beforeEach(async () => {
	chapitreId = await chapitre();
	autreChapitreId = await chapitre();
});

afterAll(async () => {
	await cleanupAllTestData();
});

describe('publishChapterContents', () => {
	it('publie tous les objectifs demandés, et l’élève les lit', async () => {
		const ids = [await objectif('Un'), await objectif('Deux'), await objectif('Trois')];

		const r = await publishChapterContents(
			{
				chapterId: chapitreId,
				teacherId: profId,
				items: ids.map((itemId) => ({ contentType: 'checklist' as const, itemId }))
			},
			prof
		);

		expect(r).toEqual({ publishedCount: 3, refused: [] });
		const { data } = await eleve
			.from('chapter_checklist_items')
			.select('id')
			.eq('chapter_id', chapitreId);
		expect((data ?? []).map((l) => l.id).sort()).toEqual([...ids].sort());
	});

	it('garde la date d’un élément déjà publié', async () => {
		const deja = await objectif('Déjà', chapitreId, true);
		const avant = await publieLe(TABLE_OBJECTIFS, deja);

		const r = await publishChapterContents(
			{
				chapterId: chapitreId,
				teacherId: profId,
				items: [{ contentType: 'checklist', itemId: deja }]
			},
			prof
		);

		expect(r).toEqual({ publishedCount: 0, refused: [] });
		expect(await publieLe(TABLE_OBJECTIFS, deja)).toBe(avant);
	});

	it('ne publie rien d’un autre chapitre', async () => {
		const ailleurs = await objectif('Ailleurs', autreChapitreId);

		const r = await publishChapterContents(
			{
				chapterId: chapitreId,
				teacherId: profId,
				items: [{ contentType: 'checklist', itemId: ailleurs }]
			},
			prof
		);

		expect(r.publishedCount).toBe(0);
		expect(r.refused).toHaveLength(1);
		expect(await publieLe(TABLE_OBJECTIFS, ailleurs)).toBeNull();
	});

	it('un élève ne publie rien : chaque élément est refusé, jamais un succès', async () => {
		const id = await objectif('Protégé');

		const r = await publishChapterContents(
			{
				chapterId: chapitreId,
				teacherId: profId,
				items: [{ contentType: 'checklist', itemId: id }]
			},
			eleve
		);

		expect(r.publishedCount).toBe(0);
		expect(r.refused).toHaveLength(1);
		expect(await publieLe(TABLE_OBJECTIFS, id)).toBeNull();
	});

	it('ouvre un exercice Blocs à la classe, et un refus n’arrête pas les autres', async () => {
		const bon = await blocs();
		const archive = await blocs(true);
		const obj = await objectif('Avec les autres');

		const r = await publishChapterContents(
			{
				chapterId: chapitreId,
				teacherId: profId,
				items: [
					{ contentType: 'blockly', itemId: archive.ligne },
					{ contentType: 'blockly', itemId: bon.ligne },
					{ contentType: 'checklist', itemId: obj }
				]
			},
			prof
		);

		expect(r.publishedCount).toBe(2);
		expect(r.refused.map((x) => x.itemId)).toEqual([archive.ligne]);
		expect(r.refused[0].message).toMatch(/archivé/i);
		expect(await publieLe('chapter_blockly_exercises', bon.ligne)).not.toBeNull();
		expect(await publieLe('chapter_blockly_exercises', archive.ligne)).toBeNull();
		await un(
			'select class_id from public.blockly_exercise_assignments where exercise_id = $1 and class_id = $2',
			[bon.exercice, classeId]
		);
	});
});
