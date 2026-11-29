import { expect, test, type Locator, type Page } from '@playwright/test';
import { figureACompleterEntry } from '../../src/lib/block-catalog/figure-a-completer';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons, isTouch, type Win } from './helpers/modele-brouillon';

/**
 * Triangle rectangle dont l'hypoténuse est donnée (outil n° 96, lot `triangle-losange`)
 * ==================================================================================
 *
 * L'exemple « Construire un triangle rectangle dont l'hypoténuse est donnée » de
 * `/aide-ecriture/blocs/figure-a-completer` (`triangle ABC : CAB = 90 ; BC = 5 cm`, A(3 ; 2),
 * B(7 ; 2)), joué dans l'aperçu admin :
 * - palette Segment · Équerre · Compas · Règle graduée ;
 * - équerre en A, règle posée en B, compas piqué en B ouvert sur 5 cm, [AC] et [BC] → juste ;
 * - compas ouvert sur 5 cm piqué en A → « pique-le en B » ;
 * - C pris sur la perpendiculaire sans compas → « construis-le avec ton compas ».
 *
 * Ce que ces tests ne voient pas : la sensation du vrai doigt. Captures :
 * `.captures/verifs/outil-hypotenuse/` (clair et sombre).
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());
test.beforeEach(() => test.setTimeout(120_000));

const SHOTS = '.captures/verifs/outil-hypotenuse';
const { openPreview, figureZone, fig, tapFigure, validate, shootThemes } = brouillons(
	'Verifs hypotenuse',
	SHOTS
);

type Pt = { x: number; y: number };

const TITRE = 'Construire un triangle rectangle dont l’hypoténuse est donnée (équerre et compas)';
const exemple = figureACompleterEntry.examples.find((e) => e.title === TITRE);
if (!exemple) throw new Error(`exemple introuvable dans le catalogue : ${TITRE}`);
const STATEMENT = `Construis le triangle ABC rectangle en A tel que BC = 5 cm.\n\n${exemple.source}`;
const WIN: Win = { xMin: 0, xMax: 12, yMin: 0, yMax: 8 };
const A = { x: 3, y: 2 };
const B = { x: 7, y: 2 };
const C = { x: 3, y: 5 };

async function press(locator: Locator): Promise<void> {
	await locator.scrollIntoViewIfNeeded();
	if (isTouch()) await locator.tap();
	else await locator.click();
}

async function outil(page: Page, id: string): Promise<void> {
	const button = fig(page).getByTestId(`outil-${id}`);
	await press(button);
	await expect(button).toHaveAttribute('aria-pressed', 'true');
}

/** Un toucher décalé de 0,05 (viser « à côté » du point, comme un doigt) */
async function toucheA(zone: Locator, p: Pt): Promise<void> {
	await tapFigure(zone, WIN, p.x + 0.05, p.y + 0.05);
}

async function equerreEnA(page: Page, zone: Locator): Promise<void> {
	await outil(page, 'equerre');
	await tapFigure(zone, WIN, A.x + (B.x - A.x) / 4, A.y);
	await expect(fig(page).getByTestId('droite-choisie')).toHaveCount(1);
	await toucheA(zone, A);
}

async function segment(page: Page, zone: Locator, p: Pt, q: Pt): Promise<void> {
	await outil(page, 'segment');
	await tapFigure(zone, WIN, p.x, p.y);
	await tapFigure(zone, WIN, q.x, q.y);
}

async function palette(page: Page): Promise<string[]> {
	return fig(page)
		.locator('[data-testid^="outil-"]')
		.evaluateAll((els) => els.map((el) => el.getAttribute('data-testid')?.replace('outil-', '')));
}

test('palette, puis équerre, compas ouvert sur 5 cm piqué en B : juste', async ({ page }) => {
	await openPreview(page, 'juste', STATEMENT);
	const zone = await figureZone(page);
	expect(await palette(page)).toEqual(['segment', 'equerre', 'compas', 'regle']);
	await equerreEnA(page, zone);
	// Règle posée le 0 en B, vers la gauche le long de [AB]
	await outil(page, 'regle');
	await toucheA(zone, B);
	await tapFigure(zone, WIN, 2, 2);
	await expect(fig(page).getByTestId('regle')).toHaveCount(1);
	// Compas piqué en B, ouvert un peu à côté de la graduation 5 cm
	await outil(page, 'compas');
	await toucheA(zone, B);
	await tapFigure(zone, WIN, 2, 1.88);
	await segment(page, zone, A, C);
	await segment(page, zone, B, C);
	await shootThemes(page, fig(page).first(), 'trace');
	await validate(page);
	await expect(fig(page).locator('p[role="status"]')).toContainText('réponse juste');
	await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'juste');
});

test('compas ouvert sur 5 cm mais piqué en A : « pique-le en B »', async ({ page }) => {
	await openPreview(page, 'compas-en-a', STATEMENT);
	const zone = await figureZone(page);
	await equerreEnA(page, zone);
	// Règle posée le 0 en A, vers le haut le long de la perpendiculaire
	await outil(page, 'regle');
	await toucheA(zone, A);
	await tapFigure(zone, WIN, 3, 7.5);
	await expect(fig(page).getByTestId('regle')).toHaveCount(1);
	// Compas piqué en A (le mauvais sommet), ouvert sur 5 cm : C tombe en (3 ; 7)
	await outil(page, 'compas');
	await toucheA(zone, A);
	await tapFigure(zone, WIN, 3.12, 7);
	const haut = { x: 3, y: 7 };
	await segment(page, zone, A, haut);
	await segment(page, zone, B, haut);
	await validate(page);
	await expect(page.locator('#contenu-principal')).toContainText(
		'Ton compas est piqué en A : c’est [BC] qui mesure 5 cm, pique-le en B.'
	);
	await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'compas-en-a');
});

test('C pris sur la perpendiculaire sans compas : « construis-le avec ton compas »', async ({
	page
}) => {
	await openPreview(page, 'sans-compas', STATEMENT);
	const zone = await figureZone(page);
	await equerreEnA(page, zone);
	await segment(page, zone, A, C);
	await segment(page, zone, B, C);
	await validate(page);
	await expect(page.locator('#contenu-principal')).toContainText(
		'Ton sommet C est placé à l’œil : construis-le avec ton compas.'
	);
	await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'sans-compas');
});
