/**
 * ClassRegularityGrid : grille de régularité (chantier `regularite`, N2, N4, E1).
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import ClassRegularityGrid from '../ClassRegularityGrid.svelte';

const GRID = {
	weeks: [
		{ start: '2026-10-12', holiday: false },
		{ start: '2026-10-19', holiday: true },
		{ start: '2026-10-26', holiday: false }
	],
	students: [
		{ id: 's1', display_name: 'Alice', tiers: [2, 0, 3] },
		{ id: 's2', display_name: 'Bob', tiers: [0, 1, 0] }
	]
};

describe('ClassRegularityGrid', () => {
	let originalFetch: typeof globalThis.fetch;
	beforeEach(() => {
		originalFetch = globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	function mockFetch(payload: unknown, ok = true) {
		globalThis.fetch = vi.fn().mockResolvedValue({
			ok,
			status: ok ? 200 : 500,
			json: async () => payload
		} as Response);
	}

	it('lit la grille de la classe', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		await expect.element(page.getByText('Alice', { exact: true })).toBeVisible();
		expect(globalThis.fetch).toHaveBeenCalledWith(
			'/api/teacher/classes/class-1/analytics/regularity'
		);
	});

	it('N2 : une case dit le palier, jamais un nombre exact', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		const cell = page.getByTitle('Alice — semaine du 12 oct. : 2 à 3 jours actifs');
		await expect.element(cell).toBeInTheDocument();
		await expect
			.element(page.getByTitle('Alice — semaine du 26 oct. : 4 jours actifs ou plus'))
			.toBeInTheDocument();
		await expect
			.element(page.getByTitle('Bob — semaine du 12 oct. : aucun jour actif'))
			.toBeInTheDocument();
	});

	it('N2 : l’appui sur une case affiche son palier (téléphone)', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		await page.getByTitle('Bob — semaine du 19 oct. (vacances) : 1 jour actif').click();
		await expect
			.element(
				page.getByText('Bob — semaine du 19 oct. (vacances) : 1 jour actif', { exact: true }).last()
			)
			.toBeVisible();
	});

	it('clavier : une seule case dans l’ordre de tabulation, les flèches parcourent la grille', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		const first = page.getByTitle('Alice — semaine du 12 oct. : 2 à 3 jours actifs');
		await expect.element(first).toHaveAttribute('tabindex', '0');
		await expect
			.element(page.getByTitle('Bob — semaine du 12 oct. : aucun jour actif'))
			.toHaveAttribute('tabindex', '-1');
		(first.element() as HTMLButtonElement).focus();
		await userEvent.keyboard('{ArrowDown}{ArrowRight}');
		const target = page.getByTitle('Bob — semaine du 19 oct. (vacances) : 1 jour actif');
		await expect.element(target).toHaveFocus();
		await expect
			.element(
				page.getByText('Bob — semaine du 19 oct. (vacances) : 1 jour actif', { exact: true }).last()
			)
			.toBeVisible();
	});

	it('N4 : la semaine de vacances porte le repère', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		await expect
			.element(page.getByTitle('semaine du 19 oct. (vacances)', { exact: true }))
			.toBeInTheDocument();
		await expect
			.element(page.getByTitle('semaine du 12 oct.', { exact: true }))
			.not.toBeInTheDocument();
	});

	it('masque les noms en mode projection', async () => {
		mockFetch(GRID);
		await render(ClassRegularityGrid, { classId: 'class-1', anonymized: true });
		await expect
			.element(page.getByText(`${lore.entities.student} 1`, { exact: true }))
			.toBeVisible();
		await expect.element(page.getByText('Alice', { exact: true })).not.toBeInTheDocument();
	});

	it('classe vide', async () => {
		mockFetch({ weeks: GRID.weeks, students: [] });
		await render(ClassRegularityGrid, { classId: 'class-1' });
		await expect
			.element(page.getByText(`Aucun ${lore.entities.student} dans ce ${lore.entities.class}.`))
			.toBeVisible();
	});

	it('E1 : chargement en échec → message dans le cadre', async () => {
		mockFetch({ error: 'boom' }, false);
		await render(ClassRegularityGrid, { classId: 'class-1' });
		await expect.element(page.getByRole('alert')).toHaveTextContent('boom');
		await expect.element(page.getByText('Régularité', { exact: true })).toBeVisible();
	});

	it('V298 : projection, lignes rangées par numéro de page', async () => {
		mockFetch(GRID);
		// Alice (s1) porte le 2, Bob (s2) le 1 : Bob passe en tête
		const { container } = await render(ClassRegularityGrid, {
			classId: 'class-1',
			anonymized: true,
			projectionNumbers: new Map([
				['s1', 2],
				['s2', 1]
			])
		});
		await expect
			.element(page.getByText(`${lore.entities.student} 2`, { exact: true }).first())
			.toBeVisible();
		const text = container.textContent ?? '';
		expect(text.indexOf(`${lore.entities.student} 1`)).toBeLessThan(
			text.indexOf(`${lore.entities.student} 2`)
		);
	});
});
