/**
 * Juge d'une case « figure » : losange à construire (outil n° 106), phase 0 validée
 * par David le 2026-11-30 (`docs/wip/outil-triangle-losange-progress.md` § 2).
 *
 * - Par la diagonale (`losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm`) : [AC] tracée,
 *   B et D au compas ouvert à 5 cm sur la règle, piqué en A puis en C.
 * - Par un angle (`losange A ; B ; C ; D : DAB = 60`) : [AB] tracé, D au rapporteur et
 *   à la règle (ou au compas), C au croisement des arcs centrés en B et en D.
 *
 * Le juge regarde le résultat (Q4) ; les deux côtés de la droite donnée sont justes.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import {
	EXTRA_SEGMENT_FEEDBACK,
	NOT_CLOSED_FEEDBACK,
	assertConstructionChecks,
	judgeConstruction
} from '../judge';
import {
	losangeSidesFeedback,
	severalLosangesFeedback,
	sideEyeballedAngleFeedback
} from '../losange';
import { centeredRulerEyeballedFeedback } from '../circle';
import {
	vertexEyeballedFeedback,
	vertexOffGraduationFeedback,
	wrongAngleTriangleFeedback,
	wrongRuledLengthFeedback,
	wrongScaleAngleFeedback
} from '../triangle';
import { intersectTraits, repereAt, rulerGraduation, traitOf, type Trait } from '../instruments';
import { solutionLines, solutionRulers, solutionTriangle } from '../drawing';
import {
	serializeConstructionAnswer,
	type DrawnCircle,
	type DrawnObject,
	type DrawnRegle,
	type DrawnRepere
} from '../answer';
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

function errorOf(source: string): string | undefined {
	return readConstructionHeader(source).errors[0]?.message;
}

const segment = (p: Position, q: Position): DrawnObject => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
/** Règle posée : le 0 en `origin`, vers `toward` */
const regle = (origin: Position, toward: Position): DrawnRegle => ({
	kind: 'regle',
	ox: origin.x,
	oy: origin.y,
	bx: toward.x,
	by: toward.y,
	sens: 1
});
/** Compas piqué en `center`, passant par `through` */
const cercle = (center: Position, through: Position): DrawnCircle => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});
/** Compas ouvert sur la graduation `mm` d'une règle posée (son 0 au centre) */
const compasSurRegle = (ruler: DrawnRegle, mm: number): DrawnCircle =>
	cercle({ x: ruler.ox, y: ruler.oy }, rulerGraduation(ruler, mm));

const traitOfObject = (o: DrawnObject): Trait => {
	const t = traitOf(o);
	if (!t) throw new Error('pas un trait');
	return t;
};
/** Le croisement de deux objets que choisit `pick` (ce que fait l'aimantation) */
function crossing(p: DrawnObject, q: DrawnObject, pick: (x: Position) => boolean): Position {
	const found = intersectTraits(traitOfObject(p), traitOfObject(q)).find(pick);
	if (!found) throw new Error('pas de croisement');
	return found;
}

