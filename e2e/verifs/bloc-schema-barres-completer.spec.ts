import { expect, test, type Page } from '@playwright/test';
import { schemaBarresEntry } from '../../src/lib/block-catalog/schema-barres';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Bloc ```schema-barres à compléter : les nombres écrits dans le schéma (outil n° 32)
 * ==================================================================================
 *
 * Le bloc est l'exemple « L'élève place les nombres » de `/aide-ecriture/blocs/schema-barres`,
 * lu dans `src/lib/block-catalog/schema-barres.ts`, joué dans l'aperçu admin. Une case par
 * nombre caché, posée dans le dessin :
 * - 12 dans la part de Léa, 84 au total → juste ;
 * - 84 au total, 13 dans la part → faux, la copie corrigée montre 13 en rouge et le schéma juste.
 *
 * Ce que ces tests ne voient pas : le clavier virtuel du vrai iPhone.
 *
 * Captures à l'œil : `.captures/verifs/bloc-schema-barres-completer/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/bloc-schema-barres-completer';
const decor = brouillons('Verifs schema-barres', SHOTS);
const { openPreview, validate, shootThemes } = decor;

function exemple(title: string): string {
	const found = schemaBarresEntry.examples.find((example) => example.title === title);
	if (!found) throw new Error(`exemple introuvable dans le catalogue : ${title}`);
	return found.source;
}

const STATEMENT = `Léa et Tom ont 84 billes en tout ; Léa en a 12 de plus que Tom. Complète le schéma.\n\n${exemple('L’élève place les nombres')}`;

/** Le schéma joué : le premier visible (l'aperçu a des copies cachées) */
const schema = (page: Page) => page.locator('.schema-barres-cadre:visible').first();

/** Tape un nombre dans chaque case du schéma, dans l'ordre */
async function remplir(page: Page, valeurs: string[]): Promise<void> {
	const champs = schema(page).locator('.schema-barres-saisie math-field');
	await expect(champs).toHaveCount(valeurs.length);
	for (const [i, valeur] of valeurs.entries()) {
		const champ = champs.nth(i);
		await champ.scrollIntoViewIfNeeded();
		await champ.click();
		// MathLive prend le focus un peu après le clic : une frappe trop tôt partirait dans le
		// champ précédent
		await expect.poll(() => champ.evaluate((el) => el === document.activeElement)).toBe(true);
		await page.keyboard.type(valeur, { delay: 80 });
	}
}

test('les cases sont dans le dessin ; 12 et 84 : juste', async ({ page }) => {
	await openPreview(page, 'juste', STATEMENT);
	await schema(page).scrollIntoViewIfNeeded();
	await shootThemes(page, schema(page), 'vide');
	const cadre = await schema(page).boundingBox();
	const cases = schema(page).locator('.schema-barres-saisie');
	await expect(cases).toHaveCount(2);
	for (const box of [await cases.nth(0).boundingBox(), await cases.nth(1).boundingBox()]) {
		expect(box && cadre).toBeTruthy();
		if (!box || !cadre) continue;
		expect(box.x).toBeGreaterThanOrEqual(cadre.x - 1);
		expect(box.x + box.width).toBeLessThanOrEqual(cadre.x + cadre.width + 1);
	}
	await remplir(page, ['12', '84']);
	await shootThemes(page, schema(page), 'saisie');
	await validate(page);
	await expect(page.getByText('Le schéma juste :')).toHaveCount(0);
	await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'juste');
});

test('13 au lieu de 12 : faux, 13 en rouge et le schéma juste dessous', async ({ page }) => {
	await openPreview(page, 'faux', STATEMENT);
	await remplir(page, ['13', '84']);
	await validate(page);
	await expect(page.locator('text.schema-barres-faux:visible').first()).toHaveText('13');
	await expect(page.getByText('Le schéma juste :').first()).toBeVisible();
	await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'faux');
});
