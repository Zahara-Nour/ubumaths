/**
 * Boîte de l'objectif : ce que le formulaire enverra (objectifs-chapitre, PR 2)
 * ============================================================================
 * Le groupe et les deux listes repartent tels quels, même si les modèles ne se
 * chargent pas ; ouvrir « Ajouter » ensuite repart de vide.
 */

import { afterEach, beforeEach, describe, it, expect, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import { lore } from '#lib/config/lore.ts';
import ChapterAddDialogs from '../ChapterAddDialogs.svelte';

const OBJECTIF = {
	id: 'o1',
	content: 'Factoriser',
	description: null,
	groupName: 'Formes',
	practiceTemplateIds: ['a', 'b'],
	testTemplateIds: ['b']
};

async function show() {
	const { component } = await render(ChapterAddDialogs, {
		templateId: 'modele',
		supabase: {} as never,
		availableExercises: [],
		availableWorksheets: [],
		availableSeries: [],
		takenExerciseIds: [],
		takenWorksheetIds: [],
		takenSeriesIds: [],
		objectiveGroupNames: ['Formes', 'Formes', 'Signe'],
		onDocumentAdded: () => {}
	});
	return component;
}
const envoi = () => Object.fromEntries(new FormData(document.querySelector('form')!));

beforeEach(() => {
	vi.stubGlobal(
		'fetch',
		vi.fn(async () => new Response('', { status: 500 }))
	);
});
afterEach(() => vi.unstubAllGlobals());

describe('ChapterAddDialogs — objectif', () => {
	it('renvoie le groupe et les listes, même sans la liste des modèles', async () => {
		(await show()).modifierObjectif(OBJECTIF);
		await expect.element(page.getByText('Les modèles ne se chargent pas.').first()).toBeVisible();
		expect(envoi()).toMatchObject({
			itemId: 'o1',
			content: 'Factoriser',
			groupName: 'Formes',
			practiceTemplateIds: '["a","b"]',
			testTemplateIds: '["b"]'
		});
		expect(document.querySelectorAll('datalist option')).toHaveLength(2);
	});

	it('« Ajouter » après une correction repart de vide', async () => {
		const c = await show();
		c.modifierObjectif(OBJECTIF);
		await expect.element(page.getByLabelText('Groupe (facultatif)')).toHaveValue('Formes');
		c.ouvrirAjout('checklistItem', null);
		await expect.element(page.getByLabelText('Groupe (facultatif)')).toHaveValue('');
		expect(envoi()).toMatchObject({ practiceTemplateIds: '[]', testTemplateIds: '[]' });
	});

	it('« Ce que le Galopin doit savoir faire », sans élision (D67)', async () => {
		(await show()).modifierObjectif(OBJECTIF);
		await expect
			.element(page.getByText(`Ce que le ${lore.entities.student} doit savoir faire`))
			.toBeVisible();
	});
});
