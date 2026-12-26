/**
 * Juge d'une case « figure » : poser les codes et les noms des sommets (`verifier: codes …`,
 * outil n° 86, chantier `outil-figure-codes`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-figure-codes-progress.md`).
 *
 * Les faits de l'énoncé (« ABC est isocèle en A ») ; avec l'outil noms, les faits doivent
 * être vrais sur le dessin avec les noms de l'élève ; avec l'outil codes, ils doivent être
 * codés, et aucun code ne doit être faux (un code juste en plus est accepté).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	CODES_ORDER_FEEDBACK,
	codesMissingEqualFeedback,
	codesMissingNamesFeedback,
	codesMissingRightFeedback,
	codesNotRightOnFigureFeedback,
	codesSolution,
	codesUnequalOnFigureFeedback,
	codesWrongEqualFeedback,
	codesWrongRightFeedback,
	parseCodesAnswer,
	serializeCodesAnswer,
	type PlacedCode
} from '../codes';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import type { CodesCheck } from '#lib/ubumark/types/construction.ts';

// ============================================================================
// Constantes
// ============================================================================

/** Triangle isocèle en A : A en haut, B en bas à gauche, C en bas à droite */
const ISOCELES = ['A = point(5, 6)', 'B = point(2, 1)', 'C = point(8, 1)', 'polygone(A, B, C)'];
const A = { x: 5, y: 6 };
const B = { x: 2, y: 1 };
const C = { x: 8, y: 1 };

/** Rectangle ABCD (6 × 3), dans l'ordre */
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

function headerOf(source: string) {
	return readConstructionHeader(source);
}

