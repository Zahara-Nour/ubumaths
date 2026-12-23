import { mkdir, writeFile } from 'node:fs/promises';
import { expect, test, type Locator, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';

/**
 * « Un souci ? », image de la page (chantier `un-souci`, partie 3) : en pleine question, l'image
 * jointe est montrée puis arrive au stockage ; retirée, rien n'arrive ; en messagerie, jamais
 * proposée.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs e2e/verifs/un-souci-image --project=ordi-chrome
 *
 * Écrit des signalements de eleve01, effacés à la fin avec leur image.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Un seul ménage à la fin : en parallèle, deux passages effaceraient les mêmes lignes
test.describe.configure({ mode: 'serial' });

const SHOTS = '.captures/verifs/un-souci-image';
const NOTE = 'Vérification automatique de un-souci en image, à effacer.';
const PHONE = { viewport: { width: 375, height: 667 }, isMobile: true, hasTouch: true };

test.beforeAll(async () => {
	assertLocalServerEnv();
	// 10 signalements par heure : sans remise à zéro, des passages rapprochés finissent en 429
	await sql(
		`delete from rate_limits where key in (
		   select prefix || id from profiles, unnest(array['bug-report:', 'bug-report-screenshot:']) prefix
		    where email = 'eleve01@local.test')`
	);
	await mkdir(SHOTS, { recursive: true });
});
test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});

async function openPanel(page: Page) {
	const dialog = page.getByRole('dialog', { name: 'Un souci sur cette page ?' });
	await expect(async () => {
		await page.getByRole('button', { name: 'Un souci ?' }).click();
		await expect(dialog).toBeVisible({ timeout: 2_000 });
	}).toPass({ timeout: 30_000 });
	return dialog;
}

/** L'aperçu, pour le relire à l'œil (la CSP interdit `fetch` sur une adresse `blob:`). */
async function savePreview(preview: Locator, name: string) {
	const url = await preview.evaluate((node) => {
		const img = node as HTMLImageElement;
		const canvas = document.createElement('canvas');
		canvas.width = img.naturalWidth;
		canvas.height = img.naturalHeight;
		canvas.getContext('2d')?.drawImage(img, 0, 0);
		return canvas.toDataURL('image/png');
	});
	await writeFile(`${SHOTS}/${name}.png`, Buffer.from(url.split(',')[1], 'base64'));
}

/** Efface les signalements du test par l'admin, seule voie qui efface aussi l'image. */
test.afterAll(async ({ browser, baseURL }) => {
	const rows = await sql<{ id: string }>(
		'select id::text from bug_reports where description = $1',
		[NOTE]
	);
	if (rows.length === 0) return;
	const context = await browser.newContext({ baseURL });
	const page = await context.newPage();
	await login(page, 'admin@local.test', 'local-admin');
	const response = await page.request.delete('/api/bug-reports/batch', {
		data: { reportIds: rows.map(({ id }) => id) },
		headers: { origin: baseURL ?? '' }
	});
	expect(await response.json()).toMatchObject({ success: true });
	await context.close();
});

test('en pleine question : l’image montrée arrive avec le signalement', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(90_000);
	const context = await browser.newContext({ baseURL, ...PHONE });
	const page = await context.newPage();
	await login(page, 'eleve01@local.test', 'local-eleve');
	const [template] = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and type = 'fill_in_blanks'
		  order by created_at limit 1`
	);
	const items = [{ templateId: template.id, quantity: 1, delay: 300 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(items)));
	await page.goto(`/automaths/test?modeles=${query}&mode=interactive`);
	await page.waitForLoadState('networkidle');
	await page.getByRole('button', { name: "C'est parti !" }).click();
	const field = page.getByTestId('interactive-question').locator('math-field').first();
	await field.click();
	await page.keyboard.type('12/5', { delay: 80 });

	const dialog = await openPanel(page);
	const preview = dialog.getByRole('img', { name: /Ce qui sera envoyé/ });
	await expect(preview).toBeVisible();
	// Le clavier de maths se ferme sous le panneau
	await page.waitForTimeout(800);
	await page.screenshot({ path: `${SHOTS}/panneau.png` });
	await savePreview(preview, 'image-envoyee');

	await dialog.getByRole('textbox', { name: /précision/ }).fill(NOTE);
	await dialog.getByRole('button', { name: 'Ça ne marche pas' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();
	await expect
		.poll(async () => {
			const [row] = await sql<{ size: number }>(
				`select (o.metadata->>'size')::int as size from bug_reports r
				   join storage.objects o
				     on o.bucket_id = 'bug-report-screenshots' and o.name = r.screenshot_path
				  where r.description = $1`,
				[NOTE]
			);
			return row?.size;
		})
		.toBeGreaterThan(5_000);
	await context.close();
});

test('page défilée : l’image montre ce qui est à l’écran ; retirée, elle ne part pas', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(90_000);
	const context = await browser.newContext({ baseURL, ...PHONE });
	const page = await context.newPage();
	await login(page, 'eleve01@local.test', 'local-eleve');
	await page.goto('/glossaire');
	await page.waitForLoadState('networkidle');
	await page.getByRole('textbox').first().fill('nombre');
	await page.locator('main').evaluate((main) => main.scrollTo(0, 150));
	await page.screenshot({ path: `${SHOTS}/glossaire-vrai.png` });
	const uploads: string[] = [];
	page.on('request', (request) => {
		if (request.url().endsWith('/screenshot')) uploads.push(request.url());
	});
	const dialog = await openPanel(page);
	const preview = dialog.getByRole('img', { name: /Ce qui sera envoyé/ });
	await expect(preview).toBeVisible();
	await savePreview(preview, 'glossaire-image');
	await dialog.getByRole('checkbox', { name: 'Joindre l’image de la page' }).click();
	await expect(preview).toHaveCount(0);
	await dialog.getByRole('textbox', { name: /précision/ }).fill(NOTE);
	await dialog.getByRole('button', { name: 'Autre' }).click();
	await expect(page.getByText('Merci, c’est envoyé !')).toBeVisible();
	await page.waitForTimeout(1_000);
	expect(uploads).toEqual([]);
	await context.close();
});

test('messagerie : aucune image proposée', async ({ browser, baseURL }) => {
	test.setTimeout(60_000);
	const context = await browser.newContext({ baseURL, ...PHONE });
	const page = await context.newPage();
	await login(page, 'eleve01@local.test', 'local-eleve');
	await page.goto('/messages/inbox');
	const dialog = await openPanel(page);
	await expect(dialog.getByRole('button', { name: 'Autre' })).toBeVisible();
	await expect(dialog.getByRole('checkbox')).toHaveCount(0);
	await context.close();
});
