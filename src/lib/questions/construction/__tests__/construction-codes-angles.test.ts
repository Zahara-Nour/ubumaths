/**
 * Juge d'une case « figure » : coder des angles égaux (`verifier: codes … ; angle B = angle C`,
 * outil n° 91, chantier `outil-codes-angles`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-codes-angles-progress.md`).
 *
 * Même nombre de petits arcs = même mesure ; chaque égalité de l'énoncé est codée, aucun code
 * n'est faux, un code juste en plus est accepté. Un coin porte un seul code : le carré ou des
 * arcs (Q1). Deux angles droits égaux codés d'arcs : juste (Q2).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	codesMissingEqualAnglesFeedback,
	codesSquaresNotArcsFeedback,
	codesSolution,
	codesUnequalAnglesOnFigureFeedback,
	codesWrongEqualAnglesFeedback,
	parseCodesAnswer,
	serializeCodesAnswer,
	type PlacedCode
} from '../codes';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import { codesText, type CodesCheck } from '#lib/ubumark/types/construction.ts';

// ============================================================================
// Constantes
// ============================================================================

/** Triangle isocèle en A : A en haut, B en bas à gauche, C en bas à droite */
const ISOCELES = ['A = point(5, 6)', 'B = point(2, 1)', 'C = point(8, 1)', 'polygone(A, B, C)'];
const A = { x: 5, y: 6 };
const B = { x: 2, y: 1 };
const C = { x: 8, y: 1 };

/** Losange ABCD : A à gauche, B en bas, C à droite, D en haut */
const LOSANGE = [
	'A = point(1, 3)',
	'B = point(5, 1)',
	'C = point(9, 3)',
	'D = point(5, 5)',
	'polygone(A, B, C, D)'
];
const L = { A: { x: 1, y: 3 }, B: { x: 5, y: 1 }, C: { x: 9, y: 3 }, D: { x: 5, y: 5 } };

/** Rectangle ABCD (6 × 3) */
const RECTANGLE = [
	'A = point(1, 1)',
	'B = point(7, 1)',
	'C = point(7, 4)',
	'D = point(1, 4)',
	'polygone(A, B, C, D)'
];
const R = { A: { x: 1, y: 1 }, B: { x: 7, y: 1 }, C: { x: 7, y: 4 }, D: { x: 1, y: 4 } };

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

const nom = (letter: string, p: { x: number; y: number }): PlacedCode => ({
	kind: 'nom',
	letter,
	...p
});
const trait = (
	p: { x: number; y: number },
	q: { x: number; y: number },
	count: 1 | 2 | 3 = 1
): PlacedCode => ({ kind: 'trait', x1: p.x, y1: p.y, x2: q.x, y2: q.y, count });
const droit = (p: { x: number; y: number }): PlacedCode => ({ kind: 'droit', ...p });
const arc = (p: { x: number; y: number }, count: 1 | 2 | 3 = 1): PlacedCode => ({
	kind: 'arc',
	...p,
	count
});

// ============================================================================
// Tests
// ============================================================================

describe('verifier: codes — angles égaux, lecture', () => {
	it('lit « angle B = angle C » et « angle A = angle B = angle C »', () => {
		const [check] = checksOf(
			figure('codes AB = AC ; angle B = angle C', 'codes', ISOCELES)
		) as CodesCheck[];
		expect(check.equalAngles).toEqual([['B', 'C']]);
		const [three] = checksOf(
			figure('codes angle A = angle B = angle C', 'codes', ISOCELES)
		) as CodesCheck[];
		expect(three.equalAngles).toEqual([['A', 'B', 'C']]);
	});

	it('« angle en B » est admis', () => {
		const [check] = checksOf(
			figure('codes angle en B = angle en C', 'codes', ISOCELES)
		) as CodesCheck[];
		expect(check.equalAngles).toEqual([['B', 'C']]);
	});

	it('se réécrit tel quel dans les messages à l’auteur', () => {
		const [check] = checksOf(
			figure('codes AB = AC ; angle B = angle C ; angle droit A', 'codes', ISOCELES)
		) as CodesCheck[];
		expect(codesText(check)).toBe('codes AB = AC ; angle B = angle C ; angle droit A');
	});

	it('refuse un angle seul, un angle écrit deux fois, plus de trois égalités', () => {
		expect(headerErrors(figure('codes angle B', 'codes', ISOCELES))).not.toEqual([]);
		expect(headerErrors(figure('codes angle B = angle B', 'codes', ISOCELES))).not.toEqual([]);
		expect(
			headerErrors(figure('codes angle B = angle C ; angle C = angle A', 'codes', ISOCELES))
		).not.toEqual([]);
		expect(
			headerErrors(
				figure(
					'codes angle A = angle B ; angle C = angle D ; angle E = angle F ; angle G = angle H',
					'codes',
					ISOCELES
				)
			)
		).not.toEqual([]);
	});
});

describe('verifier: codes — angles égaux, garde de l’auteur', () => {
	it('accepte une égalité vraie sur le dessin', () => {
		expect(() => assertChecks(figure('codes angle B = angle C', 'codes', ISOCELES))).not.toThrow();
	});

	it('refuse une égalité fausse sur le dessin', () => {
		expect(() => assertChecks(figure('codes angle A = angle B', 'codes', ISOCELES))).toThrow(
			ConstructionAuthorError
		);
	});

	it('refuse un sommet qui n’est pas un coin de deux côtés', () => {
		expect(() => assertChecks(figure('codes angle B = angle E', 'codes', ISOCELES))).toThrow(
			ConstructionAuthorError
		);
	});
});

