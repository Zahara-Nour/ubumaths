import { expect, test, type Page } from '@playwright/test';
import { tableurEntry } from '../../src/lib/block-catalog/tableur';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Bloc ```tableur : la formule de tableur jouée dans l'aperçu admin (chantier
 * `outil-formule-tableur`)
 * ===========================================================================
 *
 * Le bloc de départ est l'exemple « Le double d'un nombre » de `/aide-ecriture/blocs/tableur`,
 * lu dans `src/lib/block-catalog/tableur.ts`. L'élève tape dans le champ de la cellule B2
 * (avec la touche « = » de la rangée), valide :
 * - =A2+A2 → juste (une autre formule que celle de l'auteur) ;
 * - =14 → faux, « Une formule doit utiliser les cellules. ».
 *
 * Ce que ces tests ne voient pas : le clavier du vrai iPhone.
 *
 * Captures à l'œil : `.captures/verifs/bloc-tableur/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/bloc-tableur';
const decor = brouillons('Verifs tableur', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

function exemple(title: string): string {
	const found = tableurEntry.examples.find((example) => example.title === title);
	if (!found) throw new Error(`exemple introuvable dans le catalogue : ${title}`);
	return found.source;
}

const STATEMENT = `Quelle formule taper en B2 ?\n\n${exemple('Le double d’un nombre')}`;

const feuille = (page: Page) => page.locator('[data-tableur]:visible').first();

/** La touche « = », puis la suite tapée au clavier dans le champ de B2 */
async function taper(page: Page, suite: string): Promise<void> {
	const champ = feuille(page).getByLabel('Formule de la cellule B2');
	await champ.click();
	await feuille(page).getByRole('button', { name: 'Écrire =' }).click();
	await page.keyboard.type(suite, { delay: 60 });
	await expect(champ).toHaveValue(`=${suite}`);
}

test('une autre formule juste (=A2+A2) est juste', async ({ page }) => {
	await openPreview(page, 'juste', STATEMENT);
	await taper(page, 'A2+A2');
	await shootThemes(page, feuille(page), 'saisie');
	await validate(page);
	await expect(feuille(page)).toHaveAttribute('data-etat', 'juste');
	await shootThemes(page, feuille(page), 'juste');
});

test('=14 : faux, la formule doit utiliser les cellules', async ({ page }) => {
	await openPreview(page, 'constante', STATEMENT);
	await taper(page, '14');
	await validate(page);
	await expect(feuille(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain('Une formule doit utiliser les cellules.');
	await shootThemes(page, feuille(page), 'faux');
});
