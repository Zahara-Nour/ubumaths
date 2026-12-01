/**
 * C17 — page « Séries » : badge « verrouillée », Modifier désactivé si
 * verrouillée, Dupliquer / Supprimer / Créer une évaluation.
 * Q46 — même menu de forme que le panier à côté de « Copier le lien ».
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

const goto = vi.hoisted(() => vi.fn(async () => {}));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({ goto })
);

const toaster = vi.hoisted(() => ({
	success: vi.fn(),
	error: vi.fn(),
	warning: vi.fn(),
	info: vi.fn()
}));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({ toaster }));

import Page from '../+page.svelte';
import type { SeriesWithUsage } from '#lib/types/evaluation.ts';
import { parseSeriesLink } from '#lib/validation/series.ts';

const ITEM = {
	templateId: '11111111-1111-4111-8111-111111111111',
	quantity: 4,
	delay: 20
};

function series(overrides: Partial<SeriesWithUsage>): SeriesWithUsage {
	return {
		id: 'serie-libre',
		title: 'Tables de 7',
		description: null,
		grade: '6',
		items: [ITEM],
		notion_node_id: null,
		series_type: null,
		group_name: null,
		part_name: null,
		created_by: 'prof',
		created_at: '2026-09-30T10:00:00Z',
		updated_at: '2026-09-30T10:00:00Z',
		locked: false,
		evaluations_count: 0,
		...overrides
	};
}

async function renderPage(list: SeriesWithUsage[]) {
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, { target: main, props: { data: { series: list } } as never });
}

describe('Page Séries (C17)', () => {
	it('série verrouillée : badge et « Modifier » désactivé ; libre : actif', async () => {
		const { container } = await renderPage([
			series({ id: 'serie-verrouillee', title: 'Verrouillée', locked: true, evaluations_count: 1 }),
			series({ id: 'serie-libre', title: 'Libre' })
		]);

		const cards = container.querySelectorAll('[data-testid="series-card"]');
		expect(cards).toHaveLength(2);
		const [locked, free] = Array.from(cards);

		expect(locked.textContent).toContain('verrouillée');
		expect(free.textContent).not.toContain('verrouillée');

		const editButton = (card: Element) =>
			Array.from(card.querySelectorAll('button')).find((b) => b.textContent?.includes('Modifier'))!;
		expect(editButton(locked).disabled).toBe(true);
		expect(editButton(free).disabled).toBe(false);
	});

	it('chaque série propose Dupliquer, Supprimer, Copier le lien et Créer une évaluation', async () => {
		await renderPage([series({})]);
		for (const label of ['Dupliquer', 'Supprimer', 'Copier le lien', 'Créer un contrôle']) {
			await expect.element(page.getByRole('button', { name: label })).toBeVisible();
		}
	});

	it('« Créer une évaluation » ouvre le formulaire sur CETTE série', async () => {
		await renderPage([series({ id: 'serie-42' })]);
		await page.getByRole('button', { name: 'Créer un contrôle' }).click();
		expect(goto).toHaveBeenCalledWith('/dashboard/teacher/assessments/new?series=serie-42');
	});

	it('aucune série : invitation à composer un panier', async () => {
		await renderPage([]);
		await expect.element(page.getByText("Aucune série pour l'instant.")).toBeVisible();
	});
});

describe('Page Séries — lien de série (Q44, Q46)', () => {
	let writeText: ReturnType<typeof vi.fn>;

	beforeEach(() => {
		writeText = vi.fn(async () => {});
		Object.defineProperty(navigator, 'clipboard', { value: { writeText }, configurable: true });
		Object.values(toaster).forEach((fn) => fn.mockClear());
	});

	it('par défaut : lien sans forme, vers le panier', async () => {
		await renderPage([series({})]);
		await page.getByRole('button', { name: 'Copier le lien' }).click();

		await vi.waitFor(() => expect(writeText).toHaveBeenCalledTimes(1));
		const link = new URL(writeText.mock.calls[0][0] as string);
		expect(link.pathname).toBe('/automaths/panier');
		expect(link.searchParams.has('categories')).toBe(false);
		expect(parseSeriesLink(link.searchParams)).toEqual({ success: true, lines: [ITEM] });
		expect(toaster.success).toHaveBeenCalledWith('Lien copié');
	});

	it('« En classe » : lien qui lance la série sous cette forme', async () => {
		await renderPage([series({})]);
		await page.getByRole('combobox', { name: 'Forme du lien' }).click();
		await page.getByRole('option', { name: 'En classe' }).click();
		await page.getByRole('button', { name: 'Copier le lien' }).click();

		await vi.waitFor(() => expect(writeText).toHaveBeenCalledTimes(1));
		const link = new URL(writeText.mock.calls[0][0] as string);
		expect(link.pathname).toBe('/automaths/test');
		expect(link.searchParams.get('mode')).toBe('display');
	});

	it('« Course aux nombres » : une durée est proposée et portée par le lien', async () => {
		await renderPage([series({})]);
		await page.getByRole('combobox', { name: 'Forme du lien' }).click();
		await page.getByRole('option', { name: 'Course aux nombres' }).click();
		await page.getByLabelText('Temps limite (minutes)').fill('12');
		await page.getByRole('button', { name: 'Copier le lien' }).click();

		await vi.waitFor(() => expect(writeText).toHaveBeenCalledTimes(1));
		const link = new URL(writeText.mock.calls[0][0] as string);
		expect(link.searchParams.get('mode')).toBe('course');
		expect(link.searchParams.get('time')).toBe('720');
	});
});
