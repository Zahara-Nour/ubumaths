/**
 * Juge d'une case « figure » : coder un angle d'un sommet de plusieurs coins (`verifier: codes
 * angle droit AHB`, outil n° 92, chantier `outil-codes-angles`, phase 0 validée par David le
 * 2026-11-29, `docs/wip/outil-codes-angles-progress.md`).
 *
 * Au pied H d'une hauteur, chaque coin (AHB, AHC) se code à part ; un angle s'y nomme par trois
 * lettres. Le carré d'un autre coin droit de H, entre les deux mêmes droites, est accepté (Q1).
 * Les arcs aussi à trois lettres, pour une bissectrice (Q2). Un angle coupé par un autre côté
 * ne se code pas (Q3).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	codesCorners,
	codesMissingEqualAnglesFeedback,
	codesMissingRightFeedback,
	codesSides,
	codesSolution,
	codesWrongEqualAnglesFeedback,
	codesWrongRightFeedback,
	parseCodesAnswer,
	serializeCodesAnswer,
	type PlacedCode
} from '../codes';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import { codesText, type CodesCheck } from '#lib/ubumark/types/construction.ts';

// ============================================================================
// Types
// ============================================================================

type Point = { x: number; y: number };

// ============================================================================
// Constantes
// ============================================================================

/** Triangle ABC et sa hauteur [AH] : H sur [BC], posé sans couper le côté */
const HAUTEUR = [
	'A = point(3, 6)',
	'B = point(0, 1)',
	'C = point(9, 1)',
	'H = point(3, 1)',
	'polygone(A, B, C)',
	'segment(A, H)'
];
const A = { x: 3, y: 6 };
const B = { x: 0, y: 1 };
const C = { x: 9, y: 1 };
const H = { x: 3, y: 1 };

/** La même, plus un segment [AK] qui n'est pas une hauteur */
const AVEC_K = [...HAUTEUR, 'K = point(6, 1)', 'segment(A, K)'];
const K = { x: 6, y: 1 };

/** Deux segments perpendiculaires qui se croisent en O : [AB] et les deux moitiés [OC], [OD] */
const CROIX = [
	'A = point(1, 3)',
	'B = point(9, 3)',
	'C = point(5, 6)',
	'D = point(5, 0)',
	'O = point(5, 3)',
	'segment(A, B)',
	'segment(O, C)',
	'segment(O, D)'
];
const X = {
	A: { x: 1, y: 3 },
	B: { x: 9, y: 3 },
	C: { x: 5, y: 6 },
	D: { x: 5, y: 0 },
	O: { x: 5, y: 3 }
};

/** Triangle ABC et sa bissectrice [AD] (ABC isocèle en A : la hauteur l'est aussi) */
const BISSECTRICE = [
	'A = point(5, 6)',
	'B = point(2, 1)',
	'C = point(8, 1)',
	'D = point(5, 1)',
	'polygone(A, B, C)',
	'segment(A, D)'
];
const T = { A: { x: 5, y: 6 }, B: { x: 2, y: 1 }, C: { x: 8, y: 1 }, D: { x: 5, y: 1 } };

// ============================================================================
// Functions
// ============================================================================

function figure(verifier: string, tools: string, body: string[]): string {
	return [
		'fenetre: 0 ; 10 ; 0 ; 7',
		`outils: ${tools}`,
		`verifier: ${verifier}`,
		'---',
		...body
	].join('\n');
}

function headerErrors(source: string) {
	return readConstructionHeader(source).errors;
}

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, placed: PlacedCode[] | string) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		typeof placed === 'string' ? placed : serializeCodesAnswer(placed),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function assertChecks(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source)
	);
}

/** Carré dans le coin de `at` entre ses côtés vers p et q */
const droit = (at: Point, p?: Point, q?: Point): PlacedCode =>
	p && q ? { kind: 'droit', ...at, rays: [p, q] } : { kind: 'droit', ...at };
const arc = (at: Point, p: Point, q: Point, count: 1 | 2 | 3 = 1): PlacedCode => ({
	kind: 'arc',
	...at,
	count,
	rays: [p, q]
});
const nom = (letter: string, p: Point): PlacedCode => ({ kind: 'nom', letter, ...p });

// ============================================================================
// Tests
// ============================================================================

describe('verifier: codes — angle à trois lettres, lecture', () => {
	it('lit « angle droit AHB » et « angle BAD = angle DAC »', () => {
		const [check] = checksOf(figure('codes angle droit AHB', 'codes', HAUTEUR)) as CodesCheck[];
		expect(check.rightAngles).toEqual(['AHB']);
		const [arcs] = checksOf(
			figure('codes angle BAD = angle DAC', 'codes', BISSECTRICE)
		) as CodesCheck[];
		expect(arcs.equalAngles).toEqual([['BAD', 'DAC']]);
	});

	it('se réécrit tel quel dans les messages à l’auteur', () => {
		const [check] = checksOf(figure('codes angle droit AHB', 'codes', HAUTEUR)) as CodesCheck[];
		expect(codesText(check)).toBe('codes angle droit AHB');
	});

	it('refuse un sommet répété, le même angle écrit dans les deux sens', () => {
		expect(headerErrors(figure('codes angle droit AHA', 'codes', HAUTEUR))).not.toEqual([]);
		expect(headerErrors(figure('codes angle droit HHB', 'codes', HAUTEUR))).not.toEqual([]);
		expect(
			headerErrors(figure('codes angle droit AHB ; angle droit BHA', 'codes', HAUTEUR))
		).not.toEqual([]);
		expect(
			headerErrors(figure('codes angle droit AHB ; angle BHA = angle AHC', 'codes', HAUTEUR))
		).not.toEqual([]);
	});
});

