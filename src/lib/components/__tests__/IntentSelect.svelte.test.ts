/**
 * IntentSelect — menu « Intention » de l'éditeur (ADR 0057, C3 et C7)
 *
 * - Menu libellé par l'intention choisie, avec une aide courte.
 * - Choisir une intention met à jour la valeur liée ; « Application » la vide.
 * - Carte de cours : Cours et Méthode seulement, Cours par défaut.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import IntentSelect from '../IntentSelect.svelte';
import type { TemplateIntent } from '#lib/questions/template-intent.ts';

function bound(initial: TemplateIntent | null, isCourseCard = false) {
	const state = { value: initial };
	return {
		state,
		props: {
			get intent() {
				return state.value;
			},
			set intent(next: TemplateIntent | null) {
				state.value = next;
			},
			isCourseCard
		}
	};
}

describe('IntentSelect', () => {
	it('sans intention : « Application » et son aide', async () => {
		await render(IntentSelect, { intent: null, isCourseCard: false });

		await expect
			.element(page.getByRole('combobox', { name: 'Intention : Application' }))
			.toBeVisible();
		await expect.element(page.getByText('automatisme', { exact: false })).toBeVisible();
	});

	it('lecture : intention Méthode affichée', async () => {
		await render(IntentSelect, { intent: 'method', isCourseCard: false });

		await expect.element(page.getByRole('combobox', { name: 'Intention : Méthode' })).toBeVisible();
	});

	it('écriture : choisir Démonstration', async () => {
		const { state, props } = bound(null);
		await render(IntentSelect, props);

		await page.getByRole('combobox', { name: 'Intention : Application' }).click();
		await page.getByRole('option', { name: 'Démonstration' }).click();
		expect(state.value).toBe('proof');
	});

	it('écriture : « Application » vide l’intention', async () => {
		const { state, props } = bound('proof');
		await render(IntentSelect, props);

		await page.getByRole('combobox', { name: 'Intention : Démonstration' }).click();
		await page.getByRole('option', { name: 'Application' }).click();
		expect(state.value).toBeNull();
	});

	it('carte de cours : Cours par défaut, seulement Cours et Méthode', async () => {
		await render(IntentSelect, { intent: null, isCourseCard: true });

		await page.getByRole('combobox', { name: 'Intention : Cours' }).click();
		await expect.element(page.getByRole('option', { name: 'Méthode' })).toBeVisible();
		await expect.element(page.getByRole('option', { name: 'Algorithme' })).not.toBeInTheDocument();
		await expect.element(page.getByRole('option', { name: 'Application' })).not.toBeInTheDocument();
	});
});
