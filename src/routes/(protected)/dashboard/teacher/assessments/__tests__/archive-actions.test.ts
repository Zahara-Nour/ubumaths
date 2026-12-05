/**
 * Publier / archiver / désarchiver un contrôle (écart D22) : seulement un
 * brouillon se publie, un publié s'archive, un archivé se désarchive. La garde
 * est dans la requête (`.eq('status', …)`) : un POST direct sur un autre statut
 * ne change rien (409, ou succès si le statut voulu est déjà là).
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { actions } from '../+page.server';
import { called, createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const TEACHER = '22222222-2222-4222-8222-222222222222';
const EVALUATION = '55555555-5555-4555-8555-555555555555';

/**
 * `currentStatus` : le statut en base (`null` : ligne invisible) ; la mise à
 * jour ne touche une ligne que s'il est celui attendu ; la relecture le rend.
 */
function post(action: 'publish' | 'archive' | 'unarchive', currentStatus: string | null) {
	const fake = createFakeSupabase((table, calls) => {
		if (table === 'profiles') return { data: { id: TEACHER, role: 'teacher' } };
		if (!calls.some((c) => c.method === 'update')) {
			return { data: currentStatus ? { status: currentStatus } : null };
		}
		const statusFilter = calls.find((c) => c.method === 'eq' && c.args[0] === 'status');
		const matches = currentStatus && (!statusFilter || statusFilter.args[1] === currentStatus);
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

	it('archiver un brouillon : refusé (409, recharger la page), rien d’écrit', async () => {
		const { promise } = post('archive', 'draft');
		expect(await promise).toMatchObject({
			status: 409,
			data: { message: expect.stringContaining('recharge la page') }
		});
	});

	it('archiver un contrôle déjà archivé (autre onglet) : succès, rien à faire', async () => {
		const { promise } = post('archive', 'archived');
		expect(await promise).toEqual({ success: true });
	});

	it('contrôle invisible (d’un autre professeur) : 404', async () => {
		const { promise } = post('archive', null);
		expect(await promise).toMatchObject({ status: 404 });
	});

	it('publier un brouillon : statut published, filtré sur draft', async () => {
		const { promise, fake } = post('publish', 'draft');
		expect(await promise).toEqual({ success: true });
		const [query] = fake.on('evaluations');
		expect(called(query, 'update', { status: 'published' })).toBe(true);
		expect(called(query, 'eq', 'status', 'draft')).toBe(true);
	});

	it('publier un contrôle archivé : refusé (409), il se désarchive', async () => {
		const { promise } = post('publish', 'archived');
		expect(await promise).toMatchObject({ status: 409 });
	});

	it('désarchiver : retour à published, filtré sur archived', async () => {
		const { promise, fake } = post('unarchive', 'archived');
		expect(await promise).toEqual({ success: true });
		const [query] = fake.on('evaluations');
		expect(called(query, 'update', { status: 'published' })).toBe(true);
		expect(called(query, 'eq', 'status', 'archived')).toBe(true);
	});

	it('désarchiver un contrôle publié (autre onglet) : succès, rien à faire', async () => {
		const { promise } = post('unarchive', 'published');
		expect(await promise).toEqual({ success: true });
	});

	it('désarchiver un brouillon : refusé (409)', async () => {
		const { promise } = post('unarchive', 'draft');
		expect(await promise).toMatchObject({ status: 409 });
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
