import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Les lois post-bac dans l'Atelier (chantier lois-post-bac, PR L1b)
 * ==================================================================
 *
 * `.poisson` dessine ses bâtons et son tableau, `.student` et `.khideux` leur
 * courbe ; χ²(1) coupée en haut, avec la mention ; une probabilité loin du
 * centre s'écrit « ≈ 6,2 × 10⁻¹⁶ », jamais « 0 ».
 */

test('.poisson, .student, .khideux : dessinées sous la ligne', async ({ page }, info) => {
	// Une fenêtre haute et une console sans plafond : chaque dessin se capture en entier
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const poisson = await calc(page, '.poisson X 3 P(X > 10)');
	expect(poisson.refused).toBe(false);
	await expect(poisson.line.locator('.reponse')).toContainText('X suit P(3)');
	const poissonFigure = poisson.line.locator('figure.stat-figure').first();
	await expect(poissonFigure.locator('table.stat-tableau').first()).toBeVisible();
	await expect(poissonFigure).toContainText('P(X > 10) ≈ 0,00029');
	await expect(poissonFigure).toContainText('valeurs suivantes non représentées');
	await poissonFigure.scrollIntoViewIfNeeded();
	await poissonFigure.screenshot({ path: info.outputPath('poisson.png') });

	const student = await calc(page, '.student T 10 P(T > 2)');
	expect(student.refused).toBe(false);
	const studentFigure = student.line.locator('figure.stat-figure').first();
	await expect(studentFigure).toContainText('V(T) = 5/4 = 1,25');
	await expect(studentFigure.locator('svg polyline').first()).toBeVisible();
	await studentFigure.scrollIntoViewIfNeeded();
	await studentFigure.screenshot({ path: info.outputPath('student.png') });

	const chi = await calc(page, '.khideux K 1 P(K ⩽ 3,841)');
	expect(chi.refused).toBe(false);
	const chiFigure = chi.line.locator('figure.stat-figure').first();
	await expect(chiFigure).toContainText('la courbe monte au-delà du cadre');
	await expect(chiFigure).toContainText('P(K ⩽ 3,841) ≈ 0,950');
	await chiFigure.scrollIntoViewIfNeeded();
	await chiFigure.screenshot({ path: info.outputPath('khideux.png') });

	await calc(page, '.normale Y 0 1');
	const far = await calc(page, 'P(Y > 8)');
	expect(far.text).toContain('P(Y > 8) ≈ 6,2 × 10⁻¹⁶');
	const near = await calc(page, 'P(Y ⩽ 8)');
	expect(near.text).toContain('≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)');
});

/**
 * Les quantiles (PR L1c) : `P(Y ⩽ ?) = 0,95` écrit avec la loi dessine l'aire
 * de 0,95 et la flèche vers a ; sur les bâtons, ceux de l'événement en couleur
 * et la flèche sur k ; tapé seul, la réponse sans dessin.
 */
test('quantiles : l’aire, la flèche vers a, les bâtons jusqu’à k', async ({ page }, info) => {
	await page.setViewportSize({ width: 1280, height: 2400 });
	await openAtelier(page);
	await page.addStyleTag({ content: '#atelier-console { --hauteur: 95% !important; }' });

	const normal = await calc(page, '.normale Y 0 1 P(Y ⩽ ?) = 0,95');
	expect(normal.refused).toBe(false);
	const normalFigure = normal.line.locator('figure.stat-figure').first();
	await expect(normalFigure).toContainText('P(Y ⩽ a) = 0,95 pour a ≈ 1,645');
	await expect(normalFigure.locator('.stat-quantile text')).toContainText(['a ≈ 1,645', '0,95']);
	await expect(normalFigure.locator('polygon.stat-aire')).toBeVisible();
	await normalFigure.scrollIntoViewIfNeeded();
	await normalFigure.screenshot({ path: info.outputPath('quantile-normale.png') });

	const student = await calc(page, '.student T 10 P(? ⩽ T ⩽ ?) = 0,95');
	const studentFigure = student.line.locator('figure.stat-figure').first();
	await expect(studentFigure.locator('.stat-quantile line')).toHaveCount(2);
	await studentFigure.scrollIntoViewIfNeeded();
	await studentFigure.screenshot({ path: info.outputPath('quantile-student.png') });

	const poisson = await calc(page, '.poisson X 4 P(X ⩽ ?) = 0,95');
	const poissonFigure = poisson.line.locator('figure.stat-figure').first();
	await expect(poissonFigure).toContainText('k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95');
	await expect(poissonFigure.locator('.stat-quantile text')).toHaveText('k = 8');
	await expect(poissonFigure.locator('rect.stat-rectangle-hors')).toHaveCount(4);
	await poissonFigure.scrollIntoViewIfNeeded();
	await poissonFigure.screenshot({ path: info.outputPath('quantile-poisson.png') });

	const alone = await calc(page, 'P(Y > ?) = 0,05');
	expect(alone.text).toContain('P(Y > a) = 0,05 pour a ≈ 1,645');
});
