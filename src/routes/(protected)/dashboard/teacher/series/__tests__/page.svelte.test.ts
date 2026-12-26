/**
 * C17 — page « Séries » : badge « verrouillée », Modifier désactivé si
 * verrouillée, Dupliquer / Supprimer / Créer un contrôle.
 * Q46 — même menu de forme que le panier à côté de « Copier le lien », dans la
 * fenêtre « Partager » (chantier `series-tuiles`).
 * `series-tuiles` — « Lancer », actions en icônes, contrôles cliquables, filtres.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

const goto = vi.hoisted(() => vi.fn(async (_url: string | URL) => {}));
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

/** Bouton d'une carte, par son nom accessible (icône seule : `aria-label`) */
function cardButton(card: Element, name: string): HTMLButtonElement {
	const found = Array.from(card.querySelectorAll('button')).find(
		(b) => b.getAttribute('aria-label') === name || b.textContent?.trim() === name
	);
	if (!found) throw new Error(`Bouton « ${name} » absent`);
	return found;
}

function cards(container: Element): Element[] {
	return Array.from(container.querySelectorAll('[data-testid="series-card"]'));
}

describe('Page Séries (C17)', () => {
	it('série verrouillée : badge et « Modifier » désactivé ; libre : actif', async () => {
		const { container } = await renderPage([
			series({ id: 'serie-verrouillee', title: 'Verrouillée', locked: true, evaluations_count: 1 }),
			series({ id: 'serie-libre', title: 'Libre' })
		]);

		const [locked, free] = cards(container);
		expect(cards(container)).toHaveLength(2);

		expect(locked.textContent).toContain('verrouillée');
		expect(free.textContent).not.toContain('verrouillée');
		expect(cardButton(locked, 'Modifier').disabled).toBe(true);
		expect(cardButton(free, 'Modifier').disabled).toBe(false);
	});

	it('chaque série propose Lancer, Créer un contrôle et les actions en icônes', async () => {
		const { container } = await renderPage([series({})]);
		for (const label of [
			'Lancer',
			'Créer un contrôle',
			'Modifier',
			'Dupliquer',
			'Supprimer',
			'Partager'
		]) {
			await expect.element(page.getByRole('button', { name: label, exact: true })).toBeVisible();
		}
		// Les actions secondaires n'ont plus de texte : icône seule, info-bulle
		const [card] = cards(container);
		for (const label of ['Modifier', 'Dupliquer', 'Supprimer', 'Partager']) {
			const button = cardButton(card, label);
			expect(button.textContent?.trim()).toBe('');
			expect(button.title).not.toBe('');
		}
		// Le menu de forme du lien n'est plus sur la tuile
		expect(card.querySelector('[role="combobox"]')).toBeNull();
		expect(page.getByRole('combobox', { name: 'Forme du lien' }).elements()).toHaveLength(0);
	});

	it('« Créer un contrôle » ouvre le formulaire sur CETTE série', async () => {
		await renderPage([series({ id: 'serie-42' })]);
		await page.getByRole('button', { name: 'Créer un contrôle' }).click();
		expect(goto).toHaveBeenCalledWith('/dashboard/teacher/assessments/new?series=serie-42');
	});

	it('aucune série : invitation à composer un panier', async () => {
		await renderPage([]);
		await expect.element(page.getByText("Aucune série pour l'instant.")).toBeVisible();
	});
});

describe('Page Séries — Lancer', () => {
	beforeEach(() => goto.mockClear());

	it('« Lancer » puis « En classe » : la série sous cette forme, retour à « Mes séries »', async () => {
		await renderPage([series({})]);
		await page.getByRole('button', { name: 'Lancer', exact: true }).click();
		await page.getByRole('button', { name: /En classe/ }).click();

		await vi.waitFor(() => expect(goto).toHaveBeenCalledTimes(1));
		const target = new URL(String(goto.mock.calls[0][0]), 'https://exemple.test');
		expect(target.pathname).toBe('/automaths/test');
		expect(target.searchParams.get('mode')).toBe('display');
		expect(target.searchParams.get('depuis')).toBe('series');
		expect(parseSeriesLink(target.searchParams)).toEqual({ success: true, lines: [ITEM] });
	});

	it('Course aux nombres : le temps choisi est porté par le lancement', async () => {
		await renderPage([series({})]);
		await page.getByRole('button', { name: 'Lancer', exact: true }).click();
		await page.getByRole('button', { name: /Course aux nombres/ }).click();
		await page.getByLabelText('Temps imparti (minutes)').fill('3');
		await page.getByRole('button', { name: 'Commencer le test' }).click();

		await vi.waitFor(() => expect(goto).toHaveBeenCalledTimes(1));
		const target = new URL(String(goto.mock.calls[0][0]), 'https://exemple.test');
		expect(target.searchParams.get('mode')).toBe('course');
		expect(target.searchParams.get('time')).toBe('180');
	});
});

