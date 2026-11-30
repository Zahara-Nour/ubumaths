import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * `.réciproque` rend la formule ET ses ensembles, départ → arrivée, comme le
 * registre (chantier `registre-reference`, Q1 ; réponses de David du 2026-11-30).
 */

const PUIS = '\\text{,}\\quad ';

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('.réciproque : la formule et ses ensembles se lisent sur la ligne', async ({ page }) => {
	const root = await calc(page, '.réciproque sqrt(x)');
	expect(root.latex).toBe(`x^2${PUIS}[0 ; +\\infty[ \\to [0 ; +\\infty[`);
	const homographic = await calc(page, '.réciproque (2x+1)/(x-3)');
	expect(homographic.latex).toContain('\\setminus');
	await page.screenshot({ path: test.info().outputPath('sans-nom.png'), fullPage: false });

	// Une fonction nommée garde son nom, et sa carte f⁻¹ apparaît
	await calc(page, 'f(x) = 2x+3');
	const named = await calc(page, '.réciproque f');
	expect(named.latex).toBe(
		`f^{-1}\\left( x \\right) = \\dfrac{x - 3}{2}${PUIS}\\mathbb{R} \\to \\mathbb{R}`
	);
	await page.screenshot({ path: test.info().outputPath('nommee.png'), fullPage: false });
});

test('.réciproque : le refus « pas bijective » compose ses formules', async ({ page }) => {
	const refused = await calc(page, '.réciproque x^2');
	expect(refused.refused).toBe(true);
	expect(refused.text).toContain("Cette fonction n'est pas bijective sur ℝ");
	expect(refused.text).toContain('.réciproque x^2 sur [0 ; +∞[');
	// Pas de `$` laissé à l'écran : les formules du message sont composées
	expect(refused.text).not.toContain('$');
	await page.screenshot({ path: test.info().outputPath('refus.png'), fullPage: false });

	const restricted = await calc(page, '.réciproque x^2 sur [0 ; +∞[');
	expect(restricted.latex).toBe(`\\sqrt{x}${PUIS}[0 ; +\\infty[ \\to [0 ; +\\infty[`);
});
