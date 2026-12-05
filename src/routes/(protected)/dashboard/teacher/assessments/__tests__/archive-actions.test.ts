/**
 * Archiver / désarchiver un contrôle (écart D22) : seulement un contrôle publié
 * s'archive, seulement un archivé se désarchive. La garde est dans la requête
 * (`.eq('status', …)`) : un POST direct sur un brouillon ne change rien.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { actions } from '../+page.server';
import { called, createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const TEACHER = '22222222-2222-4222-8222-222222222222';
const EVALUATION = '55555555-5555-4555-8555-555555555555';

/** `currentStatus` : le statut en base ; la mise à jour ne touche une ligne que s'il est celui attendu. */
function post(action: 'archive' | 'unarchive', currentStatus: string) {
	const fake = createFakeSupabase((table, calls) => {
		if (table === 'profiles') return { data: { id: TEACHER, role: 'teacher' } };
		const statusFilter = calls.find((c) => c.method === 'eq' && c.args[0] === 'status');
		const matches = !statusFilter || statusFilter.args[1] === currentStatus;
		return { data: matches ? [{ id: EVALUATION }] : [] };
	});
	const form = new FormData();
	form.set('id', EVALUATION);
	const promise = actions[action]({
		request: new Request('http://localhost', { method: 'POST', body: form }),
		locals: {
			supabase: fake.client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		}
	} as never);
	return { promise, fake };
}

beforeEach(() => {
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('actions « Archiver » et « Désarchiver »', () => {
	it('archiver un contrôle publié : statut archived, filtré sur published', async () => {
		const { promise, fake } = post('archive', 'published');
		expect(await promise).toEqual({ success: true });
		const [query] = fake.on('evaluations');
		expect(called(query, 'update', { status: 'archived' })).toBe(true);
		expect(called(query, 'eq', 'status', 'published')).toBe(true);
	});

	it('archiver un brouillon : refusé (404), rien d’écrit', async () => {
		const { promise } = post('archive', 'draft');
		expect(await promise).toMatchObject({ status: 404 });
	});

	it('désarchiver : retour à published, filtré sur archived', async () => {
		const { promise, fake } = post('unarchive', 'archived');
		expect(await promise).toEqual({ success: true });
		const [query] = fake.on('evaluations');
		expect(called(query, 'update', { status: 'published' })).toBe(true);
		expect(called(query, 'eq', 'status', 'archived')).toBe(true);
	});

	it('désarchiver un contrôle publié : refusé (404)', async () => {
		const { promise } = post('unarchive', 'published');
		expect(await promise).toMatchObject({ status: 404 });
	});

	it('identifiant illisible : 400', async () => {
		const fake = createFakeSupabase((table) =>
			table === 'profiles' ? { data: { id: TEACHER, role: 'teacher' } } : { data: [] }
		);
		const form = new FormData();
		form.set('id', 'pas-un-uuid');
		const result = await actions.archive({
			request: new Request('http://localhost', { method: 'POST', body: form }),
			locals: {
				supabase: fake.client,
				safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
			}
		} as never);
		expect(result).toMatchObject({ status: 400 });
		expect(fake.on('evaluations')).toHaveLength(0);
	});
});