describe('verifier: codes — angles égaux, outil codes', () => {
	const source = figure('codes AB = AC ; angle B = angle C', 'codes', ISOCELES);

	it('nominal : un trait sur [AB] et [AC], un arc en B et en C', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(B), arc(C)]).status).toBe('correct');
	});

	it('limite : deux arcs en B et en C', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(B, 2), arc(C, 2)]).status).toBe('correct');
	});

	it('erreur : un arc en B seulement', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(B)])).toEqual({
			status: 'incorrect',
			feedback: codesMissingEqualAnglesFeedback('B', 'C')
		});
	});

	it('erreur : des nombres d’arcs différents en B et en C', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(B), arc(C, 2)]).feedback).toBe(
			codesMissingEqualAnglesFeedback('B', 'C')
		);
	});

	it('erreur : l’angle en A codé comme ceux en B et en C', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(A), arc(B), arc(C)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongEqualAnglesFeedback('A', 'B')
		});
	});

	it('losange : un arc en A et en C, deux en B et en D ; un arc partout est faux', () => {
		const losange = figure('codes angle A = angle C ; angle B = angle D', 'codes', LOSANGE);
		expect(judge(losange, [arc(L.A), arc(L.C), arc(L.B, 2), arc(L.D, 2)]).status).toBe('correct');
		expect(judge(losange, [arc(L.A), arc(L.B), arc(L.C), arc(L.D)]).feedback).toBe(
			codesWrongEqualAnglesFeedback('A', 'B')
		);
	});

	it('Q1 : un arc juste en plus est accepté', () => {
		const sans = figure('codes AB = AC', 'codes', ISOCELES);
		expect(judge(sans, [trait(A, B), trait(A, C), arc(B), arc(C)]).status).toBe('correct');
	});

	it('Q2 : deux angles droits égaux codés d’arcs, quand l’énoncé dit seulement leur égalité', () => {
		const rectangle = figure('codes angle A = angle B', 'codes', RECTANGLE);
		expect(judge(rectangle, [arc(R.A), arc(R.B)]).status).toBe('correct');
		expect(judge(rectangle, [droit(R.A), droit(R.B)]).feedback).toBe(
			codesSquaresNotArcsFeedback('A', 'B')
		);
	});

	it('Q2 : un angle droit de l’énoncé ne va pas dans une égalité d’angles (un code par coin)', () => {
		expect(
			headerErrors(figure('codes angle droit A ; angle A = angle B', 'codes', RECTANGLE))
		).not.toEqual([]);
	});

	it('Q2 : « angle droit A » demande le carré, pas un arc', () => {
		const rectangle = figure('codes angle droit A', 'codes', RECTANGLE);
		expect(judge(rectangle, [arc(R.A)]).status).toBe('incorrect');
	});

	it('un coin qui porte le carré et des arcs : réponse forgée', () => {
		expect(judge(source, [trait(A, B), trait(A, C), arc(B), arc(C), droit(B)])).toEqual({
			status: 'incorrect'
		});
	});

	it('un arc sans l’outil codes : réponse forgée', () => {
		const noms = figure('codes angle B = angle C', 'noms', ISOCELES);
		expect(judge(noms, [nom('A', A), nom('B', B), nom('C', C), arc(B)])).toEqual({
			status: 'incorrect'
		});
	});
});

describe('verifier: codes — angles égaux, outil noms', () => {
	const source = figure('codes angle B = angle C', 'noms, codes', ISOCELES);

	it('limite : B et C échangés', () => {
		expect(judge(source, [nom('A', A), nom('C', B), nom('B', C), arc(B), arc(C)]).status).toBe(
			'correct'
		);
	});

	it('erreur : A nommé en bas, l’égalité est fausse sur son dessin', () => {
		expect(judge(source, [nom('B', A), nom('A', B), nom('C', C), arc(A), arc(C)]).feedback).toBe(
			codesUnequalAnglesOnFigureFeedback('B', 'C')
		);
	});
});

describe('angles égaux — code faux avec les lettres de l’élève (revue)', () => {
	it('B et C échangés : le message dit ses lettres', () => {
		const source = figure('codes angle B = angle C', 'noms, codes', ISOCELES);
		// L'élève appelle C le sommet en bas à gauche, B celui en bas à droite ; il code A comme C
		expect(
			judge(source, [nom('A', A), nom('C', B), nom('B', C), arc(A), arc(B), arc(C)]).feedback
		).toBe(codesWrongEqualAnglesFeedback('A', 'C'));
	});
});

describe('angles égaux — réponse et correction', () => {
	it('se relit telle qu’écrite', () => {
		const placed = [arc(A, 3), droit(B), arc(C)];
		expect(parseCodesAnswer(serializeCodesAnswer(placed))).toEqual(placed);
	});

	it.each(['arc(1;2;4)', 'arc(1;2)', 'arc(1;2;0)'])('illisible : %s', (value) => {
		expect(parseCodesAnswer(value)).toBeNull();
	});

	it.each(['codes', 'noms, codes'])('la correction est jugée juste (outils: %s)', (tools) => {
		const source = figure(
			'codes angle A = angle C ; angle B = angle D ; AB = BC = CD = DA',
			tools,
			LOSANGE
		);
		const [check] = checksOf(source) as CodesCheck[];
		expect(judge(source, codesSolution(check, constructionShapes(source))).status).toBe('correct');
	});
});