describe('losange par un côté et une diagonale', () => {
	const A = { x: 2, y: 5 };
	const C = { x: 10, y: 5 };
	const BODY = ['A = point(2, 5)', 'C = point(10, 5)', 'd = segment(A, C)'];
	const VERIFIER = 'losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm';
	const figure = (
		verifier = VERIFIER,
		header: string[] = [],
		body: string[] = BODY,
		window = '0 ; 12 ; 0 ; 10'
	) => [`fenetre: ${window}`, ...header, `verifier: ${verifier}`, '---', ...body].join('\n');
	const SOURCE = figure();
	const above = (p: Position) => p.y > 5 + 1e-6;
	const below = (p: Position) => p.y < 5 - 1e-6;

	const RULER_A = regle(A, C);
	const ARC_A = compasSurRegle(RULER_A, 50);
	const RULER_C = regle(C, A);
	const ARC_C = compasSurRegle(RULER_C, 50);
	const B = crossing(ARC_A, ARC_C, above);
	const D = crossing(ARC_A, ARC_C, below);
	const ARCS = [RULER_A, ARC_A, RULER_C, ARC_C];
	const SIDES = [segment(A, B), segment(B, C), segment(C, D), segment(D, A)];
	const NOMINAL: DrawnObject[] = [...ARCS, ...SIDES];

	describe('lecture de l’en-tête', () => {
		it('lit le côté et la diagonale ; palette Segment · Compas · Règle graduée', () => {
			const { spec, errors } = readConstructionHeader(SOURCE);
			expect(errors).toEqual([]);
			expect(spec.checks).toEqual([
				{
					kind: 'losange',
					points: ['A', 'B', 'C', 'D'],
					construction: {
						by: 'diagonale',
						side: { length: 50, unit: 'cm' },
						diagonal: { length: 80, unit: 'cm' }
					},
					line: 2
				}
			]);
			expect(spec.tools).toEqual(['segment', 'compas', 'regle']);
		});

		it('admet la diagonale d’abord, et BA / CA', () => {
			expect(errorOf(figure('losange A ; B ; C ; D : CA = 8 cm ; BA = 5 cm'))).toBeUndefined();
		});

		it('refuse un côté pas plus long que la moitié de la diagonale (les arcs ne se coupent pas)', () => {
			expect(errorOf(figure('losange A ; B ; C ; D : AB = 4 cm ; AC = 8 cm'))).toMatch(
				/plus long que la moitié de la diagonale/
			);
		});

		it('refuse un losange sans rien de donné, ou un autre côté que [AB]', () => {
			expect(errorOf(figure('losange A ; B ; C ; D'))).toMatch(/donner le côté et la diagonale/);
			expect(errorOf(figure('losange A ; B ; C ; D : BC = 5 cm ; AC = 8 cm'))).toMatch(
				/donner le côté \[AB\] et la diagonale \[AC\]/
			);
		});

		it('refuse trois sommets, le quadrillage, une autre vérification, un outil hors palette', () => {
			expect(errorOf(figure('losange A ; B ; C : AB = 5 cm ; AC = 8 cm'))).toMatch(
				/quatre sommets/
			);
			expect(errorOf(figure(VERIFIER, ['grille: 1']))).toMatch(/papier uni/);
			expect(errorOf(figure(`${VERIFIER} ; segment [AC]`))).toBeDefined();
			expect(errorOf(figure(VERIFIER, ['outils: segment, compas, regle, equerre']))).toMatch(
				/outil equerre hors de la palette/
			);
			expect(errorOf(figure(VERIFIER, ['outils: segment, compas']))).toMatch(
				/il faut la règle graduée/
			);
		});
	});

	describe('erreurs de l’auteur', () => {
		it('accepte la figure nominale', () => {
			expect(() => assertChecks(SOURCE)).not.toThrow();
		});

		it('refuse une diagonale qui n’est pas tracée, ou d’une autre longueur', () => {
			expect(() =>
				assertChecks(figure(VERIFIER, [], ['A = point(2, 5)', 'C = point(10, 5)']))
			).toThrow(/la diagonale \[AC\] doit être tracée/);
			expect(() => assertChecks(figure('losange A ; B ; C ; D : AB = 5 cm ; AC = 7 cm'))).toThrow(
				/mesure 8 cm dans la figure, pas 7 cm/
			);
		});

		it('refuse B ou D déjà dans la figure', () => {
			expect(() => assertChecks(figure(VERIFIER, [], [...BODY, 'B = point(6, 8)']))).toThrow(
				/B est déjà un point de la figure/
			);
		});

		it('refuse un losange qui ne tient pas dans la fenêtre (le 10 cm / 8 cm du BO)', () => {
			expect(() => assertChecks(figure('losange A ; B ; C ; D : AB = 10 cm ; AC = 8 cm'))).toThrow(
				/tenir dans la fenêtre/
			);
		});

		it('refuse un losange presque plat', () => {
			// Avec AC = 8 cm, le côté le plus court (4,1 cm) laisse B à 9 mm de (AC) : seule une
			// petite diagonale donne un losange presque plat
			const body = ['A = point(2, 5)', 'C = point(4, 5)', 'd = segment(A, C)'];
			expect(() =>
				assertChecks(figure('losange A ; B ; C ; D : AB = 1 cm 1 mm ; AC = 2 cm', [], body))
			).toThrow(/presque plat/);
		});
	});

	describe('verdict', () => {
		it('nominal : arcs de 5 cm en A et en C, les quatre côtés → juste', () => {
			expect(judge(SOURCE, NOMINAL)).toEqual({ status: 'correct' });
		});

		it('limite : un arc, B, puis l’autre arc → juste (l’ordre des gestes ne compte pas)', () => {
			const objects = [RULER_A, ARC_A, RULER_C, ARC_C, segment(A, B), segment(B, C)];
			expect(judge(SOURCE, [...objects, segment(C, D), segment(D, A)])).toEqual({
				status: 'correct'
			});
		});

		it('les côtés tracés dans l’autre ordre, et la diagonale [BD] → juste', () => {
			const objects = [...ARCS, segment(D, C), segment(C, B), segment(B, A), segment(A, D)];
			expect(judge(SOURCE, [...objects, segment(B, D)])).toEqual({ status: 'correct' });
		});

		it('compas ouvert à l’œil en A → « Ton compas est ouvert à l’œil »', () => {
			const arcA = cercle(A, { x: A.x, y: A.y + 5.04 });
			const b = crossing(arcA, ARC_C, above);
			const d = crossing(arcA, ARC_C, below);
			const sides = [segment(A, b), segment(b, C), segment(C, d), segment(d, A)];
			expect(judge(SOURCE, [RULER_C, ARC_C, arcA, ...sides])).toEqual({
				status: 'incorrect',
				feedback: centeredRulerEyeballedFeedback()
			});
		});

		it('B placé à la règle seule, à l’œil → « construis-le avec ton compas »', () => {
			const objects = [RULER_C, ARC_C, ...SIDES];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: vertexEyeballedFeedback('B')
			});
		});

		it('compas ouvert à 4,5 cm en C → « Ton côté [BC] mesure 4,5 cm au lieu de 5 cm »', () => {
			const arcC = compasSurRegle(RULER_C, 45);
			const b = crossing(ARC_A, arcC, above);
			const d = crossing(ARC_A, arcC, below);
			const objects = [RULER_A, ARC_A, RULER_C, arcC];
			const sides = [segment(A, b), segment(b, C), segment(C, d), segment(d, A)];
			expect(judge(SOURCE, [...objects, ...sides])).toEqual({
				status: 'incorrect',
				feedback: wrongRuledLengthFeedback('B', 'C', 45, { length: 50, unit: 'cm' })
			});
		});

		it('compas ouvert à 4,5 cm en A et en C → « Ton côté [AB] mesure 4,5 cm au lieu de 5 cm »', () => {
			const arcA = compasSurRegle(RULER_A, 45);
			const arcC = compasSurRegle(RULER_C, 45);
			const b = crossing(arcA, arcC, above);
			const d = crossing(arcA, arcC, below);
			const sides = [segment(A, b), segment(b, C), segment(C, d), segment(d, A)];
			expect(judge(SOURCE, [RULER_A, arcA, RULER_C, arcC, ...sides])).toEqual({
				status: 'incorrect',
				feedback: wrongRuledLengthFeedback('A', 'B', 45, { length: 50, unit: 'cm' })
			});
		});

		it('un côté manquant → figure pas fermée ; rien autour de [AC] → « Trace les côtés »', () => {
			expect(judge(SOURCE, [...ARCS, ...SIDES.slice(0, 3)])).toEqual({
				status: 'incorrect',
				feedback: NOT_CLOSED_FEEDBACK
			});
			expect(judge(SOURCE, ARCS)).toEqual({
				status: 'incorrect',
				feedback: losangeSidesFeedback(['A', 'B', 'C', 'D'])
			});
		});

		it('B et D du même côté de (AC) : pas de losange fermé', () => {
			const objects = [...ARCS, segment(A, B), segment(B, C)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: NOT_CLOSED_FEEDBACK
			});
		});

		it('un trait de trop → refusé', () => {
			expect(judge(SOURCE, [...NOMINAL, segment(B, { x: 1, y: 9 })])).toEqual({
				status: 'incorrect',
				feedback: EXTRA_SEGMENT_FEEDBACK
			});
		});

		it('un point ou un report : réponse forgée', () => {
			expect(judge(SOURCE, [...NOMINAL, { kind: 'point', x: 1, y: 1 }])).toEqual({
				status: 'incorrect'
			});
		});
	});

	describe('correction', () => {
		it('les quatre côtés, les arcs en A et en C, les côtés codés, pas de règle', () => {
			const source = SOURCE;
			const checks = checksOf(source);
			const points = constructionPositions(source);
			const shapes = constructionShapes(source);
			const lines = solutionLines(checks, points, [], shapes, constructionExpected(source));
			expect(lines).toHaveLength(4);
			const correction = solutionTriangle(checks, points, shapes, []);
			expect(correction?.arcs.map((arc) => arc.center)).toEqual([A, C]);
			expect(correction?.arcs[0].radius).toBeCloseTo(5);
			expect(correction?.marks).toHaveLength(4);
			expect(solutionRulers(checks, points, shapes, [])).toEqual([]);
		});
	});
});

