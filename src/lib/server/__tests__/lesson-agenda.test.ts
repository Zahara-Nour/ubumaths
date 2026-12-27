/**
 * Agenda de l'élève : une panne n'est pas « aucun cours »
 * @module server/lesson-agenda.test
 */
import { describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { loadStudentAgendas } from '../lesson-agenda.ts';

type Result = { data: unknown; error: { message: string } | null };

function client(tables: Record<string, Result>) {
	const from = vi.fn((table: string) => {
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'eq', 'in', 'gte', 'order', 'range']) chain[m] = () => chain;
		chain.then = (resolve: (v: unknown) => unknown) => Promise.resolve(tables[table]).then(resolve);
		return chain;
	});
	return { supabase: { from } as unknown as SupabaseClient<Database>, from };
}

const membership = (isPrivate: boolean, isActive = true) => ({
	data: [
		{
			class: {
				id: 'c1',
				name: 'ZZ',
				is_active: isActive,
				time_zone: 'Asia/Qatar',
				school: { is_private_lessons: isPrivate }
			}
		}
	],
	error: null
});

describe('loadStudentAgendas', () => {
	it('élève du lycée, ou classe désactivée : aucun agenda, aucune lecture de plus', async () => {
		for (const members of [membership(false), membership(true, false)]) {
			const { supabase, from } = client({ class_members: members });
			expect(await loadStudentAgendas(supabase, 'e1')).toEqual([]);
			expect(from).toHaveBeenCalledTimes(1);
		}
	});

	it('vacances illisibles : agenda null, pas une liste vide', async () => {
		const { supabase } = client({
			class_members: membership(true),
			class_lessons: { data: [], error: null },
			class_holidays: { data: null, error: { message: 'panne' } }
		});
		expect(await loadStudentAgendas(supabase, 'e1')).toEqual([
			{ class_id: 'c1', name: 'ZZ', agenda: null }
		]);
	});

	it('classes illisibles : exception', async () => {
		const { supabase } = client({ class_members: { data: null, error: { message: 'panne' } } });
		await expect(loadStudentAgendas(supabase, 'e1')).rejects.toThrow('panne');
	});
});
