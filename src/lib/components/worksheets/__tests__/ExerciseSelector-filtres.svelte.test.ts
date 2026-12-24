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

const CLASS_A = '30000000-0000-4000-8000-000000000001';
const BAC = '10000000-0000-4000-8000-000000000001';

const filterOptions: ExerciseFilterOptions = {
	nodes: [],
	themeGroups: [],
	sourceTypes: [{ id: BAC, name: 'Bac' }],
	examPapers: [],
	classes: [{ id: CLASS_A, name: '1re A' }]
};

const initialHref = window.location.href;
let requests: URL[] = [];
let totalPages = 0;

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
	totalPages = 0;
	const realFetch = window.fetch.bind(window);
	vi.spyOn(window, 'fetch').mockImplementation(async (input, init) => {
		const url = new URL(input instanceof Request ? input.url : String(input), initialHref);
		if (url.pathname !== '/api/exercises') return realFetch(input, init);
		requests.push(url);
		return Response.json({
			exercises: [],
			pagination: { page: 1, limit: 20, total: 0, totalPages }
		});
	});
});

afterEach(() => {
	vi.useRealTimers();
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

	it('« Pas encore donné à » : choisir une classe filtre et s’écrit dans l’adresse', async () => {
		setAddress('?version=2');
		await openSelector();
		await screen.getByRole('button', { name: 'Afficher les filtres' }).click();
		await screen.getByRole('combobox', { name: 'Pas encore donné à : Peu importe' }).click();
		await screen.getByRole('option', { name: '1re A' }).click();
		await screen.getByRole('button', { name: lore.actions.filter }).click();
		await expect.poll(() => lastRequest()?.get('not_given_to')).toBe(CLASS_A);
		expect(address().get('not_given_to')).toBe(CLASS_A);
		expect(address().get('version')).toBe('2');
	});

	it('une classe absente de la liste est ignorée', async () => {
		setAddress(`?not_given_to=${BAC}`);
		await openSelector();
		expect(lastRequest()?.has('not_given_to')).toBe(false);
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

	it('page suivante : les filtres de la liste affichée, pas ceux en cours de saisie', async () => {
		totalPages = 3;
		setAddress('?level=2');
		await openSelector();
		await screen.getByRole('button', { name: 'Afficher les filtres' }).click();
		await screen.getByRole('combobox', { name: /^Catégorie :/ }).click();
		await screen.getByRole('option', { name: 'Technique' }).click();
		await screen.getByRole('button', { name: 'Page suivante' }).click();
		await expect.poll(() => lastRequest()?.get('page')).toBe('2');
		expect(lastRequest()?.get('level')).toBe('2');
		expect(lastRequest()?.has('category')).toBe(false);
	});

	it('fermer juste après avoir tapé : ni requête ni adresse après coup', async () => {
		await openSelector();
		const before = requests.length;
		// Horloge simulée : sur une machine lente, le clic arrivait après les 400 ms réelles
		vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] });
		await screen.getByRole('searchbox').fill('suite');
		await screen.getByRole('button', { name: lore.actions.cancel }).click();
		await vi.advanceTimersByTimeAsync(600);
		expect(requests.length).toBe(before);
		expect(address().has('search')).toBe(false);
	});

	it('le panneau de la bibliothèque s’ouvre, sans la case « non rangées »', async () => {
		await openSelector();
		await screen.getByRole('button', { name: 'Afficher les filtres' }).click();
		await expect.element(screen.getByRole('combobox', { name: /^Niveau :/ })).toBeVisible();
		await expect.element(screen.getByRole('combobox', { name: /^Correction :/ })).toBeVisible();
		expect(document.body.textContent).not.toContain('rangées sur aucune notion');
	});
});
