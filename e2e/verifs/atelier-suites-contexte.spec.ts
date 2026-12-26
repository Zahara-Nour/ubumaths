import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Les suites lues par le registre d'après le contexte de calcul (chantier
 * `registre-reference`, étape C, PR C5, David, 2026-12-02) : les termes d'une
 * récurrence, le premier terme écrit comme un calcul (`3/2`, `a + 1`),
 * `.évaluer u en n=3`, le premier rang réglé sur la carte.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('suites (C5) : premier terme en fraction, termes, `.évaluer u en n=3`', async ({ page }) => {
	await calc(page, 'a = 2');
	await calc(page, 'u(n+1) = 2u(n)');
	const first = await calc(page, 'u(0) = 3/2');
	expect(first.refused).toBe(false);
	// La carte montre le premier terme tel que tapé
	await expect(page.getByLabel('u(0) =, premier terme de u')).toHaveValue('3/2');

	expect((await calc(page, 'u(2)')).latex).toBe('6');
	expect((await calc(page, 'u_3 + 1')).latex).toBe('13');
	expect((await calc(page, 'u(u(1))')).latex).toBe('12');
	expect((await calc(page, '.évaluer u en n=3')).latex).toBe('12');

	// Un calcul qui cite une valeur : le premier terme suit a
	await calc(page, 'u(0) = a + 1');
	expect((await calc(page, 'u(1)')).latex).toBe('6');
	await calc(page, 'a = 4');
	expect((await calc(page, 'u(1)')).latex).toBe('10');

	// Une lettre sans valeur : refusé, le premier terme ne change pas
	expect((await calc(page, 'u(0) = z')).refused).toBe(true);
	await expect(page.getByLabel('u(0) =, premier terme de u')).toHaveValue('a + 1');

	// Une commande ne lit pas une récurrence
	const command = await calc(page, '.variations u');
	expect(command.refused).toBe(true);
	await expect(command.line).toContainText('Ses termes se calculent un par un, comme u(5).');
	await page.screenshot({ path: test.info().outputPath('suites-c5.png'), fullPage: true });
});

test('suites (C5) : le premier rang réglé sur la carte', async ({ page }) => {
	await calc(page, 'v(n+1) = v(n) + 2 avec v_1 = 5');
	const before = await calc(page, 'v(0)');
	expect(before.refused).toBe(true);
	await expect(before.line).toContainText("v(0) n'existe pas : la suite commence au rang 1.");
	expect((await calc(page, 'v_3')).latex).toBe('9');

	await calc(page, 'w(n) = 2n+1');
	const rank = page.getByLabel('Rang du premier terme de w');
	await rank.fill('3');
	await rank.press('Tab');
	const variations = await calc(page, '.variations w');
	await expect(variations.line).toContainText('w est étudiée à partir du rang 3.');
	expect((await calc(page, '.résoudre w(n) < 10')).latex).toBe('3 \\leq n \\leq 4');
});
