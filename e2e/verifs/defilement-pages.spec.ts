import { expect, test, type Page } from '@playwright/test';
import { login } from './helpers/comptes';

/**
 * Défilement d'une page à l'autre (V423), sur un écran de téléphone : une page ouverte par un
 * clic commence en haut, « Précédent » retrouve la page là où on l'avait laissée. Le cadre qui
 * défile est `#contenu-principal`, pas la fenêtre.
 *
 *   VERIFS_PORT=5179 pnpm test:verifs 'verifs/defilement-pages\.spec' --project=ordi-chrome
 */

test.use({ viewport: { width: 393, height: 852 } });

const EXERCICES = '/dashboard/teacher/contenu/exercices';
const FICHES = '/dashboard/teacher/contenu/worksheets';

const DOCUMENTS_URL = '/dashboard/teacher/documents';
const PAGINATION = { page: 1, limit: 20, total: 20, totalPages: 1 };
const DOCUMENTS = Array.from({ length: 20 }, (_, i) => ({
	id: `00000000-0000-4000-8000-0000000000${String(i + 1).padStart(2, '0')}`,
	title: `Document fictif ${i + 1}`,
	sourceType: 'text',
	grades: [],
	topics: [],
	enabledForRag: true,
	chunkCount: 1,
	createdAt: '2026-01-01T00:00:00Z',
	updatedAt: '2026-01-01T00:00:00Z'
}));

const position = (page: Page) =>
	page.locator('#contenu-principal').evaluate((cadre) => Math.round(cadre.scrollTop));

/** Amène au milieu de l'écran le dernier lien visible vers `prefixe`, rend la position du cadre */
async function descendreAuDernierLien(page: Page, prefixe: string) {
	const lien = page.locator(`#contenu-principal a[href^="${prefixe}"]:visible`).last();
	await lien.evaluate((a) => a.scrollIntoView({ block: 'center', behavior: 'instant' }));
	const depart = await position(page);
	expect(depart, 'la liste doit être défilée').toBeGreaterThan(200);
	return { lien, depart };
}

async function allerRetour(page: Page, prefixe: string) {
	const { lien, depart } = await descendreAuDernierLien(page, prefixe);
	const liste = page.url();
	await lien.click();
	await expect(page).not.toHaveURL(liste);
	await expect.poll(() => position(page), { message: 'la page ouverte commence en haut' }).toBe(0);
	await page.goBack();
	await expect(page).toHaveURL(liste);
	await expect
		.poll(async () => Math.abs((await position(page)) - depart), {
			message: 'la liste revient où elle était'
		})
		.toBeLessThanOrEqual(2);
}

test('V423 : la page 2 du Shtam s’ouvre en haut, Précédent retrouve la page 1', async ({
	page
}) => {
	await page.goto('/shtam');
	await page.waitForLoadState('networkidle');
	await allerRetour(page, '/shtam?page=');
});

test.describe('tableau de bord du prof', () => {
	test.skip(process.env.VERIFS_URL !== undefined, 'comptes locaux seulement');

	test.beforeEach(async ({ page }) => {
		await login(page, 'teacher');
	});

	for (const [nom, adresse] of [
		['un exercice', EXERCICES],
		['une fiche', FICHES]
	] as const) {
		test(`V423 : ${nom} s’ouvre en haut, Précédent retrouve la liste`, async ({ page }) => {
			await page.goto(adresse);
			await page.waitForLoadState('networkidle');
			await allerRetour(page, `${adresse}/`);
		});
	}

	test('V423 : la page 2 des exercices commence en haut, Précédent y ramène', async ({ page }) => {
		await page.goto(EXERCICES);
		await page.waitForLoadState('networkidle');
		// Pagination sans changement de page SvelteKit : l'adresse est réécrite à la main
		await page.getByRole('button', { name: 'Suivant', exact: true }).click();
		await expect(page).toHaveURL(/\?page=2/);
		await expect(page.getByText(/^Page 2 sur/)).toBeVisible();
		await expect.poll(() => position(page)).toBe(0);
		await allerRetour(page, `${EXERCICES}/`);
		await expect(page.getByText(/^Page 2 sur/)).toBeVisible();
	});

	test('V423 : Précédent attend une liste chargée après l’affichage de la page', async ({
		page
	}) => {
		// Réponse fictive et lente : la page est courte tant qu'elle n'est pas arrivée
		await page.route('**/api/documents?*', async (route) => {
			await new Promise((resolve) => setTimeout(resolve, 600));
			await route.fulfill({ json: { documents: DOCUMENTS, pagination: PAGINATION } });
		});
		await page.goto(DOCUMENTS_URL);
		await expect(page.getByText('Document fictif 20', { exact: true })).toBeVisible();
		await page
			.locator('#contenu-principal')
			.evaluate((cadre) => cadre.scrollTo({ top: 3000, behavior: 'instant' }));
		expect(await position(page)).toBe(3000);
		await page.locator('a[href="/dashboard"]').first().dispatchEvent('click');
		await expect(page).toHaveURL(/\/dashboard$/);
		await page.goBack();
		await expect(page.getByText('Document fictif 20', { exact: true })).toBeVisible();
		await expect.poll(() => position(page)).toBe(3000);
	});
});
