import { expect, test, type Page } from '@playwright/test';
import { echiquierEntry } from '../../src/lib/block-catalog/echiquier';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Bloc ```echiquier : l'échiquier à construire joué dans l'aperçu admin (chantier `outil-echiquier`)
 * =================================================================================================
 *
 * Le bloc de départ est l'exemple « Un tableau à construire » de `/aide-ecriture/blocs/echiquier`,
 * lu dans `src/lib/block-catalog/echiquier.ts`. L'élève choisit les en-têtes et les données dans
 * les listes, ajoute des lignes, valide :
 * - le tableau de l'auteur, lignes dans un autre ordre → juste ;
 * - une ligne en trop (« durée ») → faux, message, la ligne barrée en rouge ;
 * - griser (exemple « Griser ce qui ne sert pas », PR 2) : tableau juste, colonne « poires » grisée
 *   → juste ; rien de grisé → faux, « … ne sert pas : grise-la. ».
 *
 * Ce que ces tests ne voient pas : la liste native d'iOS (bits-ui dessine sa propre liste).
 *
 * Captures à l'œil : `.captures/verifs/bloc-echiquier/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/bloc-echiquier';
const decor = brouillons('Verifs echiquier', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

function exemple(title: string): string {
	const found = echiquierEntry.examples.find((example) => example.title === title);
	if (!found) throw new Error(`exemple introuvable dans le catalogue : ${title}`);
	return found.source;
}

const STATEMENT = `Au marché, Léa achète 5 kg de pommes à 3 € le kg. Quel est le prix des pommes ? Construis l'échiquier du problème.\n\n${exemple('Un tableau à construire')}`;

/** Le tableau visible de la carte jouée (l'aperçu en rend d'autres, cachés) */
const tableau = (page: Page) => page.locator('[data-echiquier]:visible').first();

/** Choisit `valeur` dans la liste nommée `nom` */
async function choisir(page: Page, nom: string, valeur: string): Promise<void> {
	await tableau(page).getByRole('combobox', { name: nom }).click();
	await page.getByRole('option', { name: valeur, exact: true }).click();
}

/** Construit le tableau : `lignes` (en-tête et donnée), une colonne `pommes` */
async function construire(page: Page, lignes: [string, string][]): Promise<void> {
	await choisir(page, 'Colonne 1 : à choisir', 'pommes');
	for (const [l, [entete, donnee]] of lignes.entries()) {
		if (l > 0) await tableau(page).getByRole('button', { name: '+ Ligne' }).click();
		await choisir(page, `Ligne ${l + 1} : à choisir`, entete);
		if (donnee !== '') await choisir(page, `Case ${entete}, pommes : vide`, donnee);
	}
}

test('le tableau de l’auteur, lignes dans un autre ordre, est juste', async ({ page }) => {
	await openPreview(page, 'juste', STATEMENT);
	await construire(page, [
		['prix total', '?'],
		['prix unitaire', '3 €/kg'],
		['masse totale', '5 kg']
	]);
	// Les boutons d'ajout tiennent entiers dans la largeur de la carte, même sur téléphone
	const bloc = await tableau(page).boundingBox();
	for (const nom of ['+ Ligne', '+ Colonne']) {
		const bouton = await tableau(page).getByRole('button', { name: nom }).boundingBox();
		expect(bloc && bouton && bouton.x + bouton.width <= bloc.x + bloc.width, nom).toBe(true);
	}
	await shootThemes(page, tableau(page), 'saisie');
	await validate(page);
	await expect(tableau(page)).toHaveAttribute('data-etat', 'juste');
	await shootThemes(page, tableau(page), 'juste');
});

test('une ligne en trop : faux, message, la ligne barrée en rouge', async ({ page }) => {
	await openPreview(page, 'faux', STATEMENT);
	await construire(page, [
		['prix unitaire', '3 €/kg'],
		['masse totale', '5 kg'],
		['prix total', '?'],
		['durée', '']
	]);
	await validate(page);
	await expect(tableau(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain('La ligne « durée » ne sert pas.');
	await expect(tableau(page).locator('[data-echiquier-ligne="3"]')).toHaveClass(/echiquier-faux/);
	await shootThemes(page, tableau(page), 'faux');
});

const STATEMENT_GRISER = `Léa achète 5 kg de pommes à 3 € le kg et 2 kg de poires à 4 € le kg. Quel est le prix des pommes ? Construis l'échiquier, puis grise ce qui ne sert pas.\n\n${exemple('Griser ce qui ne sert pas')}`;

/** Le tableau complet de l'exemple « Griser » : deux colonnes, trois lignes */
async function construireComplet(page: Page): Promise<void> {
	await choisir(page, 'Colonne 1 : à choisir', 'pommes');
	await tableau(page).getByRole('button', { name: '+ Colonne' }).click();
	await choisir(page, 'Colonne 2 : à choisir', 'poires');
	const lignes: [string, string, string][] = [
		['prix unitaire', '3 €/kg', '4 €/kg'],
		['masse', '5 kg', '2 kg'],
		['prix total', '?', '']
	];
	for (const [l, [entete, pommes, poires]] of lignes.entries()) {
		if (l > 0) await tableau(page).getByRole('button', { name: '+ Ligne' }).click();
		await choisir(page, `Ligne ${l + 1} : à choisir`, entete);
		await choisir(page, `Case ${entete}, pommes : vide`, pommes);
		if (poires !== '') await choisir(page, `Case ${entete}, poires : vide`, poires);
	}
}

test('griser : la colonne des poires grisée, juste', async ({ page }) => {
	await openPreview(page, 'griser-juste', STATEMENT_GRISER);
	await construireComplet(page);
	await tableau(page).getByRole('button', { name: 'Griser la colonne poires' }).click();
	await expect(tableau(page).locator('[data-echiquier-colonne="1"]')).toHaveAttribute(
		'data-grise',
		''
	);
	await shootThemes(page, tableau(page), 'griser-saisie');
	await validate(page);
	await expect(tableau(page)).toHaveAttribute('data-etat', 'juste');
	await shootThemes(page, tableau(page), 'griser-juste');
});

test('griser : rien de grisé, faux, la colonne nommée', async ({ page }) => {
	await openPreview(page, 'griser-faux', STATEMENT_GRISER);
	await construireComplet(page);
	await validate(page);
	await expect(tableau(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain(
		'Ton tableau est juste, mais la colonne « poires » ne sert pas : grise-la.'
	);
	await expect(tableau(page).locator('[data-echiquier-colonne="1"]')).toHaveClass(
		/echiquier-gris-faux/
	);
	await shootThemes(page, tableau(page), 'griser-faux');
});
