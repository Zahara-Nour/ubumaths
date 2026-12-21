import { mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Page } from '@playwright/test';
import { ADMIN, assertLocalServerEnv, login } from './helpers/carnet';
import { playedSounds, spyOnSounds } from './helpers/sons-grand-prix';

/**
 * Démonstration du Grand Prix, sans élèves (`/dev/grand-prix-demo`)
 * =================================================================
 *
 * Phase 0 du 2026-12-19 (docs/wip/grand-prix-demo-progress.md). Les élèves imaginaires
 * rejoignent les 4 écuries (25 cavaliers), la course part (bips, trompette), on accélère ×4
 * jusqu'à l'arrivée (sabots, clameur, fanfare, fête, photo-finish, podium), puis « Rejouer » en
 * individuelle et arrivée serrée, puis « Arrêter la course » avant la première foulée. Aucune
 * requête vers l'API du Grand Prix : rien en base. Captures : `.captures/verifs/grand-prix-demo/`.
 */

// Constantes
const BOARD = { width: 1440, height: 900 };
const SHOTS = resolve('.captures/verifs/grand-prix-demo');

test.describe.configure({ mode: 'serial' });
test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function shoot(page: Page, name: string): Promise<void> {
	mkdirSync(SHOTS, { recursive: true });
	await page.screenshot({ path: join(SHOTS, `${name}.png`) });
}

/** Clic avant l'hydratation perdu : on reclique jusqu'à ce que le réglage tienne */
async function choose(page: Page, name: string): Promise<void> {
	const button = page.getByRole('button', { name, exact: true });
	await expect(async () => {
		await button.click();
		await expect(button).toHaveAttribute('aria-pressed', 'true', { timeout: 500 });
	}).toPass({ timeout: 10_000 });
}

async function fillLobby(page: Page, riders: number): Promise<void> {
	await page.getByRole('button', { name: /entrer les élèves/ }).click();
	await expect(page.getByText(`${riders} cavaliers en selle`)).toBeVisible({ timeout: 15_000 });
}

/** Donne le départ, attend la fin du compte à rebours, puis accélère */
async function launchFast(page: Page): Promise<void> {
	await page.getByRole('button', { name: 'Donner le départ' }).click();
	await page.getByRole('button', { name: 'Accélérer ×4' }).click({ timeout: 10_000 });
}

test('démonstration du Grand Prix : écuries, individuelle serrée, arrêt, sans rien en base', async ({
	browser
}) => {
	test.setTimeout(180_000);
	assertLocalServerEnv();
	const context = await browser.newContext({ viewport: BOARD });
	await context.addInitScript(spyOnSounds);
	const page = await context.newPage();
	const raceRequests: string[] = [];
	page.on('request', (request) => {
		if (request.url().includes('/api/grand-prix')) raceRequests.push(request.url());
	});
	try {
		await login(page, ADMIN.email, ADMIN.password);
		await page.goto('/dev/grand-prix-demo');
		await expect(page.getByRole('heading', { name: /Démonstration du Grand Prix/ })).toBeVisible();
		await choose(page, 'Courte');

		// Attente : 25 cavaliers dans 4 écuries, un code qui ne peut pas être celui d'une vraie course
		await fillLobby(page, 25);
		await expect(page.getByRole('img', { name: 'Code D E M O' })).toBeVisible();
		// Sabots au pas à l'arrivée, espacés : bien moins de 25 bruits pour 25 élèves en 6 s
		const arrivals = (await playedSounds(page)).filter((s) => s === 'arrival').length;
		expect(arrivals).toBeGreaterThan(1);
		expect(arrivals).toBeLessThanOrEqual(6);
		for (const team of ['Sandomir', 'Sinusborg', 'Turingrad', 'Lobatchevsk']) {
			await expect(page.getByText(new RegExp(`· ${team}$`))).toBeVisible();
		}
		await expect(page.getByText(/· Cracovenn$/)).toHaveCount(0);
		await shoot(page, '1-attente');

		// Course : 3, 2, 1, « Partez ! » (bips, trompette), accélérée jusqu'à l'arrivée
		await launchFast(page);
		const atStart = await playedSounds(page);
		expect(atStart.filter((s) => s === 'beep')).toHaveLength(3);
		expect(atStart).toContain('start');
		await expect(page.getByRole('button', { name: 'Vitesse normale' })).toBeVisible();
		await page.waitForTimeout(6000);
		await shoot(page, '2-course');
		await expect(page.getByText(/franchit la ligne en tête !/)).toBeVisible({ timeout: 40_000 });
		await shoot(page, '3-fete');
		await expect
			.poll(() => playedSounds(page), { timeout: 5_000 })
			.toEqual(expect.arrayContaining(['hooves', 'roar', 'fanfare']));
		await expect(page.getByRole('heading', { name: 'Photo-finish' })).toBeVisible({
			timeout: 10_000
		});
		await shoot(page, '4-photo-finish');
		await page.getByRole('button', { name: 'Voir le podium' }).click();
		await expect(
			page.getByRole('heading', { name: /^L’écurie de .+ remporte le Grand Prix !$/ })
		).toBeVisible();
		// Pas de retour sur les questions : la démonstration n'en a pas
		await expect(page.getByRole('button', { name: /questions difficiles/ })).toHaveCount(0);
		await shoot(page, '5-podium');

		// Rejouer, en individuelle (8 couloirs pleins) et arrivée serrée
		await page.getByRole('button', { name: 'Rejouer' }).click();
		await choose(page, 'Individuelle');
		await choose(page, 'Arrivée serrée');
		await expect(page.getByLabel('Élèves imaginaires')).toHaveValue('8');
		await fillLobby(page, 8);
		await launchFast(page);
		await expect(page.getByRole('heading', { name: 'Photo-finish' })).toBeVisible({
			timeout: 45_000
		});
		// Individuelle : l'écart se compte en foulées, une seule foulée = « d'une encolure » (V335)
		// Le paragraphe garde le saut de ligne du gabarit avant l'écart : `\s` et le drapeau `s`
		await expect(page.getByText(/ devance .*\sd'une encolure\./s)).toBeVisible();
		await shoot(page, '6-photo-finish-serree');

		// Arrêter la course avant la première foulée : sans confirmation, aucun cheval n'a avancé
		await page.getByRole('button', { name: 'Voir le podium' }).click();
		await page.getByRole('button', { name: 'Rejouer' }).click();
		await fillLobby(page, 8);
		await page.getByRole('button', { name: 'Donner le départ' }).click();
		await page.getByRole('button', { name: 'Arrêter la course' }).click();
		await expect(
			page.getByRole('heading', { name: 'Course arrêtée : aucun cheval n’a avancé.' })
		).toBeVisible();

		expect(raceRequests).toEqual([]);
	} finally {
		await context.close();
	}
});
