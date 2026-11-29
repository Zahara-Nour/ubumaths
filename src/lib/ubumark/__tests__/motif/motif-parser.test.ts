/**
 * Bloc ```motif : parseur (chantier `outil-motif-suivant`, outil n° 72)
 *
 * Phase 0 : `pieces: jetons | allumettes | cubes`, puis 2 à 5 `etape:` suivies de leur dessin en
 * retrait ; la dernière étape est celle que l'élève construit. Erreurs d'auteur en français.
 */

import { describe, it, expect } from 'vitest';
import {
	findMotifsAConstruire,
	hasMotifAConstruire,
	parseMotifContent
} from '#lib/ubumark/parser/motif-parser.ts';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import type { MotifNode } from '#lib/ubumark/types/motif.ts';

const body = (...lines: string[]) => lines.join('\n');

/** Croix de jetons : 5, 9, puis 13 jetons */
const CROIX = body(
	'pieces: jetons',
	'etape:',
	'  . o .',
	'  o o o',
	'  . o .',
	'etape:',
	'  . . o . .',
	'  . . o . .',
	'  o o o o o',
	'  . . o . .',
	'  . . o . .',
	'etape:',
	'  . . . o . . .',
	'  . . . o . . .',
	'  . . . o . . .',
	'  o o o o o o o',
	'  . . . o . . .',
	'  . . . o . . .',
	'  . . . o . . .'
);

/** Rangée de carrés d'allumettes : 1, 2, puis 3 carrés */
const CARRES = body(
	'pieces: allumettes',
	'etape:',
	'  +-+',
	'  | |',
	'  +-+',
	'etape:',
	'  +-+-+',
	'  | | |',
	'  +-+-+',
	'etape:',
	'  +-+-+-+',
	'  | | | |',
	'  +-+-+-+'
);

const count = (cases: boolean[][]) => cases.flat().filter(Boolean).length;

function messages(source: string): string {
	return parseMotifContent(source)
		.errors.map((e) => e.message)
		.join('\n');
}

describe('motif — jetons', () => {
	it('lit les étapes données et l’étape attendue', () => {
		const node = parseMotifContent(CROIX);
		expect(node.errors).toEqual([]);
		const spec = node.spec!;
		expect(spec.pieces).toBe('jetons');
		expect(spec.donnees.map((g) => count(g.cases))).toEqual([5, 9]);
		expect(count(spec.attendue!.cases)).toBe(13);
		expect(spec.boite).toEqual({ rows: 7, cols: 7 });
		// La boîte de l'étape attendue, un carreau de plus de chaque côté
		expect(spec.grille).toEqual({ rows: 9, cols: 9 });
		expect(spec.solution).toBe(false);
	});

	it('la boîte est celle des jetons, pas du dessin (des . autour)', () => {
		const node = parseMotifContent(
			body('pieces: jetons', 'etape:', '  o', 'etape:', '  . . .', '  . o o', '  . . .')
		);
		expect(node.spec?.boite).toEqual({ rows: 1, cols: 2 });
		expect(node.spec?.grille).toEqual({ rows: 3, cols: 4 });
	});

	it('clés accentuées acceptées : pièces, étape', () => {
		const node = parseMotifContent(body('pièces: jetons', 'étape:', '  o', 'étape:', '  o o'));
		expect(node.errors).toEqual([]);
	});

	it('dessin sans retrait accepté, jetons collés aussi', () => {
		const node = parseMotifContent(body('pieces: jetons', 'etape:', 'o', 'etape:', 'oo'));
		expect(node.errors).toEqual([]);
		expect(count(node.spec!.attendue!.cases)).toBe(2);
	});

	it('solution: oui', () => {
		expect(parseMotifContent(`${CROIX}\nsolution: oui`).spec?.solution).toBe(true);
	});
});

