/**
 * Éditeur de série (chantier `bilan-chapitre`, PR 2) : nom du groupe et partie,
 * libres et facultatifs, avec les noms déjà utilisés proposés à la saisie ;
 * enregistrés avec la série, espaces en trop retirés au bord.
 */
import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({
		goto: vi.fn(async () => {})
	})
);
const { submitAction } = vi.hoisted(() => ({
	submitAction: vi.fn(async (_action: string, _form: FormData) => ({ ok: true }))
}));
vi.mock('#lib/utils/form-action.ts', () => ({ submitAction }));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({
	toaster: { success: vi.fn(), error: vi.fn(), warning: vi.fn(), info: vi.fn() }
}));

import Page from '../+page.svelte';
import type { DbSeries } from '#lib/types/evaluation.ts';

// Données fictives
const SERIES: DbSeries = {
	id: 'serie',
	title: '1ère Spé · Arbres pondérés · Cours',
	description: null,
	grade: '1_SPE',
	items: [],
	notion_node_id: null,
	series_type: 'course',
	group_name: 'Arbres pondérés',
	part_name: null,
	created_by: 'prof',
	created_at: '2026-12-01T10:00:00Z',
	updated_at: '2026-12-01T10:00:00Z'
};
const NODES = [{ id: 'br', name: 'Probabilités', kind: 'branch', parent_id: null, position: 0 }];

async function renderPage() {
	submitAction.mockClear();
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, {
		target: main,
		props: {
			data: {
				series: { ...SERIES, items: [{ templateId: 'aa', quantity: 2, delay: 20 }] },
				templates: [],
				nodes: NODES,
				placementNames: {
					groupNames: ['Arbres pondérés', 'Espérance'],
					partNames: ['Probabilités conditionnelles']
				},
				durationSignals: null,
				observedDurations: null
			}
		} as never
	});
}

describe('Éditeur de série — nom du groupe et partie', () => {
	it('montre le nom de groupe enregistré et propose les noms déjà utilisés', async () => {
		const screen = await renderPage();
		const group = page.getByLabelText(/Nom du groupe/);
		await expect.element(group).toHaveValue('Arbres pondérés');
		const listId = group.element().getAttribute('list');
		const options = [...document.querySelectorAll(`datalist#${CSS.escape(listId!)} option`)];
		expect(options.map((o) => o.getAttribute('value'))).toEqual(['Arbres pondérés', 'Espérance']);
		await screen.unmount();
	});

	it('enregistre la partie écrite et efface le nom de groupe vidé', async () => {
		const screen = await renderPage();
		await page.getByLabelText(/Nom du groupe/).fill('');
		await page.getByLabelText(/^Partie/).fill('  Variables aléatoires ');
		await screen.getByRole('button', { name: 'Enregistrer' }).click();
		await vi.waitFor(() => expect(submitAction).toHaveBeenCalled());
		const form = submitAction.mock.calls[0][1];
		expect(form.get('group_name')).toBe('');
		expect(form.get('part_name')).toBe('Variables aléatoires');
		await screen.unmount();
	});
});
