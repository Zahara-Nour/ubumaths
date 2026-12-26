/**
 * /api/exercises/[id]/themes (ADR 0058, PR 2) : entrées validées, auteur seul,
 * thème inconnu ou archivé refusé, réponse `{ theme_ids }`. Les droits de la base
 * sont prouvés par tests/integration/themes-exercices.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { error } from '@sveltejs/kit';
import { createFakeSupabase, type Call } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const TEACHER_ID = '11111111-1111-4111-8111-111111111111';
const auth = vi.hoisted(() => ({ requireRole: vi.fn() }));
vi.mock('#lib/server/middleware/auth.ts', () => auth);

import { PUT } from '../+server';

// ============================================================================
// Constantes
// ============================================================================

const EXERCISE_ID = '22222222-2222-4222-8222-222222222222';
const LOG = '33333333-3333-4333-8333-333333333333';
const CONVEX = '44444444-4444-4444-8444-444444444444';
const OLD = '55555555-5555-4555-8555-555555555555';

// ============================================================================
// Fonctions
// ============================================================================

interface Decor {
	author?: string | null;
	/** Thèmes posés avant l'appel, puis après une écriture. */
	links?: string[];
	after?: string[];
	/** Thèmes connus de la liste : id → archivé ? */
	known?: Record<string, boolean>;
	/** Lignes rendues par le DELETE (refus RLS : zéro). */
	deleted?: string[];
}

function fakeWith(decor: Decor = {}) {
	const { author = TEACHER_ID, links = [], after = links, known = {}, deleted } = decor;
	let written = false;
	return createFakeSupabase((table: string, calls: Call[]) => {
		const ms = calls.map((c) => c.method);
		if (table === 'exercises') return { data: author ? { created_by: author } : null };
		if (table === 'exercise_themes') {
			const asked = (calls.find((c) => c.method === 'in')?.args[1] ?? []) as string[];
			return {
				data: asked
					.filter((id) => id in known)
					.map((id) => ({ id, archived_at: known[id] ? '2026-12-01T00:00:00Z' : null }))
			};
		}
		if (ms.includes('delete')) {
			written = true;
			const removed = (calls.find((c) => c.method === 'in')?.args[1] ?? []) as string[];
			return { data: (deleted ?? removed).map((theme_id) => ({ theme_id })) };
		}
		if (ms.includes('upsert')) {
			written = true;
			return { data: [] };
		}
		return { data: (written ? after : links).map((theme_id) => ({ theme_id })) };
	});
}

function put(fake: ReturnType<typeof fakeWith>, body: unknown, id = EXERCISE_ID) {
	const request = new Request('http://localhost', {
		method: 'PUT',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return PUT({ params: { id }, request, locals: { supabase: fake.client } } as never);
}

function writes(fake: ReturnType<typeof fakeWith>) {
	return fake
		.on('exercise_theme_links')
		.flatMap((q) => q.calls)
		.filter((c) => c.method === 'upsert' || c.method === 'delete');
}

// ============================================================================
// Tests
// ============================================================================

beforeEach(() => {
	auth.requireRole.mockReset();
	auth.requireRole.mockResolvedValue({ user: { id: TEACHER_ID } });
});

describe('PUT /api/exercises/[id]/themes', () => {
	it('pas prof (élève, admin) : 403 de `requireRole`, rien lu ni écrit', async () => {
		auth.requireRole.mockImplementation(async () => {
			error(403, 'Accès refusé');
		});
		const fake = fakeWith();
		await expect(put(fake, { theme_ids: [LOG] })).rejects.toMatchObject({ status: 403 });
		expect(auth.requireRole).toHaveBeenCalledWith(expect.anything(), 'teacher');
		expect(fake.queries).toEqual([]);
	});

	it('identifiant d’exercice invalide : 400', async () => {
		const fake = fakeWith();
		const response = await put(fake, { theme_ids: [LOG] }, 'pas-un-uuid');
		expect(response.status).toBe(400);
		expect(fake.queries).toEqual([]);
	});

	it.each([
		['corps illisible', '{'],
		['pas de liste', {}],
		['identifiant faux', { theme_ids: ['logarithme'] }],
		['clé en trop', { theme_ids: [LOG], extra: 1 }],
		['liste trop longue', { theme_ids: Array.from({ length: 101 }, () => LOG) }]
	])('%s : 400, rien écrit', async (_, body) => {
		const fake = fakeWith();
		const response = await put(fake, body);
		expect(response.status).toBe(400);
		expect(writes(fake)).toEqual([]);
	});

	it('exercice introuvable (ou illisible) : 404', async () => {
		const fake = fakeWith({ author: null });
		expect((await put(fake, { theme_ids: [LOG] })).status).toBe(404);
		expect(writes(fake)).toEqual([]);
	});

	it('pas l’auteur : 403, rien écrit', async () => {
		const fake = fakeWith({ author: '99999999-9999-4999-8999-999999999999' });
		expect((await put(fake, { theme_ids: [LOG] })).status).toBe(403);
		expect(writes(fake)).toEqual([]);
	});

	it('auteur : ajoute ce qui manque, retire le reste, rend la liste à jour', async () => {
		const fake = fakeWith({ links: [OLD, LOG], after: [LOG, CONVEX], known: { [CONVEX]: false } });
		const response = await put(fake, { theme_ids: [LOG, CONVEX] });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ theme_ids: [LOG, CONVEX] });

		const calls = fake.on('exercise_theme_links').flatMap((q) => q.calls);
		const upsert = calls.find((c) => c.method === 'upsert');
		expect(upsert?.args[0]).toEqual([{ exercise_id: EXERCISE_ID, theme_id: CONVEX }]);
		const deleteQuery = fake
			.on('exercise_theme_links')
			.find((q) => q.calls.some((c) => c.method === 'delete'));
		expect(deleteQuery?.calls).toContainEqual({ method: 'in', args: ['theme_id', [OLD]] });
		expect(deleteQuery?.calls).toContainEqual({ method: 'eq', args: ['exercise_id', EXERCISE_ID] });
	});

	it('liste vide : retire tous les thèmes', async () => {
		const fake = fakeWith({ links: [LOG], after: [] });
		const response = await put(fake, { theme_ids: [] });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ theme_ids: [] });
	});

	it('thème inconnu : 400, rien écrit', async () => {
		const fake = fakeWith({ known: {} });
		const response = await put(fake, { theme_ids: [LOG] });
		expect(response.status).toBe(400);
		expect(writes(fake)).toEqual([]);
	});

	it('thème archivé à ajouter : 400, rien écrit', async () => {
		const fake = fakeWith({ known: { [LOG]: true } });
		const response = await put(fake, { theme_ids: [LOG] });
		expect(response.status).toBe(400);
		expect(writes(fake)).toEqual([]);
	});

	it('thème archivé déjà posé : il reste, sans erreur', async () => {
		const fake = fakeWith({ links: [OLD], known: { [OLD]: true } });
		const response = await put(fake, { theme_ids: [OLD] });
		expect(response.status).toBe(200);
		expect(writes(fake)).toEqual([]);
	});

	it('retrait refusé en silence par la RLS (zéro ligne, le thème reste) : 403', async () => {
		const fake = fakeWith({ links: [LOG], after: [LOG], deleted: [] });
		const response = await put(fake, { theme_ids: [] });
		expect(response.status).toBe(403);
	});
});
