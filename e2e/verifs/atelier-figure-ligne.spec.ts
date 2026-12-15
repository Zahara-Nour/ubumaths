import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * La figure dans une ligne, conduite par le module sans écran (chantier
 * `registre-reference`, étape C, PR C7b, David, 2026-12-03) : constructions,
 * mesures et refus répondent comme avant, et une mesure vaut sa valeur dans une
 * commande (`.résoudre AC x = 10` → `S = {2}`), un angle approché y est refusé.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('figure (C7b) : constructions, mesures, refus, mesure dans une commande', async ({ page }) => {
	for (const line of ['A = (0;0)', 'B = (4;0)', 'C = (4;3)', 'E = (1;2)', 'd = (AB)']) {
		expect((await calc(page, line)).refused, line).toBe(false);
	}
	expect((await calc(page, 'I = milieu(A, C)')).refused).toBe(false);

	// La figure tapée seule, et une mesure sur une ligne
	await expect((await calc(page, 'I')).line).toContainText('I');
	expect((await calc(page, 'I')).latex).toContain('\\dfrac{3}{2}');
	expect((await calc(page, 'AC')).latex).toBe('5');
	expect((await calc(page, 'aire(A, B, C)')).latex).toBe('6');
	expect((await calc(page, 'angle(B, A, E)')).latex).toContain('\\approx');
	const segment = await calc(page, '[AB]');
	await expect(segment.line).toContainText('segment de longueur');

	// Un point dans un calcul, un genre gardé
	const point = await calc(page, 'A + 1');
	expect(point.refused).toBe(true);
	await expect(point.line).toContainText('On ne calcule pas encore avec des points.');
	const kept = await calc(page, 'I = 5');
	expect(kept.refused).toBe(true);
	await expect(kept.line).toContainText('« I » est déjà un point.');

	// Q-C7-1 (a) : une mesure vaut sa valeur dans une commande
	const solved = await calc(page, '.résoudre AC x = 10');
	expect(solved.refused).toBe(false);
	expect(solved.latex).toContain('2');
	const derived = await calc(page, '.dériver AC x^2');
	expect(derived.latex).toContain('10');
	const area = await calc(page, '.simplifier aire(A, B, C) + 1');
	expect(area.latex).toBe('7');
	const angle = await calc(page, '.simplifier angle(B, A, E)');
	expect(angle.refused).toBe(true);
	await expect(angle.line).toContainText('Cet angle n’a qu’une valeur approchée');
	// Retouches de C7b : pas de parenthèses inutiles autour de la valeur, `(AB)` seule est une droite
	const limit = await calc(page, '.limite AC x en 1');
	expect(limit.latex).not.toContain('\\left( 5');
	const line = await calc(page, '.simplifier (AB)');
	expect(line.refused).toBe(true);
	await expect(line.line).toContainText('On ne calcule pas avec une courbe.');
	// Un point reste refusé dans une commande
	const cited = await calc(page, '.dériver A x');
	expect(cited.refused).toBe(true);
	await page.screenshot({ path: test.info().outputPath('figure-c7b.png'), fullPage: true });
});
