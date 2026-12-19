import { mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { expect, test, type Page } from '@playwright/test';
import { ADMIN, assertLocalServerEnv, login } from './helpers/carnet';
import { playedSounds, spyOnSounds } from './helpers/sons-czar';

/**
 * Démonstration de la Bataille contre le Czar, sans élèves (`/dev/czar-demo`)
 * ===========================================================================
 *
 * Phase 0 du 2026-12-19 (docs/wip/czar-demo-progress.md). Les élèves imaginaires
 * rejoignent (25 boucliers, « tchink »), la bataille part (tambours, cor), on
 * accélère ×4 jusqu'à la victoire (fracas, fanfare), puis « Rejouer » en sablier
 * vide (tic-tac, ricanement), puis « Arrêter la bataille ». Aucune requête vers
 * l'API de la bataille : rien en base. Captures : `.captures/verifs/czar-demo/`.
 */

// Constantes
const BOARD = { width: 1440, height: 900 };
const SHOTS = resolve('.captures/verifs/czar-demo');

test.describe.configure({ mode: 'serial' });
test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');

// Functions
async function shoot(page: Page, name: string): Promise<void> {
	mkdirSync(SHOTS, { recursive: true });
	await page.screenshot({ path: join(SHOTS, `${name}.png`) });
}

async function fillLobby(page: Page): Promise<void> {
	await page.getByRole('button', { name: /entrer les élèves/ }).click();
	await expect(page.getByText('25 Galopins prêts')).toBeVisible({ timeout: 15_000 });
}

/** Lance la bataille, attend la fin du compte à rebours, puis accélère */
async function launchFast(page: Page): Promise<void> {
	await page.getByRole('button', { name: 'Lancer la bataille' }).click();
	await page.getByRole('button', { name: 'Accélérer ×4' }).click({ timeout: 10_000 });
}

test('démonstration du Czar : victoire, sablier vide, arrêt, sans rien en base', async ({
	browser
}) => {
	test.setTimeout(150_000);
	assertLocalServerEnv();
	const context = await browser.newContext({ viewport: BOARD });
	await context.addInitScript(spyOnSounds);
	const page = await context.newPage();
	const battleRequests: string[] = [];
	page.on('request', (request) => {
		if (request.url().includes('/api/czar')) battleRequests.push(request.url());
	});
	try {
		await login(page, ADMIN.email, ADMIN.password);
		await page.goto('/dev/czar-demo');
		await expect(page.getByRole('heading', { name: /Démonstration du Czar/ })).toBeVisible();
		// Clic avant l'hydratation perdu : on reclique jusqu'à ce que le réglage tienne
		const oneMinute = page.getByRole('button', { name: '1 min' });
		await expect(async () => {
			await oneMinute.click();
			await expect(oneMinute).toHaveAttribute('aria-pressed', 'true', { timeout: 500 });
		}).toPass({ timeout: 10_000 });

		// Attente : 25 boucliers, un code qui ne peut pas être celui d'une vraie bataille
		await fillLobby(page);
		await expect(page.getByText('Le Czar aura 125 PV (25 × 5)')).toBeVisible();
		await expect(page.getByRole('img', { name: 'Code D E M O' })).toBeVisible();
		expect(await playedSounds(page)).toContain('clink');
		await shoot(page, '1-attente');

		// Bataille : 3, 2, 1, « En garde ! » (tambours, cor), puis accélérée jusqu'à la victoire
		await launchFast(page);
		const sounds = await playedSounds(page);
		expect(sounds.filter((s) => s === 'drum')).toHaveLength(3);
		expect(sounds).toContain('horn');
		await expect(page.getByRole('button', { name: 'Vitesse normale' })).toBeVisible();
		await page.waitForTimeout(3000);
		await shoot(page, '2-bataille');
		await expect(page.getByRole('heading', { name: 'Victoire !' })).toBeVisible({
			timeout: 30_000
		});
		await expect(page.getByText(/125 coups portés par 25 Galopins/)).toBeVisible();
		// Sablier de 1 min : la victoire tombe avant la fin
		await expect(page.getByText(/vaincu en 0:\d\d/)).toBeVisible();
		await expect
			.poll(() => playedSounds(page), { timeout: 5_000 })
			.toEqual(expect.arrayContaining(['hit', 'thunder', 'fall', 'fanfare']));
		// Pas de retour sur les questions : la démonstration n'en a pas
		await expect(page.getByRole('button', { name: /questions difficiles/ })).toHaveCount(0);
		await shoot(page, '3-victoire');

		// Rejouer, en sablier vide : le Czar tient bon, tic-tac puis ricanement
		await page.getByRole('button', { name: 'Rejouer' }).click();
		await page.getByRole('button', { name: 'Sablier vide' }).click();
		await fillLobby(page);
		await launchFast(page);
		await expect(page.getByRole('heading', { name: 'Le Czar a tenu bon' })).toBeVisible({
			timeout: 30_000
		});
		await expect(page.getByText(/Il ne restait que \d+ PV sur 125 !/)).toBeVisible();
		const atDefeat = await playedSounds(page);
		expect(atDefeat).toContain('laugh');
		expect(atDefeat.filter((s) => s === 'tick').length).toBeGreaterThan(3);
		await shoot(page, '4-sablier-vide');

		// Arrêter la bataille : comme un sablier vide
		await page.getByRole('button', { name: 'Rejouer' }).click();
		await expect(page.getByText('25 Galopins prêts')).toBeVisible({ timeout: 15_000 });
		await page.getByRole('button', { name: 'Lancer la bataille' }).click();
		await page.getByRole('button', { name: 'Arrêter la bataille' }).click();
		await expect(page.getByRole('heading', { name: 'Le Czar a tenu bon' })).toBeVisible();
		await expect(page.getByText('Il ne restait que 125 PV sur 125 !')).toBeVisible();

		expect(battleRequests).toEqual([]);
	} finally {
		await context.close();
	}
});
