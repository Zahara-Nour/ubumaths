import { expect, test, type Locator, type Page } from '@playwright/test';
import { calc, openAtelier } from './helpers/atelier';

/**
 * Frontière de la virgule dans l'Atelier (chantier `registre-reference`, #3360)
 * ============================================================================
 *
 * Le registre parle la langue interne (point décimal) ; l'élève tape et lit la
 * virgule (ADR 0046). À l'écran : une ligne tapée à la virgule reçoit une
 * réponse, et AUCUN point décimal n'y paraît — ni dans la formule, ni dans le
 * texte. Les lignes ambiguës (`max(1,5)`, `dans [-3,3]`) sont refusées.
 */

/** Un point décimal (`0.5`) : jamais à l'écran */
const DECIMAL_POINT = /\d\.\d/;

/** Lignes tapées à la virgule, qui doivent répondre */
const ANSWERED: readonly (readonly [line: string, shown: string | null])[] = [
	['0,5 + 0,25', '0{,}75'],
	['.résoudre 2x = 0,6', '0{,}3'],
	['.résoudre x^2=0,25 dans [0;1]', '0{,}5'],
	['.résoudre x^2=0,04 dans [0,1;1]', '0{,}2'],
	['.résoudre sin(x)=0 dans [0, 2π]', '2 \\pi'],
	['.résoudre x^2=2 dans [0 , 1,5]', '\\sqrt{2}'],
	['max(1,5 ; 2)', '2'],
	['.variations x^2 dans [0,5 ; 3]', null],
	['.taylor e^x ordre 2 en 0,5', null],
	['.intégrer x de 0,5 à 1', null],
	['.stats 12,5 ; 3 ; 4', null],
	['.ajustement 1 ; 2 ; 3 : 1,5 ; 2,5 ; 4', null]
];

/** Lignes ambiguës : refusées, avec la forme à écrire */
const REFUSED: readonly (readonly [line: string, said: string])[] = [
	['max(1,5)', 'max(1 ; 5)'],
	['.stats 1,2,3', '1 ; 2 ; 3'],
	['.résoudre x^2=4 dans [-3,3]', '[-3,3]']
];

test.beforeEach(async ({ page }) => {
	await openAtelier(page);
});

test('#3360 — une ligne à la virgule répond, sans point décimal à l’écran', async ({ page }) => {
	for (const [line, shown] of ANSWERED) {
		const answer = await calc(page, line);
		expect(answer.refused, `${line} → « ${answer.text} »`).toBe(false);
		expect(answer.text, line).not.toMatch(DECIMAL_POINT);
		expect(answer.latex ?? '', line).not.toMatch(DECIMAL_POINT);
		if (shown !== null) expect(answer.latex ?? '', line).toContain(shown);
	}
	await page.screenshot({ path: test.info().outputPath('virgule.png'), fullPage: false });
});

test('#3360 — une virgule ambiguë est refusée, avec la forme à écrire', async ({ page }) => {
	for (const [line, said] of REFUSED) {
		const answer = await calc(page, line);
		expect(answer.refused, `${line} → « ${answer.text} »`).toBe(true);
		expect(answer.text, line).toContain(said);
		// Un message est du texte : jamais de commande LaTeX à lire (`2\\pi`)
		expect(answer.text, line).not.toContain('\\');
	}
	await page.screenshot({ path: test.info().outputPath('refus.png'), fullPage: false });
});

/** Dans une carte (V360) : le nom, ce qu'on y tape, ce que le champ montre ou dit */
const CARDS: readonly (readonly [create: string, name: string, keys: string, shown: string])[] = [
	['a = 1', 'a', '0,5+1', '0{,}5+1'],
	['b = 1', 'b', '1,5/2', '\\frac{1{,}5}{2}'],
	['c : y = x', 'c', 'y=0,5x+1', 'y=0{,}5x+1']
];

/**
 * Remplacer ce que contient le champ d'une carte. ⚠️ Mesuré : le focus arrive
 * après le clic, et Cmd+A ne sélectionne rien dans MathLive piloté.
 */
async function typeInCard(page: Page, name: string, keys: string): Promise<Locator> {
	const field = page.locator(`math-field[aria-label="Définition de ${name}"]`);
	await field.click();
	await expect(field).toBeFocused();
	await field.evaluate((el) =>
		(el as unknown as { executeCommand: (c: string) => void }).executeCommand('selectAll')
	);
	await page.keyboard.type(keys, { delay: 30 });
	await page.keyboard.press('Enter');
	return page.locator('article.objet').filter({ has: field });
}

test('V360 — un décimal se tape dans la carte d’une valeur et d’une courbe', async ({ page }) => {
	for (const [create, name, keys, shown] of CARDS) {
		await calc(page, create);
		const card = await typeInCard(page, name, keys);
		await expect
			.poll(() =>
				card.locator('math-field').evaluate((el) => (el as unknown as { value: string }).value)
			)
			.toBe(shown);
		await expect(card).toHaveAttribute('data-status', 'ok');
		await expect(card.locator('.refus')).toHaveCount(0);
	}

	const card = await typeInCard(page, 'a', 'max(1,2)');
	await expect(card.locator('.refus')).toHaveText('Sépare les valeurs avec « ; » : max(1 ; 2)');
	await page.screenshot({ path: test.info().outputPath('cartes.png'), fullPage: false });
});
