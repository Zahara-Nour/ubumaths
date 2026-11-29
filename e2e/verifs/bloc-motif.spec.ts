import { expect, test, type Page } from '@playwright/test';
import { motifEntry } from '../../src/lib/block-catalog/motif';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Bloc ```motif : le motif à continuer joué dans l'aperçu admin (chantier `outil-motif-suivant`)
 * ===========================================================================================
 *
 * Les blocs de départ sont les exemples « Escalier de jetons », « Escalier de cubes » et « Rangée de carrés
 * d'allumettes » de `/aide-ecriture/blocs/motif`, lus dans `src/lib/block-catalog/motif.ts`.
 * L'élève touche des carreaux (jetons) ou des traits entre deux points (allumettes), valide :
 * - l'étape attendue, ailleurs dans la grille → juste ;
 * - un jeton de moins → faux, « Il manque 1 jeton. » et la correction dessinée ;
 * - l'escalier retourné → faux, « La bonne forme, mais tournée… » ;
 * - trois carrés d’allumettes → juste ;
 * - cubes : l’escalier écrit sur la vue de dessus → juste, un cube de moins → faux.
 *
 * Ce que ces tests ne voient pas : la taille du doigt sur un vrai téléphone.
 *
 * Captures à l'œil : `.captures/verifs/bloc-motif/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

const SHOTS = '.captures/verifs/bloc-motif';
const decor = brouillons('Verifs motif', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

function exemple(title: string): string {
	const found = motifEntry.examples.find((example) => example.title === title);
	if (!found) throw new Error(`exemple introuvable dans le catalogue : ${title}`);
	return found.source;
}

const ESCALIER = `Dessine l’étape 4.\n\n${exemple('Escalier de jetons')}`;
const ALLUMETTES = `Dessine l’étape 3.\n\n${exemple('Rangée de carrés d’allumettes')}`;

/** Le premier motif visible de l'aperçu (il en a des cachés) */
const motif = (page: Page) => page.locator('[data-motif]:visible').first();

/**
 * Touche les places de la grille, en grille fine (rangée, colonne) : jetons, un carreau ;
 * allumettes, une allumette (rangée et colonne de parités différentes)
 */
async function toucher(page: Page, places: [number, number][]): Promise<void> {
	const grille = motif(page).locator('.motif-grille');
	await grille.scrollIntoViewIfNeeded();
	for (const [y, x] of places) {
		await grille.locator(`[data-motif-place="${y},${x}"]`).click();
	}
}

/** Escalier de 4 dans la grille 6 × 6, décalé d'un carreau vers la droite */
const ESCALIER_4: [number, number][] = [
	[1, 2],
	[2, 2],
	[2, 3],
	[3, 2],
	[3, 3],
	[3, 4],
	[4, 2],
	[4, 3],
	[4, 4],
	[4, 5]
];

test('l’escalier, ailleurs dans la grille, est juste', async ({ page }) => {
	await openPreview(page, 'juste', ESCALIER);
	await toucher(page, ESCALIER_4);
	await shootThemes(page, motif(page), 'saisie');
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'juste');
	await shootThemes(page, motif(page), 'juste');
});

test('un jeton de moins : faux, message et correction', async ({ page }) => {
	await openPreview(page, 'manque', ESCALIER);
	await toucher(page, ESCALIER_4.slice(0, -1));
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain('Il manque 1 jeton.');
	await expect(motif(page).locator('.motif-correction')).toBeVisible();
	await shootThemes(page, motif(page), 'faux');
});

test('l’escalier retourné : faux, « tournée »', async ({ page }) => {
	await openPreview(page, 'tournee', ESCALIER);
	// Le miroir : la marche haute à droite
	await toucher(
		page,
		ESCALIER_4.map(([y, x]) => [y, 7 - x])
	);
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain('La bonne forme, mais tournée');
});

test('allumettes : trois carrés posés entre les points, juste', async ({ page }) => {
	await openPreview(page, 'allumettes', ALLUMETTES);
	// Grille de 4 × 6 points (7 × 11 en grille fine) ; trois carrés à partir du point (1, 1)
	const places: [number, number][] = [
		[2, 3],
		[2, 5],
		[2, 7],
		[3, 2],
		[3, 4],
		[3, 6],
		[3, 8],
		[4, 3],
		[4, 5],
		[4, 7]
	];
	await toucher(page, places);
	await shootThemes(page, motif(page), 'allumettes-saisie');
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'juste');
});

const CUBES = `Construis l’étape 3.\n\n${exemple('Escalier de cubes')}`;

/** Écrit les hauteurs sur la vue de dessus (rangée, colonne, hauteur) */
async function ecrire(page: Page, piles: [number, number, number][]): Promise<void> {
	for (const [r, c, h] of piles) {
		const pile = motif(page).locator(`input.motif-pile[data-motif-place="${r},${c}"]`);
		await pile.scrollIntoViewIfNeeded();
		await pile.fill(String(h));
	}
}

test('cubes : l’escalier écrit sur la vue de dessus, son empilement dessiné, juste', async ({
	page
}) => {
	await openPreview(page, 'cubes', CUBES);
	// Vue de dessus de 3 × 5 ; l'escalier sur la rangée du fond, décalé d'une pile
	await ecrire(page, [
		[0, 2, 1],
		[0, 3, 2],
		[0, 4, 3]
	]);
	await expect(motif(page).locator('[data-motif-empilement] svg')).toBeVisible();
	await shootThemes(page, motif(page), 'cubes-saisie');
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'juste');
});

test('cubes : un cube de moins, faux, « Il manque 1 cube. » et la correction', async ({ page }) => {
	await openPreview(page, 'cubes-manque', CUBES);
	await ecrire(page, [
		[1, 1, 1],
		[1, 2, 2],
		[1, 3, 2]
	]);
	await validate(page);
	await expect(motif(page)).toHaveAttribute('data-etat', 'faux');
	expect(await previewText(page)).toContain('Il manque 1 cube.');
	await expect(motif(page).locator('[data-motif-correction] svg')).toBeVisible();
	await shootThemes(page, motif(page), 'cubes-faux');
});