describe('losange par un côté et un angle', () => {
	const A = { x: 4, y: 3 };
	const B = { x: 9, y: 3 };
	const BODY = ['A = point(4, 3)', 'B = point(9, 3)', 's = segment(A, B)'];
	const VERIFIER = 'losange A ; B ; C ; D : DAB = 60';
	const figure = (
		verifier = VERIFIER,
		header: string[] = [],
		body: string[] = BODY,
		window = '0 ; 13 ; 0 ; 9'
	) => [`fenetre: ${window}`, ...header, `verifier: ${verifier}`, '---', ...body].join('\n');
	const SOURCE = figure();
	/** Repère du rapporteur en A, base vers B */
	const repere = (deg: number, sens: 1 | -1 = 1): DrawnRepere => ({
		kind: 'repere',
		vx: A.x,
		vy: A.y,
		ax: B.x,
		ay: B.y,
		r: 3.15,
		deg,
		sens
	});
	const MARK = repere(60);
	const ALONG = regle(A, repereAt(MARK));
	const D = rulerGraduation(ALONG, 50);
	const ARC_B = cercle(B, A);
	const ARC_D = cercle(D, A);
	const notA = (p: Position) => Math.hypot(p.x - A.x, p.y - A.y) > 1e-6;
	const C = crossing(ARC_B, ARC_D, notA);
	const NOMINAL: DrawnObject[] = [
		MARK,
		ALONG,
		segment(A, D),
		ARC_B,
		ARC_D,
		segment(D, C),
		segment(C, B)
	];

	describe('lecture de l’en-tête', () => {
		it('lit l’angle ; palette Segment · Rapporteur · Compas · Règle graduée', () => {
			const { spec, errors } = readConstructionHeader(SOURCE);
			expect(errors).toEqual([]);
			expect(spec.checks).toEqual([
				{
					kind: 'losange',
					points: ['A', 'B', 'C', 'D'],
					construction: { by: 'angle', measure: 60 },
					line: 2
				}
			]);
			expect(spec.tools).toEqual(['segment', 'rapporteur', 'compas', 'regle']);
		});

		it('admet BAD ; refuse l’angle en B (Q3) et une mesure hors de 1° à 179°', () => {
			expect(errorOf(figure('losange A ; B ; C ; D : BAD = 60'))).toBeUndefined();
			expect(errorOf(figure('losange A ; B ; C ; D : ABC = 120'))).toMatch(
				/l’angle donné est celui en A/
			);
			expect(errorOf(figure('losange A ; B ; C ; D : DAB = 180'))).toMatch(/de 1 à 179/);
		});
	});

	describe('erreurs de l’auteur', () => {
		it('accepte la figure nominale', () => {
			expect(() => assertChecks(SOURCE)).not.toThrow();
		});

		it('refuse [AB] non tracé, ou pas en millimètres entiers', () => {
			expect(() => assertChecks(figure(VERIFIER, [], BODY.slice(0, 2)))).toThrow(
				/le côté \[AB\] doit être tracé/
			);
			expect(() =>
				assertChecks(
					figure(VERIFIER, [], ['A = point(4, 3)', 'B = point(9.04, 3)', 's = segment(A, B)'])
				)
			).toThrow(/nombre entier de millimètres/);
		});

		it('refuse un losange presque plat', () => {
			expect(() => assertChecks(figure('losange A ; B ; C ; D : DAB = 5'))).toThrow(/presque plat/);
		});
	});

	describe('verdict', () => {
		it('nominal : 60° au rapporteur, D à 5 cm sur la règle, arcs en B et en D → juste', () => {
			expect(judge(SOURCE, NOMINAL)).toEqual({ status: 'correct' });
		});

		it('limite : D au compas ouvert sur [AB] (piqué en A, passant par B) → juste', () => {
			const side = segment(A, rulerGraduation(ALONG, 70));
			const arcA = cercle(A, B);
			const d = crossing(side, arcA, () => true);
			const arcD = cercle(d, A);
			const c = crossing(ARC_B, arcD, notA);
			const objects = [MARK, side, arcA, ARC_B, arcD, segment(d, c), segment(c, B)];
			expect(judge(SOURCE, objects)).toEqual({ status: 'correct' });
		});

		it('arcs ouverts sur la règle : en B (règle vers A), en D (règle vers la droite) → juste', () => {
			const rulerB = regle(B, A);
			const arcB = compasSurRegle(rulerB, 50);
			const rulerD = regle(D, { x: D.x + 3, y: D.y });
			const arcD = compasSurRegle(rulerD, 50);
			const c = crossing(arcB, arcD, notA);
			const objects = [MARK, ALONG, segment(A, D), rulerB, arcB, rulerD, arcD];
			expect(judge(SOURCE, [...objects, segment(D, c), segment(c, B)])).toEqual({
				status: 'correct'
			});
		});

		it('compas ouvert à l’œil en D (5,03 cm, vu à l’écran) → « Ton compas est ouvert à l’œil »', () => {
			const rulerD = regle(D, { x: D.x + 3, y: D.y + 0.6 });
			const arcD = cercle(D, { x: D.x + 5.03, y: D.y - 0.02 });
			const c = crossing(ARC_B, arcD, (p) => p.x > 9);
			const objects = [MARK, ALONG, segment(A, D), ARC_B, rulerD, arcD];
			expect(judge(SOURCE, [...objects, segment(D, c), segment(c, B)])).toEqual({
				status: 'incorrect',
				feedback: centeredRulerEyeballedFeedback()
			});
		});

		it('rapporteur posé en B, 60° bien lu (DAB = 120°) → angle faux, pas « mauvaise graduation »', () => {
			const markB: DrawnRepere = { ...repere(60, -1), vx: B.x, vy: B.y, ax: A.x, ay: A.y };
			const alongB = regle(B, repereAt(markB));
			const c = rulerGraduation(alongB, 50);
			const d = { x: c.x - 5, y: c.y };
			const arcA = cercle(A, B);
			const arcC = cercle(c, B);
			const objects = [markB, alongB, segment(B, c), arcA, arcC, segment(c, d), segment(d, A)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: wrongAngleTriangleFeedback('DAB', 120, 60)
			});
		});

		it('angle obtus (DAB = 120) → juste', () => {
			const source = figure('losange A ; B ; C ; D : DAB = 120');
			const mark = repere(120);
			const along = regle(A, repereAt(mark));
			const d = rulerGraduation(along, 50);
			const arcD = cercle(d, A);
			const c = crossing(ARC_B, arcD, notA);
			const objects = [mark, along, segment(A, d), ARC_B, arcD, segment(d, c), segment(c, B)];
			expect(judge(source, objects)).toEqual({ status: 'correct' });
		});

		it('angle tracé sous (AB) → juste (les deux côtés sont justes)', () => {
			const body = ['A = point(4, 4.5)', 'B = point(9, 4.5)', 's = segment(A, B)'];
			const source = figure(VERIFIER, [], body, '0 ; 13 ; 0 ; 9');
			const a = { x: 4, y: 4.5 };
			const b = { x: 9, y: 4.5 };
			const mark: DrawnRepere = { ...repere(60, -1), vx: a.x, vy: a.y, ax: b.x, ay: b.y };
			const along = regle(a, repereAt(mark));
			const d = rulerGraduation(along, 50);
			const arcB = cercle(b, a);
			const arcD = cercle(d, a);
			const c = crossing(arcB, arcD, (p) => Math.hypot(p.x - a.x, p.y - a.y) > 1e-6);
			const objects = [mark, along, segment(a, d), arcB, arcD, segment(d, c), segment(c, b)];
			expect(judge(source, objects)).toEqual({ status: 'correct' });
		});

		it('côté d’angle en un seul long segment, D au bout de [DC] sur la graduation 5 cm → juste', () => {
			const side = segment(A, rulerGraduation(ALONG, 70));
			const objects = [MARK, ALONG, side, ARC_B, ARC_D, segment(D, C), segment(C, B)];
			expect(judge(SOURCE, objects)).toEqual({ status: 'correct' });
		});

		it('les diagonales tracées en plus → juste', () => {
			expect(judge(SOURCE, [...NOMINAL, segment(A, C), segment(B, D)])).toEqual({
				status: 'correct'
			});
		});

		it('angle à 120° (mauvaise graduation) → « tu as lu la mauvaise graduation »', () => {
			const mark = repere(120);
			const along = regle(A, repereAt(mark));
			const d = rulerGraduation(along, 50);
			const arcD = cercle(d, A);
			const c = crossing(ARC_B, arcD, notA);
			const objects = [mark, along, segment(A, d), ARC_B, arcD, segment(d, c), segment(c, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: wrongScaleAngleFeedback('DAB', 120, 60)
			});
		});

		it('angle à 55° → « Ton angle DAB mesure 55° au lieu de 60° »', () => {
			const mark = repere(55);
			const along = regle(A, repereAt(mark));
			const d = rulerGraduation(along, 50);
			const arcD = cercle(d, A);
			const c = crossing(ARC_B, arcD, notA);
			const objects = [mark, along, segment(A, d), ARC_B, arcD, segment(d, c), segment(c, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: wrongAngleTriangleFeedback('DAB', 55, 60)
			});
		});

		it('D à 4 cm → « Ton côté [AD] mesure 4 cm au lieu de 5 cm »', () => {
			const d = rulerGraduation(ALONG, 40);
			const arcD = cercle(d, { x: d.x + 5, y: d.y });
			const c = { x: d.x + 5, y: d.y };
			const objects = [MARK, ALONG, segment(A, d), ARC_B, arcD, segment(d, c), segment(c, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: wrongRuledLengthFeedback('A', 'D', 40, { length: 50, unit: 'cm' })
			});
		});

		it('D sans rapporteur, à l’œil → « trace [AD] avec le rapporteur »', () => {
			const objects = [ALONG, segment(A, D), ARC_B, ARC_D, segment(D, C), segment(C, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: sideEyeballedAngleFeedback('A', 'D')
			});
		});

		it('D sur le côté d’angle sans règle ni compas → « arrête [AD] sur une graduation »', () => {
			// Sans l'arc centré en B : à 60°, il couperait le côté d'angle en D (ABD équilatéral)
			const side = segment(A, rulerGraduation(ALONG, 70));
			const objects = [MARK, side, ARC_D, segment(D, C), segment(C, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: vertexOffGraduationFeedback('A', 'D')
			});
		});

		it('C placé à l’œil (sans les arcs) → « construis-le avec ton compas »', () => {
			const objects = [MARK, ALONG, segment(A, D), segment(D, C), segment(C, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: vertexEyeballedFeedback('C')
			});
		});

		it('le côté d’angle prolongé au-delà de D → juste', () => {
			const side = segment(A, rulerGraduation(ALONG, 70));
			const objects = [MARK, ALONG, side, segment(A, D), ARC_B, ARC_D, segment(D, C)];
			expect(judge(SOURCE, [...objects, segment(C, B)])).toEqual({ status: 'correct' });
		});

		it('deux losanges → « Trace un seul losange »', () => {
			const c2 = { x: C.x + 0.5, y: C.y };
			const objects = [...NOMINAL, segment(D, c2), segment(c2, B)];
			expect(judge(SOURCE, objects)).toEqual({
				status: 'incorrect',
				feedback: severalLosangesFeedback(['A', 'B', 'C', 'D'])
			});
		});
	});

	describe('correction', () => {
		it('trois côtés, les arcs en B et en D, l’angle de 60° en A', () => {
			const checks = checksOf(SOURCE);
			const points = constructionPositions(SOURCE);
			const shapes = constructionShapes(SOURCE);
			const lines = solutionLines(checks, points, [], shapes, constructionExpected(SOURCE));
			expect(lines).toHaveLength(3);
			const correction = solutionTriangle(checks, points, shapes, []);
			expect(correction?.arcs).toHaveLength(2);
			expect(correction?.angles).toMatchObject([{ center: A, measure: 60, sens: 1 }]);
		});
	});
});
