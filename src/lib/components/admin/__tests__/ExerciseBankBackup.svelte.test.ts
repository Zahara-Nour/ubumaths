/** ExerciseBankBackup — la carte « Exercices » de la page de sauvegarde des banques. */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ExerciseBankBackup from '../ExerciseBankBackup.svelte';

const STATS = {
	exercises: 532,
	exercise_templates: 0,
	exercise_favorites: 0,
	exercise_share_tokens: 2,
	total: 534
};

function tableStats(imported: number, skipped: number, replaced: number, failed: number) {
	return { imported, skipped, replaced, failed };
}

describe('ExerciseBankBackup', () => {
	const originalFetch = globalThis.fetch;
	const fetchMock = vi.fn();

	beforeEach(() => {
		fetchMock.mockReset();
		globalThis.fetch = fetchMock as unknown as typeof globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	it('dit ce que contient la sauvegarde, en français courant, sans mot du lore', async () => {
		render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await expect
			.element(page.getByTestId('exercise-bank-counts'))
			.toHaveTextContent(/532 exercices.*2 liens de partage.*95 images/);
		// Les catégories vides ne sont pas citées
		await expect.element(page.getByTestId('exercise-bank-counts')).not.toHaveTextContent(/favori/);

		const texte = page.getByTestId('exercise-bank-backup').element().textContent ?? '';
		expect(texte).not.toMatch(/Corvée/);
		expect(texte).not.toMatch(/backup|token|template/i);
	});

	it('un bouton principal, les autres formats en retrait', async () => {
		render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await expect
			.element(page.getByRole('button', { name: 'Télécharger la sauvegarde' }))
			.toBeVisible();
		await expect.element(page.getByText('Autres formats')).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'JSON' })).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'SQL' })).toBeVisible();
	});

	it('images illisibles : la carte le dit au lieu d’un nombre', async () => {
		render(ExerciseBankBackup, { stats: STATS, imageCount: null });

		await expect
			.element(page.getByTestId('exercise-bank-counts'))
			.toHaveTextContent(/nombre illisible/);
	});

	it('fichier choisi puis restauré : le bilan se lit en phrases', async () => {
		fetchMock.mockImplementation(async (url: string) => {
			if (url.includes('backup-stats')) {
				return new Response(JSON.stringify(STATS), {
					headers: { 'Content-Type': 'application/json' }
				});
			}
			return new Response(
				JSON.stringify({
					success: true,
					stats: {
						exercises: tableStats(3, 1, 2, 0),
						exercise_templates: tableStats(0, 0, 0, 0),
						exercise_favorites: tableStats(0, 0, 0, 0),
						exercise_share_tokens: tableStats(1, 0, 0, 0)
					},
					errors: []
				}),
				{ headers: { 'Content-Type': 'application/json' } }
			);
		});
		render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		const fichier = new File(
			[JSON.stringify({ data: { exercises: [] } })],
			'sauvegarde-exercices.json',
			{ type: 'application/json' }
		);
		await page.getByTestId('exercise-backup-input').upload(fichier);

		await expect.element(page.getByText('sauvegarde-exercices.json')).toBeVisible();
		await expect.element(page.getByText('Pour les exercices qui existent déjà')).toBeVisible();

		await page.getByRole('button', { name: 'Restaurer', exact: true }).click();
		await page.getByRole('textbox').fill('RESTAURER');
		await page.getByRole('button', { name: 'Restaurer', exact: true }).last().click();

		const bilan = page.getByTestId('exercise-restore-result');
		await expect.element(bilan).toHaveTextContent(/3 restaurés/);
		await expect.element(bilan).toHaveTextContent(/1 gardés/);
		await expect.element(bilan).toHaveTextContent(/2 remplacés/);
		await expect.element(bilan).toHaveTextContent(/Liens de partage : 1 restaurés/);
		await expect.element(bilan).not.toHaveTextContent(/Favoris/);
	});
});
