import { expect, test } from '@playwright/test';
import { calc, card, normalizeLatex, openAtelier, retypeCard } from './helpers/atelier';
import { openView, setConsole } from './helpers/grille';

/**
 * Fonction par morceaux dans l'Atelier (chantier `fonctions-par-morceaux`, PR 2)
 * ==============================================================================
 *
 * `f(x) = x pour x < 2, x^2 pour x ≥ 2` tapé dans Calcul : la carte réaffiche
 * chaque morceau avec « pour », les images prennent la formule de leur morceau,
 * la Géométrie trace les deux morceaux. Dans la carte, MathLive colle les mots
 * (`xpourx<2,x^2pourx\ge2`) : l'écriture doit se lire.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('Calcul : deux morceaux, la carte, les images', async ({ page }) => {
	expect((await calc(page, 'f(x) = x pour x < 2, x^2 pour x ≥ 2')).refused).toBe(false);

	const f = await card(page, 'f');
	expect(normalizeLatex(f.latex ?? '')).toBe(
		normalizeLatex('x\\text{ pour }x<2;x^2\\text{ pour }x\\ge2')
	);
	expect(f.message).toBeNull();
	expect((await calc(page, 'f(1)')).refused).toBe(false);
	expect((await calc(page, 'f(3)')).refused).toBe(false);
	// Q3 : une commande d'étude refusée, en français
	expect((await calc(page, '.variations f')).refused).toBe(true);
	await page.screenshot({ path: test.info().outputPath('calcul-morceaux.png'), fullPage: false });
	// Le champ en cours de modification : « ; » entre les morceaux, même tapés avec une virgule
	await page.locator('article.objet [data-latex]').first().click();
	await expect(page.locator('article.objet math-field').first()).toBeVisible();
	await page.screenshot({ path: test.info().outputPath('champ-point-virgule.png') });
});

test('la carte : deux morceaux tapés dans le champ', async ({ page }) => {
	await calc(page, 'g(x) = x');
	await retypeCard(page, 'g', 'x pour x<2,x^2 pour x>=2');
	await page.keyboard.press('Enter');

	await expect.poll(async () => (await card(page, 'g')).message).toBeNull();
	expect((await calc(page, 'g(3)')).refused).toBe(false);
	expect((await calc(page, 'g(1)')).refused).toBe(false);
	await page.screenshot({ path: test.info().outputPath('carte-morceaux.png'), fullPage: false });
});

test('la carte : des conditions qui se chevauchent, refusées', async ({ page }) => {
	await calc(page, 'g(x) = x');
	await retypeCard(page, 'g', 'x pour x<3,x^2 pour x>2');
	await page.keyboard.press('Enter');

	await expect
		.poll(async () => (await card(page, 'g')).message ?? '')
		.toContain('Les conditions se chevauchent');
	await page.screenshot({
		path: test.info().outputPath('carte-chevauchement.png'),
		fullPage: false
	});
});

test('Graphe : la courbe se trace', async ({ page }) => {
	expect((await calc(page, 'f(x) = x pour x < 2, x^2 pour x ≥ 2')).refused).toBe(false);
	await setConsole(page, false);
	await openView(page, 'Graphe');
	const curves = page.locator('path.function-curve');
	await expect(curves).toHaveCount(1);
	await expect.poll(() => curves.first().getAttribute('d')).not.toBe('');
	await page.screenshot({ path: test.info().outputPath('graphe-morceaux.png'), fullPage: false });
});

test('Graphe : zéros et extremums marqués, saut compris (V313)', async ({ page }) => {
	expect((await calc(page, 'f(x) = x^2-1 pour x < 2 ; 5-x sinon')).refused).toBe(false);
	await setConsole(page, false);
	await openView(page, 'Graphe');
	await expect(page.locator('.root-marker title')).toHaveText([
		'Zéro : x = -1',
		'Zéro : x = 1',
		'Zéro : x = 5'
	]);
	await expect(page.locator('.extremum-marker title')).toHaveText([
		'Min : (0 ; -1)',
		'Max : (2 ; 3)'
	]);
	await page.screenshot({ path: test.info().outputPath('graphe-morceaux-points.png') });
});

test('Graphe : à un saut, le rond plein le plus bas est un minimum (V313)', async ({ page }) => {
	expect((await calc(page, 'f(x) = x+1 pour x < 0 ; x-3 sinon')).refused).toBe(false);
	await setConsole(page, false);
	await openView(page, 'Graphe');
	await expect(page.locator('.root-marker title')).toHaveText(['Zéro : x = -1', 'Zéro : x = 3']);
	await expect(page.locator('.extremum-marker title')).toHaveText(['Min : (0 ; -3)']);
	await page.screenshot({ path: test.info().outputPath('graphe-saut.png') });
});

test('Graphe : croisement pile à une coupure (V313)', async ({ page }) => {
	expect((await calc(page, 'f(x) = x^2-1 pour x < 2 ; 5-x sinon')).refused).toBe(false);
	expect((await calc(page, 'g(x) = 3')).refused).toBe(false);
	await setConsole(page, false);
	await openView(page, 'Graphe');
	await expect(page.locator('.intersection-marker')).toHaveCount(2);
	await page.screenshot({ path: test.info().outputPath('graphe-croisement.png') });
});

// =============================================================================
// PR 3 : morceau en un point, ronds des coupures (phase 0 du 2026-11-28)
// =============================================================================

test('Calcul : un morceau en un point, sin(x)/x bouchée par 1', async ({ page }) => {
	expect((await calc(page, 'f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0')).refused).toBe(false);
	const f = await card(page, 'f');
	expect(f.message).toBeNull();
	expect(f.latex ?? '').toContain('pour');
	expect((await calc(page, 'f(0)')).refused).toBe(false);
	// Q7 : une fonction faite seulement d'un point, refusée
	expect((await calc(page, 'q(x) = 1 pour x = 0')).refused).toBe(true);
	await page.screenshot({ path: test.info().outputPath('calcul-point.png'), fullPage: false });
});

test('la carte : un point tapé dans le champ', async ({ page }) => {
	await calc(page, 'g(x) = x');
	// MathLive ouvre une fraction sur « / » : une formule sans fraction
	// « ; » sépare les morceaux (David, 2026-12-01) : `1,5` collé est un et demi,
	// refusé en le disant
	await retypeCard(page, 'g', 'x+1 pour x!=1,5 pour x=1');
	await page.keyboard.press('Enter');
	await expect.poll(async () => (await card(page, 'g')).message).toContain('« ; »');
	// Une autre carte : vider un champ refusé par Ctrl+A laisse un reste (vu, non étudié)
	await calc(page, 'h(x) = x');
	await retypeCard(page, 'h', 'x+1 pour x!=1;5 pour x=1');
	await page.keyboard.press('Enter');
	await expect.poll(async () => (await card(page, 'h')).message).toBeNull();
	expect((await calc(page, 'h(1)')).refused).toBe(false);
	await page.screenshot({ path: test.info().outputPath('carte-point.png'), fullPage: false });
});

/** Le Graphe de `definition` : le nombre de ronds pleins et vides. */
async function graphMarkers(
	page: import('@playwright/test').Page,
	definition: string,
	shot: string
): Promise<{ filled: number; open: number }> {
	expect((await calc(page, definition)).refused).toBe(false);
	await setConsole(page, false);
	await openView(page, 'Graphe');
	await expect
		.poll(() => page.locator('path.function-curve').first().getAttribute('d'))
		.not.toBe('');
	await page.screenshot({ path: test.info().outputPath(shot), fullPage: false });
	return {
		filled: await page.locator('circle.endpoint-closed').count(),
		open: await page.locator('circle.endpoint-open').count()
	};
}

test('Graphe : saut, un rond vide et un rond plein', async ({ page }) => {
	expect(
		await graphMarkers(page, 'f(x) = x pour x < 2, x^2 pour x ≥ 2', 'graphe-saut.png')
	).toEqual({ filled: 1, open: 1 });
});

test('Graphe : trou bouché ailleurs, rond vide et point isolé', async ({ page }) => {
	expect(
		await graphMarkers(page, 'g(x) = (x^2-1)/(x-1) pour x ≠ 1, 5 pour x = 1', 'graphe-point.png')
	).toEqual({ filled: 1, open: 1 });
});

test('Graphe : trou bouché au même endroit, un rond plein (Q5)', async ({ page }) => {
	expect(
		await graphMarkers(page, 'f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0', 'graphe-sinc.png')
	).toEqual({ filled: 1, open: 0 });
});