describe('Page Séries — nombre de contrôles', () => {
	it('aucun contrôle : rien d’affiché ; sinon un lien vers ces contrôles', async () => {
		const { container } = await renderPage([
			series({ id: 'sans', title: 'Sans contrôle', evaluations_count: 0 }),
			series({ id: 'avec', title: 'Avec contrôles', evaluations_count: 2 })
		]);
		const [without, withSome] = cards(container);
		expect(without.querySelector('a[href*="assessments"]')).toBeNull();
		expect(without.querySelector('[data-slot="card-content"]')?.textContent).not.toContain(
			'contrôle'
		);

		const link = withSome.querySelector('a[href*="assessments"]');
		expect(link?.textContent?.trim()).toBe('2 contrôles');
		expect(link?.getAttribute('href')).toBe('/dashboard/teacher/assessments?serie=avec');
	});
});

describe('Page Séries — filtres', () => {
	const LIST = [
		series({ id: 'a', title: 'Tables de 7', grade: '6' }),
		series({ id: 'b', title: 'Équations du premier degré', grade: '4' }),
		series({ id: 'c', title: 'Tables de 8', grade: '5' })
	];

	function titles(container: Element): string[] {
		return cards(container).map(
			(c) => c.querySelector('[data-slot="card-title"]')?.textContent ?? ''
		);
	}

	it('recherche dans le titre, sans tenir compte des accents ni des majuscules', async () => {
		const { container } = await renderPage(LIST);
		await page.getByRole('searchbox', { name: 'Rechercher une série' }).fill('equation');
		await vi.waitFor(() => expect(titles(container)).toEqual(['Équations du premier degré']));
	});

	it('niveau : seules les séries de ce niveau ; le menu ne propose que les niveaux présents', async () => {
		const { container } = await renderPage(LIST);
		await page.getByRole('combobox', { name: 'Niveau' }).click();
		const options = page.getByRole('option');
		await expect.element(options.first()).toBeVisible();
		expect(options.elements().map((o) => o.textContent?.replace('✓', '').trim())).toEqual([
			'Tous les niveaux',
			'6ème',
			'5ème',
			'4ème'
		]);
		await page.getByRole('option', { name: '5ème' }).click();
		await vi.waitFor(() => expect(titles(container)).toEqual(['Tables de 8']));
	});

	it('aucune série ne correspond : message et bouton pour tout réafficher', async () => {
		const { container } = await renderPage(LIST);
		await page.getByRole('searchbox', { name: 'Rechercher une série' }).fill('zzz');
		await expect.element(page.getByText('Aucune série ne correspond.')).toBeVisible();
		await page.getByRole('button', { name: 'Effacer les filtres' }).click();
		await vi.waitFor(() => expect(cards(container)).toHaveLength(3));
	});
});

describe('Page Séries — Partager : lien de série (Q44, Q46)', () => {
	let writeText: ReturnType<typeof vi.fn>;

	beforeEach(() => {
		writeText = vi.fn(async () => {});
		Object.defineProperty(navigator, 'clipboard', { value: { writeText }, configurable: true });
		Object.values(toaster).forEach((fn) => fn.mockClear());
	});

	async function openShare() {
		await renderPage([series({})]);
		await page.getByRole('button', { name: 'Partager', exact: true }).click();
		await expect.element(page.getByRole('dialog')).toBeVisible();
	}

	it('par défaut : lien sans forme, vers le panier', async () => {
		await openShare();
		await page.getByRole('button', { name: 'Copier le lien' }).click();

		await vi.waitFor(() => expect(writeText).toHaveBeenCalledTimes(1));
		const link = new URL(writeText.mock.calls[0][0] as string);
		expect(link.pathname).toBe('/automaths/panier');
		expect(link.searchParams.has('categories')).toBe(false);
		expect(parseSeriesLink(link.searchParams)).toEqual({ success: true, lines: [ITEM] });
		expect(toaster.success).toHaveBeenCalledWith('Lien copié');
	});

	it('« En classe » : lien qui lance la série sous cette forme', async () => {
		await openShare();
		await page.getByRole('combobox', { name: 'Forme du lien' }).click();
		await page.getByRole('option', { name: 'En classe' }).click();
		await page.getByRole('button', { name: 'Copier le lien' }).click();

		await vi.waitFor(() => expect(writeText).toHaveBeenCalledTimes(1));
		const link = new URL(writeText.mock.calls[0][0] as string);
		expect(link.pathname).toBe('/automaths/test');
		expect(link.searchParams.get('mode')).toBe('display');
	});

	it('« Course aux nombres » : une durée est proposée et portée par le lien', async () => {
		await openShare();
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
