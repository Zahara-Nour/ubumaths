/**
 * Le triangle puis son cercle circonscrit (outil n° 98, chantier `outil-figure-composee-plus`,
 * phase 0 validée par David le 2026-11-29, `docs/wip/outil-figure-composee-plus-progress.md` § 2).
 *
 * `triangle ABC : …` devient une étape d'une figure composée : l'élève construit C, puis le
 * cercle circonscrit à SON triangle (C d'un côté de (AB) ou de l'autre). Papier uni seulement.
 * Verdict : la première étape fausse, « Étape n : … ».
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction, type Position } from '../judge';
import { CIRCLE_EYEBALLED_FEEDBACK } from '../circle';
import { severalTrianglesFeedback, vertexEyeballedFeedback } from '../triangle';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import { intersectTraits, perpendicularThrough, traitOf, type Trait } from '../instruments';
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

const droite = (p: Position, q: Position): DrawnObject => ({
	kind: 'droite',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const segment = (p: Position, q: Position): DrawnObject => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const cercle = (center: Position, through: Position): DrawnObject => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});
const report = (center: Position, a: Position, b: Position): DrawnObject => ({
	kind: 'report',
	cx: center.x,
	cy: center.y,
	ax: a.x,
	ay: a.y,
	bx: b.x,
	by: b.y
});
const point = (p: Position): DrawnObject => ({ kind: 'point', x: p.x, y: p.y });

/** Intersections de deux objets tracés, comme l'aimantation les donne (triées par y) */
function cross(p: DrawnObject, q: DrawnObject): Position[] {
	return intersectTraits(traitOf(p) as Trait, traitOf(q) as Trait).sort((u, v) => u.y - v.y);
}

/** Médiatrice de [PQ] au compas (rayon PQ) et à la règle : les deux arcs et la droite */
function mediatrice(p: Position, q: Position): { arcs: DrawnObject[]; line: DrawnObject } {
	const arcs = [cercle(p, q), cercle(q, p)];
	const [low, high] = cross(arcs[0], arcs[1]);
	return { arcs, line: droite(low, high) };
}

/** Le triangle de C, puis ses médiatrices de [AB] et [AC], et le cercle de centre leur croisement */
function circumcircle(c: Position): DrawnObject[] {
	const mAB = mediatrice(A, B);
	const mAC = mediatrice(A, c);
	const [o] = cross(mAB.line, mAC.line);
	return [...mAB.arcs, mAB.line, ...mAC.arcs, mAC.line, cercle(o, A)];
}

// A(3 ; 6), B(9 ; 6) : AB = 6 ; u = 5, v = 4 (triangle acutangle). C possibles : (6,75 ; 6 ± 3,31).
// Médiatrices de [AB] et [AC] (arcs de rayon AB, AC) dans la fenêtre, d'un côté comme de l'autre.
const A = { x: 3, y: 6 };
const B = { x: 9, y: 6 };
const U1 = { x: 1, y: 12.5 };
const U2 = { x: 6, y: 12.5 };
const V1 = { x: 7, y: 12.5 };
const V2 = { x: 11, y: 12.5 };
const BODY = [
	'A = point(3, 6)',
	'B = point(9, 6)',
	's = segment(A, B)',
	'u = segment(point(1, 12.5), point(6, 12.5))',
	'v = segment(point(7, 12.5), point(11, 12.5))'
];
const WINDOW = 'fenetre: 0 ; 12 ; 0 ; 13';
const TOOLS = 'outils: segment, droite, compas, report';

function figure(steps: string[], header: string[] = [TOOLS], body: string[] = BODY): string {
	return [WINDOW, ...header, ...steps.map((s) => `verifier: ${s}`), '---', ...body].join('\n');
}

const TRIANGLE_PUIS_CERCLE = figure([
	'triangle ABC : AC = u ; BC = v',
	'cercle c = cercle_circonscrit(A, B, C)'
]);

const REPORT_A = report(A, U1, U2);
const REPORT_B = report(B, V1, V2);
const [C_LOW, C_HIGH] = cross(REPORT_A, REPORT_B);
const triangle = (c: Position) => [REPORT_A, REPORT_B, segment(A, c), segment(B, c)];

