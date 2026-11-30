/**
 * Image d'un point par une rotation, sur papier uni (outil n° 71a, chantier
 * `outil-figure-controles`, phase 0 validée par David le 2026-11-30, journal § 5).
 *
 * `verifier: point A' = rotation(A, centre=O, angle=50)` sans `grille:` : l'élève pose
 * le rapporteur en O (base sur [OA)), marque 50°, trace le côté de O par le repère,
 * puis le cercle de centre O passant par A ; A' est à leur intersection.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction, type Position } from '../judge';
import {
	POINT_EYEBALLED_FEEDBACK,
	POINT_NOT_IN_PLACE_FEEDBACK,
	pointSolution,
	rotationAngleFeedback,
	rotationDistanceFeedback,
	rotationSenseFeedback
} from '../point';
import { intersectTraits, repereAt, traitOf, type Trait } from '../instruments';
import { serializeConstructionAnswer, type DrawnObject, type DrawnRepere } from '../answer';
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
	['fenetre: 0 ; 10 ; 0 ; 9', ...header, `verifier: ${verifier}`, '---', ...body].join('\n');

const O = { x: 4, y: 4 };
const A = { x: 8, y: 4 };
const BODY = ['O = point(4, 4)', 'A = point(8, 4)'];
const ROTATION_50 = figure("point A' = rotation(A, centre=O, angle=50)");
const ROTATION_MINUS_50 = figure("point A' = rotation(A, centre=O, angle=-50)");

const repere = (deg: number, sens: 1 | -1 = 1): DrawnRepere => ({
	kind: 'repere',
	vx: O.x,
	vy: O.y,
	ax: A.x,
	ay: A.y,
	r: 3,
	deg,
	sens
});
const droite = (p: Position, q: Position): DrawnObject => ({
	kind: 'droite',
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
const point = (p: Position): DrawnObject => ({ kind: 'point', x: p.x, y: p.y });

/** L'intersection de deux traits la plus proche de `near` */
function crossing(p: DrawnObject, q: DrawnObject, near: Position): Position {
	const found = intersectTraits(traitOf(p) as Trait, traitOf(q) as Trait);
	return found.sort(
		(u, v) => Math.hypot(u.x - near.x, u.y - near.y) - Math.hypot(v.x - near.x, v.y - near.y)
	)[0];
}

const rotate = (deg: number, r = 4): Position => ({
	x: O.x + r * Math.cos((deg * Math.PI) / 180),
	y: O.y + r * Math.sin((deg * Math.PI) / 180)
});

/** Le geste complet : repère, côté de O par le repère, cercle de centre O par A, point */
function construct(deg: number, sens: 1 | -1 = 1): DrawnObject[] {
	const mark = repere(deg, sens);
	const side = droite(O, repereAt(mark));
	const circle = cercle(O, A);
	return [mark, side, circle, point(crossing(side, circle, rotate(sens * deg)))];
}

describe('rotation sur papier uni — lecture', () => {
	it('sans outils:, la palette du point gagne le rapporteur', () => {
		const { spec, errors } = readConstructionHeader(ROTATION_50);
		expect(errors).toEqual([]);
		expect(spec.tools).toContain('rapporteur');
		expect(spec.tools).toContain('compas');
	});

	it('un symétrique sur papier uni n’a toujours pas le rapporteur', () => {
		const { spec } = readConstructionHeader(figure("point A' = symetrie(A, centre=O)", BODY));
		expect(spec.tools).not.toContain('rapporteur');
	});

	it('rapporteur écrit dans outils: : accepté pour une rotation', () => {
		const { errors } = readConstructionHeader(
			figure("point A' = rotation(A, centre=O, angle=50)", BODY, [
				'outils: point, droite, compas, rapporteur'
			])
		);
		expect(errors).toEqual([]);
	});

	it('les arguments nommés dans l’autre ordre', () => {
		const source = figure("point A' = rotation(A, angle=50, centre=O)");
		expect(judge(source, construct(50))).toEqual({ status: 'correct' });
	});
});

