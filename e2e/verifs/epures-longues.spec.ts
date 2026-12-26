import { readFileSync, readdirSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { parseConstructionAnswer } from '../../src/lib/questions/construction/answer';
import { assertLocalServerEnv, PHONE } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Les épures longues (chantier `epures-achras`, lot 3) : chaque modèle du lot joué au toucher sur
 * un écran de téléphone, d'après ses réponses de contrôle (`testSpecs`) : la solution de l'auteur,
 * juste ; les côtés tracés en droites, faux, avec le message ; un seul trait, et le corrigé dessiné.
 *
 *   VERIFS_PORT=5181 pnpm test:verifs epures-longues --project=ordi-chrome
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.use({ viewport: PHONE });

const DOSSIER = 'scripts/questions/epures-lot3';
const CAPTURES = '.captures/verifs/epures-longues';
const FENETRE = { xMin: 0, xMax: 10, yMin: 0, yMax: 8 };
const { openPreview, figureZone, tapFigure, validate, fig, previewText } = brouillons(
	'EpuresLongues',
	CAPTURES
);

interface Spec {
	description: string;
	variationIndex: number;
	variables: Record<string, string>;
	answers: string[];
}
const MODELES = readdirSync(DOSSIER)
	.filter((f) => f.endsWith('.json'))
	.sort()
	.map((f) => ({ nom: f.slice(0, -5), ...JSON.parse(readFileSync(`${DOSSIER}/${f}`, 'utf8')) }));

test.beforeAll(() => assertLocalServerEnv());
test.beforeEach(() => {
	test.skip(test.info().project.name !== 'ordi-chrome', 'un seul navigateur suffit');
});

/** Ouvre le modèle au tirage de la réponse de contrôle, et la trace au toucher */
async function tracer(page: Page, modele: (typeof MODELES)[number], spec: Spec) {
	const { statement, correction } = modele.variations[spec.variationIndex];
	await openPreview(page, `${modele.nom} ${spec.description}`, statement, {
		correction,
		variables: Object.entries(spec.variables).map(([name, expression]) => ({ name, expression }))
	});
	const zone = await figureZone(page);
	const outil = { cercle: 'Compas', droite: /^(Règle|Droite)$/, segment: 'Segment' };
	let courant = '';
	for (const o of parseConstructionAnswer(spec.answers[0]) ?? []) {
		if (o.kind !== 'cercle' && o.kind !== 'droite' && o.kind !== 'segment') throw new Error(o.kind);
		if (o.kind !== courant) {
			await fig(page).getByRole('button', { name: outil[o.kind], exact: true }).first().click();
			courant = o.kind;
		}
		const touches: [number, number][] =
			o.kind === 'cercle'
				? [
						[o.cx, o.cy],
						[o.x, o.y]
					]
				: [
						[o.x1, o.y1],
						[o.x2, o.y2]
					];
		for (const [x, y] of touches) await tapFigure(zone, FENETRE, x, y);
	}
}

for (const modele of MODELES) {
	const specs: Spec[] = modele.testSpecs;

	test(`${modele.nom} : la solution au toucher, juste`, async ({ page }) => {
		await tracer(page, modele, specs[0]);
		await fig(page).screenshot({ path: `${CAPTURES}/${modele.nom}-trace.png` });
		await validate(page);
		await expect(page.locator('.correction-card-wrapper').first()).toBeVisible();
		await page.screenshot({ path: `${CAPTURES}/${modele.nom}-juste.png`, fullPage: true });
		const texte = await previewText(page);
		expect(texte).not.toContain('dépassent');
		expect(texte).not.toContain('à l’œil');
		expect(texte).not.toMatch(/on peut en/);
	});

	test(`${modele.nom} : les côtés en droites, faux`, async ({ page }) => {
		const droites = specs.find((s) => s.description.includes('en droites'))!;
		await tracer(page, modele, droites);
		await validate(page);
		await expect(
			page.getByText('Tes côtés dépassent : trace-les avec l’outil Segment.').first()
		).toBeVisible();
		await page.screenshot({ path: `${CAPTURES}/${modele.nom}-droites.png`, fullPage: true });
		// La solution de l'auteur : ses côtés d'un côté, sa construction de l'autre, une fois chacun
	});

	test(`${modele.nom} : un seul trait, le corrigé de l’auteur`, async ({ page }) => {
		const [premier] = specs[0].answers[0].split('|');
		await tracer(page, modele, { ...specs[0], answers: [premier] });
		await validate(page);
		const construction = (parseConstructionAnswer(specs[0].answers[0]) ?? []).filter(
			(o) => o.kind !== 'segment'
		);
		await expect(fig(page).getByTestId('bonne-epure').locator('circle, line')).toHaveCount(
			construction.length
		);
		await expect(fig(page).getByTestId('bon-segment')).toHaveCount(
			specs[0].answers[0].split('|').length - construction.length
		);
		await expect(page.getByText(/Trace les côtés/).first()).toBeVisible();
		await page.screenshot({ path: `${CAPTURES}/${modele.nom}-corrige.png` });
	});
}
