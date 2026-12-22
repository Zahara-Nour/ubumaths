import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv, login, sql } from './helpers/carnet';
import { acquireLock, LOCK_WAIT_MAX_MS, releaseLock } from './helpers/verrou';

/**
 * Lot d'écarts `signaler-revision` (E123) : au téléphone, en révision, le bouton
 * « Signaler un problème » ne couvre aucun bouton de la carte.
 *
 *   VERIFS_PORT=5183 pnpm test:verifs signaler-revision-ecran --project=ordi-chrome
 *
 * Lecture seule de eleve10, sous le verrou des élèves 10 à 15. Téléphone simulé sous
 * Chrome. Captures : `.captures/verifs/signaler-revision-ecran/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.describe.configure({ mode: 'default' });

// Constantes

const PASSWORD = 'local-eleve';
const E10 = 'eleve10@local.test';
const SHOTS = '.captures/verifs/signaler-revision-ecran';
const WIDTH = 393;
/** Du bas de l'écran au centre de l'ancienne place du bouton (`bottom-6`, 48 px) */
const OLD_BUTTON_CENTER = 48;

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

test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'téléphone simulé sous Chrome seul');
});

// Functions

/** Boutons, liens et champs que « Signaler un problème » recouvre (cadres qui se croisent). */
async function coveredControls(page: Page): Promise<string[]> {
	return page.evaluate(() => {
		const report = document.querySelector('button[aria-label="Signaler un problème"]');
		if (!report) throw new Error('bouton « Signaler un problème » absent');
		const a = report.getBoundingClientRect();
		return [...document.querySelectorAll<HTMLElement>('button, a, input, math-field')]
			.filter((el) => el !== report && el.closest('main') !== null)
			.filter((el) => {
				const b = el.getBoundingClientRect();
				if (b.width === 0 || b.height === 0) return false;
				return a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
			})
			.map((el) => el.getAttribute('aria-label') ?? el.textContent?.trim() ?? el.tagName);
	});
}

// Tests

test('E123 — révision : « Voir la correction » se touche, même en bas de l’écran', async ({
	browser,
	baseURL
}) => {
	test.setTimeout(120_000);
	const context = await browser.newContext({
		baseURL,
		viewport: { width: WIDTH, height: 659 },
		isMobile: true,
		hasTouch: true
	});
	try {
		const page = await context.newPage();
		await login(page, E10, PASSWORD);
		const [deck] = await sql<{ id: string }>(
			`select d.id::text from srs_decks d join auth.users u on u.id = d.owner_id
			  where u.email = $1 and d.is_auto_managed limit 1`,
			[E10]
		);
		expect(deck, 'le paquet « Programme » de eleve10').toBeDefined();
		await page.goto(`/dashboard/revisions/decks/${deck.id}/study`);
		const flip = page.getByRole('button', { name: 'Voir la correction' });
		await expect(flip).toBeVisible({ timeout: 60_000 });
		await expect(page.getByRole('button', { name: 'Signaler un problème' })).toBeVisible();
		await page.waitForLoadState('networkidle');
		const box = await flip.boundingBox();
		if (!box) throw new Error('bouton « Voir la correction » absent');
		// L'écran finit là où l'ancien bouton tombait sur « Voir la correction »
		const height = Math.round(box.y + box.height / 2 + OLD_BUTTON_CENTER);
		await page.setViewportSize({ width: WIDTH, height });
		await page.waitForTimeout(300);
		await page.screenshot({ path: `${SHOTS}/bas-ecran.png` });
		expect(await coveredControls(page)).toEqual([]);
		await flip.click({ timeout: 5_000 });
		await expect(
			page.locator('.flip-card-back').getByRole('button', { name: 'Retour à la question' })
		).toBeVisible();
	} finally {
		await context.close();
	}
});
