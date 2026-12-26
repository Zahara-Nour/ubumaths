import { expect, test, type Locator, type Page } from '@playwright/test';
import { figureACompleterEntry } from '../../src/lib/block-catalog/figure-a-completer';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons, isTouch, type Win } from './helpers/modele-brouillon';

/**
 * Losange à construire (outil n° 106, lot `triangle-losange`)
 * ==========================================================
 *
 * Les deux exemples « Construire un losange… » de `/aide-ecriture/blocs/figure-a-completer`,
 * joués dans l'aperçu admin :
 * - par la diagonale (`losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm`, A(2 ; 5), C(10 ; 5)) :
 *   palette Segment · Compas · Règle graduée ; compas ouvert sur 5 cm en A puis en C, les
 *   quatre côtés → juste ; sans le compas en A → « Ton sommet B est placé à l'œil » ;
 * - par un angle (`losange A ; B ; C ; D : DAB = 60`, A(4 ; 3), B(9 ; 3)) : palette Segment ·
 *   Rapporteur · Compas · Règle graduée ; repère à 60°, D à 5 cm sur la règle, arcs de 5 cm
 *   en B et en D → juste.
 *
 * Ce que ces tests ne voient pas : la sensation du vrai doigt. Captures :
 * `.captures/verifs/outil-losange/` (clair et sombre).
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());
test.beforeEach(() => test.setTimeout(120_000));

const SHOTS = '.captures/verifs/outil-losange';
const { openPreview, figureZone, fig, tapFigure, validate, shootThemes } = brouillons(
	'Verifs losange',
	SHOTS
);

type Pt = { x: number; y: number };

function exemple(titre: string): string {
	const found = figureACompleterEntry.examples.find((e) => e.title === titre);
	if (!found) throw new Error(`exemple introuvable dans le catalogue : ${titre}`);
	return found.source;
}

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

async function palette(page: Page): Promise<string[]> {
	return fig(page)
		.locator('[data-testid^="outil-"]')
		.evaluateAll((els) => els.map((el) => el.getAttribute('data-testid')?.replace('outil-', '')));
}

test.describe('par la diagonale', () => {
	const STATEMENT = `Construis le losange ABCD de côté 5 cm tel que AC = 8 cm.\n\n${exemple(
		'Construire un losange par un côté et une diagonale (compas)'
	)}`;
	const WIN: Win = { xMin: 0, xMax: 12, yMin: 0, yMax: 10 };
	const A = { x: 2, y: 5 };
	const B = { x: 6, y: 8 };
	const C = { x: 10, y: 5 };
	const D = { x: 6, y: 2 };
	const touche = (zone: Locator, p: Pt) => tapFigure(zone, WIN, p.x + 0.05, p.y + 0.05);

	/** Règle posée le 0 en `p` vers `vers`, compas piqué en `p` ouvert à côté de la graduation 5 cm */
	async function arc(page: Page, zone: Locator, p: Pt, vers: Pt, cinq: Pt): Promise<void> {
		await outil(page, 'regle');
		await touche(zone, p);
		await tapFigure(zone, WIN, vers.x, vers.y);
		await expect(fig(page).getByTestId('regle')).toHaveCount(1);
		await outil(page, 'compas');
		await touche(zone, p);
		await tapFigure(zone, WIN, cinq.x, cinq.y - 0.12);
	}

	async function cotes(page: Page, zone: Locator): Promise<void> {
		await outil(page, 'segment');
		for (const [p, q] of [
			[A, B],
			[B, C],
			[C, D],
			[D, A]
		]) {
			await tapFigure(zone, WIN, p.x, p.y);
			await tapFigure(zone, WIN, q.x, q.y);
		}
	}

	test('palette, puis compas sur 5 cm en A et en C, les quatre côtés : juste', async ({ page }) => {
		await openPreview(page, 'diagonale-juste', STATEMENT);
		const zone = await figureZone(page);
		expect(await palette(page)).toEqual(['segment', 'compas', 'regle']);
		await arc(page, zone, A, { x: 11, y: 5 }, { x: 7, y: 5 });
		await arc(page, zone, C, { x: 1, y: 5 }, { x: 5, y: 5 });
		await cotes(page, zone);
		await shootThemes(page, fig(page).first(), 'diagonale-trace');
		await validate(page);
		await expect(fig(page).locator('p[role="status"]')).toContainText('réponse juste');
		await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'diagonale-juste');
	});

	test('sans le compas en A : « Ton sommet B est placé à l’œil »', async ({ page }) => {
		await openPreview(page, 'diagonale-oeil', STATEMENT);
		const zone = await figureZone(page);
		await arc(page, zone, C, { x: 1, y: 5 }, { x: 5, y: 5 });
		await cotes(page, zone);
		await validate(page);
		await expect(page.locator('#contenu-principal')).toContainText(
			'Ton sommet B est placé à l’œil : construis-le avec ton compas.'
		);
		await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'diagonale-oeil');
	});
});

