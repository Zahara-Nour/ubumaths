/**
 * Travaux d'une séance : deux ajouts en même temps (L192, base locale)
 * ====================================================================
 *
 * Migration : 20261219061129_travaux_seance_ecriture_verifiee.sql
 * Modules : src/lib/server/journal-add-worksheet.ts (appendLine, removeLine),
 * journal-homework.ts (setHomeworkForEntryChecked), journal-add-series.ts.
 *
 * Les raccourcis « Ajouter au cahier de texte » lisent la liste de la séance, y ajoutent
 * une ligne et réécrivent la liste. Deux ajouts simultanés : le second effaçait la ligne
 * du premier, sans erreur. Comportement validé par David (2026-12-19) :
 *   - normal : les deux lignes sont écrites ;
 *   - limite : séance pleine, le second reçoit « Cette séance a déjà N travaux à faire » ;
 *   - erreur : liste changée à chaque essai, « non ajoutée », jamais une ligne perdue en silence.
 *
 * Aucun accès nouveau (question d'accès tranchée par David, 2026-12-19) : tout passe par
 * les clients CONNECTÉS (RLS). Le décor est posé par `pg` (superutilisateur).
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
import { addSeriesToJournal } from '#lib/server/journal-add-series.ts';
import { appendLine, removeLine } from '#lib/server/journal-add-worksheet.ts';
import { MAX_HOMEWORK_ITEMS } from '#lib/server/validation/journal.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-concurrence-${Date.now().toString(36)}`;

/** Refus « la liste a changé depuis sa lecture » */
const LISTE_CHANGEE = '40001';
const PRIVILEGE_INSUFFISANT = '42501';

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let eleve: SupabaseClient<Database>;
let classeId: string;
let today: string;
const modeles: string[] = [];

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

/** Une série d'un modèle publié, posée par `pg` (décor) */
async function nouvelleSerie(n: number): Promise<string> {
	const modele = (
		await un<{ id: string }>(
			`insert into public.question_templates (type, title, level, grades, status, variations, created_by)
			 values ('numerical_exact', $1, 1, '{6}', 'published', '[{}]'::jsonb, $2) returning id`,
			[`Modèle ${n} ${RUN}`, profId]
		)
	).id;
	modeles.push(modele);
	return (
		await un<{ id: string }>(
			`insert into public.series (title, grade, items, created_by) values ($1, '6', $2::jsonb, $3)
			 returning id`,
			[
				`Série ${n} ${RUN}`,
				JSON.stringify([{ templateId: modele, quantity: 2, delay: 30 }]),
				profId
			]
		)
	).id;
}

/** Séance du jour, non publiée, avec `n` lignes ; rend son id et ceux des lignes */
async function seance(n: number): Promise<{ id: string; lignes: string[] }> {
	const entry = await un<{ id: string }>(
		`insert into public.class_journal_entries (class_id, entry_date, lesson_content, is_published)
		 values ($1, current_date, 'Brouillon', false) returning id`,
		[classeId]
	);
	const lignes: string[] = [];
	for (let i = 0; i < n; i++) {
		const hw = await un<{ id: string }>(
			`insert into public.journal_entry_homework (entry_id, content, due_date, display_order)
			 values ($1, $2, current_date + 3, $3) returning id`,
			[entry.id, `Ligne ${i}`, i]
		);
		lignes.push(hw.id);
	}
	return { id: entry.id, lignes };
}

async function contenus(entryId: string): Promise<string[]> {
	return (
		await sql<{ content: string }>(
			`select content from public.journal_entry_homework where entry_id = $1
			 order by display_order`,
			[entryId]
		)
	).map((r) => r.content);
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
	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days')`,
		[classeId, e.id]
	);
	prof = await connecte(p.email);
	eleve = await connecte(e.email);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
	await sql('delete from public.series where created_by = $1', [profId]);
	await sql('delete from public.question_templates where id = any($1::uuid[])', [modeles]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
});

// ============================================================================
// TESTS — la fonction de la base
// ============================================================================

describe('set_journal_entry_homework_checked', () => {
	it('écrit quand les lignes lues sont encore celles de la séance', async () => {
		const { id, lignes } = await seance(1);
		const { error } = await prof.rpc('set_journal_entry_homework_checked', {
			p_entry_id: id,
			p_items: [
				{ id: lignes[0], content: 'Ligne 0', due_date: '' },
				{ content: 'Neuve', due_date: '' }
			],
			p_expected_ids: lignes
		});
		expect(error).toBeNull();
		expect(await contenus(id)).toEqual(['Ligne 0', 'Neuve']);
	});

	it('refuse (40001) et n’écrit RIEN quand une ligne a été ajoutée depuis la lecture', async () => {
		const { id, lignes } = await seance(2);
		const { error } = await prof.rpc('set_journal_entry_homework_checked', {
			p_entry_id: id,
			p_items: [
				{ id: lignes[0], content: 'Ligne 0', due_date: '' },
				{ content: 'Neuve', due_date: '' }
			],
			// Lu avant que « Ligne 1 » arrive
			p_expected_ids: [lignes[0]]
		});
		expect(error?.code).toBe(LISTE_CHANGEE);
		expect(await contenus(id)).toEqual(['Ligne 0', 'Ligne 1']);
	});

	it('refuse un élève par sa garde (42501), même avec les bonnes lignes', async () => {
		const { id } = await seance(0);
		const { error } = await eleve.rpc('set_journal_entry_homework_checked', {
			p_entry_id: id,
			p_items: [{ content: 'Intrus', due_date: '' }],
			p_expected_ids: []
		});
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		// Le message de la garde : un refus de policy plus loin rendrait aussi 42501
		expect(error?.message).toContain('Reserve au professeur');
		expect(await contenus(id)).toEqual([]);
	});

	it('un élève qui envoie une liste vide n’efface rien (refus de la garde, pas silence)', async () => {
		const { id, lignes } = await seance(2);
		const { error } = await eleve.rpc('set_journal_entry_homework_checked', {
			p_entry_id: id,
			p_items: [],
			p_expected_ids: lignes
		});
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		expect(await contenus(id)).toEqual(['Ligne 0', 'Ligne 1']);
	});

	it('anon ne peut pas l’appeler, rien d’écrit', async () => {
		const { id } = await seance(0);
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
		const { error } = await anon.rpc('set_journal_entry_homework_checked', {
			p_entry_id: id,
			p_items: [{ content: 'Intrus', due_date: '' }],
			p_expected_ids: []
		});
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		expect(await contenus(id)).toEqual([]);
	});
});

