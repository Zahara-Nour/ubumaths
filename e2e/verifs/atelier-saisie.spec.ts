import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Lot d'écarts `atelier-saisie` (2026-12-04) : les réponses à l'écran de
 * V136 (degrés approchés), V183 (A(1;2) dans le champ), V184, V185, V186.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('V136 : solutions approchées en degrés, rendues par MathLive', async ({ page }) => {
	const solved = await calc(page, '.résoudre sin(x) = 2sin(10°) dans [0;360]');
	expect(solved.refused).toBe(false);
	expect(solved.latex ?? '').toContain('\\approx');
	expect(solved.latex ?? '').not.toContain('arcsin');
	await page.screenshot({ path: test.info().outputPath('v136-degres.png'), fullPage: false });
});

test('V183, V184, V185, V186 : refus et réponses en français', async ({ page }) => {
	expect((await calc(page, 'A\\left(1;2\\right)')).text).toContain(
		'Pour définir un point, écris A = (1 ; 2).'
	);
	expect((await calc(page, '.simplifier 90° + 1')).text).toContain(
		'On ne peut pas ajouter un angle et un nombre sans unité.'
	);
	expect((await calc(page, '3 parmi 10')).text).toContain('120');
	expect((await calc(page, 'C(10 ; 3)')).text).toContain('pour une combinaison, écris 3 parmi 10');
	expect((await calc(page, '.stats 1 ; 2 : 1,5 ; 3')).text).toContain(
		'Un effectif est un nombre entier'
	);
	await page.screenshot({ path: test.info().outputPath('refus.png'), fullPage: false });
});
