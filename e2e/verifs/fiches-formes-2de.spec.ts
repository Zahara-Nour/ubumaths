import { readFileSync } from 'node:fs';
import { expect, test, type Page } from '@playwright/test';
import { assertLocalServerEnv } from './helpers/carnet';
import { brouillons } from './helpers/modele-brouillon';

/**
 * Fiches de la revue de Seconde qui attendaient un outil (chantier `fiches-formes-2de`)
 * ======================================================================================
 *
 * Les variations modifiées des modèles de `scripts/questions/2de-nombres-*`, copiées telles
 * quelles dans un brouillon au tirage fixé, puis jouées dans l'aperçu admin : le message lu par
 * l'élève (message de forme n° 75, facteurs premiers n° 76, |a − b| n° 79) et son rendu (virgule
 * décimale, parenthèses, gras).
 *
 * Captures à l'œil : `.captures/verifs/fiches-formes-2de/`.
 */

test.skip(process.env.VERIFS_URL !== undefined, 'serveur de dev et base locale seulement');
test.beforeAll(() => assertLocalServerEnv());

// Types

interface Variable {
	name: string;
	expression: string;
}

interface Variation {
	statement: string;
	variables?: Variable[];
	conditions?: string[];
	[key: string]: unknown;
}

interface Cas {
	nom: string;
	fichier: string;
	variation: number;
	tirage: Record<string, string>;
	saisie: string;
	attendu: string;
}

// Constantes

const SHOTS = '.captures/verifs/fiches-formes-2de';
const decor = brouillons('Verifs fiches formes 2de', SHOTS);
const { openPreview, validate, previewText, shootThemes } = decor;

const CAS: Cas[] = [
	{
		nom: 'b04-fraction-plus-grande-que-1',
		fichier: '2de-nombres-b/04-entier-plus-fraction',
		variation: 3,
		tirage: { q: '3', d: '5', r: '2' },
		saisie: '2+7/5',
		attendu: 'il reste encore un entier dedans.'
	},
	{
		nom: 'b04-fraction-recopiee',
		fichier: '2de-nombres-b/04-entier-plus-fraction',
		variation: 3,
		tirage: { q: '3', d: '5', r: '2' },
		saisie: '17/5',
		attendu: 's’il reste un entier dans ta fraction, sors-le.'
	},
	{
		nom: 'b10-reste-trop-grand',
		fichier: '2de-nombres-b/10-division-euclidienne',
		variation: 3,
		tirage: { w: '0', b: '12', q: '13', r: '1' },
		saisie: '12*12+13',
		attendu: 'tu peux encore faire un paquet de'
	},
	{
		nom: 'b10-nombre-recopie',
		fichier: '2de-nombres-b/10-division-euclidienne',
		variation: 3,
		tirage: { w: '0', b: '12', q: '13', r: '1' },
		saisie: '157',
		attendu: 'on demande la division euclidienne'
	},
	{
		nom: 'b12-sans-puissance',
		fichier: '2de-nombres-b/12-nombre-premier-decomposition',
		variation: 3,
		tirage: { a: '2', b: '3', c: '7', w: '0' },
		saisie: '2*2*3*7',
		attendu: 'Regroupe les facteurs égaux en puissance'
	},
	{
		nom: 'c103-puissance-de-moins-3',
		fichier: '2de-nombres-c1/03-notation-puissance',
		variation: 1,
		tirage: { a: '3', n: '2' },
		saisie: '9',
		attendu: 'on demande une puissance de'
	},
	{
		nom: 'c103-exposant-negatif',
		fichier: '2de-nombres-c1/03-notation-puissance',
		variation: 2,
		tirage: { a: '5', n: '3' },
		saisie: '0.008',
		attendu: 'avec un exposant négatif'
	},
	{
		nom: 'c107-mantisse-trop-grande',
		fichier: '2de-nombres-c1/07-ecriture-scientifique',
		variation: 0,
		tirage: { M: '52', p: '-4' },
		saisie: '52*10^-5',
		attendu: 'doit être compris entre'
	}
];

// Functions

/** La variation du fichier de modèle, au tirage fixé (variables données remplacées par leur valeur) */
function variationFixee(cas: Cas): Variation {
	const modele = JSON.parse(readFileSync(`scripts/questions/${cas.fichier}.json`, 'utf-8')) as {
		variations: Variation[];
	};
	const { statement: _statement, ...variation } = modele.variations[cas.variation];
	const variables = (variation.variables ?? []).map((v) =>
		cas.tirage[v.name] === undefined ? v : { name: v.name, expression: cas.tirage[v.name] }
	);
	return { ...variation, statement: '', variables };
}

/** Énoncé de la variation (passé à part à `openPreview`) */
function enonce(cas: Cas): string {
	const modele = JSON.parse(readFileSync(`scripts/questions/${cas.fichier}.json`, 'utf-8')) as {
		variations: Variation[];
	};
	return modele.variations[cas.variation].statement;
}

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

/** Texte comparable : apostrophes typographiques et signe moins unifiés */
const uni = (s: string): string => s.replace(/['’]/g, '’').replace(/[−-]/g, '−');

// Tests

for (const cas of CAS) {
	test(`${cas.nom} : le message de la fiche`, async ({ page }) => {
		const { statement: _vide, ...extra } = variationFixee(cas);
		await openPreview(page, cas.nom, enonce(cas), extra);
		await taper(page, cas.saisie);
		await validate(page);
		await expect.poll(async () => uni(await previewText(page))).toContain(uni(cas.attendu));
		expect(await previewText(page)).not.toContain('pas écrite sous la forme demandée');
		await shootThemes(page, page.locator('#contenu-principal'), cas.nom);
	});
}

test('a05 : |5 − x| juste pour la distance entre x et 5', async ({ page }) => {
	const cas: Cas = {
		nom: 'a05-distance-a-l-envers',
		fichier: '2de-nombres-a/05-distance-entre-deux-nombres',
		variation: 6,
		tirage: { c: '5', s: '0' },
		saisie: '',
		attendu: ''
	};
	const { statement: _vide, ...extra } = variationFixee(cas);
	await openPreview(page, cas.nom, enonce(cas), extra);
	// La touche « | » arrive en « \ » dans la case : la valeur est posée directement
	const field = page.locator('math-field:visible').first();
	await field.click();
	await field.evaluate((el) => {
		const mathField = el as HTMLElement & {
			executeCommand: (command: [string, string]) => boolean;
		};
		mathField.executeCommand(['insert', '\\lvert 5-x\\rvert']);
	});
	await validate(page);
	await expect.poll(() => previewText(page)).toContain('Juste');
	await shootThemes(page, page.locator('#contenu-principal'), cas.nom);
});
