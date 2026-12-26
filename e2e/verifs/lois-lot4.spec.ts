import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Les lois à densité du lot 4 dans l'Atelier (chantier lois-post-bac, PR L4b)
 * ===========================================================================
 *
 * `.fisher`, `.gamma`, `.bêta` dessinent leur courbe sous la ligne ; une courbe
 * qui part de l'infini (Fisher d₁ < 2, gamma k < 1, bêta a ou b < 1) s'arrête
 * au haut du cadre, avec la mention ; ce qu'une loi à densité reçoit d'office
 * (quantile, poignées de l'aire, bouton Répartition, curseur d'un paramètre)
 * marche pour elles aussi.
 */

test('.fisher, .gamma, .bêta : dessinées sous la ligne', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const fisher = await calc(page, '.fisher F 3 20 P(F > 3,1)');
	expect(fisher.refused).toBe(false);
	await expect(fisher.line.locator('.reponse')).toContainText('F suit F(3 ; 20)');
	const fisherFigure = fisher.line.locator('figure.stat-figure').first();
	await expect(fisherFigure).toContainText('E(F) = 10/9 ≈ 1,11');
	await expect(fisherFigure).toContainText('P(F > 3,1) ≈ 0,050');
	await expect(fisherFigure.locator('svg polyline').first()).toBeVisible();
	await fisherFigure.scrollIntoViewIfNeeded();
	await fisherFigure.screenshot({ path: info.outputPath('fisher.png') });

	const gamma = await calc(page, '.gamma G 0,5 1 P(G ⩽ 0,5)');
	expect(gamma.refused).toBe(false);
	const gammaFigure = gamma.line.locator('figure.stat-figure').first();
	await expect(gammaFigure).toContainText('la courbe monte au-delà du cadre');
	await gammaFigure.scrollIntoViewIfNeeded();
	await gammaFigure.screenshot({ path: info.outputPath('gamma-k-petit.png') });

	const exponential = await calc(page, '.gamma G 1 3');
	await expect(exponential.line.locator('.reponse')).toContainText(
		'G suit Γ(1 ; 3), c’est-à-dire E(3)'
	);

	const beta = await calc(page, '.bêta Y 0,5 0,5 P(Y ⩽ 0,1)');
	expect(beta.refused).toBe(false);
	const betaFigure = beta.line.locator('figure.stat-figure').first();
	await expect(betaFigure).toContainText('la courbe monte au-delà du cadre');
	await expect(betaFigure).toContainText('P(Y ⩽ 0,1) ≈ 0,205');
	await betaFigure.scrollIntoViewIfNeeded();
	await betaFigure.screenshot({ path: info.outputPath('beta-en-u.png') });

	const betaUsual = await calc(page, 'Y ~ Bêta(2 ; 5)');
	expect(betaUsual.refused).toBe(false);
	await betaUsual.line
		.locator('figure.stat-figure')
		.first()
		.screenshot({
			path: info.outputPath('beta-2-5.png')
		});
});

test('lot 4 : quantile, poignées, Répartition, curseur d’un paramètre', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	// Le quantile tapé seul relit la loi retenue, et se dessine
	await calc(page, '.fisher F 3 20');
	const quantile = await calc(page, 'P(F ⩽ ?) = 0,95');
	expect(quantile.text).toContain('P(F ⩽ a) = 0,95 pour a ≈ 3,098');

	// Les poignées de l'aire
	const gamma = await calc(page, '.gamma G 2 3 P(0,5 ⩽ G ⩽ 1)');
	await expect(gamma.line.locator('.stat-poignee')).toHaveCount(2);
	await gamma.line.getByRole('slider', { name: 'Poignée de l’aire : borne droite' }).focus();
	await page.keyboard.press('ArrowRight');
	await expect(gamma.line.locator('.stat-poignees-texte')).toHaveText(/^P\(0,5 ⩽ G ⩽ 1,\d+\) ≈ 0,/);
	await gamma.line.screenshot({ path: info.outputPath('gamma-poignees.png') });

	// Le bouton Répartition : F à côté de la densité
	const beta = await calc(page, '.bêta Y 2 5');
	await beta.line.getByRole('button', { name: 'Répartition' }).click();
	await expect(beta.line.locator('.stat-cote-a-cote svg.stat-svg')).toHaveCount(2);
	await expect(beta.line.locator('.stat-curseur-texte')).toHaveText(/^F\(.*\) = P\(Y ⩽ .*\) ≈ 0,/);
	await beta.line.screenshot({ path: info.outputPath('beta-repartition.png') });

	// Un paramètre au curseur : le dessin suit
	await calc(page, 'k = 2');
	const law = await calc(page, '.gamma H k 3');
	await expect(law.line.locator('.reponse')).toContainText('H suit Γ(2 ; 3)');
	const slider = page.getByRole('slider', { name: 'Curseur de k' });
	await slider.focus();
	for (let press = 0; press < 5; press++) await slider.press('ArrowRight');
	await expect(law.line.locator('.suivi')).toContainText('H suit Γ(');
	await law.line.screenshot({ path: info.outputPath('gamma-curseur.png') });
});
