import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Les listes lues par le registre d'après le contexte de calcul (chantier
 * `registre-reference`, étape C, PR C7a, David, 2026-12-03) : `.stats L`,
 * `L : M` appariées ligne par ligne avec leur note, et le refus d'une liste
 * citée comme un nombre — jusque dans une commande (`.simplifier L`, `.stats 2L`).
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('listes (C7a) : `.stats L`, `L : M` par ligne, une liste n’est pas un nombre', async ({
	page
}) => {
	expect((await calc(page, 'L = 1 ; 2 ; 3 ; 4')).refused).toBe(false);
	expect((await calc(page, 'M = 2 ; 4 ; 5 ; 8')).refused).toBe(false);

	const stats = await calc(page, '.stats L');
	expect(stats.refused).toBe(false);
	await expect(stats.line).toContainText('Effectif : 4');

	// Valeurs : effectifs, ligne par ligne (2 + 4 + 5 + 8 = 19)
	const counted = await calc(page, '.stats L : M');
	await expect(counted.line).toContainText('Effectif : 19');
	const fit = await calc(page, '.ajustement L : M');
	expect(fit.refused).toBe(false);
	await expect(fit.line).toContainText('n = 4');

	for (const line of ['L + 1', '.simplifier L', '.résoudre x = L']) {
		const refused = await calc(page, line);
		expect(refused.refused, line).toBe(true);
		await expect(refused.line).toContainText('L est une liste : utilise .stats L');
	}
	// Déjà dans .stats : la phrase dit d'écrire la liste seule (V182, choisie par David le 2026-12-03)
	const inStats = await calc(page, '.stats 2L');
	expect(inStats.refused).toBe(true);
	await expect(inStats.line).toContainText('Dans .stats, écris L seule : .stats L');
	await page.screenshot({ path: test.info().outputPath('listes-c7a.png'), fullPage: true });
});
