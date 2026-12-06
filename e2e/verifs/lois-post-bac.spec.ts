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
