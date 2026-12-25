/** « Donner » une série à des élèves choisis (chantier `donner-serie`) */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

const toaster = vi.hoisted(() => ({ success: vi.fn(), error: vi.fn() }));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({ toaster }));

import GiveSeriesDialog from '../GiveSeriesDialog.svelte';

const OVERVIEW = {
	classes: [
		{ id: 'c1', name: 'Cours de Léa', students: [{ id: 'lea', name: 'Léa Fictive' }] },
		{ id: 'c2', name: 'Cours de Tom', students: [{ id: 'tom', name: 'Tom Fictif' }] }
	],
	assignments: [
		{
			id: 'don-tom',
			studentId: 'tom',
			studentName: 'Tom Fictif',
			dueDate: null,
			note: null,
			runs: 2,
			first: { correct: 6, total: 10 },
			best: { correct: 9, total: 10 },
			doneAt: '2026-12-22T10:00:00Z',
			missedTitles: ['Dériver un produit']
		}
	]
};

const appels: { url: string; method: string; body: unknown }[] = [];
let reponsePost: () => Response;

beforeEach(() => {
	appels.length = 0;
	vi.clearAllMocks();
	reponsePost = () => Response.json({ given: 1, alreadyGiven: 0 }, { status: 201 });
	vi.stubGlobal('fetch', async (url: string, init?: RequestInit) => {
		const method = init?.method ?? 'GET';
		appels.push({ url, method, body: init?.body ? JSON.parse(String(init.body)) : null });
		if (method === 'POST') return reponsePost();
		if (method === 'DELETE') return new Response(null, { status: 204 });
		return Response.json(OVERVIEW);
	});
});
afterEach(() => vi.unstubAllGlobals());

const ouvrir = async () =>
	await render(GiveSeriesDialog, { open: true, series: { id: 'serie', title: 'Dérivation' } });

describe('GiveSeriesDialog', () => {
	it('donne aux élèves cochés, avec la consigne', async () => {
		await ouvrir();
		const donner = page.getByRole('button', { name: /^Donner/ });
		await expect.element(donner).toBeDisabled();
		await page.getByRole('checkbox', { name: 'Léa Fictive' }).click();
		await page.getByLabelText('Consigne (facultatif)').fill('Sans calculatrice');
		await page.getByRole('button', { name: 'Donner à 1 élève' }).click();
		await vi.waitFor(() =>
			expect(appels.find((a) => a.method === 'POST')).toEqual({
				url: '/api/series/serie/dons',
				method: 'POST',
				body: { studentIds: ['lea'], dueDate: null, note: 'Sans calculatrice' }
			})
		);
		await vi.waitFor(() => expect(toaster.success).toHaveBeenCalledWith('Série donnée à 1 élève'));
	});

	it('montre qui l’a déjà : case grisée, premier et meilleur résultat, modèles ratés', async () => {
		await ouvrir();
		await expect.element(page.getByRole('checkbox', { name: 'Tom Fictif' })).toBeDisabled();
		const ligne = page.getByTestId('given-series');
		await expect.element(ligne).toHaveTextContent('6 justes sur 10');
		await expect.element(ligne).toHaveTextContent('meilleur : 9 justes sur 10 (2 passages)');
		await expect.element(ligne).toHaveTextContent('Dériver un produit');
	});

	it('retirer demande une confirmation', async () => {
		await ouvrir();
		await page.getByRole('button', { name: 'Retirer la série à Tom Fictif' }).click();
		expect(appels.some((a) => a.method === 'DELETE')).toBe(false);
		await page.getByRole('button', { name: 'Oui, retirer' }).click();
		await vi.waitFor(() =>
			expect(appels.find((a) => a.method === 'DELETE')?.url).toBe('/api/series/serie/dons/don-tom')
		);
	});

	it('refus du serveur : le message s’affiche, le choix reste', async () => {
		reponsePost = () =>
			Response.json({ message: 'Cette échéance est déjà passée' }, { status: 400 });
		await ouvrir();
		await page.getByRole('checkbox', { name: 'Léa Fictive' }).click();
		await page.getByRole('button', { name: 'Donner à 1 élève' }).click();
		await expect.element(page.getByText('Cette échéance est déjà passée')).toBeVisible();
		await expect.element(page.getByRole('checkbox', { name: 'Léa Fictive' })).toBeChecked();
	});
});
