import { expect, test, type Locator, type Page } from '@playwright/test';
import { mkdirSync } from 'node:fs';
import { assertLocalServerEnv, login, PHONE, sql, TEACHER } from './helpers/carnet';

/**
 * Page « Mon cours » d'une classe, sur téléphone (écart V434)
 * ==========================================================
 *
 * Le titre des chapitres se lit en entier, les boutons passent dessous, et ceux de l'en-tête
 * restent dans l'écran. Sur grand écran, l'en-tête garde ses boutons à droite du nom.
 *
 * Base LOCALE seulement. Le test crée SA classe et l'efface à la fin (ses chapitres avec elle).
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

const SHOTS = '.captures/verifs/cours-classe';
const CLASS_NAME = `ZZ Cours téléphone ${process.pid}`;
const CHAPTER_TITLE = 'Fonctions affines, droites du plan et systèmes de deux équations';

let classId = '';

async function box(locator: Locator) {
	await expect(locator).toBeVisible();
	const bounds = await locator.boundingBox();
	if (!bounds) throw new Error('élément sans boîte à l’écran');
	return bounds;
}

async function openClass(page: Page) {
	await login(page, TEACHER.email, TEACHER.password);
	await page.goto(`/dashboard/teacher/cours/${classId}`);
	await page.waitForLoadState('networkidle');
}

test.beforeAll(async () => {
	assertLocalServerEnv();
	mkdirSync(SHOTS, { recursive: true });
	const [row] = await sql<{ id: string }>(
		`insert into classes (name, is_active, join_code) values ($1, true, $2) returning id`,
		[CLASS_NAME, crypto.randomUUID().slice(0, 8).toUpperCase()]
	);
	classId = row.id;
	await sql(
		`insert into class_chapters (class_id, title, display_order, is_visible)
		 values ($1, $2, 0, false)`,
		[classId, CHAPTER_TITLE]
	);
});

test.afterAll(async () => {
	if (classId) await sql(`delete from classes where id = $1`, [classId]);
});

test.describe('téléphone', () => {
	test.use({ viewport: PHONE, isMobile: true, hasTouch: true });

	test('titre lisible, boutons dessous et boutons de l’en-tête dans l’écran', async ({ page }) => {
		await openClass(page);
		const width = page.viewportSize()?.width ?? 0;
		await page.screenshot({ path: `${SHOTS}/telephone.png`, fullPage: true });

		const title = await box(page.getByRole('heading', { name: CHAPTER_TITLE }));
		expect(title.width).toBeGreaterThan(150);
		const open = page.getByRole('link', { name: 'Gérer le contenu' });
		expect((await box(open)).y).toBeGreaterThanOrEqual(title.y + title.height);
		await expect(open.locator('xpath=..')).toHaveCSS('opacity', '1');

		const name = await box(page.getByRole('heading', { name: CLASS_NAME }));
		const create = await box(page.getByRole('button', { name: 'Nouveau chapitre' }));
		expect(create.x).toBeGreaterThanOrEqual(0);
		expect(create.x + create.width).toBeLessThanOrEqual(width);
		expect(create.y).toBeGreaterThanOrEqual(name.y + name.height);
	});
});

test('grand écran : les boutons de l’en-tête restent à droite du nom @bureau', async ({ page }) => {
	await openClass(page);
	const name = await box(page.getByRole('heading', { name: CLASS_NAME }));
	const create = await box(page.getByRole('button', { name: 'Nouveau chapitre' }));
	expect(create.x).toBeGreaterThan(name.x + name.width);
	expect(create.y).toBeLessThan(name.y + name.height);
});
