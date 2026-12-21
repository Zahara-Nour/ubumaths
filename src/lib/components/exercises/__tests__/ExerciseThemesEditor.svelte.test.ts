import { page, userEvent } from 'vitest/browser';
import { describe, expect, it, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';

const navigation = vi.hoisted(() => ({ refreshAll: vi.fn(async () => {}) }));
vi.mock('$app/navigation', () => navigation);

import ExerciseThemesEditor from '../ExerciseThemesEditor.svelte';

/**
 * Bloc « Thèmes » de la page d'un exercice (ADR 0058, PR 2).
 *
 * Sans thème enregistré, tous les proposés arrivent cochés mais pas enregistrés ;
 * le bouton s'active dès que la sélection diffère de l'enregistré ; un thème
 * choisi qu'aucune notion ne propose est signalé. Clics par `userEvent`.
 */

const groups = [{ id: 'g-analyse', key: 'analyse', name: 'Analyse', position: 1 }];
const themes = [
	{
		id: 't-log',
		key: 'logarithme',
		name: 'Logarithme',
		group_id: 'g-analyse',
		position: 1,
		archived: false
	},
	{
		id: 't-cvx',
		key: 'convexite',
		name: 'Convexité',
		group_id: 'g-analyse',
		position: 2,
		archived: false
	},
	{
		id: 't-old',
		key: 'ancien',
		name: 'Ancien thème',
		group_id: 'g-analyse',
		position: 3,
		archived: true
	}
];

function saveButton() {
	return page.getByRole('button', { name: 'Enregistrer les thèmes' });
}

function box(name: string) {
	return page.getByRole('checkbox', { name }).first();
}

beforeEach(() => {
	navigation.refreshAll.mockClear();
});

describe('ExerciseThemesEditor', () => {
	it('sans thème enregistré : les proposés arrivent cochés, à enregistrer', async () => {
		await render(ExerciseThemesEditor, {
			exerciseId: 'e1',
			groups,
			themes,
			savedIds: [],
			proposals: [
				{ theme_id: 't-log', count: 3 },
				{ theme_id: 't-cvx', count: 1 }
			]
		});

		await expect.element(page.getByTestId('themes-proposes-non-enregistres')).toBeVisible();
		await expect.element(box('Logarithme')).toBeChecked();
		await expect.element(box('Convexité')).toBeChecked();
		await expect.element(page.getByText('3 notions')).toBeVisible();
		await expect.element(saveButton()).toBeEnabled();
	});

	it('thèmes enregistrés : bouton grisé jusqu’à un changement', async () => {
		await render(ExerciseThemesEditor, {
			exerciseId: 'e1',
			groups,
			themes,
			savedIds: ['t-log'],
			proposals: [{ theme_id: 't-log', count: 2 }]
		});

		await expect.element(saveButton()).toBeDisabled();
		await userEvent.click(box('Logarithme'));
		await expect.element(saveButton()).toBeEnabled();
		await expect.element(page.getByText('Modifications non enregistrées')).toBeVisible();
	});

	it('un thème choisi qu’aucune notion ne propose est signalé', async () => {
		await render(ExerciseThemesEditor, {
			exerciseId: 'e1',
			groups,
			themes,
			savedIds: ['t-cvx'],
			proposals: [{ theme_id: 't-log', count: 1 }]
		});

		await expect
			.element(page.getByText('aucune de ses notions ne renvoie à ce thème'))
			.toBeVisible();
	});

	it('un thème archivé non choisi ne paraît pas dans la liste', async () => {
		await render(ExerciseThemesEditor, {
			exerciseId: 'e1',
			groups,
			themes,
			savedIds: [],
			proposals: []
		});

		await userEvent.click(page.getByText('Tous les thèmes'));
		await expect.element(box('Logarithme')).toBeVisible();
		expect(page.getByText(/Ancien thème/).elements()).toHaveLength(0);
	});

	it('enregistrer envoie la sélection, puis relit la page', async () => {
		const fetchMock = vi
			.spyOn(globalThis, 'fetch')
			.mockResolvedValue(Response.json({ theme_ids: ['t-log'] }));
		try {
			await render(ExerciseThemesEditor, {
				exerciseId: 'e1',
				groups,
				themes,
				savedIds: [],
				proposals: [{ theme_id: 't-log', count: 1 }]
			});
			await userEvent.click(saveButton());
			await vi.waitFor(() => expect(navigation.refreshAll).toHaveBeenCalled());
			const [url, init] = fetchMock.mock.calls[0];
			expect(url).toBe('/api/exercises/e1/themes');
			expect(JSON.parse(String(init?.body))).toEqual({ theme_ids: ['t-log'] });
		} finally {
			fetchMock.mockRestore();
		}
	});
});
