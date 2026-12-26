import { expect, type Page } from '@playwright/test';

/**
 * « Mes séries » → « Lancer » sur la série `title` : rend la main fenêtre ouverte.
 *
 * `networkidle` n'attend pas l'hydratation, longue de plusieurs secondes quand la base locale a des
 * centaines de séries : un clic parti avant elle est perdu, d'où la reprise. La liste filtrée ne
 * prouve rien, Svelte reprend la recherche tapée avant l'hydratation.
 */
export async function openSeriesLaunch(page: Page, title: string): Promise<void> {
	await page.goto('/dashboard/teacher/series');
	await page.waitForLoadState('networkidle');
	await page.getByPlaceholder(/Rechercher/).fill(title);
	const launch = page.getByRole('button', { name: 'Lancer', exact: true });
	const dialog = page.getByRole('dialog');
	await expect(launch).toHaveCount(1, { timeout: 30_000 });
	await expect(async () => {
		if (!(await dialog.isVisible())) await launch.click({ timeout: 2_000 });
		await expect(dialog).toBeVisible({ timeout: 2_000 });
	}).toPass({ timeout: 30_000 });
}
