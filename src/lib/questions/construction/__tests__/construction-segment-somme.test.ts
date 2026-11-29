/**
 * Case « figure » : reports bout à bout au compas (outil n° 83, chantier
 * `outil-compas-arcs`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-compas-arcs-progress.md` § 2 et § 2 bis).
 *
 * `verifier: segment AB = DE + EF + FD sur [Ax)` : l'élève reporte au Report les
 * côtés à la suite sur [Ax), puis trace [AB] au segment. Juste : un segment d'un
 * bout en A, sur [Ax), l'autre bout B construit (intersection de traits construits)
 * et AB = la somme des longueurs. L'ordre des reports est libre.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import { missingSegmentFeedback, offRayFeedback, severalSegmentsFeedback } from '../segment-length';
import {
	segmentSumEyeballedFeedback,
	segmentSumTooLongFeedback,
	segmentSumTooShortFeedback
} from '../segment-sum';
import { basePointsOf, constructionOf, intersectTraits, type Trait } from '../instruments';
import { solutionLines, solutionTriangle } from '../drawing';
import { serializeConstructionAnswer, type DrawnObject } from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, objects: DrawnObject[]) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeConstructionAnswer(objects),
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

// Triangle DEF : DE = 3, EF = 4, FD = 5 (périmètre 12) ; [Ax) horizontale de A(2 ; 2)
const D = { x: 1, y: 9 };
const E = { x: 4, y: 9 };
const F = { x: 4, y: 5 };
const A = { x: 2, y: 2 };
const X = { x: 19, y: 2 };
const BODY = [
	'D = point(1, 9)',
	'E = point(4, 9)',
	'F = point(4, 5)',
	'polygone(D, E, F)',
	'A = point(2, 2)',
	'X = point(19, 2, visible=faux)',
	'x = demidroite(A, X)'
];

function figure(verifier: string, body: string[] = BODY, window = '0 ; 20 ; 0 ; 10'): string {
	return [`fenetre: ${window}`, `verifier: ${verifier}`, '---', ...body].join('\n');
}

const PERIMETER = figure('segment AB = DE + EF + FD sur [Ax)');

const segment = (p: Position, q: Position): DrawnObject => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});

/** Report : compas piqué en `center`, ouvert sur l'écartement [pq] */
const report = (center: Position, p: Position, q: Position): DrawnObject => ({
	kind: 'report',
	cx: center.x,
	cy: center.y,
	ax: p.x,
	ay: p.y,
	bx: q.x,
	by: q.y
});

/**
 * Le report suivant sur la demi-droite d'origine `origin` vers `toward` : le cercle
 * centré en `from`, de l'écartement [pq], coupe la demi-droite au-delà de `from` ;
 * le point rendu est celui où l'écran aimante le toucher (`intersectTraits`)
 */
function next(
	from: Position,
	p: Position,
	q: Position,
	origin: Position = A,
	toward: Position = X
): { object: DrawnObject; at: Position } {
	const ray: Trait = { kind: 'ray', a: origin, b: toward };
	const radius = Math.hypot(q.x - p.x, q.y - p.y);
	const along = (r: Position) =>
		(r.x - origin.x) * (toward.x - origin.x) + (r.y - origin.y) * (toward.y - origin.y);
	const crossings = intersectTraits(ray, { kind: 'circle', center: from, radius });
	const at = crossings.reduce((best, r) => (along(r) > along(best) ? r : best));
	return { object: report(from, p, q), at };
}

/** Les reports à la suite depuis `origin`, côté après côté ; le dernier point atteint */
function chain(
	sides: [Position, Position][],
	origin: Position = A,
	toward: Position = X
): { objects: DrawnObject[]; end: Position; stops: Position[] } {
	const objects: DrawnObject[] = [];
	const stops: Position[] = [];
	let at = origin;
	for (const [p, q] of sides) {
		const step = next(at, p, q, origin, toward);
		objects.push(step.object);
		at = step.at;
		stops.push(at);
	}
	return { objects, end: at, stops };
}

describe('outil n° 83 — la chaîne de reports construit B', () => {
	it('A → P1 → P2 → B : chaque point est l’intersection d’un report construit et de [Ax)', () => {
		const { objects, end, stops } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		expect(end.x).toBeCloseTo(14, 12);
		expect(end.y).toBeCloseTo(2, 12);
		const points = constructionPositions(PERIMETER);
		const shapes = constructionShapes(PERIMETER);
		const construction = constructionOf(
			objects,
			basePointsOf(points, shapes.segments),
			shapes.traits
		);
		expect(construction.built.size).toBe(3);
		for (const p of stops) expect(construction.isBuilt(p)).toBe(true);
		// Un point de [Ax) pris à l'œil, à la même distance, n'est pas construit sans les reports
		const alone = constructionOf([], basePointsOf(points, shapes.segments), shapes.traits);
		expect(alone.isBuilt(end)).toBe(false);
	});
});

