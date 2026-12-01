import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Les suites tapées dans Calcul (chantier `registre-reference`, famille
 * « suites », David, 2026-12-01) : l'écriture du cours `u_n = …` définit, le
 * premier terme d'une récurrence s'écrit, `u_{n+1} − u_n` se simplifie et
 * `.limite u` se lit en +∞.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('suites : écriture du cours, premier terme, limite sans point', async ({ page }) => {
	await calc(page, 'u_n = 2n+1');
	expect((await calc(page, 'u_5')).latex).toBe('11');
	expect((await calc(page, '.simplifier u_{n+1}-u_n')).latex).toBe('2');

	await calc(page, 'v_{n+1} = 2v_n+1 avec v_0 = 3');
	expect((await calc(page, 'v_3')).latex).toBe('31');
	await calc(page, 'v(0) = 1');
	expect((await calc(page, 'v(3)')).latex).toBe('15');

	await calc(page, 'w(n) = (2n+1)/(n+3)');
	expect((await calc(page, '.limite w')).latex).toContain('= 2');
	await page.screenshot({ path: test.info().outputPath('suites.png'), fullPage: true });
});

test('suites : `.variations` par la fonction quand le signe de la différence manque', async ({
	page
}) => {
	await calc(page, 'u(n) = sqrt(n)');
	const answer = await calc(page, '.variations u');
	expect(answer.refused).toBe(false);
	expect(answer.latex).toBe('x \\mapsto \\sqrt{x}');
	await expect(answer.line).toContainText(
		'x ↦ √x est croissante sur [0 ; +∞[, donc u est croissante. Limite en +∞ : +∞.'
	);

	// Fonction non monotone sur tout l'intervalle : le refus reste
	await calc(page, 'v(n) = sqrt(n) - n');
	expect((await calc(page, '.variations v')).refused).toBe(true);
});

test('suites : un seuil au-delà de 100, une grande puissance (V162, V163)', async ({ page }) => {
	await calc(page, 'u(n) = 1/n');
	const threshold = await calc(page, '.résoudre u(n) < 0,01');
	expect(threshold.refused).toBe(false);
	expect(threshold.latex).toBe('n \\geq 101');
	await expect(threshold.line).toContainText(
		"u est étudiée à partir du rang 1 : u(0) n'existe pas."
	);

	expect((await calc(page, '.résoudre x > 100')).latex).toBe('S = ]100 ; +\\infty[');

	// Gelait la page : le refus, tout de suite
	await calc(page, 'v(n) = 1,5^n/n^100');
	expect((await calc(page, '.variations v')).refused).toBe(true);
	await page.screenshot({ path: test.info().outputPath('seuil.png'), fullPage: true });
});
