/**
 * GET /api/teacher/template-options : prof seulement (vraie garde), brouillons
 * marqués, notion nommée, jamais de liste partielle ni de cache partagé.
 */

import { describe, it, expect, vi } from 'vitest';
import { GET } from '../+server';

type Row = Record<string, unknown>;

function call(role: string | null, templates: { data: Row[] | null; error: unknown }) {
	const tables: Record<string, { data: Row[] | null; error: unknown }> = {
		question_templates: templates,
		classification_nodes: { data: [{ id: 'n', name: 'Équations' }], error: null }
	};
	const from = vi.fn((table: string) => {
		const chain = {
			select: () => chain,
			eq: () => chain,
			order: () => chain,
			single: async () => ({ data: { id: 'u', role }, error: null }),
			range: async (start: number, end: number) => ({
				...tables[table],
				data: tables[table].data?.slice(start, end + 1) ?? null
			})
		};
		return chain;
	});
	const setHeaders = vi.fn();
	const user = role ? { id: 'u' } : null;
	const event = {
		locals: { supabase: { from }, safeGetSession: async () => ({ session: user && {}, user }) },
		setHeaders
	} as unknown as Parameters<typeof GET>[0];
	return { response: Promise.resolve().then(() => GET(event)), from, setHeaders };
}

const row = (id: string, title: string, status = 'published', node: string | null = 'n') => ({
	id,
	title,
	status,
	grades: ['4'],
	level: 1,
	classification_node_id: node
});

describe('GET /api/teacher/template-options', () => {
	it('rend tous les modèles, triés, brouillons et cartes de cours marqués', async () => {
		const { response, setHeaders } = call('teacher', {
			data: [
				{ ...row('b', 'Zéro', 'draft', null), course_card: true },
				{ ...row('a', 'Équation'), course_card: null }
			],
			error: null
		});
		expect(await (await response).json()).toEqual({
			templates: [
				{
					id: 'a',
					title: 'Équation',
					grades: ['4'],
					level: 1,
					draft: false,
					courseCard: false,
					notion: 'Équations'
				},
				{
					id: 'b',
					title: 'Zéro',
					grades: ['4'],
					level: 1,
					draft: true,
					courseCard: true,
					notion: null
				}
			]
		});
		expect(setHeaders).toHaveBeenCalledWith({ 'Cache-Control': 'private, no-store' });
	});

	it.each(['student', null])('refuse %s, sans lire les modèles', async (role) => {
		const { response, from } = call(role, { data: [], error: null });
		await expect(response).rejects.toMatchObject({ status: expect.any(Number) });
		expect(from).not.toHaveBeenCalledWith('question_templates');
	});

	it('lecture en échec → 500', async () => {
		const { response } = call('teacher', { data: null, error: { message: 'boom' } });
		await expect(response).rejects.toMatchObject({ status: 500 });
	});
});
