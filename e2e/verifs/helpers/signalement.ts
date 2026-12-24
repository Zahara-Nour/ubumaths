import { writeFile } from 'node:fs/promises';
import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { expect, type Browser, type Locator, type Page } from '@playwright/test';
import type { WorkInProgress } from '#lib/types/bug-reports.ts';
import { ADMIN, login, sql } from './carnet';

/** L'aperçu, pour le relire à l'œil (la CSP interdit `fetch` sur une adresse `blob:`). */
export async function savePreview(preview: Locator, path: string) {
	const url = await preview.evaluate((node) => {
		const img = node as HTMLImageElement;
		const canvas = document.createElement('canvas');
		canvas.width = img.naturalWidth;
		canvas.height = img.naturalHeight;
		canvas.getContext('2d')?.drawImage(img, 0, 0);
		return canvas.toDataURL('image/png');
	});
	await writeFile(path, Buffer.from(url.split(',')[1], 'base64'));
}

/** Efface les signalements d'un test, reconnus à leur phrase. */
export async function removeReports(notes: string[]): Promise<void> {
	await sql('delete from bug_reports where description = any($1)', [notes]);
}

/** Le compte peut signaler de nouveau : le plafond horaire ne compte pas les essais précédents. */
export async function resetReportLimit(email: string): Promise<void> {
	await sql(
		`delete from rate_limits where key in (
		   select prefix || id from profiles, unnest(array['bug-report:', 'bug-report-screenshot:']) prefix
		    where email = $1)`,
		[email]
	);
}

/**
 * L'élève ouvre « Un souci ? » (barre du haut), écrit `note` et envoie. Rend la question jointe,
 * telle qu'elle est en base ; panneau et image envoyée sous `shots`, préfixés de `name`.
 */
export async function reportFromHeader(
	page: Page,
	{ note, shots, name }: { note: string; shots: string; name: string }
): Promise<WorkInProgress> {
	mkdirSync(shots, { recursive: true });
	await page.getByRole('button', { name: 'Un souci ?', exact: true }).click();
	const dialog = page.getByRole('dialog', { name: 'Un souci sur cette page ?' });
	const preview = dialog.getByRole('img', { name: /Ce qui sera envoyé/ });
	await expect(preview).toBeVisible();
	await savePreview(preview, join(shots, `${name}-image.png`));
	await page.screenshot({ path: join(shots, `${name}-panneau.png`) });
	await dialog.getByRole('textbox', { name: /précision/ }).fill(note);
	await dialog.getByRole('button', { name: 'Erreur dans l’exercice' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();
	await expect(dialog).toHaveCount(0);
	const [row] = await sql<{ work: WorkInProgress[] }>(
		`select session_context->'work' as work from bug_reports where description = $1`,
		[note]
	);
	expect(row.work).toHaveLength(1);
	return row.work[0];
}

/**
 * L'admin lit le signalement `note` d'une question de jeu : partie, graine retrouvée par le
 * serveur, puis « Rejouer cette question » avec la réponse de l'élève.
 */
export async function checkReportAsAdmin(
	browser: Browser,
	{
		note,
		shots,
		name,
		seen
	}: { note: string; shots: string; name: string; seen: (string | RegExp)[] }
): Promise<void> {
	const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
	try {
		const page = await context.newPage();
		await login(page, ADMIN.email, ADMIN.password);
		await page.goto('/dashboard/admin/bug-reports');
		await page.waitForLoadState('networkidle');
		await page.getByText(note).first().click();
		const work = page.getByRole('dialog').getByTestId('reported-work');
		for (const text of seen) await expect(work).toContainText(text);
		const overflow = await page
			.getByRole('dialog')
			.evaluate((node) => node.scrollWidth - node.clientWidth);
		expect(overflow, 'la fenêtre ne déborde pas en largeur').toBeLessThanOrEqual(0);
		await work.scrollIntoViewIfNeeded();
		await page.screenshot({ path: join(shots, `${name}-admin.png`) });
		await work.getByRole('link', { name: 'Rejouer cette question' }).click();
		await expect(page.getByRole('heading', { name: 'Rejouer la question' })).toBeVisible();
		await expect(page.getByTestId('global-verdict').first()).toBeVisible();
		await page.waitForTimeout(800);
		await page.screenshot({ path: join(shots, `${name}-rejouer.png`), fullPage: true });
	} finally {
		await context.close();
	}
}
