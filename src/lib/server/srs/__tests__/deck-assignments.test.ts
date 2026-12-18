/**
 * Paquets du prof déjà attribués (L200)
 * =====================================
 *
 * « Attribué » se lit dans `srs_deck_assignments`, jamais dans
 * `srs_decks.is_assigned` : ce drapeau ne marque que les copies des élèves, le
 * paquet source ne le porte jamais.
 */
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { countDeckAssignments } from '../deck-assignments';

// Types
type Call = { method: string; args: unknown[] };

// Constantes
const D1 = '00000000-0000-4000-8000-0000000000d1';
const D2 = '00000000-0000-4000-8000-0000000000d2';

// Functions
/** Faux client : compte les lignes de `srs_deck_assignments` du paquet filtré. */
function fakeClient(rows: { source_deck_id: string }[], calls: Call[], fail = false) {
	return {
		from(table: string) {
			expect(table).toBe('srs_deck_assignments');
			let deckId: unknown;
			const builder: Record<string, unknown> = {
				select: (...args: unknown[]) => {
					calls.push({ method: 'select', args });
					return builder;
				},
				eq: (...args: unknown[]) => {
					calls.push({ method: 'eq', args });
					if (args[0] === 'source_deck_id') deckId = args[1];
					return builder;
				}
			};
			builder.then = (resolve: (value: unknown) => unknown) =>
				resolve(
					fail
						? { count: null, error: { message: 'refusé' } }
						: { count: rows.filter((r) => r.source_deck_id === deckId).length, error: null }
				);
			return builder;
		}
	} as unknown as SupabaseClient<Database>;
}

describe('countDeckAssignments', () => {
	it('L200 : compte les attributions de chaque paquet source', async () => {
		const rows = Array.from({ length: 6 }, () => ({ source_deck_id: D1 }));
		const counts = await countDeckAssignments(fakeClient(rows, []), [D1, D2]);
		expect(counts.get(D1)).toBe(6);
		expect(counts.get(D2)).toBe(0);
	});

	it('compte sans rapatrier les lignes (head), jamais tronqué', async () => {
		const calls: Call[] = [];
		await countDeckAssignments(fakeClient([], calls), [D1]);
		expect(calls.find((c) => c.method === 'select')?.args[1]).toEqual({
			count: 'exact',
			head: true
		});
	});

	it('aucun paquet → aucune lecture', async () => {
		const calls: Call[] = [];
		expect((await countDeckAssignments(fakeClient([], calls), [])).size).toBe(0);
		expect(calls).toEqual([]);
	});

	it('lecture en échec → erreur, jamais « 0 attribution » par défaut', async () => {
		await expect(countDeckAssignments(fakeClient([], [], true), [D1])).rejects.toThrow();
	});
});