describe('outil n° 98 : le triangle puis son cercle circonscrit', () => {
	it('le triangle et le cercle forment une figure composée, acceptée à la publication', () => {
		expect(isCompositeFigure(checksOf(TRIANGLE_PUIS_CERCLE))).toBe(true);
		expect(() => assertChecks(TRIANGLE_PUIS_CERCLE)).not.toThrow();
	});

	it('nominal : C construit au-dessus de (AB), puis le cercle circonscrit à SON triangle', () => {
		expect(judge(TRIANGLE_PUIS_CERCLE, [...triangle(C_HIGH), ...circumcircle(C_HIGH)])).toEqual({
			status: 'correct'
		});
	});

	it('nominal : C construit sous (AB), le cercle de ce triangle-là', () => {
		expect(judge(TRIANGLE_PUIS_CERCLE, [...triangle(C_LOW), ...circumcircle(C_LOW)])).toEqual({
			status: 'correct'
		});
	});

	it('C placé à l’œil : « Étape 1 : … » (le message du triangle), le cercle n’est pas jugé', () => {
		const c = { x: 6.7, y: 9.3 };
		const verdict = judge(TRIANGLE_PUIS_CERCLE, [segment(A, c), segment(B, c), ...circumcircle(c)]);
		expect(verdict).toEqual({
			status: 'incorrect',
			feedback: `Étape 1 : ${vertexEyeballedFeedback('C')}`
		});
	});

	it('triangle juste, cercle tracé à l’œil : « Étape 2 : … »', () => {
		// Le bon cercle, son centre posé sans médiatrice
		const [o] = cross(mediatrice(A, B).line, mediatrice(A, C_HIGH).line);
		const verdict = judge(TRIANGLE_PUIS_CERCLE, [...triangle(C_HIGH), cercle(o, A)]);
		expect(verdict).toEqual({
			status: 'incorrect',
			feedback: `Étape 2 : ${CIRCLE_EYEBALLED_FEEDBACK}`
		});
	});

	it('le cercle de l’autre triangle (l’autre C) est faux', () => {
		const verdict = judge(TRIANGLE_PUIS_CERCLE, [
			...triangle(C_HIGH),
			...circumcircle(C_LOW),
			REPORT_A
		]);
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toMatch(/^Étape 2 : /);
	});

	it('le centre O après le triangle (Q3) : point O = centre(cercle_circonscrit(A, B, C))', () => {
		const source = figure(
			['triangle ABC : AC = u ; BC = v', 'point O = centre(cercle_circonscrit(A, B, C))'],
			['outils: segment, droite, compas, report, point']
		);
		expect(() => assertChecks(source)).not.toThrow();
		const mAB = mediatrice(A, B);
		const mAC = mediatrice(A, C_HIGH);
		const [o] = cross(mAB.line, mAC.line);
		expect(
			judge(source, [...triangle(C_HIGH), ...mAB.arcs, mAB.line, ...mAC.arcs, mAC.line, point(o)])
		).toEqual({ status: 'correct' });
	});

	it('triangle rectangle (6G6F-1) : l’angle droit à l’équerre, puis le cercle', () => {
		const source = figure(
			['triangle ABC : CAB = 90 ; AC = u', 'cercle c = cercle_circonscrit(A, B, C)'],
			['outils: segment, equerre, report, droite, compas'],
			[
				'A = point(3, 3)',
				'B = point(9, 3)',
				's = segment(A, B)',
				'u = segment(point(1, 12.5), point(5, 12.5))'
			]
		);
		expect(() => assertChecks(source)).not.toThrow();
		const a = { x: 3, y: 3 };
		const b = { x: 9, y: 3 };
		const c = { x: 3, y: 7 };
		const square = perpendicularThrough(
			traitOf(segment(a, b)) as Extract<Trait, { a: Position }>,
			a
		);
		const mAB = mediatrice(a, b);
		const mAC = mediatrice(a, c);
		const [o] = cross(mAB.line, mAC.line);
		expect(
			judge(source, [
				square,
				report(a, { x: 1, y: 12.5 }, { x: 5, y: 12.5 }),
				segment(a, c),
				segment(b, c),
				...mAB.arcs,
				mAB.line,
				...mAC.arcs,
				mAC.line,
				cercle(o, a)
			])
		).toEqual({ status: 'correct' });
	});
});

