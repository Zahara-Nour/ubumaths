/**
 * ClassCurriculumPointGrid — component tests.
 *
 * Mock fetch + smoke checks rendering grille / sort / mode projection.
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ClassCurriculumPointGrid from '../ClassCurriculumPointGrid.svelte';

const sampleGrid = {
	students: [
		{ id: 's1', display_name: 'Alice Martin' },
		{ id: 's2', display_name: 'Bob Dupont' }
	],
	points: [
		{ id: 'cap1', name: 'Additionner', notion_name: 'Entiers' },
		{ id: 'cap2', name: 'Comparer $\\frac{1}{2}$ et $\\frac{1}{3}$', notion_name: 'Fractions' }
	],
	cells: {
		's1:cap1': 'acquise_en_memoire',
		's1:cap2': 'a_remedier',
		's2:cap1': 'en_apprentissage',
		's2:cap2': 'non_commencee'
	},
	columnStats: {
		cap1: { acquise_pct: 50, remediate_pct: 0 },
		cap2: { acquise_pct: 0, remediate_pct: 50 }
	}
};

describe('ClassCurriculumPointGrid', () => {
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

	it('renders student names, point names and notions after fetch', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect.element(page.getByText('Alice Martin')).toBeVisible();
		await expect.element(page.getByText('Bob Dupont')).toBeVisible();
		await expect.element(page.getByText('Additionner')).toBeVisible();
		// Le nom du point est rendu (LaTeX compris), sous l'étiquette de sa notion.
		await expect.element(page.getByText(/^Comparer/)).toBeVisible();
		expect(document.querySelector('thead math-span')).not.toBeNull();
		await expect.element(page.getByText('Fractions')).toBeVisible();
	});

	it('V299 : légende des icônes sous le titre, sans jargon FSRS', async () => {
		mockFetch(sampleGrid);
		const { container } = await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		const legend = page.getByRole('list', { name: 'Légende' });
		await expect.element(legend).toBeVisible();
		const items = [...container.querySelectorAll('ul[aria-label="Légende"] li')].map((li) =>
			(li.textContent ?? '').trim()
		);
		expect(items).toEqual([
			'À remédier',
			'À renforcer',
			'En apprentissage',
			'Acquise',
			'Non commencée'
		]);
		await expect
			.element(
				page.getByText(
					`Où en est chaque ${lore.entities.student} sur chaque point, d’après ses révisions.`
				)
			)
			.toBeVisible();
		expect(container.textContent ?? '').not.toMatch(/FSRS/);
	});

	it('shows empty state when class has no students', async () => {
		mockFetch({ students: [], points: [], cells: {}, columnStats: {} });
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect
			.element(page.getByText(`Aucun ${lore.entities.student} dans ce ${lore.entities.class}.`))
			.toBeVisible();
	});

	it('shows "no points" message when students have no skill_attempts', async () => {
		mockFetch({
			students: [{ id: 's1', display_name: 'Alice' }],
			points: [],
			cells: {},
			columnStats: {}
		});
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect.element(page.getByText(/Aucun point du programme travaillé/)).toBeVisible();
	});

	it('renders column stats (% acquise / % à remédier)', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect.element(page.getByText('50%').first()).toBeVisible();
	});

	it('replaces student names by anonymized labels in projection mode', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, { classId: 'class-1', anonymized: true });
		await expect.element(page.getByText(`${lore.entities.student} 1`)).toBeVisible();
		await expect.element(page.getByText(`${lore.entities.student} 2`)).toBeVisible();
	});

	it('le nom de l’élève mène à son suivi, qui reviendra à cette analytique', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect
			.element(page.getByRole('link', { name: 'Alice Martin' }))
			.toHaveAttribute('href', '/dashboard/teacher/students/s1?depuis=analytique&classe=class-1');
	});

	it('mode projection : aucun lien vers le suivi (il afficherait le vrai nom)', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, { classId: 'class-1', anonymized: true });
		await expect.element(page.getByText(`${lore.entities.student} 1`)).toBeVisible();
		expect(document.querySelectorAll('a[href*="/dashboard/teacher/students/"]')).toHaveLength(0);
	});

	it('renders error message when fetch fails', async () => {
		globalThis.fetch = vi.fn().mockResolvedValue({
			ok: false,
			status: 500,
			json: async () => ({ error: 'Internal' })
		} as Response);
		await render(ClassCurriculumPointGrid, { classId: 'class-1' });
		await expect.element(page.getByText('⚠ Internal')).toBeVisible();
	});

	it('V298 : projection, numéros de la page et infobulles sans vrai nom', async () => {
		mockFetch(sampleGrid);
		await render(ClassCurriculumPointGrid, {
			classId: 'class-1',
			anonymized: true,
			projectionNumbers: new Map([
				['s1', 4],
				['s2', 7]
			])
		});
		await expect.element(page.getByText(`${lore.entities.student} 4`)).toBeVisible();
		await expect.element(page.getByText(`${lore.entities.student} 7`)).toBeVisible();
		const titles = [...document.querySelectorAll('[title]')].map((e) => e.getAttribute('title'));
		expect(titles.some((t) => t?.startsWith(`${lore.entities.student} 4 — `))).toBe(true);
		expect(titles.filter((t) => /Alice|Bob/.test(t ?? ''))).toEqual([]);
	});
});
