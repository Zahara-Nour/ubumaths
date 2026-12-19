/**
 * V265 — `findOrCreateStudentCopy` : cas que la vraie base ne laisse pas
 * reproduire à coup sûr (les autres sont couverts par
 * `tests/integration/carnet-assigne-copie-eleve.test.ts`).
 *
 *   - un carnet créé entre le comptage (49) et l'insertion : la policy
 *     (`42501`) ou le trigger de limite (`P0001`) refusent → `limit`, pas 500 ;
 *   - contenu d'origine illisible : erreur, rien inséré.
 */
import { describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { findOrCreateStudentCopy } from '../notebook-student-copy.ts';

const STUDENT = '00000000-0000-4000-8000-0000000000e1';
const ORIGIN = {
	id: '00000000-0000-4000-8000-00000000000a',
	title: 'Carnet ZZ',
	description: null,
	content: { version: '1.0', metadata: {}, cells: [] }
};

/** Client minimal : recherche sans copie, 49 carnets, insertion refusée. */
function fakeClient(insertCode: string) {
	const insert = vi.fn();
	// Recherche de la copie : select('id').eq().eq().maybeSingle() ;
	// comptage : select('id', { count }).eq(), attendu directement.
	const search = {
		eq: () => search,
		maybeSingle: async () => ({ data: null, error: null })
	};
	const counting = { eq: async () => ({ count: 49, error: null }) };
	const query = {
		select: (_columns: string, options?: { count?: string }) =>
			options?.count ? counting : search,
		insert: (row: unknown) => {
			insert(row);
			return {
				select: () => ({
					single: async () => ({ data: null, error: { code: insertCode, message: 'refus' } })
				})
			};
		}
	};
	const client = { from: () => query } as unknown as SupabaseClient<Database>;
	return { client, insert };
}

describe('findOrCreateStudentCopy', () => {
	it.each(['42501', 'P0001'])('insertion refusée par la limite (%s) : limit', async (code) => {
		const { client, insert } = fakeClient(code);
		expect(await findOrCreateStudentCopy(client, STUDENT, ORIGIN)).toEqual({ kind: 'limit' });
		expect(insert).toHaveBeenCalledOnce();
	});

	it('autre refus : erreur', async () => {
		const { client } = fakeClient('XX000');
		await expect(findOrCreateStudentCopy(client, STUDENT, ORIGIN)).rejects.toThrow(
			'Création de la copie impossible'
		);
	});

	it('contenu d’origine illisible : erreur, rien inséré', async () => {
		const { client, insert } = fakeClient('42501');
		await expect(
			findOrCreateStudentCopy(client, STUDENT, { ...ORIGIN, content: { cells: 'non' } })
		).rejects.toThrow('illisible');
		expect(insert).not.toHaveBeenCalled();
	});
});