describe('motif — allumettes', () => {
	it('lit les allumettes : 4, 7, puis 10', () => {
		const node = parseMotifContent(CARRES);
		expect(node.errors).toEqual([]);
		const spec = node.spec!;
		expect(spec.pieces).toBe('allumettes');
		expect(spec.donnees.map((g) => count(g.cases))).toEqual([4, 7]);
		expect(count(spec.attendue!.cases)).toBe(10);
		// Boîte en points : 2 rangées, 4 colonnes ; un point de plus de chaque côté
		expect(spec.boite).toEqual({ rows: 2, cols: 4 });
		expect(spec.grille).toEqual({ rows: 7, cols: 11 });
	});

	it('un dessin qui commence par une allumette verticale à gauche', () => {
		const node = parseMotifContent(
			body('pieces: allumettes', 'etape:', '  +', '  |', '  +', 'etape:', '  +-+', '  |', '  +')
		);
		expect(node.errors).toEqual([]);
		expect(count(node.spec!.attendue!.cases)).toBe(2);
	});

	it('une rangée sans allumette verticale (vide) dans le dessin', () => {
		const node = parseMotifContent(
			body('pieces: allumettes', 'etape:', '  +-+', 'etape:', '  +-+', '', '  +-+')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.attendue?.rows).toBe(3);
	});
});

describe('motif — cubes', () => {
	/** Escalier : 1, puis 1 2, puis 1 2 3 (une rangée) */
	const ESCALIER = body('pieces: cubes', 'etape:', '  1', 'etape:', '  1 2', 'etape:', '  1 2 3');

	it('lit les hauteurs : la boîte en piles, la grille de l’élève une pile de plus de chaque côté', () => {
		const spec = parseMotifContent(ESCALIER).spec!;
		expect(spec.pieces).toBe('cubes');
		expect(spec.donnees.map((d) => d.hauteurs)).toEqual([[[1]], [[1, 2]]]);
		expect(spec.attendue?.hauteurs).toEqual([[1, 2, 3]]);
		expect(spec.attendue?.cases).toEqual([[true, true, true]]);
		expect(spec.boite).toEqual({ rows: 1, cols: 3 });
		expect(spec.grille).toEqual({ rows: 3, cols: 5 });
	});

	it('plusieurs rangées (la première au fond), 0 et . pour une case sans pile, collées ou séparées par /', () => {
		const a = parseMotifContent(body('pieces: cubes', 'etape:', '  1', 'etape:', '  2 0', '  1 1'));
		const b = parseMotifContent(body('pieces: cubes', 'etape:', '  1', 'etape:', '  2. / 11'));
		expect(a.errors).toEqual([]);
		expect(a.spec?.attendue?.hauteurs).toEqual([
			[2, 0],
			[1, 1]
		]);
		expect(b.spec?.attendue?.hauteurs).toEqual(a.spec?.attendue?.hauteurs);
	});

	it('la boîte est celle des piles, pas des 0 autour', () => {
		const spec = parseMotifContent(
			body('pieces: cubes', 'etape:', '  1', 'etape:', '  0 0 0', '  0 2 1', '  0 0 0')
		).spec!;
		expect(spec.boite).toEqual({ rows: 1, cols: 2 });
	});

	it('erreurs : caractère, hauteur, rangées inégales, trop large, étape sans cube', () => {
		const step = (...rows: string[]) =>
			messages(body('pieces: cubes', 'etape:', '  1', 'etape:', ...rows.map((l) => `  ${l}`)));
		expect(step('1 x')).toMatch(/caractère « x » inconnu : une hauteur de 0 à 6 par pile/);
		expect(step('1 7')).toMatch(/6 cubes de haut au plus par pile/);
		expect(step('1 1', '1')).toMatch(/rangées inégales .* complète avec des 0/);
		expect(step('1 1 1 1 1 1 1')).toMatch(/trop large : 6 piles de large au plus/);
		expect(step('0 0')).toMatch(/étape 2 vide : dessine au moins un cube/);
	});

	it('énoncé masqué : `etape: ? 1x3` en piles', () => {
		const spec = parseMotifContent(
			body('pieces: cubes', 'etape:', '  1', 'etape:', '  1 2', 'etape: ? 1x3')
		).spec!;
		expect(spec.attendue).toBeNull();
		expect(spec.grille).toEqual({ rows: 3, cols: 5 });
		expect(messages(body('pieces: cubes', 'etape:', '  1', 'etape: ? 7x7'))).toMatch(
			/6 rangées et 6 colonnes au plus/
		);
	});
});

