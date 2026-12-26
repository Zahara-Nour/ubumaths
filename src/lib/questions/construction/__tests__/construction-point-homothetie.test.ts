/**
 * Image d'un point par une homothétie, sur papier uni (outil n° 71b, chantier
 * `outil-figure-controles`, phase 0 validée par David le 2026-11-30, journal § 5).
 *
 * `verifier: point A' = homothetie(A, centre=O, rapport=1.5)` sans `grille:` : l'élève
 * trace (OA), pose la règle graduée 0 en O le long de (OA) (de l'autre côté de O si le
 * rapport est négatif), et marque le point sur la graduation de OA' = 1,5 × OA.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction, type Position } from '../judge';
import {
	POINT_EYEBALLED_FEEDBACK,
	homothetyAlignedFeedback,
	homothetyDistanceFeedback,
	homothetySideFeedback,
	pointSolution
} from '../point';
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
	['fenetre: 0 ; 12 ; 0 ; 9', ...header, `verifier: ${verifier}`, '---', ...body].join('\n');

const O = { x: 4, y: 4 };
const A = { x: 8, y: 4 };
const BODY = ['O = point(4, 4)', 'A = point(8, 4)'];
const HOMOTHETY_15 = figure("point A' = homothetie(A, centre=O, rapport=1.5)");
const HOMOTHETY_MINUS_05 = figure("point A' = homothetie(A, centre=O, rapport=-0.5)");

const droite = (p: Position, q: Position): DrawnObject => ({
	kind: 'droite',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
/** La règle graduée, son 0 en `origin`, graduée vers `toward` */
const regle = (origin: Position, toward: Position): DrawnObject => ({
	kind: 'regle',
	ox: origin.x,
	oy: origin.y,
	bx: toward.x,
	by: toward.y,
	sens: 1
});
const point = (p: Position): DrawnObject => ({ kind: 'point', x: p.x, y: p.y });

/** Le geste : (OA), règle 0 en O vers `toward` (sur (OA)), point en `at` (une graduation) */
const construct = (toward: Position, at: Position): DrawnObject[] => [
	droite(O, A),
	regle(O, toward),
	point(at)
];

describe('homothétie sur papier uni — lecture', () => {
	it('sans outils:, la palette du point gagne la règle graduée', () => {
		const { spec, errors } = readConstructionHeader(HOMOTHETY_15);
		expect(errors).toEqual([]);
		expect(spec.tools).toContain('regle');
		expect(spec.tools).toContain('droite');
		expect(spec.tools).toContain('point');
	});

	it('un symétrique sur papier uni n’a toujours pas la règle graduée', () => {
		const { spec } = readConstructionHeader(figure("point A' = symetrie(A, centre=O)"));
		expect(spec.tools).not.toContain('regle');
	});

	it('regle écrite dans outils: : acceptée pour une homothétie', () => {
		const { errors } = readConstructionHeader(
			figure("point A' = homothetie(A, centre=O, rapport=1.5)", BODY, [
				'outils: point, droite, regle'
			])
		);
		expect(errors).toEqual([]);
	});

	it('les arguments nommés dans l’autre ordre', () => {
		const source = figure("point A' = homothetie(A, rapport=1.5, centre=O)");
		expect(judge(source, construct(A, { x: 10, y: 4 }))).toEqual({ status: 'correct' });
	});
});

