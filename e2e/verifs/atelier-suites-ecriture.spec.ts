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
