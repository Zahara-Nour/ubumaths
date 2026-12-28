import { mkdirSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { ADMIN, assertLocalServerEnv, login } from './helpers/carnet';
import { gotoSettled } from './helpers/pages';

/**
 * Mots proposés pendant la frappe (chantier `mots-proposes`), sur la vraie carte du banc
 * `/dev/carte-question` : modèle « Nommer un solide, prisme droit compris », devinette.
 * Serveur de dev et base locale seulement. Captures : `.captures/verifs/mots-proposes/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/mots-proposes';
const PHONE = { width: 390, height: 664 };

async function openCard(page: Page) {
	await login(page, ADMIN.email, ADMIN.password);
	await gotoSettled(page, '/dev/carte-question?sorte=b80d1619&mode=saisie');
	const input = page.locator('[data-situation="b80d1619-saisie"]').getByRole('combobox');
	await input.scrollIntoViewIfNeeded();
	return input;
}

for (const [name, size] of [
	['telephone', PHONE],
	['ordinateur', { width: 1280, height: 800 }]
] as const) {
	test(`${name} : la liste s’ouvre à 2 lettres, un mot touché remplit la case`, async ({
		page
	}) => {
		mkdirSync(SHOTS, { recursive: true });
		await page.setViewportSize(size);
		const input = await openCard(page);
		await input.pressSequentially('d');
		await expect(page.getByRole('option')).toHaveCount(0);
		await input.pressSequentially('r');
		await expect(page.getByRole('option')).toHaveText(['pavé droit', 'prisme droit']);

		const list = await page.getByRole('listbox').boundingBox();
		const box = await input.boundingBox();
		if (!list || !box) throw new Error('case ou liste absente de l’écran');
		expect(list.x).toBeGreaterThanOrEqual(0);
		expect(list.x + list.width).toBeLessThanOrEqual(size.width);
		// Collée à la case, dessus ou dessous, sans la recouvrir
		const gap = Math.max(list.y - (box.y + box.height), box.y - (list.y + list.height));
		expect(gap).toBeGreaterThanOrEqual(0);
		expect(gap).toBeLessThan(12);
		await page.screenshot({ path: `${SHOTS}/${name}-ouverte.png` });

		await page.getByRole('option', { name: 'prisme droit' }).click();
		await expect(input).toHaveValue('prisme droit');
		await expect(input).toBeFocused();
		await expect(page.getByRole('option')).toHaveCount(0);
		await page.screenshot({ path: `${SHOTS}/${name}-choisi.png` });
	});
}

test('téléphone, clavier ouvert (écran raccourci) : la liste reste visible', async ({ page }) => {
	await page.setViewportSize(PHONE);
	const input = await openCard(page);
	await page.setViewportSize({ width: 390, height: 340 });
	await input.focus();
	await input.pressSequentially('cy');
	const list = await page.getByRole('listbox').boundingBox();
	expect(list?.y).toBeGreaterThanOrEqual(0);
	expect((list?.y ?? 0) + (list?.height ?? 0)).toBeLessThanOrEqual(340);
	await page.screenshot({ path: `${SHOTS}/telephone-clavier.png` });
});
