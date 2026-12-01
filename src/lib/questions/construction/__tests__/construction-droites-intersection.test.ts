/**
 * Plusieurs droites à construire et leur point d'intersection (outil n° 99, chantier
 * `outil-figure-composee-plus`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-figure-composee-plus-progress.md` § 1).
 *
 * `droite m = mediatrice(A, B)` devient une étape d'une figure composée ; le point
 * `point O = intersection(m, m')` reprend les droites des étapes d'avant par leur nom.
 * Papier uni seulement. Verdict : la première étape fausse, « Étape n : … ».
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import { LINE_EYEBALLED_FEEDBACK } from '../line';
import { POINT_EYEBALLED_FEEDBACK, POINT_NOT_IN_PLACE_FEEDBACK } from '../point';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import { perpendicularThrough, rulerGraduation, isStraight } from '../instruments';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import { isCompositeFigure } from '#lib/ubumark/types/construction.ts';

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function errorsOf(source: string): string[] {
	return readConstructionHeader(source).errors.map((e) => e.message);
}

function judge(source: string, objects: DrawnObject[]) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeConstructionAnswer(objects),
		constructionShapes(source),
		constructionExpected(source),
		source
	);
}

function assertChecks(source: string) {
	assertConstructionChecks(
		checksOf(source),
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source),
		source
	);
}

const droite = (x1: number, y1: number, x2: number, y2: number): DrawnObject => ({
	kind: 'droite',
	x1,
	y1,
	x2,
	y2
});
const cercle = (cx: number, cy: number, x: number, y: number): DrawnObject => ({
	kind: 'cercle',
	cx,
	cy,
	x,
	y
});
const point = (x: number, y: number): DrawnObject => ({ kind: 'point', x, y });

// Triangle ABC rectangle en A : A(3 ; 3), B(7 ; 3), C(3 ; 7). Médiatrices : de [AB] x = 5,
// de [AC] y = 5, de [BC] y = x ; elles se coupent en O(5 ; 5).
const BODY = [
	'A = point(3, 3)',
	'B = point(7, 3)',
	'C = point(3, 7)',
	'a = segment(A, B)',
	'b = segment(A, C)',
	'c = segment(B, C)'
];
const TOOLS = 'outils: droite, compas, point';

function figure(steps: string[], header: string[] = [TOOLS]): string {
	return [
		'fenetre: 0 ; 10 ; 0 ; 10',
		...header,
		...steps.map((s) => `verifier: ${s}`),
		'---',
		...BODY
	].join('\n');
}

const TWO = figure([
	'droite m = mediatrice(A, B)',
	"droite m' = mediatrice(A, C)",
	"point O = intersection(m, m')"
]);
const THREE = figure([
	'droite m = mediatrice(A, B)',
	"droite m' = mediatrice(A, C)",
	"droite m'' = mediatrice(B, C)",
	"point O = intersection(m, m')"
]);

// Médiatrice de [AB] au compas : cercles de rayon 3 en A et B, coupés en (5 ; 3 ± √5)
const R5 = Math.sqrt(5);
const MEDIATRICE_AB = [cercle(3, 3, 6, 3), cercle(7, 3, 4, 3), droite(5, 3 - R5, 5, 3 + R5)];
// Médiatrice de [AC] : cercles de rayon 3 en A et C, coupés en (3 ± √5 ; 5)
const MEDIATRICE_AC = [cercle(3, 3, 3, 6), cercle(3, 7, 3, 4), droite(3 - R5, 5, 3 + R5, 5)];
// Médiatrice de [BC] : cercles de rayon 5 en B et C, coupés en (5 ± d ; 5 ± d), d = √(17/2)
const D = Math.sqrt(17 / 2);
const MEDIATRICE_BC = [cercle(7, 3, 12, 3), cercle(3, 7, 8, 7), droite(5 - D, 5 - D, 5 + D, 5 + D)];

describe('outil n° 99 : plusieurs droites et leur point d’intersection', () => {
	it('deux médiatrices et leur croisement forment une figure composée', () => {
		expect(isCompositeFigure(checksOf(TWO))).toBe(true);
		expect(() => assertChecks(TWO)).not.toThrow();
	});

	it('nominal : les deux médiatrices construites, O marqué à leur croisement', () => {
		expect(judge(TWO, [...MEDIATRICE_AB, ...MEDIATRICE_AC, point(5, 5)])).toEqual({
			status: 'correct'
		});
	});

	it('l’ordre des tracés ne compte pas', () => {
		expect(judge(TWO, [...MEDIATRICE_AC, point(5, 5), ...MEDIATRICE_AB])).toEqual({
			status: 'correct'
		});
	});

	it('trois médiatrices concourantes : la troisième est une étape jugée', () => {
		expect(() => assertChecks(THREE)).not.toThrow();
		expect(
			judge(THREE, [...MEDIATRICE_AB, ...MEDIATRICE_AC, ...MEDIATRICE_BC, point(5, 5)])
		).toEqual({ status: 'correct' });
		// Sans la troisième : « Étape 3 : … »
		const verdict = judge(THREE, [...MEDIATRICE_AB, ...MEDIATRICE_AC, point(5, 5)]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toMatch(/^Étape 3 : /);
	});

	it('la seconde médiatrice tracée à l’œil : « Étape 2 : … »', () => {
		expect(judge(TWO, [...MEDIATRICE_AB, droite(0, 5, 10, 5), point(5, 5)])).toEqual({
			status: 'incorrect',
			feedback: `Étape 2 : ${LINE_EYEBALLED_FEEDBACK}`
		});
	});

	it('la première médiatrice manque : « Étape 1 : … »', () => {
		const verdict = judge(TWO, [...MEDIATRICE_AC, point(5, 5)]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toMatch(/^Étape 1 : /);
	});

	it('O posé à l’œil, sur aucun croisement : « Étape 3 : … »', () => {
		expect(judge(TWO, [...MEDIATRICE_AB, ...MEDIATRICE_AC, point(5.6, 5.6)])).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${POINT_EYEBALLED_FEEDBACK}`
		});
	});

	it('O marqué au croisement d’une médiatrice et d’un cercle : pas à sa place', () => {
		// x = 5 coupe le cercle de centre A de rayon 3 en (5 ; 3 + √5)
		expect(judge(TWO, [...MEDIATRICE_AB, ...MEDIATRICE_AC, point(5, 3 + R5)])).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${POINT_NOT_IN_PLACE_FEEDBACK}`
		});
	});

	it('l’expression écrite en entier se lit aussi', () => {
		const source = figure([
			'droite m = mediatrice(A, B)',
			"droite m' = mediatrice(A, C)",
			'point O = intersection(mediatrice(A, B), mediatrice(A, C))'
		]);
		expect(() => assertChecks(source)).not.toThrow();
		expect(judge(source, [...MEDIATRICE_AB, ...MEDIATRICE_AC, point(5, 5)])).toEqual({
			status: 'correct'
		});
	});
});

describe('outil n° 99 : refus à la publication', () => {
	it('le point nomme une droite d’une étape d’après', () => {
		const source = figure([
			'droite m = mediatrice(A, B)',
			"point O = intersection(m, m')",
			"droite m' = mediatrice(A, C)"
		]);
		expect(errorsOf(source).join(' ; ')).toContain(
			"point O : la droite m' est construite à une étape d’après"
		);
	});

	it('deux droites qui sont la même droite', () => {
		const source = figure([
			'droite m = mediatrice(A, B)',
			"droite m' = mediatrice(B, A)",
			"point O = intersection(m, m')"
		]);
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
	});

	it('deux étapes nommées pareil', () => {
		const source = figure([
			'droite m = mediatrice(A, B)',
			'droite m = mediatrice(A, C)',
			'point O = intersection(m, m)'
		]);
		expect(errorsOf(source).join(' ; ')).toContain('deux étapes nommées m');
	});

	it('papier uni seulement', () => {
		const source = figure(
			[
				'droite m = mediatrice(A, B)',
				"droite m' = mediatrice(A, C)",
				"point O = intersection(m, m')"
			],
			['grille: 1', TOOLS]
		);
		expect(errorsOf(source).join(' ; ')).toContain(
			'une figure composée se construit sur papier uni'
		);
	});

	// Outil n° 98 : le triangle à construire est devenu une étape d'une figure composée
	it('une droite mêlée à un triangle à construire : un programme de construction', () => {
		const source = figure(
			['droite m = mediatrice(A, B)', 'triangle ABD : AD = 4 cm ; BD = 5 cm'],
			['outils: droite, compas, segment, regle']
		);
		expect(errorsOf(source)).toEqual([]);
		expect(isCompositeFigure(checksOf(source))).toBe(true);
	});
});

// Revue de code (2026-11-29) : un cas rouge par constat
describe('outil n° 99 : revue', () => {
	// [AB] : A(3 ; 3), B(7 ; 3) mesure 4 cm ; milieu (5 ; 3) marqué à 20 mm sur la règle
	const RULER_TOOLS = 'outils: droite, compas, point, regle, equerre';
	const regle = (ox: number, oy: number, bx: number, by: number): DrawnObject => ({
		kind: 'regle',
		ox,
		oy,
		bx,
		by,
		sens: 1
	});

	/** Règle de A vers B, milieu marqué à 20 mm, puis l'équerre le long de [AB] par ce point */
	function rulerAB(source: string): DrawnObject[] {
		const r = regle(3, 3, 7, 3);
		if (r.kind !== 'regle') throw new Error('règle');
		const m = rulerGraduation(r, 20);
		const guide = constructionShapes(source).traits.filter(isStraight)[0];
		if (!guide) throw new Error('pas de trait droit');
		return [r, point(m.x, m.y), perpendicularThrough(guide, m)];
	}

	it('médiatrice à la règle graduée puis (BC) : juste, le milieu marqué n’est pas de trop', () => {
		const source = figure(
			['droite m = mediatrice(A, B)', 'droite_par B ; C'],
			['outils: droite, point, regle, equerre']
		);
		expect(errorsOf(source)).toEqual([]);
		const verdict = judge(source, [...rulerAB(source), droite(7, 3, 3, 7)]);
		expect(verdict).toEqual({ status: 'correct' });
	});

	it('médiatrice à la règle, médiatrice au compas, puis O : juste ; sans O, « Étape 3 » point manquant', () => {
		const source = figure(
			[
				'droite m = mediatrice(A, B)',
				"droite m' = mediatrice(A, C)",
				"point O = intersection(m, m')"
			],
			[RULER_TOOLS]
		);
		expect(errorsOf(source)).toEqual([]);
		const ab = rulerAB(source);
		expect(judge(source, [...ab, ...MEDIATRICE_AC, point(5, 5)])).toEqual({ status: 'correct' });
		const verdict = judge(source, [...ab, ...MEDIATRICE_AC]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).not.toContain('pas à sa place');
		expect(verdict.feedback).toMatch(/^Étape 3 : /);
	});

	it('un point seul au croisement de deux médiatrices écrites en entier : refusé (gardes des droites)', () => {
		const source = [
			'fenetre: 0 ; 10 ; 0 ; 10',
			'outils: droite, compas, point',
			'verifier: point O = intersection(mediatrice(A, B), mediatrice(A, C))',
			'---',
			'A = point(3, 3)',
			'B = point(7, 3, visible=faux)',
			'C = point(3, 7)'
		].join('\n');
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
	});

	it('segment de 4,5 cm puis sa médiatrice au compas : publiable (la règle sert au segment)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 10',
			'outils: segment, regle, droite, compas',
			'verifier: segment AB = 4,5 cm',
			'verifier: droite m = mediatrice(A, B)',
			'---',
			'A = point(4, 4)'
		].join('\n');
		expect(errorsOf(source)).toEqual([]);
		expect(() => assertChecks(source)).not.toThrow();
	});

	it('une droite d’étape et un trait de la figure : message clair', () => {
		const source = figure([
			'droite m = mediatrice(A, B)',
			"droite m' = mediatrice(A, C)",
			'point O = intersection(m, c)'
		]);
		expect(errorsOf(source).join(' ; ')).toContain('c n’est pas une droite à construire');
	});
});
