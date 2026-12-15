import { expect, test } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * `.intégrer`, `.dériver`, `.taylor` dans l'Atelier : la réponse AFFICHÉE est
 * celle du registre (chantier `registre-reference`, PR `.intégrer`).
 *
 * Une ligne par comportement validé par David le 2026-11-29 : décimal gardé,
 * condition du paramètre, refus de paramètre, angle remarquable calculé, angle
 * quelconque gardé en degrés (étapes comprises), borne en degrés.
 */

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('.intégrer : décimal, paramètre, refus, degrés', async ({ page }) => {
	expect((await calc(page, '.intégrer 0,5x de 0 à 1')).latex).toBe('0{,}25');

	const conditioned = await calc(page, '.intégrer e^(a x) de 0 à 1');
	expect(conditioned.latex).toContain('(a \\neq 0)');

	const refused = await calc(page, '.intégrer 1/x de 1 à a');
	expect(refused.refused).toBe(true);
	expect(refused.text).toContain('Le résultat dépend de a');

	expect((await calc(page, '.intégrer cos(60°)*x')).latex).toBe('\\dfrac{1}{4} x^2 + C');
	expect((await calc(page, '.intégrer cos(x) de 0 à 90°')).latex).toBe('1');
	expect((await calc(page, '.taylor cos(60°)*x 2')).latex).toBe('\\dfrac{1}{2} x');
	await page.screenshot({ path: test.info().outputPath('integrer.png'), fullPage: false });
});

test('angle quelconque : réponse ET étapes en degrés', async ({ page }) => {
	const answer = await calc(page, '.intégrer cos(20°)*x');
	expect(answer.latex).toContain('20{}^{\\circ}');
	expect(answer.latex).not.toContain('\\pi');
	await answer.line.getByRole('button', { name: /Comment/ }).click();
	const steps = answer.line.locator('.etapes');
	await expect(steps).toContainText('Étape 1');
	// Ni le signe ni son LaTeX : l'angle reste celui que l'élève a tapé
	const written = await steps.evaluate((box) => `${box.textContent ?? ''} ${box.innerHTML}`);
	expect(written).not.toMatch(/π|\\pi/);
	expect(written).toContain('20');

	const derived = await calc(page, '.dériver cos(20°)*x');
	expect(derived.latex).toContain('20{}^{\\circ}');
	await page.screenshot({ path: test.info().outputPath('degres.png'), fullPage: false });
});

// V222 (décision de David du 2026-12-06) : la parité est montrée avant l'IPP
// cyclique, et « On sort le signe − » ne vient qu'après, le moins écrit
test('IPP cyclique : la parité du sinus est une étape', async ({ page }) => {
	const answer = await calc(page, '.intégrer e^x sin(-2x)');
	await answer.line.getByRole('button', { name: /Comment/ }).click();
	const steps = answer.line.locator('.etapes');
	await expect(steps).toContainText('La fonction sinus est impaire');
	const text = (await steps.textContent()) ?? '';
	expect(text.indexOf('impaire')).toBeLessThan(text.indexOf('On sort le signe'));
	// La console est basse : on amène l'étape de parité sous les yeux
	const title = steps.getByText('La fonction sinus est impaire').first().locator('..');
	await expect(title.locator('math-span')).toHaveText(
		'\\sin\\left( -2 x \\right) = -\\sin\\left( 2 x \\right)'
	);
	await title.scrollIntoViewIfNeeded();
	// Laisser MathLive dessiner la formule avant la capture
	await page.waitForTimeout(500);
	await page.screenshot({ path: test.info().outputPath('parite.png'), fullPage: false });
});