// Revue de code (2026-11-30) : un cas rouge par constat
describe('outil n° 98 : revue', () => {
	it('un essai abandonné vers l’autre C ne change pas le C de l’élève', () => {
		// Triangle construit sous (AB), [AC] commencé d'abord vers le C du haut puis laissé
		expect(
			judge(TRIANGLE_PUIS_CERCLE, [...triangle(C_LOW), segment(A, C_HIGH), ...circumcircle(C_LOW)])
		).toEqual({ status: 'correct' });
	});

	it('les deux triangles tracés : « Étape 1 : Trace un seul triangle ABC. »', () => {
		expect(
			judge(TRIANGLE_PUIS_CERCLE, [
				...triangle(C_LOW),
				segment(A, C_HIGH),
				segment(B, C_HIGH),
				...circumcircle(C_LOW)
			])
		).toEqual({
			status: 'incorrect',
			feedback: `Étape 1 : ${severalTrianglesFeedback('A', 'B', 'C')}`
		});
	});

	it('A ou B construit à une étape d’avant : refusé (le triangle part de [AB] tracé)', () => {
		const errors = errorsOf(
			figure(
				['segment AB = 6 cm', 'triangle ABC : AC = u ; BC = v'],
				['outils: regle, segment, droite, compas, report'],
				[
					'A = point(3, 6)',
					'u = segment(point(1, 12.5), point(6, 12.5))',
					'v = segment(point(7, 12.5), point(11, 12.5))'
				]
			)
		);
		expect(errors.join('\n')).toMatch(/B est construit à une étape d’avant/);
	});

	it('l’angle droit seul en dernière étape : rien ne reprend C, pas de refus « pas fixé »', () => {
		const errors = errorsOf(
			figure(
				['cercle c = cercle_circonscrit(A, B, D)', 'triangle ABC : CAB = 90'],
				['outils: segment, equerre, droite, compas, report'],
				['A = point(3, 6)', 'B = point(9, 6)', 'D = point(6, 9)', 's = segment(A, B)']
			)
		);
		expect(errors.join('\n')).not.toMatch(/pas fixé/);
	});
});

describe('outil n° 98 : refus à la publication', () => {
	it('un triangle dont C n’est pas fixé (angle droit seul) ne se suit pas d’une étape', () => {
		const errors = errorsOf(
			figure(
				['triangle ABC : CAB = 90', 'cercle c = cercle_circonscrit(A, B, C)'],
				['outils: segment, equerre, droite, compas, report']
			)
		);
		expect(errors.join('\n')).toMatch(/C n’est pas fixé/);
	});

	it('un triangle suivi de ses mesures ne se mêle pas à un cercle', () => {
		const errors = errorsOf(
			figure(
				['triangle ABC : AC = u ; BC = v · mesure AC', 'cercle c = cercle_circonscrit(A, B, C)'],
				['outils: segment, droite, compas, report, regle']
			)
		);
		expect(errors.join('\n')).toMatch(/ne se mêle pas/);
	});

	it('sur quadrillage : refusé', () => {
		const errors = errorsOf(
			figure(
				['triangle ABC : AC = u ; BC = v', 'cercle c = cercle_circonscrit(A, B, C)'],
				[TOOLS, 'grille: 1']
			)
		);
		expect(errors.join('\n')).toMatch(/papier uni/);
	});

	it('le cercle d’un des deux C sort de la fenêtre : « Étape 2 : … »', () => {
		// Fenêtre coupée à y = 2,65 : C sous (AB) y est (y ≈ 2,69), son cercle en sort (bas ≈ 2,6)
		const source = [
			'fenetre: 0 ; 12 ; 2.65 ; 13',
			TOOLS,
			'verifier: triangle ABC : AC = u ; BC = v',
			'verifier: cercle c = cercle_circonscrit(A, B, C)',
			'---',
			...BODY
		].join('\n');
		expect(() => assertChecks(source)).toThrow(/^Étape 2 : .*d’un côté ou de l’autre\)$/);
	});
});
