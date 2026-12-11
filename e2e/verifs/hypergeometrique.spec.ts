import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * La loi hypergéométrique dans l'Atelier (chantier lois-post-bac, PR L4b-H)
 * ========================================================================
 *
 * `.hypergéométrique X 32 4 5` et `X ~ H(32 ; 4 ; 5)` : la phrase, le tableau
 * et les bâtons sous la ligne ; `.approcher X par B` superpose les bâtons
 * hachurés de B(5 ; 0,125) ; ce qu'une loi à bâtons reçoit d'office (quantile,
 * bouton Répartition, curseur d'un paramètre) marche pour elle aussi.
 */

test('.hypergéométrique : tableau et bâtons, approximation par B', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const law = await calc(page, '.hypergéométrique X 32 4 5 P(X ⩾ 1)');
	expect(law.refused).toBe(false);
	await expect(law.line.locator('.reponse')).toContainText(
		'X suit H(32 ; 4 ; 5) : 5 tirages sans remise parmi 32 individus dont 4 succès'
	);
	const figure = law.line.locator('figure.stat-figure').first();
	await expect(figure).toContainText('E(X) = 5/8 ≈ 0,63');
	await expect(figure).toContainText('P(X ⩾ 1) ≈ 0,512');
	await expect(figure).toContainText('0,407');
	await figure.scrollIntoViewIfNeeded();
	await figure.screenshot({ path: info.outputPath('h-32-4-5.png') });

	const certain = await calc(page, 'Y ~ H(10 ; 10 ; 5)');
	await expect(certain.line.locator('.reponse')).toContainText('(Y = 5 à coup sûr)');

	const approached = await calc(page, '.approcher X par B');
	expect(approached.refused).toBe(false);
	await expect(approached.line.locator('.reponse')).toContainText(
		'X suit H(32 ; 4 ; 5), approchée par B(5 ; 0,125)'
	);
	const overlay = approached.line.locator('figure.stat-figure').first();
	await expect(overlay).toContainText('condition usuelle n ⩽ N/10 non remplie (5 > 3,2)');
	await overlay.scrollIntoViewIfNeeded();
	await overlay.screenshot({ path: info.outputPath('h-approchee-par-b.png') });

	// H(10 ; 8 ; 5) commence à 3, B(5 ; 0,8) à 0 : les bâtons de 0 à 5
	await calc(page, '.hypergéométrique Z 10 8 5');
	const shifted = await calc(page, '.approcher Z par B');
	const shiftedFigure = shifted.line.locator('figure.stat-figure').first();
	// Impossible sous H, pas sous B : la valeur sous B reste dite (L4b-H-bis)
	const impossible = await calc(page, 'P(Z ⩽ 2)');
	expect(impossible.text).toContain('avec B(5 ; 0,8) : ≈ 0,058, écart ≈ 0,058');
	await impossible.line.screenshot({ path: info.outputPath('h-impossible-sous-b.png') });
	await shiftedFigure.scrollIntoViewIfNeeded();
	await shiftedFigure.screenshot({ path: info.outputPath('h-10-8-5-par-b.png') });
});

test('.hypergéométrique : quantile, Répartition, curseur d’un paramètre', async ({
	page
}, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	await calc(page, 'X ~ H(32 ; 4 ; 5)');
	const quantile = await calc(page, 'P(X ⩽ ?) = 0,95');
	expect(quantile.text).toContain('k = 2');
	await quantile.line.screenshot({ path: info.outputPath('h-quantile.png') });

	const law = await calc(page, '.hypergéométrique W 50 20 10');
	await law.line.getByRole('button', { name: 'Répartition' }).click();
	await expect(law.line.locator('.stat-cote-a-cote svg.stat-svg')).toHaveCount(2);
	await law.line.screenshot({ path: info.outputPath('h-repartition.png') });

	await calc(page, 't = 5');
	const moved = await calc(page, '.hypergéométrique V 32 4 t');
	await expect(moved.line.locator('.reponse')).toContainText('V suit H(32 ; 4 ; 5)');
	const slider = page.getByRole('slider', { name: 'Curseur de t' });
	await slider.focus();
	// Pas de 0,1 : t = 5,3 n'est pas un nombre de tirages, le refus de la ligne tapée (L1h, § 6h)
	for (let press = 0; press < 3; press++) await slider.press('ArrowRight');
	await expect(moved.line).toContainText('H(N ; K ; n) : N, K, n entiers, K ⩽ N et n ⩽ N');
	await moved.line.screenshot({ path: info.outputPath('h-curseur-refus.png') });
	// t = 6 : le dessin revient
	for (let press = 0; press < 7; press++) await slider.press('ArrowRight');
	await expect(moved.line.locator('.suivi')).toContainText('V suit H(32 ; 4 ; 6)');
	await moved.line.screenshot({ path: info.outputPath('h-curseur.png') });
});
