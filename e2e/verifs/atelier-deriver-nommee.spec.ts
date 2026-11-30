import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * `.dériver f` : une fonction citée par son nom garde son nom, `f′(x) = …` ;
 * une expression rend la dérivée seule (chantier `registre-reference`,
 * demande de David du 2026-11-30).
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('.dériver : la fonction nommée garde son nom, l’expression non', async ({ page }) => {
	expect((await calc(page, '.dériver 2x+3')).latex).toBe('2');

	await calc(page, 'f(x) = x^2');
	const named = await calc(page, '.dériver f');
	expect(named.latex).toBe("f'\\left( x \\right) = 2 x");
	expect((await calc(page, '.dériver f(x)')).latex).toBe("f'\\left( x \\right) = 2 x");
	await page.screenshot({ path: test.info().outputPath('nommee.png'), fullPage: false });

	// Une expression qui cite f : pas de nom
	expect((await calc(page, '.dériver f(x)+1')).latex).toBe('2 x');
	expect((await calc(page, '.dériver f(2x)')).latex).toBe('8 x');
	// La dérivée seconde, et la lettre de la fonction
	expect((await calc(page, ".dériver f'")).latex).toBe("f''\\left( x \\right) = 2");
	await calc(page, 'g(t) = ln(t)');
	expect((await calc(page, '.dériver g')).latex).toBe(
		"g'\\left( t \\right) = \\dfrac{1}{t}\\text{,}\\quad\\text{pour }t > 0"
	);
	await page.screenshot({ path: test.info().outputPath('seconde-et-lettre.png'), fullPage: false });
});
