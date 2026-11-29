/**
 * Bloc ```motif : réponse attendue et jugement (chantier `outil-motif-suivant`)
 *
 * Phase 0 (David, 2026-11-29) : juste si les pièces posées sont l'étape attendue à une
 * translation près ; forme tournée ou retournée = faux, avec son message ; sinon « il
 * manque N », « N de trop », « le bon nombre, mais pas la bonne forme ».
 */

import { describe, it, expect } from 'vitest';
import { parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
import {
	expectedMotifAnswer,
	isMotifAnswerCorrect,
	motifAnswerVerdict,
	MOTIF_TOURNE,
	motifCubesAnswer,
	motifSolutionAnswer,
	readExpectedMotifAnswer,
	solutionGrid,
	solutionHeights
} from '#lib/ubumark/utils/motif-answer.ts';

const body = (...lines: string[]) => lines.join('\n');

/** Attendu d'un motif dont la dernière étape est `last` (lignes du dessin) */
function attendu(
	pieces: 'jetons' | 'allumettes' | 'cubes',
	first: string[],
	last: string[]
): string {
	const node = parseMotifContent(
		body(
			`pieces: ${pieces}`,
			'etape:',
			...first.map((l) => `  ${l}`),
			'etape:',
			...last.map((l) => `  ${l}`)
		)
	);
	if (node.spec === null) throw new Error(node.errors.map((e) => e.message).join(' ; '));
	return expectedMotifAnswer(node.spec);
}

/** Réponse de l'élève : rangées de 0 et 1 */
const reponse = (...rows: string[]) => rows.join('/');

describe('réponse attendue', () => {
	it('jetons : le dessin recadré, avec le genre de pièces', () => {
		const expected = attendu('jetons', ['o'], ['. . .', '. o o', '. . .']);
		expect(expected).toBe('jetons : 11');
		expect(readExpectedMotifAnswer(expected)).toEqual({ pieces: 'jetons', grid: [[true, true]] });
	});

	it('allumettes : recadré sur les coins (rangées et colonnes paires)', () => {
		expect(attendu('allumettes', ['+-+'], ['+-+', '| |', '+-+'])).toBe('allumettes : 010/101/010');
		// Une allumette verticale seule : de coin à coin
		expect(attendu('allumettes', ['+-+'], ['+', '|', '+'])).toBe('allumettes : 0/1/0');
	});

	it('illisible : null', () => {
		expect(readExpectedMotifAnswer('billes : 11')).toBeNull();
		expect(readExpectedMotifAnswer('jetons : 12')).toBeNull();
	});
});

describe('jugement — jetons (croix de 5)', () => {
	const expected = attendu('jetons', ['o'], ['. o .', 'o o o', '. o .']);

	it('la croix, ailleurs dans la grille : juste', () => {
		const ailleurs = reponse('00000', '00010', '00111', '00010', '00000');
		expect(isMotifAnswerCorrect(ailleurs, expected)).toBe(true);
		expect(motifAnswerVerdict(ailleurs, expected)).toEqual({ juste: true });
	});

	it('il manque des jetons : singulier et pluriel', () => {
		expect(motifAnswerVerdict(reponse('010', '111', '000'), expected)).toEqual({
			juste: false,
			message: 'Il manque 1 jeton.'
		});
		expect(motifAnswerVerdict(reponse('010', '110', '000'), expected).message).toBe(
			'Il manque 2 jetons.'
		);
	});

	it('jetons de trop : singulier et pluriel', () => {
		expect(motifAnswerVerdict(reponse('110', '111', '010'), expected).message).toBe(
			'1 jeton de trop.'
		);
		expect(motifAnswerVerdict(reponse('111', '111', '010'), expected).message).toBe(
			'2 jetons de trop.'
		);
	});

	it('le bon nombre, pas la bonne forme', () => {
		expect(motifAnswerVerdict(reponse('11111'), expected).message).toBe(
			'Le bon nombre de jetons, mais pas la bonne forme.'
		);
	});

	it('rien posé, ou illisible : faux, sans message', () => {
		expect(motifAnswerVerdict('', expected)).toEqual({ juste: false });
		expect(motifAnswerVerdict('01/2', expected)).toEqual({ juste: false });
		expect(motifAnswerVerdict('11', 'n’importe quoi')).toEqual({ juste: false });
	});
});

describe('jugement — forme tournée ou retournée', () => {
	it('une rangée verticale au lieu d’horizontale : faux, tournée', () => {
		const expected = attendu('jetons', ['o o'], ['o o o']);
		expect(motifAnswerVerdict(reponse('1', '1', '1'), expected)).toEqual({
			juste: false,
			message: MOTIF_TOURNE
		});
		expect(MOTIF_TOURNE).toBe(
			'La bonne forme, mais tournée : garde le même sens que les étapes d’avant.'
		);
	});

	it('un L retourné (miroir) : faux, tournée', () => {
		const expected = attendu('jetons', ['o'], ['o .', 'o .', 'o o']);
		expect(motifAnswerVerdict(reponse('01', '01', '11'), expected).message).toBe(MOTIF_TOURNE);
	});
});

describe('jugement — allumettes (rangée de 2 carrés, 7 allumettes)', () => {
	const expected = attendu('allumettes', ['+-+', '| |', '+-+'], ['+-+-+', '| | |', '+-+-+']);
	// Grille de l'élève : 4 × 6 points → 7 × 11 en grille fine ; les carrés décalés d'un point
	const DEUX_CARRES = reponse(
		'00000000000',
		'00000000000',
		'00010100000',
		'00101010000',
		'00010100000',
		'00000000000',
		'00000000000'
	);

	it('les deux carrés, décalés : juste', () => {
		expect(motifAnswerVerdict(DEUX_CARRES, expected)).toEqual({ juste: true });
	});

	it('il manque une allumette ; deux de trop', () => {
		const sansUne = DEUX_CARRES.replace('00010100000', '00010000000');
		expect(motifAnswerVerdict(sansUne, expected).message).toBe('Il manque 1 allumette.');
		const plus = reponse('01010', '10101', '01010', '10000', '01000');
		expect(motifAnswerVerdict(plus, expected).message).toBe('2 allumettes de trop.');
	});

	it('les deux carrés l’un sous l’autre : tournée', () => {
		const colonne = reponse('010', '101', '010', '101', '010');
		expect(motifAnswerVerdict(colonne, expected).message).toBe(MOTIF_TOURNE);
	});

	it('7 allumettes, autre forme', () => {
		const autre = reponse('0101010', '1000001', '0101000', '0000000', '0000000');
		expect(motifAnswerVerdict(autre, expected).message).toBe(
			'Le bon nombre d’allumettes, mais pas la bonne forme.'
		);
	});

	it('une pièce sur un coin (réponse que l’écran ne produit pas) : faux', () => {
		expect(isMotifAnswerCorrect(reponse('111', '101', '010'), expected)).toBe(false);
	});
});

describe('solutionGrid : l’étape attendue dans la grille de l’élève, à un carreau du bord', () => {
	it('jetons', () => {
		const spec = parseMotifContent(
			body('pieces: jetons', 'etape:', '  o', 'etape:', '  o o')
		).spec!;
		expect(solutionGrid(spec)).toEqual([
			[false, false, false, false],
			[false, true, true, false],
			[false, false, false, false]
		]);
	});

	it('allumettes : décalée d’un point', () => {
		const spec = parseMotifContent(
			body('pieces: allumettes', 'etape:', '  +', '  |', '  +', 'etape:', '  +-+')
		).spec!;
		const grid = solutionGrid(spec)!;
		expect(grid.length).toBe(spec.grille.rows);
		expect(grid[2][3]).toBe(true);
		expect(grid.flat().filter(Boolean)).toHaveLength(1);
	});
});

describe('cubes (escalier 1, 1 2, puis 1 2 3)', () => {
	const expected = attendu('cubes', ['1 2'], ['1 2 3']);
	/** Réponse de l'élève : rangées de hauteurs (une case vide : `-` ou 0) */
	const hauteurs = (...rows: string[]) => rows.join(' / ');

	it('réponse attendue : les hauteurs recadrées', () => {
		expect(expected).toBe('cubes : 1 2 3');
		expect(attendu('cubes', ['1'], ['0 0 0', '0 2 1', '0 0 0'])).toBe('cubes : 2 1');
		expect(readExpectedMotifAnswer(expected)).toEqual({
			pieces: 'cubes',
			grid: [[true, true, true]],
			hauteurs: [[1, 2, 3]]
		});
	});

	it('juste à une translation près, cases vides ou 0', () => {
		expect(isMotifAnswerCorrect(hauteurs('0 0 0 0 0', '0 1 2 3 0', '0 0 0 0 0'), expected)).toBe(
			true
		);
		expect(isMotifAnswerCorrect(hauteurs('- - - - -', '- - - - -', '1 2 3 - -'), expected)).toBe(
			true
		);
	});

	it('il manque, de trop : le total des cubes', () => {
		expect(motifAnswerVerdict(hauteurs('0 1 2 2 0'), expected)).toEqual({
			juste: false,
			message: 'Il manque 1 cube.'
		});
		expect(motifAnswerVerdict(hauteurs('0 1 2 0 0'), expected).message).toBe('Il manque 3 cubes.');
		expect(motifAnswerVerdict(hauteurs('1 2 3 1 0'), expected).message).toBe('1 cube de trop.');
	});

	it('tourné ou retourné : faux, avec son message', () => {
		// L'escalier monte vers la gauche
		expect(motifAnswerVerdict(hauteurs('0 3 2 1 0'), expected).message).toBe(MOTIF_TOURNE);
		// En profondeur au lieu de la largeur
		expect(motifAnswerVerdict(hauteurs('0 1 0', '0 2 0', '0 3 0'), expected).message).toBe(
			MOTIF_TOURNE
		);
	});

	it('le bon nombre de cubes, mais pas la forme', () => {
		expect(motifAnswerVerdict(hauteurs('0 2 2 2 0'), expected).message).toBe(
			'Le bon nombre de cubes, mais pas la bonne forme.'
		);
	});

	it('rien posé ou illisible : faux, sans message', () => {
		expect(motifAnswerVerdict('', expected)).toEqual({ juste: false });
		expect(motifAnswerVerdict(hauteurs('0 0 0'), expected)).toEqual({ juste: false });
		expect(motifAnswerVerdict(hauteurs('0 9 0'), expected)).toEqual({ juste: false });
	});

	it('motifSolutionAnswer : l’étape à une pile du bord, et elle est juste', () => {
		const exemple = motifSolutionAnswer(expected);
		expect(exemple).toBe('0 0 0 0 0 / 0 1 2 3 0 / 0 0 0 0 0');
		expect(isMotifAnswerCorrect(exemple, expected)).toBe(true);
	});

	it('motifCubesAnswer : vide sans cube', () => {
		expect(motifCubesAnswer([[0, 0]])).toBe('');
		expect(motifCubesAnswer([[0, 2]])).toBe('0 2');
	});

	it('solutionHeights : dans la grille de l’élève', () => {
		const node = parseMotifContent(body('pieces: cubes', 'etape:', '  1', 'etape:', '  2 1'));
		expect(solutionHeights(node.spec!)).toEqual([
			[0, 0, 0, 0],
			[0, 2, 1, 0],
			[0, 0, 0, 0]
		]);
	});
});
