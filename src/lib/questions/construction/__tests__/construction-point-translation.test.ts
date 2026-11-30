/**
 * Image d'un point par une translation, sur papier uni (outil n° 71c, chantier
 * `outil-figure-controles`, phase 0 validée par David le 2026-11-30, journal § 5).
 *
 * `verifier: point M' = translation(M, vecteur=(A, B))` sans `grille:` : jugé comme le
 * 4e sommet du parallélogramme ABM'M. Geste : reporter AM depuis B et AB depuis M
 * (report), M' à l'intersection des deux arcs.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction, type Position } from '../judge';
import {
	POINT_EYEBALLED_FEEDBACK,
	POINT_NOT_IN_PLACE_FEEDBACK,
	crossedParallelogramFeedback,
	pointSolution,
	translationDirectionFeedback
} from '../point';
import { intersectTraits, perpendicularThrough, traitOf, type StraightTrait } from '../instruments';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';
import type { PointCheck } from '#lib/ubumark/types/construction.ts';

function judge(source: string, objects: DrawnObject[]) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return judgeConstruction(
		spec.checks,
		constructionPositions(source),
		serializeConstructionAnswer(objects),
		constructionShapes(source),
		constructionExpected(source)
	);
}

function assertAuthor(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	assertConstructionChecks(
		spec.checks,
		constructionPositions(source),
		constructionShapes(source),
		constructionExpected(source)
	);
}

const figure = (verifier: string, body: string[] = BODY, header: string[] = []) =>
	['fenetre: 0 ; 12 ; 0 ; 8', ...header, `verifier: ${verifier}`, '---', ...body].join('\n');

// Vecteur AB = (3 ; 1) ; M(5 ; 2) → M'(8 ; 3)
const A = { x: 1, y: 6 };
const B = { x: 4, y: 7 };
const M = { x: 5, y: 2 };
const IMAGE = { x: 8, y: 3 };
const BODY = ['A = point(1, 6)', 'B = point(4, 7)', 'vecteur(A, B)', 'M = point(5, 2)'];
const VERIFIER = "point M' = translation(M, vecteur=(A, B))";
const TRANSLATION = figure(VERIFIER);

/** Report : l'écartement [from, to] piqué en `center` */
const report = (center: Position, from: Position, to: Position): DrawnObject => ({
	kind: 'report',
	cx: center.x,
	cy: center.y,
	ax: from.x,
	ay: from.y,
	bx: to.x,
	by: to.y
});
const point = (p: Position): DrawnObject => ({ kind: 'point', x: p.x, y: p.y });
const dist = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);

/** Le geste : AM reporté depuis B, AB reporté depuis M */
const REPORTS = [report(B, A, M), report(M, A, B)];

/** L'autre intersection des deux reports : ABM'M croisé */
const CROSSED = intersectTraits(
	{ kind: 'circle', center: B, radius: dist(A, M) },
	{ kind: 'circle', center: M, radius: dist(A, B) }
).find((p) => dist(p, IMAGE) > 0.1) as Position;

describe('translation d’un point sur papier uni — lecture', () => {
	it('sans outils:, la palette du point a le report et le compas', () => {
		const { spec, errors } = readConstructionHeader(TRANSLATION);
		expect(errors).toEqual([]);
		expect(spec.tools).toEqual(expect.arrayContaining(['point', 'report', 'compas']));
	});

	it('outils: écrit sans le report : refusé (les reports sont le geste)', () => {
		const { errors } = readConstructionHeader(
			figure(VERIFIER, BODY, ['outils: point, droite, compas'])
		);
		expect(errors.map((e) => e.message).join('\n')).toMatch(/translation.*report/);
	});

	it('outils: avec le report : accepté', () => {
		const { errors } = readConstructionHeader(figure(VERIFIER, BODY, ['outils: point, report']));
		expect(errors).toEqual([]);
	});

	it('dans un programme de construction : refusé', () => {
		const { errors } = readConstructionHeader(
			[
				'fenetre: 0 ; 12 ; 0 ; 8',
				'outils: point, droite, compas, report',
				'verifier: droite m = mediatrice(A, B)',
				`verifier: ${VERIFIER}`,
				'---',
				...BODY
			].join('\n')
		);
		expect(errors.map((e) => e.message).join('\n')).toMatch(
			/translation ne se mêle pas à un programme de construction/
		);
	});
});

describe('translation d’un point sur papier uni — erreurs d’auteur', () => {
	it('translation acceptée sans quadrillage', () => {
		expect(() => assertAuthor(TRANSLATION)).not.toThrow();
	});

	it('M sur la droite (AB) : refusé (parallélogramme aplati)', () => {
		const body = ['A = point(1, 1)', 'B = point(4, 2)', 'vecteur(A, B)', 'M = point(7, 3)'];
		expect(() => assertAuthor(figure(VERIFIER, body))).toThrow(/aplati/);
	});

	it('M presque sur (AB) : refusé (les deux intersections se confondent)', () => {
		const body = ['A = point(1, 1)', 'B = point(4, 2)', 'vecteur(A, B)', 'M = point(7, 3.05)'];
		expect(() => assertAuthor(figure(VERIFIER, body))).toThrow(/aplati/);
	});

	it('M égal à B : refusé (le langage des figures ne calcule pas l’expression)', () => {
		const body = ['A = point(1, 6)', 'B = point(4, 7)', 'vecteur(A, B)'];
		expect(() => assertAuthor(figure("point M' = translation(B, vecteur=(A, B))", body))).toThrow(
			/ne se calcule pas/
		);
	});

	it('A invisible : refusé', () => {
		const body = ['A = point(1, 6, visible=faux)', 'B = point(4, 7)', 'M = point(5, 2)'];
		expect(() => assertAuthor(figure(VERIFIER, body))).toThrow(/A n’est pas visible/);
	});

	it('M’ hors de la fenêtre : refusé', () => {
		const body = ['A = point(1, 6)', 'B = point(4, 7)', 'vecteur(A, B)', 'M = point(10, 2)'];
		expect(() => assertAuthor(figure(VERIFIER, body))).toThrow(/hors de la fenêtre/);
	});

	it('vecteur nommé (vecteur=v) : refusé, le message cite la forme permise', () => {
		const body = ['A = point(1, 6)', 'B = point(4, 7)', 'v = vecteur(A, B)', 'M = point(5, 2)'];
		expect(() => assertAuthor(figure("point M' = translation(M, vecteur=v)", body))).toThrow(
			/translation\(M, vecteur=\(A, B\)\)/
		);
	});
});

