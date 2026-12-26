import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * `.dériver` dit la restriction de f que l'écriture de f′ a effacée, et lit
 * `avec` / `dans` (chantier `registre-reference`, PR H-b ; lignes 13 à 18 du
 * corpus des hypothèses, validées par David le 2026-11-29).
 */

const POUR = '\\text{,}\\quad\\text{pour }';

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('.dériver : la restriction effacée est dite, l’hypothèse l’ôte', async ({ page }) => {
	const said = await calc(page, '.dériver (x^2-1)/(x+1)');
	expect(said.latex).toBe(`1${POUR}x \\neq -1`);
	// À l'écran : la mention se lit, en mots, à côté de la réponse
	await expect(said.line).toContainText('pour');
	await page.screenshot({ path: test.info().outputPath('rationnelle.png'), fullPage: false });

	expect((await calc(page, '.dériver (x^2-1)/(x+1) avec x ≠ -1')).latex).toBe('1');
	expect((await calc(page, '.dériver ln(x)')).latex).toBe(`\\dfrac{1}{x}${POUR}x > 0`);
	await page.screenshot({ path: test.info().outputPath('logarithme.png'), fullPage: false });
	expect((await calc(page, '.dériver ln(x) avec x > 0')).latex).toBe('\\dfrac{1}{x}');
	expect((await calc(page, '.dériver ln(x) dans ]0;+∞[')).latex).toBe('\\dfrac{1}{x}');

	// L'hypothèse ne suffit pas : la mention reste, sans phrase à côté
	const kept = await calc(page, '.dériver x/x avec x > -1');
	expect(kept.latex).toBe(`0${POUR}x \\neq 0`);
	await expect(kept.line).not.toContainText('garantit');

	// Rien d'effacé : rien de dit
	expect((await calc(page, '.dériver sqrt(x)')).latex).not.toContain('pour');
});

test('.dériver : une condition toujours vraie ne se dit pas', async ({ page }) => {
	// sin(x) + 2 > 0 pour tout x (David, 2026-11-29)
	const silent = await calc(page, '.dériver ln(sin(x)+2)');
	expect(silent.latex).not.toContain('pour');
	await expect(silent.line).not.toContainText('pour');
	await page.screenshot({ path: test.info().outputPath('toujours-vraie.png'), fullPage: false });

	// La borne est touchée (sin(x) = −1) : la condition reste dite
	const said = await calc(page, '.dériver ln(sin(x)+1)');
	expect(said.latex).toContain(`${POUR}\\sin`);
	await expect(said.line).toContainText('pour');

	expect((await calc(page, '(sin(x)+2)/(sin(x)+2)')).latex).toBe('1');
});

test('.dériver : refus de lecture de l’hypothèse', async ({ page }) => {
	const refused = await calc(page, '.dériver x/x avec');
	expect(refused.refused).toBe(true);
	expect(refused.text).toContain('Il manque ce qui suit « avec ».');
});