describe('verifier: codes — coins d’un sommet de trois côtés', () => {
	it('le pied H posé sur [BC] a deux coins, AHB et AHC, droits ; pas de coin plat', () => {
		const corners = codesCorners(
			codesSides(constructionShapes(figure('codes angle droit AHB', 'codes', HAUTEUR)))
		);
		const atH = corners.filter((c) => c.vertex === 'H');
		expect(
			atH.map((c) =>
				c.rays
					.map((r) => r.name)
					.sort()
					.join('')
			)
		).toEqual(expect.arrayContaining(['AB', 'AC']));
		expect(atH).toHaveLength(2);
		expect(atH.every((c) => !c.alone && Math.abs(c.degrees - 90) < 1e-9)).toBe(true);
	});

	it('A, d’où part la hauteur, a deux coins (BAH, HAC) et plus le grand angle BAC (Q3)', () => {
		const corners = codesCorners(
			codesSides(constructionShapes(figure('codes angle droit AHB', 'codes', HAUTEUR)))
		);
		expect(corners.filter((c) => c.vertex === 'A')).toHaveLength(2);
		// B et C gardent leur coin seul
		expect(corners.filter((c) => c.vertex === 'B').map((c) => c.alone)).toEqual([true]);
	});
});

describe('verifier: codes — angle à trois lettres, garde de l’auteur', () => {
	it('accepte « angle droit AHB » et « angle droit AHC »', () => {
		expect(() => assertChecks(figure('codes angle droit AHB', 'codes', HAUTEUR))).not.toThrow();
		expect(() => assertChecks(figure('codes angle droit CHA', 'codes', HAUTEUR))).not.toThrow();
	});

	it('refuse « angle droit H » quand H a plusieurs coins, en proposant trois lettres', () => {
		expect(() => assertChecks(figure('codes angle droit H', 'codes', HAUTEUR))).toThrow(
			/plusieurs coins.*angle droit A?HB|plusieurs coins.*trois lettres/
		);
	});

	it('refuse un côté non tracé, un angle plat, un angle coupé par la hauteur', () => {
		expect(() => assertChecks(figure('codes angle droit AHE', 'codes', HAUTEUR))).toThrow(
			ConstructionAuthorError
		);
		expect(() =>
			assertChecks(figure('codes angle droit BAH', 'codes', HAUTEUR.slice(0, 5)))
		).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(figure('codes angle droit BHC', 'codes', HAUTEUR))).toThrow(
			/pas un coin/
		);
		expect(() => assertChecks(figure('codes angle BAC = angle ABC', 'codes', HAUTEUR))).toThrow(
			/pas un coin/
		);
	});

	it('refuse un angle qui n’est pas droit sur le dessin', () => {
		expect(() => assertChecks(figure('codes angle droit AKB', 'codes', AVEC_K))).toThrow(
			/pas droit/
		);
	});

	it('refuse le même coin écrit d’une lettre et de trois', () => {
		const rectangle = [
			'A = point(1, 1)',
			'B = point(7, 1)',
			'C = point(7, 4)',
			'D = point(1, 4)',
			'polygone(A, B, C, D)'
		];
		expect(() => assertChecks(figure('codes angle droit A', 'codes', rectangle))).not.toThrow();
		expect(() => assertChecks(figure('codes angle droit DAB', 'codes', rectangle))).not.toThrow();
		expect(() =>
			assertChecks(figure('codes angle droit A ; angle droit DAB', 'codes', rectangle))
		).toThrow(/un coin porte un seul code/);
	});
});

