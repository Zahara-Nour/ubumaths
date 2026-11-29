/**
 * Juge d'une case « figure » : coder la construction d'un symétrique (`verifier: codes
 * symetrique A ; B par d`, outil n° 94, chantier `outil-codes-symetrique`, phase 0 validée par
 * David le 2026-11-29, `docs/wip/outil-codes-symetrique-progress.md`).
 *
 * La figure est donnée (Q1) : l'axe, A, A' et [AA']. L'élève code le petit carré au pied de
 * [AA'] sur l'axe et le même nombre de traits sur ses deux moitiés. Deux paires à la même
 * distance de l'axe codées pareil : juste (Q2). La ligne est seule (Q3).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	codesCorners,
	codesMissingFootRightFeedback,
	codesMissingHalvesFeedback,
	codesSides,
	codesSolution,
	codesWrongEqualFeedback,
	codesWrongEqualSidesFeedback,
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

/** Axe vertical x = 5 ; A à 3 de l'axe, B à 2 */
const AXE = ['P = point(5, 0, visible=faux)', 'Q = point(5, 7, visible=faux)', 'd = droite(P, Q)'];
const DEUX = [
	...AXE,
	'A = point(2, 5)',
	"A' = point(8, 5)",
	'B = point(3, 2)',
	"B' = point(7, 2)",
	'segment(A, A\', trait="pointilles")',
	'segment(B, B\', trait="pointilles")'
];
const A = { x: 2, y: 5 };
const A1 = { x: 8, y: 5 };
const HA = { x: 5, y: 5 };
const B = { x: 3, y: 2 };
const B1 = { x: 7, y: 2 };
const HB = { x: 5, y: 2 };
/** Un point de l'axe au-dessus et au-dessous d'un pied (un côté du coin) */
const up = (h: Point) => ({ x: h.x, y: h.y + 1 });

/** B à la même distance de l'axe que A */
const MEME_DISTANCE = [
	...AXE,
	'A = point(2, 5)',
	"A' = point(8, 5)",
	'B = point(2, 2)',
	"B' = point(8, 2)",
	"segment(A, A')",
	"segment(B, B')"
];

/** Axe oblique y = x : A(1 ; 4), A'(4 ; 1), pied (2,5 ; 2,5) */
const OBLIQUE = [
	'P = point(0, 0, visible=faux)',
	'Q = point(6, 6, visible=faux)',
	'd = droite(P, Q)',
	'A = point(1, 4)',
	"A' = point(4, 1)",
	"segment(A, A')"
];

// ============================================================================
// Functions
// ============================================================================