describe('translation d’un point sur papier uni — juge', () => {
	it('les deux reports, M’ à leur intersection : juste', () => {
		expect(judge(TRANSLATION, [...REPORTS, point(IMAGE)])).toEqual({ status: 'correct' });
	});

	it('par les parallèles à l’équerre (deux perpendiculaires chacune) : juste aussi', () => {
		const droite = (p: Position, q: Position): DrawnObject => ({
			kind: 'droite',
			x1: p.x,
			y1: p.y,
			x2: q.x,
			y2: q.y
		});
		const straight = (o: DrawnObject) => traitOf(o) as StraightTrait;
		/** Parallèle à (UV) par W : perpendiculaire à (UV) en U, puis perpendiculaire par W */
		const parallel = (u: Position, v: Position, w: Position): DrawnObject[] => {
			const side = droite(u, v);
			const first = perpendicularThrough(straight(side), u);
			return [side, first, perpendicularThrough(straight(first), w)];
		};
		const objects = [...parallel(A, B, M), ...parallel(A, M, B), point(IMAGE)];
		expect(judge(TRANSLATION, objects)).toEqual({ status: 'correct' });
	});

	it('vecteur écrit avec des espaces : juste aussi', () => {
		const source = figure("point M' = translation( M , vecteur = ( A , B ) )");
		expect(judge(source, [...REPORTS, point(IMAGE)])).toEqual({ status: 'correct' });
	});

	it('M’ posé pile au bon endroit sans construction : placé à l’œil', () => {
		expect(judge(TRANSLATION, [point(IMAGE)])).toEqual({
			status: 'incorrect',
			feedback: POINT_EYEBALLED_FEEDBACK
		});
	});

	it('l’autre intersection des reports : ABM’M croisé', () => {
		expect(judge(TRANSLATION, [...REPORTS, point(CROSSED)])).toEqual({
			status: 'incorrect',
			feedback: crossedParallelogramFeedback('ABM’M')
		});
	});

	it('glissé dans l’autre sens (de B vers A), construit : mauvais sens', () => {
		// M + (A − B) = (2 ; 1) : BM reporté depuis A, AB depuis M
		const backward = { x: 2, y: 1 };
		const objects = [report(A, B, M), report(M, A, B), point(backward)];
		expect(judge(TRANSLATION, objects)).toEqual({
			status: 'incorrect',
			feedback: translationDirectionFeedback('A', 'B')
		});
	});

	it('angle ABM droit : l’autre intersection reste « croisé », pas « mauvais sens »', () => {
		// A(1 ; 6), B(4 ; 6), M(4 ; 2) : M + BA = (1 ; 2) est aussi l'autre intersection
		const body = ['A = point(1, 6)', 'B = point(4, 6)', 'vecteur(A, B)', 'M = point(4, 2)'];
		const source = figure(VERIFIER, body);
		const a = { x: 1, y: 6 };
		const b = { x: 4, y: 6 };
		const m = { x: 4, y: 2 };
		const objects = [report(b, a, m), report(m, a, b), point({ x: 1, y: 2 })];
		expect(judge(source, objects)).toEqual({
			status: 'incorrect',
			feedback: crossedParallelogramFeedback('ABM’M')
		});
	});

	it('un point construit ailleurs (sur B) : pas à sa place', () => {
		expect(judge(TRANSLATION, [...REPORTS, point(B)])).toEqual({
			status: 'incorrect',
			feedback: POINT_NOT_IN_PLACE_FEEDBACK
		});
	});
});

describe('translation d’un point — correction', () => {
	it('papier uni : [AM], [BM’], [MM’] en pointillés, côtés opposés codés', () => {
		const { spec } = readConstructionHeader(TRANSLATION);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(TRANSLATION),
			constructionPositions(TRANSLATION)
		);
		expect(solution.at.x).toBeCloseTo(IMAGE.x);
		expect(solution.at.y).toBeCloseTo(IMAGE.y);
		expect(solution.sides).toHaveLength(3);
		expect(solution.marks?.map((m) => m.count).sort()).toEqual([1, 1, 2, 2]);
	});

	it('quadrillage : le point seul, comme avant', () => {
		const source = figure(VERIFIER, BODY, ['grille: 1']);
		const { spec } = readConstructionHeader(source);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(source),
			constructionPositions(source),
			{ grid: true }
		);
		expect(solution).toEqual({ name: "M'", at: expect.anything() });
	});

	it('quadrillage : un mauvais nœud garde « pas à sa place »', () => {
		const source = figure(VERIFIER, BODY, ['grille: 1']);
		expect(judge(source, [point({ x: 2, y: 1 })])).toEqual({
			status: 'incorrect',
			feedback: POINT_NOT_IN_PLACE_FEEDBACK
		});
	});
});
