import { expect, test, type Locator, type Page } from '@playwright/test';
import { assertLocalServerEnv, sql } from './helpers/carnet';

/**
 * Lot d'écarts `calc-plein-ecran` (E121) : la calculatrice d'une question dans une
 * séance plein écran (`/automaths/test`, calque `.series-fullscreen`).
 *
 *   VERIFS_PORT=5176 pnpm test:verifs e2e/verifs/calc-plein-ecran.spec --project=ordi-chrome
 *
 * Sans compte, rien n'est écrit en base : un modèle publié est lu, et la réponse de
 * l'API lui ajoute le réglage « calculatrice » (`options.calculator`).
 * Captures : `.captures/verifs/calc-plein-ecran/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Constantes

const SHOTS = '.captures/verifs/calc-plein-ecran';
const MODES = ['interactive', 'flash', 'typing'] as const;

test.beforeAll(() => assertLocalServerEnv());

// Functions

/** Ouvre une séance d'une question qui propose la calculatrice, et la calculatrice */
async function openCalculator(page: Page, mode: string): Promise<void> {
	const [template] = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and type = 'fill_in_blanks'
		  order by created_at limit 1`
	);
	expect(template, 'un modèle publié').toBeDefined();
	await page.route('**/api/questions/templates/**', async (route) => {
		const response = await route.fetch();
		const body = (await response.json()) as { templates: { options?: object | null }[] };
		for (const item of body.templates) {
			item.options = { ...item.options, calculator: { preset: 'college', apps: ['calculs'] } };
		}
		await route.fulfill({ response, json: body });
	});
	const items = [{ templateId: template.id, quantity: 1, delay: 300 }];
	const query = encodeURIComponent(encodeURIComponent(JSON.stringify(items)));
	await page.goto(`/automaths/test?modeles=${query}&mode=${mode}`);
	await page.waitForLoadState('networkidle');
	const start = page.getByRole('button', { name: "C'est parti !" });
	const button = page.getByTestId('calculator-button').filter({ visible: true }).first();
	await expect(start.or(button).first()).toBeVisible();
	if (await start.isVisible()) await start.click();
	await button.click();
	await expect(page.getByTestId('calculatrice-question')).toBeVisible();
}

/** Vrai si l'élément le plus haut, au centre de `target`, est `target` ou dedans. */
async function onTop(target: Locator): Promise<boolean> {
	return target.evaluate((element) => {
		const box = element.getBoundingClientRect();
		const top = document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2);
		return top !== null && element.contains(top);
	});
}

async function boxOf(target: Locator) {
	const box = await target.boundingBox();
	if (box === null) throw new Error('élément sans boîte');
	return box;
}

// Tests

for (const mode of MODES) {
	test(
		`E121 · ordinateur, ${mode} : le panneau se voit, à côté de la question`,
		{ tag: '@bureau' },
		async ({ page }) => {
			await openCalculator(page, mode);
			await page.screenshot({ path: `${SHOTS}/ordi-${mode}.png` });
			const panel = page.getByTestId('calculatrice-question');
			expect.soft(await onTop(panel), 'panneau recouvert par la série').toBe(true);
			const layer = await boxOf(page.getByTestId('series-fullscreen').locator('> div'));
			expect(layer.x + layer.width, 'question sous le panneau').toBeLessThanOrEqual(
				(await boxOf(panel)).x
			);
		}
	);

	test.describe('téléphone', () => {
		test.use({ viewport: { width: 390, height: 844 } });

		// « C'est parti ! » demande le plein écran du navigateur : le Firefox sans fenêtre de
		// Playwright passe alors à 1366 × 768, plus au téléphone. Refusé ici, comme sur iPhone.
		test.beforeEach(({ page }) =>
			page.addInitScript(() =>
				Object.defineProperty(document, 'fullscreenEnabled', { get: () => false })
			)
		);

		test(`E121 · téléphone, ${mode} : la barre repliée se voit, sous la question`, async ({
			page
		}) => {
			await openCalculator(page, mode);
			const panel = page.getByTestId('calculatrice-question');
			expect(await onTop(panel), 'plein écran recouvert par la série').toBe(true);
			await panel.getByRole('button', { name: 'Question' }).click();
			const bar = page.getByTestId('calculatrice-barre');
			await expect(bar).toBeVisible();
			await page.screenshot({ path: `${SHOTS}/telephone-${mode}.png` });
			expect.soft(await onTop(bar), 'barre recouverte par la série').toBe(true);
			// Défilée jusqu'en bas, la série s'arrête au-dessus de la barre
			const layer = page.getByTestId('series-fullscreen');
			await layer.evaluate((element) => element.scrollTo(0, element.scrollHeight));
			const content = await boxOf(layer.locator('> div'));
			expect(content.y + content.height, 'bas de la série sous la barre').toBeLessThanOrEqual(
				(await boxOf(bar)).y
			);
		});
	});
}