describe('juge : segment AB = DE + EF + FD sur [Ax)', () => {
	it('nominal : trois reports à la suite, puis [AB] → juste', () => {
		const { objects, end } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, end)])).toEqual({ status: 'correct' });
	});

	it('[BA] tracé depuis B, ou en trois morceaux qui se suivent → juste', () => {
		const { objects, end, stops } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		expect(judge(PERIMETER, [...objects, segment(end, A)])).toEqual({ status: 'correct' });
		const pieces = [segment(A, stops[0]), segment(stops[0], stops[1]), segment(stops[1], end)];
		expect(judge(PERIMETER, [...objects, ...pieces])).toEqual({ status: 'correct' });
	});

	it('un autre ordre (FD, puis DE, puis EF), écartements pris dans l’autre sens → juste', () => {
		const { objects, end } = chain([
			[D, F],
			[E, D],
			[F, E]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, end)])).toEqual({ status: 'correct' });
	});

	it('rien de tracé → vide', () => {
		expect(judge(PERIMETER, [])).toEqual({ status: 'empty' });
	});

	it('un côté oublié → « Ton segment est trop court : as-tu reporté tous les côtés ? »', () => {
		expect(segmentSumTooShortFeedback()).toBe(
			'Ton segment est trop court : as-tu reporté tous les côtés ?'
		);
		const { objects, end } = chain([
			[D, E],
			[E, F]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, end)])).toEqual({
			status: 'incorrect',
			feedback: segmentSumTooShortFeedback()
		});
	});

	it('un côté de trop → trop long', () => {
		expect(segmentSumTooLongFeedback()).toBe(
			'Ton segment est trop long : as-tu reporté un côté de trop ?'
		);
		const { objects, end } = chain([
			[D, E],
			[E, F],
			[F, D],
			[D, E]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, end)])).toEqual({
			status: 'incorrect',
			feedback: segmentSumTooLongFeedback()
		});
	});

	it('[AB] de 12 tracé à l’œil (sans report) → « Reporte les côtés au compas… »', () => {
		expect(segmentSumEyeballedFeedback('A', 'x')).toBe(
			'Reporte les côtés au compas, l’un après l’autre, sur [Ax).'
		);
		expect(judge(PERIMETER, [segment(A, { x: 14, y: 2 })])).toEqual({
			status: 'incorrect',
			feedback: segmentSumEyeballedFeedback('A', 'x')
		});
	});

	it('deux reports, le dernier bout posé à l’œil → même message', () => {
		const { objects } = chain([
			[D, E],
			[E, F]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, { x: 14, y: 2 })])).toEqual({
			status: 'incorrect',
			feedback: segmentSumEyeballedFeedback('A', 'x')
		});
	});

	it('un segment hors de [Ax) (vers E, un point construit) → message de la demi-droite', () => {
		expect(judge(PERIMETER, [segment(A, E)])).toEqual({
			status: 'incorrect',
			feedback: offRayFeedback('A', 'x')
		});
	});

	it('les reports, mais aucun segment depuis A → « Trace le segment [AB] depuis le point A. »', () => {
		const { objects, stops } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		expect(judge(PERIMETER, objects)).toEqual({
			status: 'incorrect',
			feedback: missingSegmentFeedback('A', 'B')
		});
		// Un segment qui ne part pas de A ne compte pas
		expect(judge(PERIMETER, [...objects, segment(stops[0], stops[2])])).toEqual({
			status: 'incorrect',
			feedback: missingSegmentFeedback('A', 'B')
		});
	});

	it('deux segments depuis A → « Trace un seul segment [AB] depuis le point A. »', () => {
		const { objects, end } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		expect(judge(PERIMETER, [...objects, segment(A, end), segment(A, E)])).toEqual({
			status: 'incorrect',
			feedback: severalSegmentsFeedback('A', 'B')
		});
	});

	it('un outil hors de la palette (compas, règle graduée, point) : réponse forgée', () => {
		const { objects, end } = chain([
			[D, E],
			[E, F],
			[F, D]
		]);
		const good = [...objects, segment(A, end)];
		const forged: DrawnObject[] = [
			{ kind: 'cercle', cx: A.x, cy: A.y, x: end.x, y: end.y },
			{ kind: 'regle', ox: A.x, oy: A.y, bx: X.x, by: X.y, sens: 1 },
			{ kind: 'point', x: end.x, y: end.y }
		];
		for (const extra of forged) {
			expect(judge(PERIMETER, [...good, extra])).toEqual({ status: 'incorrect' });
		}
	});

	it('un segment hors de la fenêtre : réponse forgée', () => {
		expect(judge(PERIMETER, [segment(A, { x: 30, y: 2 })])).toEqual({ status: 'incorrect' });
	});
});

