/**
 * « Paramétrable » dans le choix des exercices d'une fiche (écart L247) : lu là où le tirage lit les
 * variables (version de l'exercice), plus dans l'ancienne colonne `exercises.variables`.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page as screen } from 'vitest/browser';

vi.mock('$app/navigation', () => ({ replaceState: vi.fn() }));

import ExercisePreview from '../ExercisePreview.svelte';
import ExerciseSelector from '../ExerciseSelector.svelte';
import { lore } from '#lib/config/lore.ts';
import type { Exercise } from '#lib/exercises/types.ts';

const VARIABLES = [{ name: 'a', expression: '{{1..10}}' }];

function exercise(overrides: Partial<Exercise> = {}): Exercise {
	return {
		id: '550e8400-e29b-41d4-a716-446655440000',
		title: 'Une somme',
		category: 'technique',
		tags: [],
		distribution_mode: 'on_demand',
		is_public: false,
		created_at: '2026-01-01T00:00:00Z',
		updated_at: '2026-01-01T00:00:00Z',
		created_by: '6ba7b810-9dad-11d1-80b4-00c04fd430c8',
		variations: [{ label: 'default', statement_md: 'Calcule 2 + 3', solution_md: '5' }],
		...overrides
	};
}

const drawn = {
	'variables partagées': exercise({ shared: { variables: VARIABLES } }),
	'variables d’un niveau': exercise({
		variations: [
			{
				label: 'default',
				statement_md: 'Calcule {{a}} + 3',
				solution_md: '',
				variables: VARIABLES
			}
		]
	})
};

afterEach(() => vi.restoreAllMocks());

describe('ExercisePreview', () => {
	it.each(Object.entries(drawn))('%s : « Paramétrable » et son explication', async (_, item) => {
		await render(ExercisePreview, { props: { exercise: item } });
		await expect.element(screen.getByText('Paramétrable', { exact: true })).toBeVisible();
		await expect.element(screen.getByText(/valeurs tirées au sort/)).toBeVisible();
	});

	it('sans variables : ni l’un ni l’autre', async () => {
		await render(ExercisePreview, { props: { exercise: exercise() } });
		await expect.element(screen.getByText('Une somme')).toBeVisible();
		expect(screen.getByText('Paramétrable', { exact: true }).elements()).toHaveLength(0);
		expect(screen.getByText(/valeurs tirées au sort/).elements()).toHaveLength(0);
	});
});

describe('ExerciseSelector', () => {
	it.each([
		['à valeurs tirées', drawn['variables partagées'], 1],
		['sans variables', exercise(), 0]
	])('exercice %s', async (_, item, badges) => {
		const realFetch = window.fetch.bind(window);
		vi.spyOn(window, 'fetch').mockImplementation(async (input, init) => {
			const url = new URL(
				input instanceof Request ? input.url : String(input),
				window.location.href
			);
			if (url.pathname !== '/api/exercises') return realFetch(input, init);
			return Response.json({
				exercises: [item],
				pagination: { page: 1, limit: 20, total: 1, totalPages: 1 }
			});
		});
		await render(ExerciseSelector, {
			props: {
				onSelect: vi.fn(),
				filterOptions: {
					nodes: [],
					themeGroups: [],
					sourceTypes: [],
					examPapers: [],
					classes: []
				}
			}
		});
		await screen.getByRole('button', { name: `Ajouter des ${lore.learning.exercise}s` }).click();
		await expect.element(screen.getByText('Une somme')).toBeVisible();
		expect(screen.getByText('Paramétrable', { exact: true }).elements()).toHaveLength(badges);
	});
});