// ============================================================================
// TESTS — effacer la séance créée par un raccourci qui échoue
// ============================================================================

describe('delete_journal_entry_if_empty', () => {
	async function existe(entryId: string): Promise<boolean> {
		return (
			(await sql('select 1 from public.class_journal_entries where id = $1', [entryId])).length ===
			1
		);
	}

	it('efface une séance vide', async () => {
		const { id } = await seance(0);
		const { data, error } = await prof.rpc('delete_journal_entry_if_empty', { p_entry_id: id });
		expect(error).toBeNull();
		expect(data).toBe(true);
		expect(await existe(id)).toBe(false);
	});

	it('garde une séance qui porte un travail, et ce travail', async () => {
		const { id } = await seance(1);
		const { data, error } = await prof.rpc('delete_journal_entry_if_empty', { p_entry_id: id });
		expect(error).toBeNull();
		expect(data).toBe(false);
		expect(await contenus(id)).toEqual(['Ligne 0']);
	});

	it('refuse un élève par sa garde (42501)', async () => {
		const { id } = await seance(0);
		const { error } = await eleve.rpc('delete_journal_entry_if_empty', { p_entry_id: id });
		expect(error?.code).toBe(PRIVILEGE_INSUFFISANT);
		expect(error?.message).toContain('Reserve au professeur');
		expect(await existe(id)).toBe(true);
	});
});

// ============================================================================
// TESTS — les raccourcis
// ============================================================================

describe('deux ajouts au cahier de texte en même temps', () => {
	/** `n` séries ajoutées à la même seconde à la séance du jour */
	async function ajoutsSimultanes(n: number) {
		const series: string[] = [];
		for (let i = 1; i <= n; i++) series.push(await nouvelleSerie(i));
		const results = await Promise.all(
			series.map((seriesId) =>
				addSeriesToJournal(prof as never, profId, {
					classId: classeId,
					seriesId,
					entryDate: today,
					dueDate: isoPlus(3),
					extraText: ''
				})
			)
		);
		const entry = await un<{ id: string }>(
			`select id from public.class_journal_entries where class_id = $1 and entry_date = current_date`,
			[classeId]
		);
		return { series, results, lignes: await contenus(entry.id) };
	}

	it('trois séries ajoutées à la même seconde : les trois lignes sont écrites', async () => {
		const { series, results, lignes } = await ajoutsSimultanes(3);
		expect(results.map((r) => r.ok)).toEqual([true, true, true]);
		expect(lignes).toHaveLength(3);
		for (const seriesId of series) {
			expect(lignes.some((l) => l.includes(`[[series:${seriesId}|`))).toBe(true);
		}
	});

	it('cinq à la même seconde : chacun est écrit ou refusé avec un message, aucun perdu en silence', async () => {
		const { series, results, lignes } = await ajoutsSimultanes(5);
		results.forEach((r, i) => {
			const ecrite = lignes.some((l) => l.includes(`[[series:${series[i]}|`));
			expect(ecrite).toBe(r.ok);
			if (!r.ok) expect(r).toMatchObject({ status: 500, error: 'La ligne n’a pas été ajoutée' });
		});
		expect(results.filter((r) => r.ok).length).toBeGreaterThanOrEqual(3);
	});

	it('appendLine et removeLine simultanés : la ligne ajoutée reste, seule la retirée part', async () => {
		const { id, lignes } = await seance(2);
		const [added, removed] = await Promise.all([
			appendLine(prof as never, classeId, id, { content: 'Neuve', dueDate: null }),
			removeLine(prof as never, classeId, id, lignes[0])
		]);
		expect(added.ok).toBe(true);
		expect(removed).toBe(true);
		expect(await contenus(id)).toEqual(['Ligne 1', 'Neuve']);
	});

	it(`séance pleine (${MAX_HOMEWORK_ITEMS}) : refus « séance pleine », rien d’écrit`, async () => {
		const { id } = await seance(MAX_HOMEWORK_ITEMS);
		const added = await appendLine(prof as never, classeId, id, {
			content: 'De trop',
			dueDate: null
		});
		expect(added).toEqual({ ok: false, reason: 'full' });
		expect(await contenus(id)).toHaveLength(MAX_HOMEWORK_ITEMS);
	});
});