describe('juge : rectangle de 4 côtés sur une demi-droite oblique', () => {
	// Rectangle GHIJ : GH = 3, HI = 2 (périmètre 10) ; [Ay) de A(1 ; 1) vers Y(9 ; 7), direction (0,8 ; 0,6)
	const G = { x: 12, y: 8 };
	const H = { x: 15, y: 8 };
	const I = { x: 15, y: 6 };
	const J = { x: 12, y: 6 };
	const A2 = { x: 1, y: 1 };
	const Y = { x: 9, y: 7 };
	const RECTANGLE = figure('segment AB = GH + HI + IJ + JG sur [Ay)', [
		'G = point(12, 8)',
		'H = point(15, 8)',
		'I = point(15, 6)',
		'J = point(12, 6)',
		'polygone(G, H, I, J)',
		'A = point(1, 1)',
		'Y = point(9, 7, visible=faux)',
		'y = demidroite(A, Y)'
	]);

	it('quatre reports à la suite, puis [AB] → juste', () => {
		const { objects, end } = chain(
			[
				[G, H],
				[H, I],
				[I, J],
				[J, G]
			],
			A2,
			Y
		);
		expect(Math.hypot(end.x - A2.x, end.y - A2.y)).toBeCloseTo(10, 12);
		expect(judge(RECTANGLE, [...objects, segment(A2, end)])).toEqual({ status: 'correct' });
	});

	it('trois côtés seulement → trop court', () => {
		const { objects, end } = chain(
			[
				[G, H],
				[H, I],
				[I, J]
			],
			A2,
			Y
		);
		expect(judge(RECTANGLE, [...objects, segment(A2, end)])).toEqual({
			status: 'incorrect',
			feedback: segmentSumTooShortFeedback()
		});
	});
});

describe('outil n° 83 — erreurs de l’auteur à la publication', () => {
	it('la figure de référence passe', () => {
		expect(() => assertChecks(PERIMETER)).not.toThrow();
	});

	it.each([
		['segment AB = DE + EG sur [Ax)', BODY, 'le point G n’existe pas dans la figure'],
		[
			'segment AB = DE + EF sur [Ax)',
			[...BODY.slice(0, 2), 'F = point(4, 5, visible=faux)', 'segment(D, E)', ...BODY.slice(4)],
			'F n’est pas visible'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY, 'B = point(10, 4)'],
			'le point B existe déjà dans la figure'
		],
		[
			'segment AB = DE + EF + FD + FD + FD sur [Ax)',
			BODY,
			'ne tient pas sur la demi-droite [Ax) dans la fenêtre'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY, 'C = point(14, 2)'],
			'C est déjà sur [Ax) à la longueur de la somme'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY, 'segment(point(14, 1), point(14, 3))'],
			'un croisement (ou un bout) de traits sur [Ax) est déjà à la longueur de la somme'
		],
		// Revue : un écartement de la figure vaut déjà la somme (le prendre d'un coup, le piquer en A)
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY, 'segment(point(6, 8), point(18, 8))'],
			'deux points de la figure sont déjà écartés de la somme'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY, 'P = point(6, 1)', 'Q = point(15.6, 8.2)'],
			'deux points de la figure sont déjà écartés de la somme'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY.slice(0, 4), 'A = point(2, 2, visible=faux)', ...BODY.slice(5)],
			'A n’est pas visible'
		],
		[
			'segment AB = DE + EF + FD sur [Ax)',
			[...BODY.slice(0, 6), 'x = droite(A, X)'],
			'x n’est pas une demi-droite d’origine A'
		]
	])('« %s » refusé', (verifier, body, message) => {
		expect(() => assertChecks(figure(verifier, body))).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(figure(verifier, body))).toThrow(message);
	});

	it('sans fenêtre écrite : refusé (par la figure elle-même)', () => {
		const source = ['verifier: segment AB = DE + EF + FD sur [Ax)', '---', ...BODY].join('\n');
		expect(() => assertChecks(source)).toThrow('Fenêtre manquante');
	});

	it('deux côtés au même endroit (longueur nulle) : refusé', () => {
		const body = [...BODY, 'K = point(4, 9)'];
		expect(() => assertChecks(figure('segment AB = DE + EK sur [Ax)', body))).toThrow(
			'[EK] a une longueur nulle'
		);
	});
});

describe('outil n° 83 — la correction', () => {
	it('[AB] de la bonne longueur sur [Ax), et un cercle de report par côté, à la suite', () => {
		const checks = checksOf(PERIMETER);
		const points = constructionPositions(PERIMETER);
		const shapes = constructionShapes(PERIMETER);
		const [line] = solutionLines(checks, points, [], shapes);
		expect(line.kind).toBe('segment');
		expect(line.x1).toBe(2);
		expect(line.y1).toBe(2);
		expect(line.x2).toBeCloseTo(14, 12);
		expect(line.y2).toBeCloseTo(2, 12);
		const correction = solutionTriangle(checks, points, shapes, []);
		expect(correction?.arcs.map((a) => [a.center.x, a.center.y, a.radius])).toEqual([
			[2, 2, 3],
			[5, 2, 4],
			[9, 2, 5]
		]);
	});
});