describe('homothétie sur papier uni — erreurs d’auteur', () => {
	it('homothétie acceptée sans quadrillage', () => {
		expect(() => assertAuthor(HOMOTHETY_15)).not.toThrow();
		expect(() => assertAuthor(HOMOTHETY_MINUS_05)).not.toThrow();
	});

	it('OA qui ne tombe pas sur un millimètre : refusé', () => {
		const body = ['O = point(4, 4)', 'A = point(7.25, 4)'];
		expect(() =>
			assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=1.6)", body))
		).toThrow(/OA.*millimètre/);
	});

	it('OA’ qui ne tombe pas sur un millimètre : refusé', () => {
		const body = ['O = point(4, 4)', 'A = point(7.3, 4)'];
		expect(() =>
			assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=1.5)", body))
		).toThrow(/OA’.*millimètre/);
	});

	it('OA’ plus long que la règle : refusé', () => {
		const body = ['O = point(0.5, 0.5)', 'A = point(4.5, 3.5)'];
		expect(() =>
			assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=2.6)", body))
		).toThrow(/plus long que la règle/);
	});

	it('rapport nul ou non numérique : refusé', () => {
		expect(() => assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=0)"))).toThrow(
			/rapport/
		);
		expect(() => assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=k)"))).toThrow(
			/rapport/
		);
	});

	it('centre caché : l’élève ne peut pas y poser la règle', () => {
		const body = ['O = point(4, 4, visible=faux)', 'A = point(8, 4)'];
		expect(() =>
			assertAuthor(figure("point A' = homothetie(A, centre=O, rapport=1.5)", body))
		).toThrow(/O n’est pas visible/);
	});

	it('homothétie dans un programme de construction : refusée (elle se fait seule)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 9',
			'outils: compas, droite, point, regle',
			"verifier: point A' = homothetie(A, centre=O, rapport=1.5)",
			'verifier: cercle c = cercle(O, passant=A)',
			'---',
			...BODY
		].join('\n');
		const { errors } = readConstructionHeader(source);
		expect(errors.map((e) => e.message).join(' ')).toMatch(/homothétie/);
	});

	// Revue de 71b : sans la règle (ou sans le rapporteur, 71a), la question est impossible
	it('outils: écrit sans regle : refusé (la question serait impossible)', () => {
		const { errors } = readConstructionHeader(
			figure("point A' = homothetie(A, centre=O, rapport=1.5)", BODY, [
				'outils: point, droite, compas'
			])
		);
		expect(errors.map((e) => e.message).join(' ')).toMatch(/ajouter regle à outils:/);
	});

	it('rotation, outils: écrit sans rapporteur : refusé', () => {
		const { errors } = readConstructionHeader(
			figure("point A' = rotation(A, centre=O, angle=50)", BODY, ['outils: point, droite, compas'])
		);
		expect(errors.map((e) => e.message).join(' ')).toMatch(/ajouter rapporteur à outils:/);
	});

	it('sur quadrillage, regle dans outils: : refusée (on compte les carreaux)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 9',
			'grille: 1',
			'outils: point, regle',
			"verifier: point A' = homothetie(A, centre=O, rapport=1.5)",
			'---',
			...BODY
		].join('\n');
		expect(readConstructionHeader(source).errors).not.toEqual([]);
	});
});

