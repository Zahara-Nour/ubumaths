import { expect, test, type Browser, type Page } from '@playwright/test';
import { buildSeriesLink } from '../../src/lib/validation/series';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';

/**
 * Lot d'écarts `palotins-3` (E122) : au téléphone, en séance, l'écusson du Palotin ne
 * couvre aucun bouton. Il est dans la ligne « Quitter » et défile avec elle.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs palotins-3-ecran --project=ordi-chrome
 *
 * Lecture seule de eleve10, sous le verrou des élèves 10 à 15. Téléphone simulé sous
 * Chrome. Captures : `.captures/verifs/palotins-3-ecran/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'default' });

// Types

type Mode = 'typing' | 'flash' | 'interactive' | 'course';

// Constantes

const PASSWORD = 'local-eleve';
const E10 = 'eleve10@local.test';
const SHOTS = '.captures/verifs/palotins-3-ecran';
const WIDTH = 393;
/** Du bas de l'écran au centre de l'ancienne place de l'écusson (`bottom-20`, 44 px) */
const OLD_BADGE_CENTER = 102;

// Variables

let lockHeld = false;

// Décor

test.beforeAll(async () => {
	test.setTimeout(LOCK_WAIT_MAX_MS + 60_000);
	assertLocalServerEnv();
	await acquireLock('eleves-10-15');
	lockHeld = true;
});

test.afterAll(() => {
	if (lockHeld) releaseLock('eleves-10-15');
});

test.beforeEach(({}, testInfo) => {
	test.skip(testInfo.project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});

// Functions

async function onPhone(
	browser: Browser,
	baseURL: string | undefined,
	run: (page: Page) => Promise<void>
): Promise<void> {
	const context = await browser.newContext({
		baseURL,
		viewport: { width: WIDTH, height: 659 },
		isMobile: true,
		hasTouch: true
	});
	try {
		const page = await context.newPage();
		await login(page, E10, PASSWORD);
		await run(page);
	} finally {
		await context.close();
	}
}

async function openSeance(page: Page, mode: Mode, courseCard: boolean): Promise<void> {
	const isCourse = `(type = 'course_card' or coalesce(options->>'courseCard', '') = 'true')`;
	const templates = await sql<{ id: string }>(
		`select id::text from question_templates
		  where status = 'published' and ${courseCard ? isCourse : `not ${isCourse}`}
		  order by created_at limit 3`
	);
	expect(templates.length, 'des modèles publiés').toBeGreaterThan(0);
	const items = templates.map(({ id }) => ({ templateId: id, quantity: 1, delay: 60 }));
	await page.goto(buildSeriesLink('', items, { mode, seed: 8 }));
	await expect(page.getByTestId('palotin-badge')).toBeVisible({ timeout: 60_000 });
}

/** Boutons, liens et cases que l'écusson recouvre (cadres qui se croisent). */
async function coveredControls(page: Page): Promise<string[]> {
	return page.evaluate(() => {
		const badge = document.querySelector('[data-testid="palotin-badge"]')?.closest('button');
		if (!badge) throw new Error('écusson absent');
		const a = badge.getBoundingClientRect();
		return [...document.querySelectorAll<HTMLElement>('button, a, input, math-field')]
			.filter((el) => el !== badge && el.closest('main, .series-fullscreen') !== null)
			.filter((el) => {
				const b = el.getBoundingClientRect();
				if (b.width === 0 || b.height === 0) return false;
				return a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
			})
			.map((el) => el.getAttribute('aria-label') ?? el.textContent?.trim() ?? el.tagName);
	});
}

// Tests

for (const mode of ['typing', 'flash'] as const) {
	test(`E122 — ${mode} : « Voir la correction » se touche, même en bas de l’écran`, async ({
		browser,
		baseURL
	}) => {
		test.setTimeout(120_000);
		await onPhone(browser, baseURL, async (page) => {
			await openSeance(page, mode, true);
			const flip = page.getByRole('button', { name: 'Voir la correction' });
			const box = await flip.boundingBox();
			if (!box) throw new Error('bouton « Voir la correction » absent');
			// L'écran finit là où l'écusson d'avant tombait sur le bouton
			const height = Math.round(box.y + box.height / 2 + OLD_BADGE_CENTER);
			await page.setViewportSize({ width: WIDTH, height });
			await page.waitForTimeout(300);
			await page.screenshot({ path: `${SHOTS}/${mode}.png` });
			expect(await coveredControls(page)).toEqual([]);
			await flip.click({ timeout: 5_000 });
			await expect(
				page.locator('.flip-card-back').getByRole('button', { name: 'Retour à la question' })
			).toBeVisible();
		});
	});
}

for (const mode of ['interactive', 'course'] as const) {
	test(`E122 — ${mode} : l’écusson ne couvre rien, en haut comme en bas de la page`, async ({
		browser,
		baseURL
	}) => {
		test.setTimeout(120_000);
		await onPhone(browser, baseURL, async (page) => {
			await openSeance(page, mode, false);
			expect(await coveredControls(page), 'écran de départ').toEqual([]);
			await page.getByRole('button', { name: "C'est parti !" }).click();
			await expect(page.getByRole('button', { name: 'Valider' }).first()).toBeVisible({
				timeout: 15_000
			});
			expect(await coveredControls(page), 'en haut').toEqual([]);
			await page
				.getByTestId('series-fullscreen')
				.evaluate((layer) => layer.scrollTo(0, layer.scrollHeight));
			await page.waitForTimeout(500);
			await page.screenshot({ path: `${SHOTS}/${mode}-bas.png` });
			expect(await coveredControls(page), 'en bas').toEqual([]);
		});
	});
}

test('E122 — toucher l’écusson ouvre la fiche du Palotin, le retoucher la ferme', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(120_000);
	await onPhone(browser, baseURL, async (page) => {
		await openSeance(page, 'typing', true);
		const badge = page.getByRole('button', { name: /^Appeler / });
		await badge.click();
		const change = page.getByRole('button', { name: 'Changer de Palotin' });
		await expect(change).toBeVisible();
		// Entrée en fondu : à l'écran quand elle est finie
		await page.waitForTimeout(500);
		await page.screenshot({ path: `${SHOTS}/fiche.png` });
		await badge.click();
		await expect(change).toBeHidden();
	});
});

test('E122 — révision : l’écusson est à côté de « Quitter » et ne couvre rien', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(120_000);
	await onPhone(browser, baseURL, async (page) => {
		const [deck] = await sql<{ id: string }>(
			`select d.id::text from srs_decks d join auth.users u on u.id = d.owner_id
			  where u.email = $1 and d.is_auto_managed limit 1`,
			[E10]
		);
		expect(deck, 'le paquet « Programme » de eleve10').toBeDefined();
		await page.goto(`/dashboard/revisions/decks/${deck.id}/study`);
		await expect(page.getByRole('button', { name: 'Voir la correction' })).toBeVisible({
			timeout: 60_000
		});
		await expect(page.getByTestId('palotin-badge')).toBeVisible({ timeout: 60_000 });
		await page.waitForLoadState('networkidle');
		await page.screenshot({ path: `${SHOTS}/revision.png` });
		expect(await coveredControls(page)).toEqual([]);
		const quit = await page.getByRole('link', { name: 'Quitter' }).boundingBox();
		const badge = await page.getByTestId('palotin-badge').boundingBox();
		if (!quit || !badge) throw new Error('ligne « Quitter » absente');
		expect(badge.y).toBeLessThan(quit.y + quit.height);
		expect(badge.y + badge.height).toBeGreaterThan(quit.y);
	});
});
