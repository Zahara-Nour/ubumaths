import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Type d'erreur deviné sur une expression : familles 6 et 7 (chantier `erreurs-expressions`, #3983)
 * ================================================================================================
 *
 * Un modèle brouillon sans erreur prévue, joué dans l'aperçu admin :
 * - attendu −4x⁵, l'élève tape −4x⁶ → « Un exposant n'est pas le bon. Vérifie ton calcul. » ;
 * - attendu x/(x+1), l'élève tape (x+1)/x → « Un quotient est à l'envers. Vérifie ton calcul. ».
 *
 * Captures à l'œil : `.captures/verifs/erreurs-expressions/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/erreurs-expressions';
const decor = brouillons('Verifs erreurs expressions', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

const EXPOSANT = "Un exposant n'est pas le bon. Vérifie ton calcul.";
const QUOTIENT = "Un quotient est à l'envers. Vérifie ton calcul.";

/** Tape la réponse dans la case de la carte jouée */
async function taper(page: Page, saisie: string): Promise<void> {
	const field = page.locator('math-field:visible').first();
	await field.scrollIntoViewIfNeeded();
	const box = await field.boundingBox();
	if (!box) throw new Error('case de réponse introuvable');
	await field.click({ position: { x: Math.max(5, box.width - 15), y: box.height / 2 } });
	await page.waitForTimeout(500);
	await page.keyboard.type(saisie, { delay: 80 });
}

test('#3983 un exposant différent : la phrase sous la case', async ({ page }) => {
	await openPreview(page, 'exposant', 'Écris la dérivée de $-\\frac{2}{3}x^6$ : $?$', {
		blanks: [{ expectedAnswer: '-4x^5' }]
	});
	await taper(page, '-4x^6');
	await validate(page);
	await expect.poll(() => previewText(page)).toContain(EXPOSANT);
	expect(await previewText(page)).not.toContain(QUOTIENT);
	await shootThemes(page, page.locator('#contenu-principal'), 'exposant');
});

test('#3983 un quotient renversé : la phrase sous la case', async ({ page }) => {
	await openPreview(page, 'quotient', 'Écris le quotient de $x$ par $x+1$ : $?$', {
		blanks: [{ expectedAnswer: '\\frac{x}{x+1}' }]
	});
	await taper(page, '(x+1)/x');
	await validate(page);
	await expect.poll(() => previewText(page)).toContain(QUOTIENT);
	expect(await previewText(page)).not.toContain(EXPOSANT);
	await shootThemes(page, page.locator('#contenu-principal'), 'quotient');
});