describe('homothétie sur papier uni — jugement', () => {
	it('nominal : (OA), règle 0 en O vers A, point à 6 cm → juste', () => {
		expect(judge(HOMOTHETY_15, construct(A, { x: 10, y: 4 }))).toEqual({ status: 'correct' });
	});

	it('rapport négatif : règle de l’autre côté de O, le long de (OA) → juste', () => {
		expect(judge(HOMOTHETY_MINUS_05, construct({ x: 0, y: 4 }, { x: 2, y: 4 }))).toEqual({
			status: 'correct'
		});
	});

	// Le parseur refuse cette figure (revue de 71b) ; le juge reste une garde de plus
	it('outils: sans l’instrument, juge seul : une réponse forgée', () => {
		const source = figure("point A' = homothetie(A, centre=O, rapport=1.5)", BODY, [
			'outils: point, droite, compas'
		]);
		const { spec } = readConstructionHeader(source);
		const verdict = judgeConstruction(
			spec.checks,
			constructionPositions(source),
			serializeConstructionAnswer(construct(A, { x: 10, y: 4 })),
			constructionShapes(source),
			constructionExpected(source)
		);
		expect(verdict).toEqual({ status: 'incorrect' });
	});

	it('point posé pile au bon endroit sans règle → à l’œil', () => {
		expect(judge(HOMOTHETY_15, [droite(O, A), point({ x: 10, y: 4 })])).toEqual({
			status: 'incorrect',
			feedback: POINT_EYEBALLED_FEEDBACK
		});
	});

	it('milieu juste et A’ à l’œil : le message général, pas celui du milieu (revue)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 9',
			'outils: point, droite, compas, regle',
			"verifier: point A' = homothetie(A, centre=O, rapport=1.5)",
			'verifier: point M = milieu(O, A)',
			'---',
			...BODY
		].join('\n');
		const objects = [regle(O, A), point({ x: 6, y: 4 }), point({ x: 10.03, y: 4.2 })];
		expect(judge(source, objects)).toEqual({
			status: 'incorrect',
			feedback: POINT_EYEBALLED_FEEDBACK
		});
	});

	it('pas sur (OA) → « O, A et A’ doivent être alignés. »', () => {
		const body = [...BODY, 'B = point(4, 8)'];
		const source = figure("point A' = homothetie(A, centre=O, rapport=1.5)", body);
		const feedback = homothetyAlignedFeedback('O', 'A', "A'");
		expect(feedback).toBe('O, A et A’ doivent être alignés.');
		expect(judge(source, [regle(O, { x: 4, y: 8 }), point({ x: 4, y: 7 })])).toEqual({
			status: 'incorrect',
			feedback
		});
	});

	it('rapport positif, de l’autre côté de O → message du côté', () => {
		const feedback = homothetySideFeedback('O', 'A', "A'", 1.5);
		expect(feedback).toBe('Le rapport est positif : A’ est du même côté de O que A.');
		expect(judge(HOMOTHETY_15, construct({ x: 0, y: 4 }, { x: 1, y: 4 }))).toEqual({
			status: 'incorrect',
			feedback
		});
	});

	it('rapport négatif, du côté de A → message du côté', () => {
		const feedback = homothetySideFeedback('O', 'A', "A'", -0.5);
		expect(feedback).toBe('Le rapport est négatif : A’ est de l’autre côté de O.');
		expect(judge(HOMOTHETY_MINUS_05, construct(A, { x: 6, y: 4 }))).toEqual({
			status: 'incorrect',
			feedback
		});
	});

	it('aligné, bon côté, mauvaise graduation → « OA’ doit mesurer 1,5 fois OA. »', () => {
		const feedback = homothetyDistanceFeedback('O', 'A', "A'", 1.5);
		expect(feedback).toBe('OA’ doit mesurer 1,5 fois OA.');
		expect(judge(HOMOTHETY_15, construct(A, { x: 9, y: 4 }))).toEqual({
			status: 'incorrect',
			feedback
		});
	});

	it('rapport négatif, mauvaise graduation : la mesure sans signe', () => {
		expect(homothetyDistanceFeedback('O', 'A', "A'", -0.5)).toBe('OA’ doit mesurer 0,5 fois OA.');
		expect(judge(HOMOTHETY_MINUS_05, construct({ x: 0, y: 4 }, { x: 1, y: 4 }))).toEqual({
			status: 'incorrect',
			feedback: homothetyDistanceFeedback('O', 'A', "A'", -0.5)
		});
	});

	it('sur quadrillage, rien ne change (règle : réponse forgée)', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 9',
			'grille: 1',
			'outils: point',
			"verifier: point A' = homothetie(A, centre=O, rapport=1.5)",
			'---',
			'O = point(4, 4)',
			'A = point(8, 4)'
		].join('\n');
		expect(judge(source, [point({ x: 10, y: 4 })])).toEqual({ status: 'correct' });
		expect(judge(source, [regle(O, A), point({ x: 10, y: 4 })])).toEqual({
			status: 'incorrect'
		});
	});
});

describe('homothétie sur papier uni — correction', () => {
	it('[OA] et [OA’] en pointillés', () => {
		const { spec } = readConstructionHeader(HOMOTHETY_MINUS_05);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(HOMOTHETY_MINUS_05),
			constructionPositions(HOMOTHETY_MINUS_05)
		);
		expect(solution.at.x).toBeCloseTo(2);
		expect(solution.at.y).toBeCloseTo(4);
		expect(solution.sides).toEqual([
			[O, A],
			[O, solution.at]
		]);
		expect(solution.marks).toBeUndefined();
	});

	it('sur quadrillage, le point seul (comme avant)', () => {
		const { spec } = readConstructionHeader(HOMOTHETY_15);
		const [solution] = pointSolution(
			spec.checks as PointCheck[],
			constructionExpected(HOMOTHETY_15),
			constructionPositions(HOMOTHETY_15),
			{ grid: true }
		);
		expect(solution.sides).toBeUndefined();
	});
});
