/**
 * Liste des modèles de chapitre : les filtres affichés sont ceux de l'adresse.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { PageData } from '../$types';

const { goto } = vi.hoisted(() => ({ goto: vi.fn() }));
vi.mock('$app/navigation', () => ({ goto }));

import Page from '../+page.svelte';

function donnees(filters: PageData['filters']): PageData {
	return { templates: [], total: 0, page: 1, limit: 20, filters } as unknown as PageData;
}

describe('liste des modèles de chapitre, filtres', () => {
	beforeEach(() => goto.mockClear());

	it('montre le niveau et la recherche de l’adresse', async () => {
		await render(Page, { data: donnees({ grades: ['1_GEN'], search: 'suites' }) });
		await expect.element(page.getByText('1ère G', { exact: false })).toBeVisible();
		await expect.element(page.getByPlaceholder('Rechercher par titre...')).toHaveValue('suites');
	});

	it('une nouvelle recherche garde le niveau de l’adresse', async () => {
		await render(Page, { data: donnees({ grades: ['1_GEN'], search: '' }) });
		await page.getByPlaceholder('Rechercher par titre...').fill('suites');
		await page.getByRole('button', { name: 'Fouiller' }).click();
		expect(goto).toHaveBeenCalledWith(
			'/dashboard/teacher/contenu/templates?search=suites&grades=1_GEN'
		);
	});

	it('les filtres suivent un changement d’adresse (retour du navigateur)', async () => {
		const { rerender } = await render(Page, {
			data: donnees({ grades: ['1_GEN'], search: 'suites' })
		});
		await expect.element(page.getByText('1ère G', { exact: false })).toBeVisible();
		await expect.element(page.getByPlaceholder('Rechercher par titre...')).toHaveValue('suites');

		await rerender({ data: donnees({ grades: [], search: '' }) });
		await expect.element(page.getByText('1ère G', { exact: false })).not.toBeInTheDocument();
		await expect.element(page.getByPlaceholder('Rechercher par titre...')).toHaveValue('');
	});
});
