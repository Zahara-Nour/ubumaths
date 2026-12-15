import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';
import { openView, readCell, shownIn } from './helpers/grille';

/**
 * `.tabuler` au registre (chantier `registre-reference`, étape C, PR C8c, phase 0
 * validée par David le 2026-12-05) : sans pas, le pas vaut 1 ; une borne qui a une
 * valeur compte et s'écrit en formule ; `f′` se tabule ; `f⁻¹` dit quoi faire ;
 * une suite reste refusée dans l'Atelier.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('tabuler (C8c) : pas oublié, borne valuée, dérivée, réciproque, suite', async ({ page }) => {
	await calc(page, 'a = 2');
	await calc(page, 'f(x) = x^2');

	const plain = await calc(page, '.tabuler f de -2 à 3');
	expect(plain.refused).toBe(false);
	expect(plain.text).toContain('colonnes A et B (6 lignes)');

	const valued = await calc(page, '.tabuler f de a à 4');
	expect(valued.text).toContain('colonnes C et D (3 lignes)');

	const derivative = await calc(page, ".tabuler f' de 0 à 2");
	expect(derivative.text).toContain(
		'Tableau de f′ écrit dans la grille, colonnes E et F (3 lignes)'
	);

	const reciprocal = await calc(page, '.tabuler f⁻¹');
	expect(reciprocal.refused).toBe(true);
	expect(reciprocal.text).toContain('tabule f, et lis son tableau à l’envers');

	await calc(page, 'u(n) = 2n+1');
	const sequence = await calc(page, '.tabuler u de 0 à 5');
	expect(sequence.refused).toBe(true);
	expect(sequence.text).toContain('« u » n’en est pas une');

	await openView(page, 'Données');
	await expect.poll(() => shownIn(page, 'A6')).toBe('3');
	await expect.poll(() => shownIn(page, 'B6')).toBe('9');
	expect((await readCell(page, 'A2')).bar).toBe('=A1+1');
	expect((await readCell(page, 'C1')).bar).toBe('=a');
	await expect.poll(() => shownIn(page, 'D3')).toBe('16');
	await expect(page.getByLabel('Titre de la colonne F')).toHaveValue('f′(x)');
	expect((await readCell(page, 'F2')).bar).toBe("=f'(E2)");
	await expect.poll(() => shownIn(page, 'F3')).toBe('4');

	// La grille reste vivante : a passe à 3, la colonne C suit
	await calc(page, 'a = 3');
	await expect.poll(() => shownIn(page, 'C1')).toBe('3');
	await expect.poll(() => shownIn(page, 'D1')).toBe('9');
	await page.screenshot({ path: test.info().outputPath('tabuler-c8c.png'), fullPage: true });
});
