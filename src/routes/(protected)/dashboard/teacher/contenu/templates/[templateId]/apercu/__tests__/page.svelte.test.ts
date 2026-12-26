/**
 * Aperçu d'un modèle : bandeau, retour au modèle, modèle vide, partie illisible,
 * et un rendu en lecture seule (pas de case d'objectif).
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Page from '../+page.svelte';
import type { PageData } from '../$types';

const MODELE = '11111111-1111-4111-8111-111111111111';

function donnees(preview: Partial<PageData['preview']> = {}): PageData {
	return {
		template: { id: MODELE, title: 'Continuité', description: null, color: null },
		preview: { plan: [], checkBlock: [], empty: false, unavailable: [], ...preview }
	} as PageData;
}

describe('aperçu d’un modèle de chapitre', () => {
	it('montre le bandeau et un retour à la page du modèle', async () => {
		await render(Page, { data: donnees({ empty: true }) });
		await expect.element(page.getByText("Rien n'est enregistré.", { exact: false })).toBeVisible();
		const retour = page.getByRole('link', { name: 'Retour au modèle' });
		await expect
			.element(retour)
			.toHaveAttribute('href', `/dashboard/teacher/contenu/templates/${MODELE}`);
	});

	it('un modèle vide le dit', async () => {
		await render(Page, { data: donnees({ empty: true }) });
		await expect.element(page.getByText('Ce modèle est encore vide.')).toBeVisible();
	});

	it('une partie illisible est nommée, le reste s’affiche', async () => {
		await render(Page, {
			data: donnees({
				unavailable: ['fiches'],
				plan: [
					{
						id: 'non-classe',
						title: null,
						items: [
							{
								kind: 'checklist',
								items: [{ id: 'c1', content: 'Savoir calculer', description: null }]
							}
						]
					}
				]
			})
		});
		await expect.element(page.getByText('(fiches)', { exact: false })).toBeVisible();
		await expect.element(page.getByText('Savoir calculer')).toBeVisible();
		await expect.element(page.getByRole('checkbox')).not.toBeInTheDocument();
	});

	it('un exercice ouvre la page du professeur, qui revient à l’aperçu', async () => {
		const href = `/dashboard/teacher/contenu/exercices/e1?depuis=apercu-modele&modele=${MODELE}`;
		await render(Page, {
			data: donnees({
				plan: [
					{ id: 'non-classe', title: null, items: [{ kind: 'exercise', title: 'Limites', href }] }
				]
			})
		});
		await expect.element(page.getByRole('link', { name: /Limites/ })).toHaveAttribute('href', href);
	});
});