function checksOf(source: string) {
	const { spec, errors } = headerOf(source);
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

// ============================================================================
// Tests
// ============================================================================

describe('verifier: codes — lecture', () => {
	it('lit les égalités et les angles droits', () => {
		const [check] = checksOf(
			figure('codes AB = AC ; angle droit A ; [BC] = [AD] = CD', 'codes', ISOCELES)
		) as CodesCheck[];
		expect(check.equal).toEqual([
			[
				['A', 'B'],
				['A', 'C']
			],
			[
				['B', 'C'],
				['A', 'D'],
				['C', 'D']
			]
		]);
		expect(check.rightAngles).toEqual(['A']);
	});

	it('« angle droit en A » est admis', () => {
		const [check] = checksOf(figure('codes angle droit en A', 'codes', ISOCELES)) as CodesCheck[];
		expect(check.rightAngles).toEqual(['A']);
	});

	it.each([
		['codes', 'faits de l’énoncé'],
		['codes AB', 'illisible'],
		['codes AA = BC', 'deux fois le même sommet'],
		['codes AB = AC ; BA = BC', 'écrit deux fois'],
		['codes angle droit A ; angle droit A', 'écrit deux fois'],
		['codes AB = AC ; BC = CD ; DE = EF ; FG = GH', '3 égalités au plus']
	])('refuse « %s »', (verifier, message) => {
		const { errors } = headerOf(figure(verifier, 'codes', ISOCELES));
		expect(errors.map((e) => e.message).join(' ')).toContain(message);
	});

	it('refuse un autre outil, une autre vérification, et noms / codes ailleurs', () => {
		expect(
			headerOf(figure('codes AB = AC', 'codes, segment', ISOCELES)).errors[0].message
		).toContain('hors de la palette');
		const mixed = [
			'fenetre: 0 ; 10 ; 0 ; 7',
			'outils: codes',
			'verifier: codes AB = AC',
			'verifier: droite_par A ; B',
			'---',
			...ISOCELES
		].join('\n');
		expect(
			headerOf(mixed)
				.errors.map((e) => e.message)
				.join(' ')
		).toContain('ne se mêlent pas');
		expect(
			headerOf(figure('droite_par A ; B', 'droite, noms', ISOCELES)).errors[0].message
		).toContain('ne sert qu’à poser des codes');
	});

	it('sans outils:, la palette est Codes', () => {
		const source = ['fenetre: 0 ; 10 ; 0 ; 7', 'verifier: codes AB = AC', '---', ...ISOCELES].join(
			'\n'
		);
		expect(headerOf(source).spec.tools).toEqual(['codes']);
	});
});

describe('verifier: codes — garde de l’auteur', () => {
	it('accepte des faits vrais sur le dessin', () => {
		expect(() => assertChecks(figure('codes AB = AC', 'noms, codes', ISOCELES))).not.toThrow();
		expect(() =>
			assertChecks(
				figure(
					'codes angle droit A ; angle droit B ; angle droit C ; angle droit D',
					'codes',
					RECTANGLE
				)
			)
		).not.toThrow();
	});

	it.each([
		['codes AB = BC', 'n’ont pas la même longueur'],
		['codes angle droit B', 'n’est pas droit'],
		['codes AB = AD', 'n’est pas un côté tracé'],
		['codes angle droit D', 'n’est pas un sommet tracé']
	])('refuse « %s »', (verifier, message) => {
		expect(() => assertChecks(figure(verifier, 'codes', ISOCELES))).toThrow(
			ConstructionAuthorError
		);
		expect(() => assertChecks(figure(verifier, 'codes', ISOCELES))).toThrow(message);
	});

	it('refuse, avec l’outil noms, un point visible qui n’est pas un sommet', () => {
		expect(() =>
			assertChecks(figure('codes AB = AC', 'noms', [...ISOCELES, 'O = point(5, 3)']))
		).toThrow('n’est pas un sommet');
		expect(() =>
			assertChecks(figure('codes AB = AC', 'codes', [...ISOCELES, 'O = point(5, 3)']))
		).not.toThrow();
	});

	it('refuse un sommet qui ne s’appelle pas d’une lettre, avec l’outil noms', () => {
		const body = ['A = point(5, 6)', 'B = point(2, 1)', 'C1 = point(8, 1)', 'polygone(A, B, C1)'];
		expect(() => assertChecks(figure('codes AB = BA', 'noms', body))).toThrow();
	});
});

describe('verifier: codes — outil codes (noms affichés)', () => {
	const source = figure('codes AB = AC', 'codes', ISOCELES);

	it('nominal : un trait sur [AB] et sur [AC]', () => {
		expect(judge(source, [trait(A, B), trait(C, A)]).status).toBe('correct');
	});

	it('limite : deux traits sur chacun', () => {
		expect(judge(source, [trait(A, B, 2), trait(A, C, 2)]).status).toBe('correct');
	});

	it('vide : « empty »', () => {
		expect(judge(source, '').status).toBe('empty');
	});

	it('erreur : un trait oublié', () => {
		expect(judge(source, [trait(A, B)])).toEqual({
			status: 'incorrect',
			feedback: codesMissingEqualFeedback('AB', 'AC')
		});
	});

	it('erreur : des nombres de traits différents', () => {
		expect(judge(source, [trait(A, B), trait(A, C, 2)]).feedback).toBe(
			codesMissingEqualFeedback('AB', 'AC')
		);
	});

	it('erreur : un petit carré en B', () => {
		expect(judge(source, [trait(A, B), trait(A, C), droit(B)])).toEqual({
			status: 'incorrect',
			feedback: codesWrongRightFeedback('B')
		});
	});

	it('erreur : [BC] codé comme [AB]', () => {
		expect(judge(source, [trait(A, B), trait(A, C), trait(B, C)]).feedback).toBe(
			codesWrongEqualFeedback('AB', 'BC')
		);
	});

	it('erreur : l’angle droit attendu non codé', () => {
		const rectangle = figure(
			'codes angle droit A ; angle droit B ; angle droit C ; angle droit D',
			'codes',
			RECTANGLE
		);
		expect(judge(rectangle, [droit(R.A), droit(R.B), droit(R.C)]).feedback).toBe(
			codesMissingRightFeedback('D')
		);
	});

	it('Q1 : un code juste en plus est accepté (côtés opposés du rectangle)', () => {
		const rectangle = figure(
			'codes angle droit A ; angle droit B ; angle droit C ; angle droit D',
			'codes',
			RECTANGLE
		);
		expect(
			judge(rectangle, [
				droit(R.A),
				droit(R.B),
				droit(R.C),
				droit(R.D),
				trait(R.A, R.B),
				trait(R.C, R.D),
				trait(R.B, R.C, 2),
				trait(R.A, R.D, 2)
			]).status
		).toBe('correct');
	});

	it('une lettre posée sans l’outil noms : réponse forgée', () => {
		expect(judge(source, [trait(A, B), trait(A, C), nom('A', A)])).toEqual({
			status: 'incorrect'
		});
	});

	it('un trait hors d’un côté : réponse forgée', () => {
		expect(judge(source, 'trait(5;6;9;9;1)')).toEqual({ status: 'incorrect' });
	});
});

describe('verifier: codes — outils noms et codes', () => {
	const source = figure('codes AB = AC', 'noms, codes', ISOCELES);

	it('nominal : A en haut, B et C en bas, AB et AC codés', () => {
		expect(
			judge(source, [nom('A', A), nom('B', B), nom('C', C), trait(A, B), trait(A, C)]).status
		).toBe('correct');
	});

	it('limite : B et C échangés', () => {
		expect(
			judge(source, [nom('A', A), nom('C', B), nom('B', C), trait(A, B), trait(A, C)]).status
		).toBe('correct');
	});

	it('erreur : A en bas à gauche, AB = AC faux sur le dessin', () => {
		// A en (2, 1), B en (5, 6), C en (8, 1) : AB ≠ AC
		expect(
			judge(source, [nom('B', A), nom('A', B), nom('C', C), trait(A, B), trait(B, C)])
		).toEqual({ status: 'incorrect', feedback: codesUnequalOnFigureFeedback('AB', 'AC') });
	});

	it('erreur : une lettre manque', () => {
		expect(judge(source, [nom('A', A), nom('B', B), trait(A, B), trait(A, C)]).feedback).toBe(
			codesMissingNamesFeedback
		);
	});

	it('une lettre posée deux fois : réponse forgée', () => {
		expect(judge(source, [nom('A', A), nom('A', B), nom('C', C)]).status).toBe('incorrect');
	});

	it('messages dans les lettres de l’élève', () => {
		// B et C échangés, [AB] de l'élève = [AC] de l'auteur : un seul trait sur ce côté
		expect(judge(source, [nom('A', A), nom('C', B), nom('B', C), trait(A, C)]).feedback).toBe(
			codesMissingEqualFeedback('AB', 'AC')
		);
	});
});

describe('verifier: codes — outil noms seul (codes déjà posés)', () => {
	const source = figure('codes AB = BC = CD = AD ; angle droit A', 'noms', [
		'A = point(1, 1)',
		'B = point(4, 1)',
		'C = point(4, 4)',
		'D = point(1, 4)',
		'polygone(A, B, C, D)'
	]);
	const S = { A: { x: 1, y: 1 }, B: { x: 4, y: 1 }, C: { x: 4, y: 4 }, D: { x: 1, y: 4 } };

	it('nominal : les sommets nommés en tournant, dans un sens ou dans l’autre', () => {
		expect(judge(source, [nom('A', S.A), nom('B', S.B), nom('C', S.C), nom('D', S.D)]).status).toBe(
			'correct'
		);
		expect(judge(source, [nom('A', S.C), nom('B', S.B), nom('C', S.A), nom('D', S.D)]).status).toBe(
			'correct'
		);
	});

	it('erreur : les sommets nommés en croix', () => {
		expect(judge(source, [nom('A', S.A), nom('C', S.B), nom('B', S.C), nom('D', S.D)])).toEqual({
			status: 'incorrect',
			feedback: CODES_ORDER_FEEDBACK
		});
	});

	it('un code posé sans l’outil codes : réponse forgée', () => {
		expect(
			judge(source, [nom('A', S.A), nom('B', S.B), nom('C', S.C), nom('D', S.D), droit(S.A)]).status
		).toBe('incorrect');
	});
});

describe('verifier: codes — diagonales tracées (revue)', () => {
	const source = figure('codes AC = BD', 'noms', [...RECTANGLE, 'segment(A, C)', 'segment(B, D)']);

	it('noms en croix : faux, même si toutes les paires sont reliées', () => {
		// L'élève tourne A, C, B, D : son [AC] et son [BD] sont deux côtés opposés égaux
		expect(judge(source, [nom('A', R.A), nom('C', R.B), nom('B', R.C), nom('D', R.D)])).toEqual({
			status: 'incorrect',
			feedback: CODES_ORDER_FEEDBACK
		});
	});

	it('noms dans l’ordre : juste', () => {
		expect(judge(source, [nom('C', R.A), nom('D', R.B), nom('A', R.C), nom('B', R.D)]).status).toBe(
			'correct'
		);
	});
});

describe('verifier: codes — angle droit et noms', () => {
	it('erreur : l’angle droit de l’énoncé n’est pas au sommet nommé', () => {
		const source = figure('codes angle droit A', 'noms', [
			'A = point(1, 1)',
			'B = point(6, 1)',
			'C = point(1, 5)',
			'polygone(A, B, C)'
		]);
		expect(
			judge(source, [nom('B', { x: 1, y: 1 }), nom('A', { x: 6, y: 1 }), nom('C', { x: 1, y: 5 })])
		).toEqual({ status: 'incorrect', feedback: codesNotRightOnFigureFeedback('A') });
	});
});

describe('réponse et correction', () => {
	it('se relit telle qu’écrite', () => {
		const placed = [nom('A', A), trait(A, B, 3), droit(C)];
		expect(parseCodesAnswer(serializeCodesAnswer(placed))).toEqual(placed);
	});

	it.each(['trait(1;2;3;4;5)', 'nom(a;1;2)', 'cercle(1;2;3;4)', 'x'.repeat(5000)])(
		'illisible : %s',
		(value) => {
			expect(parseCodesAnswer(value)).toBeNull();
		}
	);

	it.each(['noms', 'codes', 'noms, codes'])(
		'la correction est jugée juste (outils: %s)',
		(tools) => {
			const source = figure('codes AB = AC ; angle droit A', tools, [
				'A = point(1, 1)',
				'B = point(5, 1)',
				'C = point(1, 5)',
				'polygone(A, B, C)'
			]);
			const [check] = checksOf(source) as CodesCheck[];
			expect(judge(source, codesSolution(check, constructionShapes(source))).status).toBe(
				'correct'
			);
		}
	);

	it('un côté ou un coin posé deux fois : réponse forgée', () => {
		const source = figure('codes AB = AC', 'codes', ISOCELES);
		expect(judge(source, [trait(A, B, 2), trait(A, C), trait(A, B)]).status).toBe('incorrect');
		expect(judge(source, [trait(A, B), trait(A, C), droit(A), droit(A)]).status).toBe('incorrect');
	});

	it('la correction est jugée juste', () => {
		const source = figure('codes AB = AC ; angle droit A', 'noms, codes', [
			'A = point(1, 1)',
			'B = point(5, 1)',
			'C = point(1, 5)',
			'polygone(A, B, C)'
		]);
		const [check] = checksOf(source) as CodesCheck[];
		const solution = codesSolution(check, constructionShapes(source));
		expect(judge(source, solution).status).toBe('correct');
	});
});