test.describe('par un angle', () => {
	const STATEMENT = `Construis le losange ABCD tel que l’angle DAB mesure 60°.\n\n${exemple(
		'Construire un losange par un côté et un angle (rapporteur et compas)'
	)}`;
	const WIN: Win = { xMin: 0, xMax: 13, yMin: 0, yMax: 9 };
	const A = { x: 4, y: 3 };
	const B = { x: 9, y: 3 };
	const cos = Math.cos(Math.PI / 3);
	const sin = Math.sin(Math.PI / 3);
	const D = { x: A.x + 5 * cos, y: A.y + 5 * sin };
	const C = { x: D.x + 5, y: D.y };
	const touche = (zone: Locator, p: Pt) => tapFigure(zone, WIN, p.x + 0.05, p.y + 0.05);

	test('repère à 60°, D à 5 cm sur la règle, arcs de 5 cm en B et en D : juste', async ({
		page
	}) => {
		await openPreview(page, 'angle-juste', STATEMENT);
		const zone = await figureZone(page);
		expect(await palette(page)).toEqual(['segment', 'rapporteur', 'compas', 'regle']);
		// Rapporteur posé en A sur [AB], repère à 60° (toucher au bord, puis ‹ ›)
		await outil(page, 'rapporteur');
		await touche(zone, A);
		await tapFigure(zone, WIN, B.x, B.y);
		await expect(page.getByTestId('rapporteur')).toHaveCount(1);
		const rayon = 0.35 * Math.min(WIN.xMax - WIN.xMin, WIN.yMax - WIN.yMin);
		const repere = { x: A.x + rayon * cos, y: A.y + rayon * sin };
		await tapFigure(zone, WIN, repere.x, repere.y);
		const curseur = page.getByTestId('rapporteur');
		for (let essai = 0; essai < 40; essai++) {
			const valeur = Number(await curseur.getAttribute('aria-valuenow'));
			if (valeur === 60) break;
			await press(page.getByTestId(valeur < 60 ? 'rapporteur-plus' : 'rapporteur-moins'));
		}
		expect(Number(await curseur.getAttribute('aria-valuenow'))).toBe(60);
		// Règle posée le 0 en A vers le repère, [AD] arrêté sur la graduation 5 cm
		await outil(page, 'regle');
		await touche(zone, A);
		await tapFigure(zone, WIN, repere.x, repere.y);
		await outil(page, 'segment');
		await tapFigure(zone, WIN, A.x, A.y);
		await tapFigure(zone, WIN, D.x, D.y);
		// Compas sur 5 cm en B puis en D : la règle posée vers A, la graduation 5 cm tombe en A
		// (un toucher ailleurs s'aimante sur l'arc déjà tracé)
		for (const centre of [B, D]) {
			await outil(page, 'regle');
			await touche(zone, centre);
			await tapFigure(zone, WIN, A.x, A.y);
			await outil(page, 'compas');
			await touche(zone, centre);
			// Pile en A : décalé, le toucher s'aimanterait sur la graduation 4,9 cm
			await tapFigure(zone, WIN, A.x, A.y);
		}
		await outil(page, 'segment');
		await tapFigure(zone, WIN, D.x, D.y);
		await tapFigure(zone, WIN, C.x, C.y);
		// [BC] tracé depuis B : la règle posée en D (vers A) aimanterait un bout tracé près d'elle
		await tapFigure(zone, WIN, B.x, B.y);
		await tapFigure(zone, WIN, C.x, C.y);
		await shootThemes(page, fig(page).first(), 'angle-trace');
		await validate(page);
		await expect(fig(page).locator('p[role="status"]')).toContainText('réponse juste');
		await shootThemes(page, page.locator('.correction-card-wrapper').first(), 'angle-juste');
	});
});