describe('rotation sur papier uni — erreurs d’auteur', () => {
	it('rotation acceptée sans quadrillage', () => {
		expect(() => assertAuthor(ROTATION_50)).not.toThrow();
	});

	it('angle non entier : le rapporteur lit des degrés', () => {
		expect(() => assertAuthor(figure("point A' = rotation(A, centre=O, angle=50.5)"))).toThrow(
			/degré/
		);
	});

	it('angle au-delà de 180° : refusé', () => {
		expect(() => assertAuthor(figure("point A' = rotation(A, centre=O, angle=200)"))).toThrow(
			/180/
		);
	});

	it('centre caché : l’élève ne peut pas y poser le rapporteur', () => {
		const body = ['O = point(4, 4, visible=faux)', 'A = point(8, 4)'];
		expect(() => assertAuthor(figure("point A' = rotation(A, centre=O, angle=50)", body))).toThrow(
			/O n’est pas visible/
		);
	});

	// Revue de 71a : la palette se déduit sur toute la figure, le rapporteur aussi
	it('une rotation et un symétrique ou un milieu dans la même figure : acceptés', () => {
		for (const other of ["point B' = symetrie(B, centre=O)", 'point I = milieu(O, A)']) {
			const source = [
				'fenetre: 0 ; 10 ; 0 ; 9',
				"verifier: point A' = rotation(A, centre=O, angle=50)",
				`verifier: ${other}`,
				'---',
				...BODY,
				'B = point(6, 2)'
			].join('\n');
			expect(readConstructionHeader(source).errors).toEqual([]);
			const written = source.replace(
				'fenetre: 0 ; 10 ; 0 ; 9',
				['fenetre: 0 ; 10 ; 0 ; 9', 'outils: point, droite, compas, rapporteur'].join('\n')
			);
			expect(readConstructionHeader(written).errors).toEqual([]);
		}
	});

	it('rotation dans un programme de construction : refusée (elle se fait seule)', () => {
		const source = [
			'fenetre: 0 ; 10 ; 0 ; 9',
			'outils: compas, droite, point',
			"verifier: point A' = rotation(A, centre=O, angle=50)",
			'verifier: cercle c = cercle(O, passant=A)',
			'---',
			...BODY
		].join('\n');
		const { errors } = readConstructionHeader(source);
		expect(errors.map((e) => e.message).join(' ')).toMatch(/rotation/);
	});

	it('fenêtre trop allongée pour le rapporteur : refusée', () => {
		const source = [
			'fenetre: 0 ; 14 ; 0 ; 4',
			"verifier: point A' = rotation(A, centre=O, angle=50)",
			'---',
			'O = point(2, 1)',
			'A = point(5, 1)'
		].join('\n');
		expect(() => assertAuthor(source)).toThrow(/allongée/);
	});

	it('rapporteur qui sort de la fenêtre en O : refusé', () => {
		const source = [
			'fenetre: 0 ; 10 ; 0 ; 9',
			"verifier: point A' = rotation(A, centre=O, angle=50)",
			'---',
			'O = point(0.3, 0.3)',
			'A = point(4.3, 0.3)'
		].join('\n');
		expect(() => assertAuthor(source)).toThrow(/rapporteur/);
	});

	it('180° près du bord : accepté (le rapporteur n’y sert pas)', () => {
		const source = [
			'fenetre: 0 ; 10 ; 0 ; 9',
			"verifier: point A' = rotation(A, centre=O, angle=180)",
			'---',
			'O = point(5, 0.3)',
			'A = point(8, 0.3)'
		].join('\n');
		expect(() => assertAuthor(source)).not.toThrow();
	});
});

