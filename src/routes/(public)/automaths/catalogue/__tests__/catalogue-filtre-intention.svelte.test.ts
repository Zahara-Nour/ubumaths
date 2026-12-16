/**
 * Catalogue Automaths : filtre « Intention » (rendu de la page)
 * =============================================================
 *
 * Phase 0 validée par David le 2026-12-16 (journal `intention-modele`, § 6) :
 * menu « Intention » (Toutes par défaut) à côté du niveau ; filtre appliqué
 * avant le rangement (notions, programme, recherche) ; gardé dans l'adresse
 * (`?intention=methode`) ; valeur inconnue ignorée ; vue Programme : points
 * sans question de l'intention masqués, chapitre vide dit (F9).
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

const pageState = vi.hoisted(() => ({
	url: new URL('http://localhost:5175/automaths/catalogue'),
	state: {}
}));
const replaceState = vi.hoisted(() => vi.fn());
vi.mock('$app/state', () => ({ page: pageState }));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({ replaceState })
);

import Page from '../+page.svelte';
import { notionButton, useWideScreen } from './catalogue-helpers.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

const NODES = [
	{ id: 'b-nombres', kind: 'branch', name: 'Nombres et calculs', parent_id: null, position: 0 },
	{ id: 'n-add', kind: 'notion', name: 'Addition', parent_id: 'b-nombres', position: 0 },
	{ id: 'n-frac', kind: 'notion', name: 'Fractions', parent_id: 'b-nombres', position: 1 },
	{ id: 'n-rel', kind: 'notion', name: 'Relatifs', parent_id: 'b-nombres', position: 2 }
];

function modele(id: string, nodeId: string, options?: Record<string, unknown>) {
	return {
		id,
		type: 'fill_in_blanks',
		title: `Modèle ${id}`,
		classification_node_id: nodeId,
		level: 1,
		grades: ['5'],
		status: 'published',
		options,
		variations: [{ statement: 'Combien font $$1+1$$ ? ____', blanks: [{ expectedAnswer: '2' }] }]
	};
}

const TEMPLATES = [
	modele('add', 'n-add'),
	modele('frac-methode', 'n-frac', { intent: 'method' }),
	modele('frac-cours', 'n-frac', { courseQuestion: true }),
	modele('rel', 'n-rel')
];

function point(id: string, name: string, rubrique: string, order: number, nodeId: string) {
	return { id, name, grade: '5', rubrique, display_order: order, node_id: nodeId };
}

const POINTS = [
	point('p-add', 'Additionner', 'Nombres et calculs > Opérations', 1, 'n-add'),
	point('p-frac', 'Comparer des fractions', 'Nombres et calculs > Fractions', 2, 'n-frac'),
	point('p-rel', 'Additionner des relatifs', 'Nombres et calculs > Fractions', 3, 'n-rel')
];

async function seedTemplatesCache(withProgramme = false) {
	questionTemplatesCache.clear();
	const body = withProgramme
		? { templates: TEMPLATES, nodes: NODES, points: POINTS, templatePoints: {} }
		: { templates: TEMPLATES, nodes: NODES };
	vi.stubGlobal('fetch', async () => new Response(JSON.stringify(body)));
	await questionTemplatesCache.fetchTemplates();
	vi.unstubAllGlobals();
}

function lastUrl(): URL {
	const call = replaceState.mock.calls.at(-1);
	if (!call) throw new Error('adresse jamais réécrite');
	return new URL(String(call[0]), 'http://localhost:5175');
}

function intentMenu() {
	return page.getByRole('combobox', { name: /^Intention :/ });
}

async function chooseIntent(label: string) {
	await intentMenu().click();
	await page.getByRole('option', { name: label, exact: true }).click();
}

describe('Catalogue Automaths — filtre « Intention »', () => {
	beforeEach(async () => {
		await useWideScreen();
		sessionStorage.clear();
		replaceState.mockClear();
		pageState.url = new URL('http://localhost:5175/automaths/catalogue');
		await seedTemplatesCache();
	});

	it('à l’arrivée : toutes les intentions, rien dans l’adresse (F1)', async () => {
		await render(Page);

		await expect.element(intentMenu()).toHaveTextContent('Toutes les intentions');
		await expect.element(notionButton('Addition')).toBeVisible();
		await expect.element(notionButton('Fractions')).toBeVisible();
	});

	it('Méthode : ses seules notions, compteur filtré, intention dans l’adresse (F3, F4)', async () => {
		await render(Page);

		await chooseIntent('Méthode');

		await expect.element(notionButton('Fractions')).toHaveAccessibleName(/1 question/);
		expect(notionButton('Addition').elements()).toHaveLength(0);
		expect(lastUrl().searchParams.get('intention')).toBe('methode');
	});

	it('Cours : l’ancien marqueur compte, la méthode non (F1, F2)', async () => {
		await render(Page);

		await chooseIntent('Cours');

		await expect.element(notionButton('Fractions')).toHaveAccessibleName(/1 question/);
		expect(notionButton('Relatifs').elements()).toHaveLength(0);
	});

	it('Application : les modèles sans intention', async () => {
		await render(Page);

		await chooseIntent('Application');

		await expect.element(notionButton('Addition')).toBeVisible();
		await expect.element(notionButton('Relatifs')).toBeVisible();
		expect(notionButton('Fractions').elements()).toHaveLength(0);
	});

	it('adresse ?intention=methode : le filtre est repris au chargement', async () => {
		pageState.url = new URL('http://localhost:5175/automaths/catalogue?intention=methode');

		await render(Page);

		await expect.element(intentMenu()).toHaveTextContent('Méthode');
		expect(notionButton('Addition').elements()).toHaveLength(0);
	});

	it('intention inconnue dans l’adresse : ignorée, toutes (F8)', async () => {
		pageState.url = new URL('http://localhost:5175/automaths/catalogue?intention=exercice');

		await render(Page);

		await expect.element(intentMenu()).toHaveTextContent('Toutes les intentions');
		await expect.element(notionButton('Addition')).toBeVisible();
	});

	it('aucune question de l’intention : message, et « Toutes les intentions » remet tout (F5)', async () => {
		await render(Page);

		await chooseIntent('Démonstration');

		await expect.element(page.getByText('Aucune question « Démonstration ».')).toBeVisible();
		await page.getByRole('button', { name: 'Toutes les intentions' }).click();
		await expect.element(notionButton('Addition')).toBeVisible();
		expect(lastUrl().searchParams.has('intention')).toBe(false);
	});

	it('recherche sans résultat avec une intention : bouton « Toutes les intentions » (F5)', async () => {
		await render(Page);
		await chooseIntent('Méthode');

		await page.getByRole('searchbox', { name: 'Chercher une question' }).fill('Modèle add');

		await expect.element(page.getByText(/^Aucune question pour/)).toBeVisible();
		await page.getByRole('button', { name: 'Toutes les intentions' }).click();
		await expect.element(page.getByText('1 question', { exact: true })).toBeVisible();
	});

	it('vue Programme : points sans méthode masqués, chapitre vide dit (F9)', async () => {
		await seedTemplatesCache(true);
		pageState.url = new URL(
			'http://localhost:5175/automaths/catalogue?niveau=5&intention=methode&chapitre=fractions'
		);

		await render(Page);

		await expect
			.element(page.getByRole('heading', { name: 'Comparer des fractions' }))
			.toBeVisible();
		expect(page.getByRole('heading', { name: 'Additionner des relatifs' }).elements()).toHaveLength(
			0
		);

		await page
			.getByRole('navigation', { name: 'Chapitres', exact: true })
			.getByRole('button', { name: /^Opérations\s*,/ })
			.click();
		await expect
			.element(page.getByText('Aucune question « Méthode » dans ce chapitre.'))
			.toBeVisible();
	});
});
