/**
 * Page élève d'un exercice donné hors fiche : les thèmes arrivent jusqu'à l'affichage
 * ===================================================================================
 *
 * Ils décident du sens de `AB` (ADR 0058). `themes` est facultatif dans le type `Exercise` : leur
 * oubli ne se voit pas au typecheck, `AB` se lirait comme une longueur.
 */
import { describe, expect, it, vi } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';
import { exerciseCapitalPairs } from '#lib/questions/capital-pairs.ts';
import type { PageServerData } from '../$types';

const USER_ID = '99999999-9999-4999-8999-999999999999';
const EXERCISE_ID = '33333333-3333-4333-8333-333333333333';
const MATRICES = {
	theme: { name: 'Calcul matriciel', position: 1, group: { key: 'matrices', position: 6 } }
};

vi.mock('#lib/server/exercise-versions.ts', () => ({
	withLatestVersion: async (_client: unknown, row: object) => ({
		...row,
		shared: null,
		variations: [],
		generic_functions: null
	})
}));
vi.mock('#lib/server/resource-tags.ts', () => ({ fetchResourceTagNames: async () => [] }));
vi.mock('#lib/server/exercise-levels.ts', () => ({ fetchExerciseLevel: async () => null }));

const { load } = await import('../+page.server');

async function loadWith(themeLinks: unknown[]) {
	const row = { id: EXERCISE_ID, title: 'Produit', category: 'technique', theme_links: themeLinks };
	const fake = createFakeSupabase((table, calls) => {
		if (table !== 'exercises') return { data: table === 'exercise_completions' ? null : [] };
		// Lecture de l'exercice (`.single()`), puis celle de ses thèmes (liste)
		return { data: calls.some((c) => c.method === 'single') ? row : [row] };
	});
	const event = {
		params: { id: EXERCISE_ID },
		locals: {
			supabase: fake.client,
			safeGetSession: async () => ({ user: { id: USER_ID } })
		},
		fetch: async () => Response.json({ has_access: true })
	};
	return (await load(event as unknown as Parameters<typeof load>[0])) as PageServerData;
}

describe('page élève d’un exercice', () => {
	it('thème de matrices : `AB` est un produit', async () => {
		const { exercise } = await loadWith([MATRICES]);
		expect(exercise.themes).toEqual([{ name: 'Calcul matriciel', group_key: 'matrices' }]);
		expect(exerciseCapitalPairs(exercise.themes)).toBe('product');
	});

	it('sans thème : longueur', async () => {
		const { exercise } = await loadWith([]);
		expect(exercise.themes).toEqual([]);
		expect(exerciseCapitalPairs(exercise.themes)).toBe('length');
	});
});