describe('motif — erreurs d’auteur', () => {
	it('pieces manquante', () => {
		expect(messages(body('etape:', '  o', 'etape:', '  o o'))).toMatch(
			/il manque la ligne pieces: \(jetons, allumettes ou cubes\)/
		);
	});

	it('pieces inconnue', () => {
		expect(messages(body('pieces: billes', 'etape:', '  o', 'etape:', '  o o'))).toMatch(
			/pieces « billes » : jetons, allumettes ou cubes/
		);
	});

	it('une seule étape, ou trop d’étapes', () => {
		expect(messages(body('pieces: jetons', 'etape:', '  o'))).toMatch(
			/au moins 2 étapes \(les données, puis celle à construire\), 1 donnée/
		);
		const six = ['pieces: jetons', ...Array.from({ length: 6 }, () => ['etape:', '  o']).flat()];
		expect(messages(body(...six))).toMatch(/5 étapes au plus/);
	});

	it('étape vide', () => {
		expect(messages(body('pieces: jetons', 'etape:', '  . .', 'etape:', '  o o'))).toMatch(
			/étape 1 vide : dessine au moins un jeton \(o\)/
		);
		expect(messages(body('pieces: allumettes', 'etape:', 'etape:', '  +-+'))).toMatch(
			/étape 1 vide : dessine au moins une allumette/
		);
	});

	it('caractère inconnu', () => {
		expect(messages(body('pieces: jetons', 'etape:', '  o x', 'etape:', '  o o'))).toMatch(
			/caractère « x » inconnu : o pour un jeton, \. pour rien/
		);
		expect(messages(body('pieces: allumettes', 'etape:', '  +=+', 'etape:', '  +-+'))).toMatch(
			/caractère « = » inconnu : \+ pour un coin, - et \| pour une allumette/
		);
	});

	it('rangées inégales (jetons)', () => {
		expect(messages(body('pieces: jetons', 'etape:', '  o o', '  o', 'etape:', '  o o o'))).toMatch(
			/étape 1 : rangées inégales \(2 cases rangée 1, 1 rangée 2\) ; complète avec des \./
		);
	});

	it('allumette mal placée', () => {
		expect(messages(body('pieces: allumettes', 'etape:', '  +--+', 'etape:', '  +-+'))).toMatch(
			/allumette mal placée/
		);
		expect(messages(body('pieces: allumettes', 'etape:', '  | |', 'etape:', '  +-+'))).toMatch(
			/allumette mal placée/
		);
	});

	it('dessin d’allumettes qui ne finit pas par une rangée de coins', () => {
		expect(
			messages(body('pieces: allumettes', 'etape:', '  +-+', '  | |', 'etape:', '  +-+'))
		).toMatch(/étape 1 : le dessin commence et finit par une rangée de coins/);
	});

	it('dessin après solution: au milieu des étapes : il doit suivre une ligne etape:', () => {
		const m = messages(
			body('pieces: jetons', 'etape:', '  o', 'solution: oui', '  o o', 'etape:', '  o o o')
		);
		expect(m).toMatch(/Ligne 5 : dessin hors d’une étape : il suit une ligne etape:/);
		expect(m).not.toMatch(/avant la première/);
	});

	it('dessin avant la première étape', () => {
		expect(messages(body('pieces: jetons', '  o o', 'etape:', '  o', 'etape:', '  o o'))).toMatch(
			/dessin avant la première ligne etape:/
		);
	});

	it('étape trop large pour un téléphone', () => {
		expect(
			messages(body('pieces: jetons', 'etape:', '  o', 'etape:', `  ${'o '.repeat(9).trim()}`))
		).toMatch(/étape 2 trop large : 8 jetons de large au plus/);
	});

	it('clé inconnue, solution et case mal écrites', () => {
		expect(messages(`${CROIX}\ntaille: 3`)).toMatch(/clé « taille » inconnue/);
		expect(messages(`${CROIX}\nsolution: peut-être`)).toMatch(/choisis oui ou non/);
		expect(messages(`${CROIX}\ncase: a`)).toMatch(/numéro de case entier/);
	});

	it('bloc en erreur : pas de spec', () => {
		expect(parseMotifContent(body('pieces: jetons')).spec).toBeNull();
	});
});

