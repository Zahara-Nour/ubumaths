/**
 * ClassCompetenceGrid — component tests (Widget F famille B).
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ClassCompetenceGrid from '../ClassCompetenceGrid.svelte';

const sampleGrid = {
	students: [
		{ id: 's1', display_name: 'Alice' },
		{ id: 's2', display_name: 'Bob' }
	],
	competences: [
		{ id: 'c1', code: 'CHER', name: 'Chercher', display_order: 1 },
		{ id: 'c2', code: 'MOD', name: 'Modéliser', display_order: 2 }
	],
	cells: {
		's1:c1': 'satisfaisante',
		's1:c2': 'fragile',
		's2:c1': null,
		's2:c2': 'tres_bonne'
	},
	columnSatisfaitPct: { c1: 50, c2: 50 },
	last_saisie_at: '2026-06-09T12:00:00Z'
};

describe('ClassCompetenceGrid', () => {
	let originalFetch: typeof globalThis.fetch;
	beforeEach(() => {
		originalFetch = globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	function mockFetch(payload: unknown) {
		globalThis.fetch = vi.fn().mockResolvedValue({
			ok: true,
			json: async () => payload
		} as Response);
	}

	it('renders competence column headers', async () => {
		mockFetch(sampleGrid);
		await render(ClassCompetenceGrid, { classId: 'class-1' });
		await expect.element(page.getByText('Chercher')).toBeVisible();
		await expect.element(page.getByText('Modéliser')).toBeVisible();
	});

	it('V299 : niveau non saisi = case « – », pas l’icône d’« insuffisante »', async () => {
		mockFetch(sampleGrid);
		const { container } = await render(ClassCompetenceGrid, { classId: 'class-1' });
		await expect.element(page.getByText('Chercher')).toBeVisible();
		const empty = container.querySelector('td[title="Non saisi"] span');
		expect(empty?.textContent?.trim()).toBe('–');
		await expect
			.element(
				page.getByText('Niveaux des 6 compétences, saisis par vous. « – » : pas encore saisi.')
			)
			.toBeVisible();
		expect(container.textContent ?? '').not.toMatch(/famille B/);
	});

	it('shows freshness chip when last_saisie_at present', async () => {
		mockFetch(sampleGrid);
		await render(ClassCompetenceGrid, { classId: 'class-1' });
		await expect.element(page.getByText(/Dernière saisie/)).toBeVisible();
	});

	it('shows "no students" empty state', async () => {
		mockFetch({
			students: [],
			competences: sampleGrid.competences,
			cells: {},
			columnSatisfaitPct: {},
			last_saisie_at: null
		});
		await render(ClassCompetenceGrid, { classId: 'class-1' });
		await expect
			.element(page.getByText(`Aucun ${lore.entities.student} dans ce ${lore.entities.class}.`))
			.toBeVisible();
	});

	it('anonymizes student names in projection mode', async () => {
		mockFetch(sampleGrid);
		await render(ClassCompetenceGrid, { classId: 'class-1', anonymized: true });
		await expect.element(page.getByText(`${lore.entities.student} 1`)).toBeVisible();
		await expect.element(page.getByText(`${lore.entities.student} 2`)).toBeVisible();
	});

	it('V298 : projection, lignes rangées par numéro de page', async () => {
		mockFetch(sampleGrid);
		// Alice (s1) porte le 2, Bob (s2) le 1 : Bob passe en tête
		const { container } = await render(ClassCompetenceGrid, {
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
