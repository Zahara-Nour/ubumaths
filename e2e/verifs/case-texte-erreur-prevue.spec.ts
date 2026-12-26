import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Erreur prévue sur une case texte (outil 103, lot `case-texte`)
 * ==============================================================
 *
 * Un modèle brouillon « Nom du solide plein : [_] » (attendu « boule », erreur prévue
 * « sphère »), joué dans l'aperçu admin :
 * - l'élève tape « Sphere » → faux, avec le message de l'erreur prévue ;
 * - il tape « cube » → faux, sans ce message ;
 * - l'éditeur montre l'erreur prévue sous la case, sans « Jamais en QCM ».
 *
 * Captures à l'œil : `.captures/verifs/case-texte-erreur-prevue/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/case-texte-erreur-prevue';
const decor = brouillons('Verifs case texte erreur prevue', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

const CREUSE = 'Une sphère est creuse : le solide plein est une boule.';
const EXTRA = {
	blanks: [{ expectedAnswer: 'boule', expectedErrors: [{ answer: 'sphère', message: CREUSE }] }]
};
const STATEMENT = 'Nom du solide plein : [_]';

/** Tape la réponse dans la case texte de la carte jouée */
async function taper(page: Page, saisie: string): Promise<void> {
	const field = page.locator('#contenu-principal input[type="text"]:visible').first();
	await field.scrollIntoViewIfNeeded();
	await field.fill(saisie);
}

test('l’élève tape « Sphere » : le message de l’erreur prévue', async ({ page }) => {
	await openPreview(page, 'sphere', STATEMENT, EXTRA);
	await taper(page, 'Sphere');
	await validate(page);
	await expect.poll(() => previewText(page)).toContain(CREUSE);
	await shootThemes(page, page.locator('#contenu-principal'), 'sphere');
});

test('l’élève tape « cube » : pas ce message', async ({ page }) => {
	await openPreview(page, 'cube', STATEMENT, EXTRA);
	await taper(page, 'cube');
	await validate(page);
	await expect.poll(() => previewText(page)).toMatch(/boule/);
	expect(await previewText(page)).not.toContain(CREUSE);
});

test('l’éditeur montre l’erreur prévue, sans « Jamais en QCM »', async ({ page }) => {
	const id = await openPreview(page, 'editeur', STATEMENT, EXTRA);
	await page.goto(`/dashboard/admin/questions/${id}/edit`);
	await page.waitForLoadState('networkidle');
	const reponse = page.getByLabel("Si l'élève répond").first();
	await expect(reponse).toHaveValue('sphère');
	await expect(page.getByLabel('Jamais en QCM')).toHaveCount(0);
	await reponse.scrollIntoViewIfNeeded();
	await page.screenshot({ path: `${SHOTS}/editeur.png` });
});
