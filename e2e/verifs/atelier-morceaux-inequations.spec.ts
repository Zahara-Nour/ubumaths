import { expect, test } from '@playwright/test';
import { calc, normalizeLatex, openAtelier, steps } from './helpers/atelier';

/**
 * Résoudre une inéquation avec une fonction par morceaux (chantier `morceaux-etude`, PR 3)
 * ======================================================================================
 *
 * `.résoudre f(x) < 4` avec `f(x) = x pour x < 0, x^2 sinon` : la ligne répond
 * `S = ]−∞ ; 2[`, et « Comment ? » montre une étape par morceau : l'inéquation
 * résolue sur ℝ, puis « On ne garde que les nombres de … » (Q1 de David,
 * 2026-11-29), puis la réunion.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('Calcul : .résoudre f(x) < 4, une étape par morceau', async ({ page }) => {
	expect((await calc(page, 'f(x) = x pour x < 0, x^2 sinon')).refused).toBe(false);

	const answer = await calc(page, '.résoudre f(x) < 4');
	expect(answer.refused).toBe(false);
	expect(normalizeLatex(answer.latex ?? '')).toBe(normalizeLatex('S = ]-\\infty ; 2['));

	const shown = normalizeLatex(await steps(answer));
	expect(shown).toContain(normalizeLatex('Pour x < 0, $f(x) = x$'));
	expect(shown).toContain(normalizeLatex('Pour x ≥ 0, $f(x) = x^2$'));
	expect(shown).toContain(normalizeLatex('On ne garde que les nombres de [0 ; +∞['));
	expect(shown).toContain(normalizeLatex('On réunit les solutions des morceaux'));
	// La console est basse et défile : une COPIE de la boîte des étapes, posée
	// par-dessus la page, pour la voir en entier sur la capture
	await answer.line.locator('.etapes').evaluate((box) => {
		const copy = box.cloneNode(true) as HTMLElement;
		copy.id = 'copie-etapes';
		Object.assign(copy.style, {
			position: 'fixed',
			inset: '0',
			zIndex: '9999',
			overflow: 'visible',
			maxHeight: 'none',
			background: 'white',
			padding: '16px'
		});
		document.body.append(copy);
	});
	await page.locator('#copie-etapes').screenshot({
		path: test.info().outputPath('inequation-morceaux-etapes.png')
	});
});
