/** ExerciseBankBackup — la carte « Exercices » de la page de sauvegarde des banques. */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ExerciseBankBackup from '../ExerciseBankBackup.svelte';
import { toaster } from '#lib/stores/toaster.svelte.ts';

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

function json(corps: unknown, status = 200) {
	return new Response(JSON.stringify(corps), {
		status,
		headers: { 'Content-Type': 'application/json' }
	});
}

function bilan(success: boolean, exercises: ReturnType<typeof tableStats>, errors: unknown[] = []) {
	return {
		success,
		stats: {
			exercises,
			exercise_templates: tableStats(0, 0, 0, 0),
			exercise_favorites: tableStats(0, 0, 0, 0),
			exercise_share_tokens: tableStats(0, 0, 0, 0)
		},
		errors
	};
}

const FICHIER = () =>
	new File([JSON.stringify({ data: { exercises: [] } })], 'sauvegarde-exercices.json', {
		type: 'application/json'
	});

/** Choisit le fichier, ouvre la boîte, tape le mot et confirme */
async function restaurer() {
	await page.getByTestId('exercise-backup-input').upload(FICHIER());
	await page.getByRole('button', { name: 'Restaurer', exact: true }).click();
	await page.getByRole('textbox').fill('RESTAURER');
	await page.getByRole('button', { name: 'Restaurer', exact: true }).last().click();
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
		vi.restoreAllMocks();
	});

	it('dit ce que contient la sauvegarde, en français courant, sans mot du lore', async () => {
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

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
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await expect
			.element(page.getByRole('button', { name: 'Télécharger la sauvegarde' }))
			.toBeVisible();
		await expect.element(page.getByText('Autres formats')).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'JSON' })).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'SQL' })).toBeVisible();
	});

	it('images illisibles : la carte le dit au lieu d’un nombre', async () => {
		await render(ExerciseBankBackup, { stats: STATS, imageCount: null });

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
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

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

	it('envoie le mot retapé et les réglages par défaut : garder, sans changer d’auteur', async () => {
		fetchMock.mockImplementation(async (url: string) =>
			url.includes('backup-stats') ? json(STATS) : json(bilan(true, tableStats(1, 0, 0, 0)))
		);
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await restaurer();
		await expect.element(page.getByTestId('exercise-restore-result')).toBeVisible();

		const envoi = fetchMock.mock.calls.find(([, init]) => init?.method === 'POST');
		expect(envoi?.[0]).toBe('/api/admin/exercises/backup');
		const corps = JSON.parse(envoi?.[1].body);
		expect(corps.confirm).toBe('RESTAURER');
		expect(corps.options).toEqual({
			conflict_strategy: 'skip',
			reassign_orphans_to_admin: false
		});
		expect(corps.backup).toEqual({ data: { exercises: [] } });
	});

	it('refus du serveur (500) : pas de bilan, la boîte reste ouverte', async () => {
		fetchMock.mockImplementation(async () => json({ message: 'Base injoignable' }, 500));
		const erreur = vi.spyOn(toaster, 'error');
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await restaurer();

		await expect.poll(() => erreur.mock.calls.flat().join(' ')).toMatch(/Base injoignable/);
		await expect.element(page.getByRole('textbox')).toBeVisible();
		await expect.element(page.getByTestId('exercise-restore-result')).not.toBeInTheDocument();
	});

	it('fini avec des échecs (207) : le bilan le dit et liste ce qui n’est pas revenu', async () => {
		fetchMock.mockImplementation(async (url: string) =>
			url.includes('backup-stats')
				? json(STATS)
				: json(
						bilan(false, tableStats(2, 0, 0, 1), [
							{
								table: 'exercises',
								record_id: '550e8400-e29b-41d4-a716-446655440001',
								error: 'Auteur inconnu'
							}
						]),
						207
					)
		);
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await restaurer();

		const resultat = page.getByTestId('exercise-restore-result');
		await expect.element(resultat).toHaveTextContent(/avec des échecs/);
		await expect.element(resultat).toHaveTextContent(/1 en échec/);
		await expect.element(resultat).toHaveTextContent(/Auteur inconnu/);
	});

	it('un fichier qui n’est ni .zip ni .json est refusé avant tout', async () => {
		await render(ExerciseBankBackup, { stats: STATS, imageCount: 95 });

		await page
			.getByTestId('exercise-backup-input')
			.upload(new File(['bonjour'], 'notes.txt', { type: 'text/plain' }));

		await expect
			.element(page.getByRole('button', { name: 'Choisir une sauvegarde' }))
			.toBeVisible();
		await expect
			.element(page.getByText('Pour les exercices qui existent déjà'))
			.not.toBeInTheDocument();
		expect(fetchMock).not.toHaveBeenCalled();
	});
});
