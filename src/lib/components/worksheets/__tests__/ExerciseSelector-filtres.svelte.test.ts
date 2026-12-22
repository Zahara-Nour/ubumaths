/**
 * Sélecteur d'exercices d'une fiche — filtres de la banque (ADR 0058 point 9, PR 5b)
 *
 * Mêmes filtres que la bibliothèque, gardés dans l'adresse de la fiche : recharger la
 * fiche puis rouvrir le sélecteur redonne les mêmes filtres. Les autres paramètres de
 * l'adresse (`?version=`) restent.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page as screen } from 'vitest/browser';

vi.mock('$app/navigation', () => ({
	replaceState: vi.fn(async (url: string | URL) => {
		window.history.replaceState(window.history.state, '', url);
	})
}));

import ExerciseSelector from '../ExerciseSelector.svelte';
import { lore } from '#lib/config/lore.ts';
import type { ExerciseFilterOptions } from '#lib/exercises/filters.ts';

// Décor

const BAC = '10000000-0000-4000-8000-000000000001';

const filterOptions: ExerciseFilterOptions = {
	nodes: [],
	themeGroups: [],
	sourceTypes: [{ id: BAC, name: 'Bac' }],
	examPapers: []
};

const initialHref = window.location.href;
let requests: URL[] = [];

function setAddress(query: string) {
	const url = new URL(initialHref);
	url.search = query;
	window.history.replaceState(window.history.state, '', url);
}

const address = () => new URL(window.location.href).searchParams;
const lastRequest = () => requests.at(-1)?.searchParams;

async function openSelector() {
	await render(ExerciseSelector, { props: { onSelect: vi.fn(), filterOptions } });
	await screen.getByRole('button', { name: `Ajouter des ${lore.learning.exercise}s` }).click();
	await expect.poll(() => requests.length).toBeGreaterThan(0);
}

beforeEach(() => {
	requests = [];
	const realFetch = window.fetch.bind(window);
	vi.spyOn(window, 'fetch').mockImplementation(async (input, init) => {
		const url = new URL(input instanceof Request ? input.url : String(input), initialHref);
		if (url.pathname !== '/api/exercises') return realFetch(input, init);
		requests.push(url);
		return Response.json({
			exercises: [],
			pagination: { page: 1, limit: 20, total: 0, totalPages: 0 }
		});
	});
});

afterEach(() => {
	vi.restoreAllMocks();
	window.history.replaceState(window.history.state, '', initialHref);
});

// Tests

describe('ExerciseSelector — filtres dans l’adresse de la fiche', () => {
	it('à l’ouverture, reprend les filtres de l’adresse', async () => {
		setAddress(`?version=2&level=2&category=technique&source=${BAC}&search=suite`);
		await openSelector();
		expect(lastRequest()?.get('level')).toBe('2');
		expect(lastRequest()?.get('category')).toBe('technique');
		expect(lastRequest()?.get('source')).toBe(BAC);
		expect(lastRequest()?.get('search')).toBe('suite');
		expect(lastRequest()?.has('version')).toBe(false);
	});

	it('ignore une valeur invalide et les filtres que le sélecteur ne montre pas', async () => {
		setAddress('?level=inconnu&non_rangees=1&tags=algebre');
		await openSelector();
		expect([...(lastRequest()?.keys() ?? [])].sort()).toEqual(['limit', 'page']);
	});

	it('la recherche s’écrit dans l’adresse, sans toucher à la version affichée', async () => {
		setAddress('?version=2');
		await openSelector();
		await screen.getByRole('searchbox').fill('exponentielle');
		await expect.poll(() => lastRequest()?.get('search')).toBe('exponentielle');
		expect(address().get('search')).toBe('exponentielle');
		expect(address().get('version')).toBe('2');
	});

	it('aucun résultat : « Retirer les filtres » vide les filtres et l’adresse', async () => {
		setAddress('?version=2&level=2&search=suite');
		await openSelector();
		await screen.getByRole('button', { name: 'Retirer les filtres' }).click();
		await expect.poll(() => lastRequest()?.has('level')).toBe(false);
		expect(address().toString()).toBe('version=2');
	});

	it('le panneau de la bibliothèque s’ouvre, sans la case « non rangées »', async () => {
		await openSelector();
		await screen.getByRole('button', { name: 'Afficher les filtres' }).click();
		await expect.element(screen.getByRole('combobox', { name: /^Niveau :/ })).toBeVisible();
		await expect.element(screen.getByRole('combobox', { name: /^Correction :/ })).toBeVisible();
		expect(document.body.textContent).not.toContain('rangées sur aucune notion');
	});
});