function figure(verifier: string, body: string[], tools = 'codes'): string {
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

const trait = (p: Point, q: Point, count: 1 | 2 | 3 = 1): PlacedCode => ({
	kind: 'trait',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y,
	count
});
/** Carré au pied h, dans le coin entre p et l'axe vers le haut */
const pied = (h: Point, p: Point): PlacedCode => ({ kind: 'droit', ...h, rays: [p, up(h)] });

// ============================================================================
// Tests
// ============================================================================

const SOURCE = figure('codes symetrique A ; B par d', DEUX);

describe('verifier: codes symetrique — lecture', () => {
	it('lit les points et l’axe, et se réécrit tel quel', () => {
		const [check] = checksOf(SOURCE) as CodesCheck[];
		expect(check.symmetric).toEqual({ points: ['A', 'B'], by: 'd' });
		expect(check.equal).toEqual([]);
		expect(codesText(check)).toBe('codes symetrique A ; B par d');
	});

	it('admet « symétrique » accentué et un seul point', () => {
		const [check] = checksOf(figure('codes symétrique A par d', DEUX)) as CodesCheck[];
		expect(check.symmetric).toEqual({ points: ['A'], by: 'd' });
	});

	it('refuse un point répété, plus de trois points, un mélange avec d’autres faits (Q3)', () => {
		expect(headerErrors(figure('codes symetrique A ; A par d', DEUX))).not.toEqual([]);
		expect(headerErrors(figure('codes symetrique A ; B ; C ; D par d', DEUX))).not.toEqual([]);
		expect(headerErrors(figure('codes AB = AC ; symetrique A par d', DEUX))).not.toEqual([]);
		expect(headerErrors(figure('codes symetrique A par', DEUX))).not.toEqual([]);
	});

	it('refuse l’outil noms : les noms sont donnés', () => {
		expect(headerErrors(figure('codes symetrique A par d', DEUX, 'noms, codes'))).not.toEqual([]);
	});
});

describe('verifier: codes symetrique — garde de l’auteur', () => {
	it('accepte la figure juste', () => {
		expect(() => assertChecks(SOURCE)).not.toThrow();
	});

	it('refuse un axe inconnu, [AA’] non tracé, A’ mal placé, un point sur l’axe', () => {
		expect(() => assertChecks(figure('codes symetrique A par e', DEUX))).toThrow(
			ConstructionAuthorError
		);
		const sansSegment = DEUX.filter((line) => !line.startsWith("segment(A, A'"));
		expect(() => assertChecks(figure('codes symetrique A par d', sansSegment))).toThrow(
			/segment\(A, A'\)/
		);
		const malPlace = DEUX.map((line) => (line === "A' = point(8, 5)" ? "A' = point(8, 4)" : line));
		expect(() => assertChecks(figure('codes symetrique A par d', malPlace))).toThrow(
			/n’est pas le symétrique/
		);
		const surAxe = [
			...AXE,
			'A = point(5, 3)',
			"A' = point(5, 3.0000001)",
			'C = point(1, 1)',
			"segment(A, A')",
			'segment(A, C)'
		];
		expect(() => assertChecks(figure('codes symetrique A par d', surAxe))).toThrow(
			ConstructionAuthorError
		);
	});
});

describe('verifier: codes symetrique — garde, suites de la revue', () => {
	it('refuse deux [PP’] de même pied (superposés), d’un côté ou de part et d’autre', () => {
		for (const [b, b1] of [
			['4', '6'],
			['6', '4']
		]) {
			const body = [
				...AXE,
				'A = point(2, 5)',
				"A' = point(8, 5)",
				`B = point(${b}, 5)`,
				`B' = point(${b1}, 5)`,
				"segment(A, A')",
				"segment(B, B')"
			];
			expect(() => assertChecks(figure('codes symetrique A ; B par d', body))).toThrow(/même pied/);
		}
	});

	it('refuse un axe segment ou demi-droite', () => {
		const corps = DEUX.slice(3);
		const segment = ['P = point(5, 0)', 'Q = point(5, 3)', 'd = segment(P, Q)', ...corps];
		expect(() => assertChecks(figure('codes symetrique A par d', segment))).toThrow(
			/doit être une droite/
		);
		const ray = ['P = point(5, 6)', 'Q = point(5, 7)', 'd = demidroite(P, Q)', ...corps];
		expect(() => assertChecks(figure('codes symetrique A par d', ray))).toThrow(
			ConstructionAuthorError
		);
	});

	it('refuse un sommet tracé au pied', () => {
		const body = [...DEUX, 'E = point(5, 5)', 'F = point(1, 1)', 'segment(E, F)'];
		expect(() => assertChecks(figure('codes symetrique A par d', body))).toThrow(/au pied/);
	});
});

describe('verifier: codes symetrique — côtés et coins', () => {
	it('[AA’] se code en deux moitiés ; l’axe ne se code pas ; quatre coins droits au pied', () => {
		const [check] = checksOf(SOURCE) as CodesCheck[];
		const sides = codesSides(constructionShapes(SOURCE), check);
		expect(sides.filter((s) => s.half === 'A')).toHaveLength(2);
		expect(sides.some((s) => !s.axis && !s.half)).toBe(false);
		const atFoot = codesCorners(sides).filter((c) => c.at.x === HA.x && c.at.y === HA.y);
		expect(atFoot).toHaveLength(4);
		expect(atFoot.every((c) => Math.abs(c.degrees - 90) < 1e-9)).toBe(true);
	});
});

describe('verifier: codes symetrique — juge', () => {
	it('nominal : carré au pied et un trait sur chaque moitié, puis deux pour B → juste', () => {
		expect(
			judge(SOURCE, [
				pied(HA, A),
				trait(A, HA),
				trait(HA, A1),
				pied(HB, B1),
				trait(B, HB, 2),
				trait(HB, B1, 2)
			])
		).toEqual({ status: 'correct' });
	});

	it('le carré de n’importe quel coin du pied suffit', () => {
		const source = figure('codes symetrique A par d', DEUX);
		const autreCoin: PlacedCode = { kind: 'droit', ...HA, rays: [A1, { x: 5, y: 4 }] };
		expect(judge(source, [autreCoin, trait(A, HA), trait(HA, A1)])).toEqual({
			status: 'correct'
		});
	});

	it('axe oblique : même chose', () => {
		const source = figure('codes symetrique A par d', OBLIQUE);
		const H = { x: 2.5, y: 2.5 };
		const corner: PlacedCode = { kind: 'droit', ...H, rays: [A, { x: 3.5, y: 3.5 }] };
		const a = { x: 1, y: 4 };
		const a1 = { x: 4, y: 1 };
		expect(
			judge(source, [{ ...corner, rays: [a, { x: 3.5, y: 3.5 }] }, trait(a, H), trait(H, a1)])
		).toEqual({ status: 'correct' });
	});

	it('un trait sur une seule moitié → les deux moitiés ont la même longueur', () => {
		expect(
			judge(SOURCE, [pied(HA, A), trait(A, HA), pied(HB, B), trait(B, HB, 2), trait(HB, B1, 2)])
		).toEqual({ status: 'incorrect', feedback: codesMissingHalvesFeedback('A') });
	});

	it('pas de carré au pied → code l’angle droit', () => {
		expect(
			judge(SOURCE, [trait(A, HA), trait(HA, A1), pied(HB, B), trait(B, HB, 2), trait(HB, B1, 2)])
		).toEqual({ status: 'incorrect', feedback: codesMissingFootRightFeedback('A') });
	});

	it('le même code pour A et B, à des distances différentes → faux, dit avec les moitiés', () => {
		const verdict = judge(SOURCE, [
			pied(HA, A),
			trait(A, HA),
			trait(HA, A1),
			pied(HB, B),
			trait(B, HB),
			trait(HB, B1)
		]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toMatch(/^La moitié de \[(AA'|BB')\] et la moitié de \[(AA'|BB')\]/);
	});

	it('le même code pour deux paires à la même distance → juste (Q2)', () => {
		const source = figure('codes symetrique A ; B par d', MEME_DISTANCE);
		const b = { x: 2, y: 2 };
		const b1 = { x: 8, y: 2 };
		expect(
			judge(source, [
				pied(HA, A),
				trait(A, HA),
				trait(HA, A1),
				pied(HB, b),
				trait(b, HB),
				trait(HB, b1)
			])
		).toEqual({ status: 'correct' });
	});

	it('un trait sur l’axe (ses bouts ne sont pas des sommets) : réponse forgée', () => {
		expect(
			judge(figure('codes symetrique A par d', DEUX), [
				pied(HA, A),
				trait(A, HA),
				trait(HA, A1),
				trait(HA, up(HA))
			])
		).toEqual({ status: 'incorrect' });
	});

	it('rien posé → vide', () => {
		expect(judge(SOURCE, '')).toEqual({ status: 'empty' });
	});

	it('la correction est jugée juste', () => {
		const [check] = checksOf(SOURCE) as CodesCheck[];
		const solution = codesSolution(check, constructionShapes(SOURCE));
		expect(judge(SOURCE, solution)).toEqual({ status: 'correct' });
	});
});

describe('verifier: codes — message des côtés inégaux', () => {
	it('garde l’ancien message pour deux côtés', () => {
		expect(codesWrongEqualFeedback('AB', 'AC')).toBe(codesWrongEqualSidesFeedback('[AB]', '[AC]'));
		expect(codesWrongEqualFeedback('AB', 'AC')).toBe(
			'[AB] et [AC] n’ont pas la même longueur : ne les code pas de la même façon.'
		);
	});
});