describe('verifier: codes — pied d’une hauteur, outil codes', () => {
	const source = figure('codes angle droit AHB', 'codes', HAUTEUR);

	it('nominal : le carré dans le coin AHB', () => {
		expect(judge(source, [droit(H, A, B)]).status).toBe('correct');
		expect(judge(source, [droit(H, B, A)]).status).toBe('correct');
	});

	it('limite : le carré dans le coin AHC est accepté (Q1)', () => {
		expect(judge(source, [droit(H, A, C)]).status).toBe('correct');
	});

	it('limite : AHB et AHC codés tous deux', () => {
		expect(judge(source, [droit(H, A, B), droit(H, A, C)]).status).toBe('correct');
	});

	it('erreur : aucun carré en H', () => {
		expect(judge(source, [])).toEqual({ status: 'empty' });
		expect(judge(source, [arc(H, A, B)])).toEqual({
			status: 'incorrect',
			feedback: codesMissingRightFeedback('AHB')
		});
		expect(codesMissingRightFeedback('AHB')).toBe('L’angle AHB est droit : code-le.');
	});

	it('erreur : un carré dans un coin qui n’est pas droit', () => {
		expect(judge(source, [droit(H, A, B), droit(B)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongRightFeedback('B')
		});
		expect(judge(source, [droit(H, A, B), droit(A, B, H)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongRightFeedback('BAH')
		});
		const withK = figure('codes angle droit AHB', 'codes', AVEC_K);
		expect(judge(withK, [droit(H, A, B), droit(K, A, C)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongRightFeedback('AKC')
		});
		expect(codesWrongRightFeedback('AKC')).toBe('L’angle AKC n’est pas droit : retire son code.');
	});

	it('réponse forgée : un carré en H sans dire le coin, un coin plat, un coin codé deux fois', () => {
		expect(judge(source, [droit(H)]).status).toBe('incorrect');
		expect(judge(source, [droit(H)]).feedback).toBeUndefined();
		expect(judge(source, [droit(H, B, C)])).toEqual({ status: 'incorrect' });
		expect(judge(source, [droit(H, A, B), droit(H, B, A)])).toEqual({ status: 'incorrect' });
	});

	it('la correction pose le carré dans le coin AHB', () => {
		const [check] = checksOf(source) as CodesCheck[];
		const solution = codesSolution(check, constructionShapes(source));
		expect(solution).toEqual([droit(H, A, B)]);
		expect(judge(source, solution).status).toBe('correct');
	});
});

describe('verifier: codes — deux segments perpendiculaires qui se croisent', () => {
	const source = figure('codes angle droit AOC', 'codes', CROIX);

	it('quatre coins en O ; un carré dans n’importe lequel suffit (Q1)', () => {
		expect(
			codesCorners(codesSides(constructionShapes(source))).filter((c) => c.vertex === 'O')
		).toHaveLength(4);
		for (const [p, q] of [
			[X.A, X.C],
			[X.C, X.B],
			[X.B, X.D],
			[X.D, X.A]
		]) {
			expect(judge(source, [droit(X.O, p, q)]).status).toBe('correct');
		}
	});
});

describe('verifier: codes — segments croisés sans être coupés (revue)', () => {
	it('refusé, en disant de couper les segments au point de croisement', () => {
		const pasCoupes = [...CROIX.slice(0, 6), 'segment(C, D)'];
		expect(() => assertChecks(figure('codes angle droit AOC', 'codes', pasCoupes))).toThrow(
			/segment\(O, …\)/
		);
	});
});

describe('verifier: codes — arcs à trois lettres (bissectrice, Q2)', () => {
	const source = figure('codes angle BAD = angle DAC', 'codes', BISSECTRICE);

	it('nominal : un arc dans chaque coin de A', () => {
		expect(judge(source, [arc(T.A, T.B, T.D), arc(T.A, T.D, T.C)]).status).toBe('correct');
	});

	it('erreur : un arc dans un seul coin', () => {
		expect(judge(source, [arc(T.A, T.B, T.D)])).toEqual({
			status: 'incorrect',
			feedback: codesMissingEqualAnglesFeedback('BAD', 'DAC')
		});
		expect(codesMissingEqualAnglesFeedback('BAD', 'DAC')).toBe(
			'Les angles BAD et DAC ont la même mesure : code-les de la même façon.'
		);
	});

	it('erreur : le même arc sur deux coins de mesures différentes', () => {
		expect(judge(source, [arc(T.A, T.B, T.D), arc(T.A, T.D, T.C), arc(T.B, T.A, T.C)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongEqualAnglesFeedback('BAD', 'B')
		});
	});

	it('la correction : un arc dans chaque coin', () => {
		const [check] = checksOf(source) as CodesCheck[];
		const solution = codesSolution(check, constructionShapes(source));
		expect(solution).toEqual([arc(T.A, T.B, T.D), arc(T.A, T.D, T.C)]);
	});
});

describe('verifier: codes — angle à trois lettres, outil noms', () => {
	const source = figure('codes angle droit AHB', 'noms', HAUTEUR);

	it('juste avec les noms de l’auteur, ou B et C échangés (son AHB est le coin droit AHC)', () => {
		expect(judge(source, [nom('A', A), nom('B', B), nom('C', C), nom('H', H)]).status).toBe(
			'correct'
		);
		expect(judge(source, [nom('A', A), nom('C', B), nom('B', C), nom('H', H)]).status).toBe(
			'correct'
		);
	});
});

describe('verifier: codes — réponse à trois coordonnées de coin', () => {
	it('se lit et se réécrit', () => {
		const text = 'droit(3;1;3;6;0;1)|arc(5;6;2;1;5;1;2)|droit(1;2)|arc(1;2;3)';
		expect(serializeCodesAnswer(parseCodesAnswer(text) ?? [])).toBe(text);
	});

	it('refuse une coordonnée hors bornes', () => {
		expect(parseCodesAnswer('droit(3;1;3;6;0;1e9)')).toBeNull();
	});
});
