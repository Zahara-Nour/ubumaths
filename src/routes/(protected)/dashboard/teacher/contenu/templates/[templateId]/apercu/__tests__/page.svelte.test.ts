/**
 * Aperçu d'un modèle : bandeau, retour au modèle, modèle vide, partie illisible,
 * objectifs cochables à l'écran seulement, et liens vers les pages de l'aperçu.
 */
import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Page from '../+page.svelte';
import type { PageData } from '../$types';

const MODELE = '11111111-1111-4111-8111-111111111111';

/** Un objectif sans modèle de questions : une case. */
const A_COCHER = {
	groupName: null,
	isCompleted: false,
	study: { practiceHref: null, testHref: null, mastery: null }
};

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
								items: [
									{
										id: 'c1',
										content: 'Savoir calculer',
										description: null,
										displayOrder: 0,
										...A_COCHER
									}
								]
							}
						]
					}
				]
			})
		});
		await expect.element(page.getByText('(fiches)', { exact: false })).toBeVisible();
		await expect.element(page.getByText('Savoir calculer')).toBeVisible();
	});

	it('un objectif se coche à l’écran : avancement à jour, rien ne part', async () => {
		const fetchMock = vi.fn();
		vi.stubGlobal('fetch', fetchMock);
		await render(Page, {
			data: donnees({
				plan: [
					{
						id: 'non-classe',
						title: null,
						items: [
							{
								kind: 'checklist',
								items: [
									{
										id: 'c1',
										content: 'Savoir calculer',
										description: null,
										displayOrder: 0,
										...A_COCHER
									}
								]
							}
						]
					}
				]
			})
		});
		await expect.element(page.getByText('0/1 atteint')).toBeVisible();
		await page.getByRole('checkbox').click();
		await expect.element(page.getByText('1/1 atteint')).toBeVisible();
		await expect.element(page.getByText('Tous les objectifs sont atteints !')).toBeVisible();
		expect(document.querySelector('form')).toBeNull();
		expect(fetchMock).not.toHaveBeenCalled();
		vi.unstubAllGlobals();
	});

	it('un exercice et une fiche ouvrent les pages de l’aperçu, la fiche par la carte élève', async () => {
		const apercu = `/dashboard/teacher/contenu/templates/${MODELE}/apercu`;
		await render(Page, {
			data: donnees({
				plan: [
					{
						id: 'non-classe',
						title: null,
						items: [
							{ kind: 'exercise', title: 'Limites', href: `${apercu}/exercice/e1` },
							{
								kind: 'worksheet',
								href: `${apercu}/fiche/w1`,
								worksheet: {
									assignment_id: 'w1',
									worksheet_id: 'w1',
									title: 'Calculs',
									type: 'worksheet',
									class_id: null,
									class_name: null,
									available_from: null,
									closes_at: null,
									show_corrections: false,
									exercise_count: 3
								}
							}
						]
					}
				]
			})
		});
		await expect
			.element(page.getByRole('link', { name: /Limites/ }))
			.toHaveAttribute('href', `${apercu}/exercice/e1`);
		await expect
			.element(page.getByRole('link', { name: 'Voir la fiche' }))
			.toHaveAttribute('href', `${apercu}/fiche/w1`);
	});
});