describe('rotation sur papier uni — jugement', () => {
	it('nominal : rapporteur, côté, cercle, point à l’intersection → juste', () => {
		expect(judge(ROTATION_50, construct(50))).toEqual({ status: 'correct' });
	});

	it('angle négatif (sens des aiguilles d’une montre), repère dans ce sens → juste', () => {
		expect(judge(ROTATION_MINUS_50, construct(50, -1))).toEqual({ status: 'correct' });
	});

	it('180° : la droite (OA) et le cercle suffisent, sans rapporteur → juste', () => {
		const source = figure("point A' = rotation(A, centre=O, angle=180)");
		const line = droite(O, A);
		const circle = cercle(O, A);
		const objects = [line, circle, point(crossing(line, circle, { x: 0, y: 4 }))];
		expect(judge(source, objects)).toEqual({ status: 'correct' });
	});

	// Le parseur refuse cette figure (revue de 71b) ; le juge reste une garde de plus
	it('outils: sans l’instrument, juge seul : une réponse forgée', () => {
		const source = figure("point A' = rotation(A, centre=O, angle=50)", BODY, [
			'outils: point, droite, compas'
		]);
		const { spec } = readConstructionHeader(source);
		const verdict = judgeConstruction(
			spec.checks,
			constructionPositions(source),
			serializeConstructionAnswer(construct(50)),
			constructionShapes(source),
			constructionExpected(source)
		);
		expect(verdict).toEqual({ status: 'incorrect' });
	});

	it('point posé pile au bon endroit sans construction → à l’œil', () => {
		expect(judge(ROTATION_50, [point(rotate(50))])).toEqual({
			status: 'incorrect',
			feedback: POINT_EYEBALLED_FEEDBACK
		});
	});

	it('tourné dans le mauvais sens → message du sens (inverse des aiguilles)', () => {
		expect(judge(ROTATION_50, construct(50, -1))).toEqual({
			status: 'incorrect',
			feedback: rotationSenseFeedback(50)
		});
		expect(rotationSenseFeedback(50)).toBe(
			'Tu as tourné dans le mauvais sens : la rotation tourne dans le sens inverse des aiguilles d’une montre.'
		);
	});

	it('angle négatif tourné dans l’autre sens → message du sens des aiguilles', () => {
		expect(judge(ROTATION_MINUS_50, construct(50))).toEqual({
			status: 'incorrect',
			feedback: rotationSenseFeedback(-50)
		});
		expect(rotationSenseFeedback(-50)).toBe(
			'Tu as tourné dans le mauvais sens : la rotation tourne dans le sens des aiguilles d’une montre.'
		);
	});

	it('bonne distance, mauvais angle → « L’angle AOA’ doit mesurer 50°. »', () => {
		const feedback = rotationAngleFeedback('A', 'O', "A'", 50);
		expect(feedback).toBe('L’angle AOA’ doit mesurer 50°.');
		expect(judge(ROTATION_50, construct(40))).toEqual({ status: 'incorrect', feedback });
	});

	it('bon angle, mauvaise distance → « OA’ doit être égal à OA »', () => {
		// Le cercle de centre A passant par O coupe le côté à 2 × 4 × cos 50° de O : construit
		const mark = repere(50);
		const side = droite(O, repereAt(mark));
		const circle = cercle(A, O);
		const objects = [mark, side, circle, point(crossing(side, circle, rotate(50, 5)))];
		const feedback = rotationDistanceFeedback('O', 'A', "A'");
		expect(feedback).toBe('OA’ doit être égal à OA : garde l’écartement du compas.');
		expect(judge(ROTATION_50, objects)).toEqual({ status: 'incorrect', feedback });
	});

	it('ni le bon angle ni la bonne distance → « pas à sa place »', () => {
		const mark = repere(40);
		const side = droite(O, repereAt(mark));
		const circle = cercle(A, O);
		const objects = [mark, side, circle, point(crossing(side, circle, rotate(40, 6)))];
		expect(judge(ROTATION_50, objects)).toEqual({
			status: 'incorrect',
			feedback: POINT_NOT_IN_PLACE_FEEDBACK
		});
	});

	it('sur quadrillage, rien ne change (rapporteur : réponse forgée)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 12',
			'grille: 1',
			'outils: point',
			"verifier: point A' = rotation(A, centre=O, angle=90)",
			'---',
			'O = point(6, 6)',
			'A = point(9, 6)'
		].join('\n');
		expect(judge(source, [point({ x: 6, y: 9 })])).toEqual({ status: 'correct' });
		expect(
			judge(source, [{ ...repere(90), vx: 6, vy: 6, ax: 9, ay: 6 }, point({ x: 6, y: 9 })])
		).toEqual({ status: 'incorrect' });
	});
});

describe('rotation sur papier uni — correction', () => {
	it('[OA] et [OA’] en pointillés, codés égaux, et l’arc de l’angle', () => {
		const { spec } = readConstructionHeader(ROTATION_50);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(ROTATION_50),
			constructionPositions(ROTATION_50)
		);
		const at = rotate(50);
		expect(solution.at.x).toBeCloseTo(at.x);
		expect(solution.at.y).toBeCloseTo(at.y);
		expect(solution.sides).toEqual([
			[O, A],
			[O, solution.at]
		]);
		expect(solution.marks).toEqual([
			{ from: O, to: A, count: 1 },
			{ from: O, to: solution.at, count: 1 }
		]);
		expect(solution.angle).toEqual({
			center: O,
			from: A,
			to: solution.at,
			measure: 50,
			sens: 1
		});
	});

	it('sur quadrillage, le point seul (comme avant)', () => {
		const { spec } = readConstructionHeader(ROTATION_50);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(ROTATION_50),
			constructionPositions(ROTATION_50),
			{ grid: true }
		);
		expect(solution.sides).toBeUndefined();
		expect(solution.angle).toBeUndefined();
	});
});