describe('motif — énoncé masqué (évaluation notée)', () => {
	it('`etape: ? 7x7` en dernier : l’étape attendue cachée, la grille de même taille', () => {
		const node = parseMotifContent(
			body('pieces: jetons', 'case: 0', 'etape:', '  o', 'etape:', '  o o', 'etape: ? 1x3')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.attendue).toBeNull();
		expect(node.spec?.boite).toEqual({ rows: 1, cols: 3 });
		expect(node.spec?.grille).toEqual({ rows: 3, cols: 5 });
	});

	it('`etape: ?` trop grande ou nulle : refusée (la grille figerait le navigateur)', () => {
		const masque = (pieces: string, taille: string) =>
			messages(body(`pieces: ${pieces}`, 'case: 0', 'etape:', '  o', `etape: ? ${taille}`));
		expect(masque('jetons', '900x900')).toMatch(
			/etape: \? 900x900 : 10 rangées et 8 colonnes au plus/
		);
		expect(masque('jetons', '0x3')).toMatch(/etape: \? 0x3 : au moins 1/);
		expect(masque('jetons', '10x8')).toBe('');
		const allumettes = (taille: string) =>
			messages(body('pieces: allumettes', 'case: 0', 'etape:', '  +-+', `etape: ? ${taille}`));
		expect(allumettes('2x9')).toMatch(/9 rangées et 8 colonnes de points au plus/);
		expect(allumettes('9x8')).toBe('');
	});

	it('`etape: ?` ailleurs qu’en dernier : refusée', () => {
		expect(
			messages(body('pieces: jetons', 'etape: ? 1x1', 'etape:', '  o', 'etape:', '  o o'))
		).toMatch(/etape: \? seulement pour la dernière étape/);
	});
});

describe('motif — dans un document', () => {
	it('parseMarkdown : un nœud motif', () => {
		const children = parseMarkdown(`Continue le motif.\n\n\`\`\`motif\n${CROIX}\n\`\`\``).children;
		expect(children.map((c) => c.type)).toEqual(['paragraph', 'motif']);
		// Allumettes : les | et les retraits du dessin arrivent intacts
		const [allumettes] = parseMarkdown(`\`\`\`motif\n${CARRES}\n\`\`\``).children as MotifNode[];
		expect(allumettes.errors).toEqual([]);
		expect(count(allumettes.spec!.attendue!.cases)).toBe(10);
		// Dans un item de liste aussi (bloc en retrait : affiché, sans case)
		const liste = parseMarkdown(
			`- Continue :\n\n  \`\`\`motif\n${CARRES.split('\n')
				.map((l) => `  ${l}`)
				.join('\n')}\n  \`\`\``
		);
		expect(JSON.stringify(liste)).toContain('"type":"motif"');
		expect(JSON.stringify(liste)).not.toContain('"errors":[{');
	});

	it('bloc non fermé : en erreur', () => {
		const children = parseMarkdown(`\`\`\`motif\n${CARRES}`).children;
		const node = children.find((c) => c.type === 'motif') as { errors: { message: string }[] };
		expect(node.errors.map((e) => e.message).join(' ')).toMatch(/bloc non fermé/);
	});

	it('findMotifsAConstruire : chaque bloc est une case ; en retrait, signalé', () => {
		const md = `Continue.\n\n\`\`\`motif\n${CROIX}\n\`\`\``;
		expect(hasMotifAConstruire(md)).toBe(true);
		const found = findMotifsAConstruire(md);
		expect(found).toHaveLength(1);
		expect(found[0]).toMatchObject({ startIndex: 2, closed: true, nested: false });
		const nested = findMotifsAConstruire(
			`- Continue :\n\n  \`\`\`motif\n${CROIX.split('\n')
				.map((l) => `  ${l}`)
				.join('\n')}\n  \`\`\``
		);
		expect(nested[0].nested).toBe(true);
		expect(hasMotifAConstruire('Rien ici.')).toBe(false);
	});
});
