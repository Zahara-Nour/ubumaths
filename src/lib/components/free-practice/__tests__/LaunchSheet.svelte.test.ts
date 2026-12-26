/**
 * Travail libre : feuille de lancement (chantier `travail-libre`, PR 2)
 *
 * - « Tout » et la Saisie choisis d'office ;
 * - une sous-notion restreint les modèles tirés ;
 * - la forme choisie est celle lancée ;
 * - notion de moins de 4 modèles : la série est plus courte, la feuille le dit ;
 * - « vu en classe » (PR 3) : dit à côté de la branche, rien sans lui.
 */
import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import LaunchSheet from '../LaunchSheet.svelte';
import type { CatalogueNotion } from '#lib/questions/catalogue.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';

const modele = (id: string) => ({ id, level: 1 }) as unknown as QuestionTemplate;

const DECIMAUX: CatalogueNotion = {
	id: 'n-dec',
	name: 'Décimaux : calculs',
	rubrics: [
		{ id: null, name: 'Général', templates: [modele('g1')] },
		{ id: 's-add', name: 'addition', templates: [modele('a1'), modele('a2')] },
		{ id: 's-mul', name: 'multiplication', templates: [modele('m1'), modele('m2'), modele('m3')] }
	]
};

async function ouvrir(notion: CatalogueNotion) {
	const onlaunch = vi.fn();
	await render(LaunchSheet, { open: true, notion, branchName: 'Nombres et calculs', onlaunch });
	return onlaunch;
}

describe('LaunchSheet', () => {
	it('vu en classe : dit à côté de la branche', async () => {
		await render(LaunchSheet, {
			open: true,
			notion: DECIMAUX,
			branchName: 'Nombres et calculs',
			seenNote: 'vu en classe il y a 3 jours',
			onlaunch: vi.fn()
		});
		await expect
			.element(page.getByText('Nombres et calculs · vu en classe il y a 3 jours'))
			.toBeVisible();
	});

	it('sans « vu » : la branche seule', async () => {
		await ouvrir(DECIMAUX);
		await expect.element(page.getByText('Nombres et calculs', { exact: true })).toBeVisible();
	});

	it('toute la notion, en Saisie, par défaut', async () => {
		const onlaunch = await ouvrir(DECIMAUX);
		await expect.element(page.getByText('10 questions · 6 modèles publiés')).toBeVisible();
		await expect
			.element(page.getByRole('button', { name: 'Tout' }))
			.toHaveAttribute('aria-pressed', 'true');
		await expect
			.element(page.getByRole('button', { name: 'Saisie' }))
			.toHaveAttribute('aria-pressed', 'true');
		await page.getByRole('button', { name: "C'est parti !" }).click();
		const [templates, mode] = onlaunch.mock.calls[0];
		expect(templates.map((t: QuestionTemplate) => t.id)).toEqual([
			'g1',
			'a1',
			'a2',
			'm1',
			'm2',
			'm3'
		]);
		expect(mode).toBe('typing');
	});

	it('une sous-notion et une forme choisies : ce sont elles qui partent', async () => {
		const onlaunch = await ouvrir(DECIMAUX);
		await page.getByRole('button', { name: 'multiplication' }).click();
		await page.getByRole('button', { name: 'Flash-cards' }).click();
		await expect.element(page.getByText('9 questions · 3 modèles publiés')).toBeVisible();
		await page.getByRole('button', { name: "C'est parti !" }).click();
		const [templates, mode] = onlaunch.mock.calls[0];
		expect(templates.map((t: QuestionTemplate) => t.id)).toEqual(['m1', 'm2', 'm3']);
		expect(mode).toBe('flash');
	});

	it('moins de 4 modèles : série plus courte, annoncée', async () => {
		await ouvrir({
			id: 'n-x',
			name: 'Échelle',
			rubrics: [{ id: null, name: 'Général', templates: [modele('e1')] }]
		});
		await expect.element(page.getByText("la série n'en a que 3")).toBeVisible();
		// Pas de sous-notion : pas de choix « Affiner »
		await expect.element(page.getByRole('group', { name: 'Affiner' })).not.toBeInTheDocument();
	});

	it('10 modèles ou plus : pas d’avertissement', async () => {
		const beaucoup = Array.from({ length: 12 }, (_, i) => modele(`b${i}`));
		await ouvrir({
			id: 'n-y',
			name: 'Durées',
			rubrics: [{ id: null, name: 'Général', templates: beaucoup }]
		});
		await expect.element(page.getByText('10 questions · 12 modèles publiés')).toBeVisible();
		await expect.element(page.getByText(/la série n'en a que/)).not.toBeInTheDocument();
	});
});
