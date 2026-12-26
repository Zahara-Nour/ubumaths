import { expect, test } from '@playwright/test';
import { allowClipboard, calc, openAtelier, readClipboard } from './helpers/atelier';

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

test('Copier une dérivée nommée : la formule seule, sans son nom', async ({ page }) => {
	await allowClipboard(page);
	const clipboard = () => readClipboard(page);

	await calc(page, 'f(x) = x^2');
	const named = await calc(page, '.dériver f');
	expect(named.latex).toBe("f'\\left( x \\right) = 2 x");
	await named.line.getByRole('button', { name: 'Copier', exact: true }).click();
	await expect.poll(clipboard).toBe('2x');
	await named.line.getByRole('button', { name: 'Autres façons de copier' }).click();
	await page.getByRole('menuitem', { name: 'Copier en LaTeX' }).click();
	await expect.poll(clipboard).toBe('2 x');

	// La condition fait partie de la réponse : elle est copiée avec la formule
	await calc(page, 'g(t) = ln(t)');
	const conditioned = await calc(page, '.dériver g');
	await conditioned.line.getByRole('button', { name: 'Copier', exact: true }).click();
	await expect.poll(clipboard).toBe('(1/t), pour t > 0');
});
