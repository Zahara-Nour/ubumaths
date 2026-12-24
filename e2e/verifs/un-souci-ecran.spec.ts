import { expect, test } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * « Un souci ? » (chantier `un-souci`) : là où la barre du haut n'est pas visible (page
 * d'erreur du tableau de bord), le bouton est dans la page, et un signalement écrit arrive
 * en base avec la bonne page, sans les secrets de l'adresse.
 *
 *   VERIFS_PORT=5180 pnpm test:verifs un-souci-ecran --project=ordi-chrome
 *
 * Écrit un signalement de eleve01, effacé à la fin.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/un-souci-ecran';
const NOTE = 'Vérification automatique du panneau un-souci, à effacer.';

test.beforeAll(async () => {
	assertLocalServerEnv();
	// 10 signalements par heure : sans remise à zéro, des passages rapprochés finissent en 429
	await sql(
		`delete from rate_limits where key in (
		   select prefix || id from profiles, unnest(array['bug-report:', 'bug-report-screenshot:']) prefix
		    where email = 'eleve01@local.test')`
	);
});
test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});
test.afterAll(async () => {
	await sql('delete from bug_reports where description = $1', [NOTE]);
});

test('page d’erreur du tableau de bord : signaler y marche', async ({ browser, baseURL }) => {
	test.setTimeout(90_000);
	const context = await browser.newContext({
		baseURL,
		viewport: { width: 375, height: 667 },
		isMobile: true,
		hasTouch: true
	});
	const page = await context.newPage();
	await login(page, 'eleve01@local.test', 'local-eleve');
	await page.goto('/dashboard/page-absente?token=abc123');
	const button = page.getByRole('button', { name: 'Un souci ?' });
	await expect(button).toHaveCount(1);
	await page.screenshot({ path: `${SHOTS}/page-erreur.png` });
	await expect(async () => {
		await button.click();
		await expect(page.getByRole('dialog')).toBeVisible({ timeout: 2_000 });
	}).toPass({ timeout: 30_000 });
	await page.getByRole('textbox', { name: /précision/ }).fill(NOTE);
	await page.getByRole('button', { name: 'Ça ne marche pas' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();

	const [row] = await sql<{ page_url: string; title: string; status: string; version: string }>(
		`select page_url, title, session_context->>'pageStatus' as status,
		        session_context->>'appVersion' as version
		   from bug_reports where description = $1`,
		[NOTE]
	);
	expect(row.page_url).toContain('/dashboard/page-absente');
	expect(row.page_url).not.toContain('abc123');
	expect(row.title).toMatch(/^Ça ne marche pas : /);
	expect(row.status).toBe('404');
	expect(row.version).toBeTruthy();
	await context.close();
});
