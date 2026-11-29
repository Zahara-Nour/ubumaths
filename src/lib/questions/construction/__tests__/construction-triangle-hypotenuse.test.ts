/**
 * Juge d'une case « figure » : triangle rectangle dont l'hypoténuse est donnée
 * (`verifier: triangle ABC : CAB = 90 ; BC = 5 cm`, ou `BC = w` à reporter) —
 * outil n° 96 d'`outils-manquants`, lot `triangle-losange` (phase 0 :
 * `docs/wip/outil-triangle-losange-progress.md` § 1, « je te suis » de David le
 * 2026-11-29).
 *
 * [AB] est tracé, papier uni. L'élève trace la perpendiculaire à (AB) en A à
 * l'équerre, ouvre le compas sur la règle graduée (ou prend l'écartement de w au
 * Report), le pique en B : C au croisement de l'arc et de la perpendiculaire.
 * Puis [AC] et [BC]. Le compas seul (Q1) ; les deux côtés de (AB) (Q4) ; pas de
 * quadrillage (Q3).
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	severalTrianglesFeedback,
	sideEyeballedFeedback,
	vertexEyeballedFeedback,
	wrongLengthFeedback,
	wrongRuledLengthFeedback
} from '../triangle';
import { centeredRulerEyeballedFeedback } from '../circle';
import {
	intersectTraits,
	isStraight,
	perpendicularThrough,
	rulerGraduation,
	traitOf,
	type StraightTrait,
	type Trait
} from '../instruments';
import { solutionRulers, solutionTriangle } from '../drawing';
import { serializeConstructionAnswer, type DrawnObject, type DrawnRegle } from '../answer';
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

function figure(
	verifier: string,
	header: string[] = [],
	body: string[] = BODY,
	window = '0 ; 12 ; 0 ; 8'
): string {
	return [`fenetre: ${window}`, ...header, `verifier: ${verifier}`, '---', ...body].join('\n');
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
/** Compas piqué en `center`, ouvert jusqu'à `through` */
const cercle = (center: Position, through: Position): DrawnObject => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});
/** Compas piqué au 0 de la règle, ouvert sur sa graduation `mm` */
const opened = (ruler: DrawnRegle, mm: number): DrawnObject =>
	cercle({ x: ruler.ox, y: ruler.oy }, rulerGraduation(ruler, mm));
const report = (center: Position, a: Position, b: Position): DrawnObject => ({
	kind: 'report',
	cx: center.x,
	cy: center.y,
	ax: a.x,
	ay: a.y,
	bx: b.x,
	by: b.y
});

/** Le trait droit de la figure qui joint p et q (ce que l'équerre longe) */
function figureTrait(source: string, p: Position, q: Position): StraightTrait {
	const near = (u: Position, v: Position) => Math.hypot(u.x - v.x, u.y - v.y) < 1e-9;
	const trait = constructionShapes(source)
		?.traits.filter(isStraight)
		.find((t) => (near(t.a, p) && near(t.b, q)) || (near(t.a, q) && near(t.b, p)));
	if (!trait) throw new Error('trait introuvable');
	return trait;
}

/** Intersections de deux objets tracés (comme l'aimantation les donne), de bas en haut */
function cross(p: DrawnObject, q: DrawnObject): Position[] {
	return intersectTraits(traitOf(p) as Trait, traitOf(q) as Trait).sort((u, v) => u.y - v.y);
}

// Papier uni, fenêtre 12 × 8 (règle de 12 cm) : A(3 ; 3), B(7 ; 3), [AB] = 4 cm ;
// hypoténuse 5 cm → [AC] = 3 cm, C(3 ; 6) ou C(3 ; 0). w : segment de 5 cm à reporter, k de 6 cm.
const A = { x: 3, y: 3 };
const B = { x: 7, y: 3 };
const W = [
	{ x: 5, y: 7 },
	{ x: 10, y: 7 }
] as const;
const BODY = [
	'A = point(3, 3)',
	'B = point(7, 3)',
	's = segment(A, B)',
	'w = segment(point(5, 7), point(10, 7))',
	'k = segment(point(3, 7.5), point(9, 7.5))'
];
const HYP = figure('triangle ABC : CAB = 90 ; BC = 5 cm');
const HYP_W = figure('triangle ABC : CAB = 90 ; BC = w');
/** L'équerre le long de [AB], en A */
const SQUARE_A = perpendicularThrough(figureTrait(HYP, A, B), A);
/** Règle posée en B, vers la gauche (le long de [AB]) */
const RULER_B = regle(B, { x: 2, y: 3 });
const ARC_B = opened(RULER_B, 50);
const [C_BELOW, C] = cross(SQUARE_A, ARC_B);
const NOMINAL: DrawnObject[] = [SQUARE_A, RULER_B, ARC_B, segment(A, C), segment(B, C)];

describe('hypoténuse donnée : lecture de l’en-tête', () => {
	it('lit l’hypoténuse en mm ; palette Segment · Équerre · Compas · Règle graduée', () => {
		const { spec, errors } = readConstructionHeader(HYP);
		expect(errors).toEqual([]);
		expect(spec.checks).toEqual([
			{
				kind: 'triangle',
				points: ['A', 'B', 'C'],
				lengths: [{ side: ['B', 'C'], length: 50, unit: 'cm' }],
				angles: [{ vertex: 'A', base: 'B', measure: 90 }],
				line: 2
			}
		]);
		expect(spec.tools).toEqual(['segment', 'equerre', 'compas', 'regle']);
	});

	it('hypoténuse à reporter (Q2) : palette Segment · Équerre · Report', () => {
		const { spec, errors } = readConstructionHeader(HYP_W);
		expect(errors).toEqual([]);
		expect(spec.checks[0]).toMatchObject({
			lengths: [{ side: ['B', 'C'], source: ['w'] }],
			angles: [{ vertex: 'A', measure: 90 }]
		});
		expect(spec.tools).toEqual(['segment', 'equerre', 'report']);
	});

	it('l’angle droit en B, l’hypoténuse [AC]', () => {
		const { spec, errors } = readConstructionHeader(figure('triangle ABC : ABC = 90 ; AC = 5 cm'));
		expect(errors).toEqual([]);
		expect(spec.checks[0]).toMatchObject({
			lengths: [{ side: ['A', 'C'], length: 50 }],
			angles: [{ vertex: 'B', measure: 90 }]
		});
	});

	it('refuse l’hypoténuse sur quadrillage (Q3)', () => {
		expect(errorOf(figure('triangle ABC : CAB = 90 ; BC = AB', ['grille: 1'], BODY))).toMatch(
			/hypoténuse.*papier uni/
		);
		expect(
			errorOf(figure('triangle ABC : CAB = 90 ; BC = 5 carreaux', ['grille: 1'], BODY))
		).toMatch(/hypoténuse.*papier uni/);
	});

	it('refuse une palette sans le compas', () => {
		expect(
			errorOf(figure('triangle ABC : CAB = 90 ; BC = 5 cm', ['outils: segment, equerre, regle']))
		).toMatch(/compas/);
	});
});

describe('hypoténuse donnée : refus de l’auteur', () => {
	it('accepte les figures nominales', () => {
		expect(() => assertChecks(HYP)).not.toThrow();
		expect(() => assertChecks(HYP_W)).not.toThrow();
	});

	it('refuse une hypoténuse pas plus longue que [AB]', () => {
		const short = figure('triangle ABC : CAB = 90 ; BC = 4 cm');
		expect(() => assertChecks(short)).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(short)).toThrow(/hypoténuse \[BC\] doit être plus longue que \[AB\]/);
		expect(() => assertChecks(figure('triangle ABC : CAB = 90 ; BC = AB'))).toThrow(
			/plus longue que \[AB\]/
		);
	});

	it('refuse un triangle presque plat ([AC] sous 5 mm)', () => {
		// [AB] = 4 cm, BC = 4,1 cm → [AC] ≈ 0,9 cm : accepté ; 4 cm 0 mm + 1 mm de w : refusé
		expect(() => assertChecks(figure('triangle ABC : CAB = 90 ; BC = 41 mm'))).not.toThrow();
		const flat = figure(
			'triangle ABC : CAB = 90 ; BC = v',
			[],
			[...BODY, 'v = segment(point(5, 1), point(9.02, 1))']
		);
		expect(() => assertChecks(flat)).toThrow(/presque plat/);
	});

	it('refuse une hypoténuse plus longue que la règle', () => {
		const long = figure('triangle ABC : CAB = 90 ; BC = 13 cm');
		expect(() => assertChecks(long)).toThrow(/règle/);
	});

	it('refuse un sommet C hors de la fenêtre des deux côtés', () => {
		// [AC] = √(64 − 16) ≈ 6,9 cm : hors de la fenêtre (hauteur 8, A à 3)
		expect(() => assertChecks(figure('triangle ABC : CAB = 90 ; BC = 8 cm'))).toThrow(
			/hors de la fenêtre/
		);
	});
});

describe('hypoténuse en cm : verdict', () => {
	it('le croisement est bien C(3 ; 6)', () => {
		expect(C.x).toBeCloseTo(3);
		expect(C.y).toBeCloseTo(6);
		expect(C_BELOW.y).toBeCloseTo(0);
	});

	it('juste : équerre en A, compas en B ouvert sur 5 cm, [AC] et [BC]', () => {
		expect(judge(HYP, NOMINAL)).toMatchObject({ status: 'correct' });
	});

	it('juste de l’autre côté de (AB) (Q4)', () => {
		const below = [SQUARE_A, RULER_B, ARC_B, segment(A, C_BELOW), segment(B, C_BELOW)];
		expect(judge(HYP, below)).toMatchObject({ status: 'correct' });
	});

	it('sans l’équerre : côté tracé à l’œil', () => {
		expect(judge(HYP, [RULER_B, ARC_B, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: sideEyeballedFeedback('A', 'C')
		});
	});

	it('la règle tournée autour de B, sans compas (Q1) : C placé à l’œil', () => {
		const turned = regle(B, C);
		expect(judge(HYP, [SQUARE_A, turned, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: vertexEyeballedFeedback('C')
		});
	});

	it('compas ouvert sur 5 cm mais piqué en A (le mauvais sommet) : pique-le en B', () => {
		const rulerA = regle(A, { x: 3, y: 8 });
		const arcA = opened(rulerA, 50);
		const [, c] = cross(SQUARE_A, arcA);
		expect(judge(HYP, [SQUARE_A, rulerA, arcA, segment(A, c), segment(B, c)])).toMatchObject({
			status: 'incorrect',
			feedback: 'Ton compas est piqué en A : c’est [BC] qui mesure 5 cm, pique-le en B.'
		});
	});

	it('compas piqué en A qui ne passe pas par C : C placé à l’œil', () => {
		const rulerA = regle(A, { x: 3, y: 8 });
		const arcA = opened(rulerA, 20);
		expect(judge(HYP, [SQUARE_A, rulerA, arcA, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: vertexEyeballedFeedback('C')
		});
	});

	it('compas ouvert à l’œil (sans règle) : le message du compas', () => {
		const arc = cercle(B, { x: 2, y: 3 });
		expect(judge(HYP, [SQUARE_A, arc, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: centeredRulerEyeballedFeedback()
		});
	});

	it('compas ouvert sur 6 cm : la longueur lue', () => {
		const arc = opened(RULER_B, 60);
		const [, c] = cross(SQUARE_A, arc);
		expect(judge(HYP, [SQUARE_A, RULER_B, arc, segment(A, c), segment(B, c)])).toMatchObject({
			status: 'incorrect',
			feedback: wrongRuledLengthFeedback('B', 'C', 60, { length: 50, unit: 'cm' })
		});
	});

	it('deux triangles : faux', () => {
		const objects = [...NOMINAL, segment(A, C_BELOW), segment(B, C_BELOW)];
		expect(judge(HYP, objects)).toMatchObject({
			status: 'incorrect',
			feedback: severalTrianglesFeedback('A', 'B', 'C')
		});
	});

	it('un Report (hors palette) : réponse forgée', () => {
		const objects = [SQUARE_A, report(B, W[0], W[1]), segment(A, C), segment(B, C)];
		expect(judge(HYP, objects)).toMatchObject({ status: 'incorrect' });
	});
});

describe('hypoténuse à reporter : verdict', () => {
	const REPORT_B = report(B, W[0], W[1]);

	it('juste : équerre en A, report de w piqué en B, [AC] et [BC]', () => {
		expect(judge(HYP_W, [SQUARE_A, REPORT_B, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'correct'
		});
	});

	it('report de w piqué en A (le mauvais sommet) : pique-le en B', () => {
		const atA = report(A, W[0], W[1]);
		const [, c] = cross(SQUARE_A, atA);
		expect(judge(HYP_W, [SQUARE_A, atA, segment(A, c), segment(B, c)])).toMatchObject({
			status: 'incorrect',
			feedback: 'Ton compas est piqué en A : c’est [BC] qui mesure w, pique-le en B.'
		});
	});

	it('report de EF (deux points) piqué en A : la longueur nommée par ses deux points', () => {
		const source = figure(
			'triangle ABC : CAB = 90 ; BC = EF',
			[],
			[...BODY, 'E = point(5, 7)', 'F = point(10, 7)']
		);
		const atA = report(A, W[0], W[1]);
		const [, c] = cross(SQUARE_A, atA);
		expect(judge(source, [SQUARE_A, atA, segment(A, c), segment(B, c)])).toMatchObject({
			status: 'incorrect',
			feedback: 'Ton compas est piqué en A : c’est [BC] qui mesure EF, pique-le en B.'
		});
	});

	it('report piqué en A, d’un écartement pris hors de la figure : C placé à l’œil', () => {
		const atA = report(A, W[0], { x: 8, y: 7 });
		expect(judge(HYP_W, [SQUARE_A, atA, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: vertexEyeballedFeedback('C')
		});
	});

	it('report de k (6 cm) au lieu de w, en B : la longueur fausse', () => {
		const longer = report(B, { x: 3, y: 7.5 }, { x: 9, y: 7.5 });
		const [, c] = cross(SQUARE_A, longer);
		expect(judge(HYP_W, [SQUARE_A, longer, segment(A, c), segment(B, c)])).toMatchObject({
			status: 'incorrect',
			feedback: wrongLengthFeedback('B', 'C')
		});
	});
});

describe('hypoténuse donnée : correction', () => {
	it('l’arc du compas centré en B, de 5 cm ; la perpendiculaire et l’angle droit', () => {
		const correction = solutionTriangle(
			checksOf(HYP),
			constructionPositions(HYP),
			constructionShapes(HYP),
			[]
		);
		expect(correction?.arcs).toEqual([{ center: B, radius: 5 }]);
		expect(correction?.guides).toHaveLength(1);
		expect(correction?.rightAngles).toHaveLength(1);
	});

	it('la règle posée en B, vers C', () => {
		const rulers = solutionRulers(
			checksOf(HYP),
			constructionPositions(HYP),
			constructionShapes(HYP),
			[]
		);
		expect(rulers).toHaveLength(1);
		expect(rulers[0]).toMatchObject({ ox: 7, oy: 3 });
	});
});

describe('hypoténuse donnée : [AB] oblique, angle droit en B', () => {
	// A(2 ; 1), B(5 ; 5) : [AB] = 5 cm ; AC = 6 cm → [BC] = √11 ≈ 3,3 cm, un C de chaque côté
	const OBLIQUE_BODY = ['A = point(2, 1)', 'B = point(5, 5)', 's = segment(A, B)'];
	const OA = { x: 2, y: 1 };
	const OB = { x: 5, y: 5 };
	const SOURCE = figure('triangle ABC : ABC = 90 ; AC = 6 cm', [], OBLIQUE_BODY);
	const SQUARE_B = perpendicularThrough(figureTrait(SOURCE, OA, OB), OB);
	const RULER_A = regle(OA, OB);
	const ARC_A = opened(RULER_A, 60);
	const crossings = cross(SQUARE_B, ARC_A);

	it('les deux C sont dans la fenêtre, [BC] = √11', () => {
		expect(crossings).toHaveLength(2);
		for (const c of crossings) {
			expect(Math.hypot(c.x - OB.x, c.y - OB.y)).toBeCloseTo(Math.sqrt(11));
		}
		expect(() => assertChecks(SOURCE)).not.toThrow();
	});

	it('juste des deux côtés de (AB)', () => {
		for (const c of crossings) {
			const objects = [SQUARE_B, RULER_A, ARC_A, segment(OA, c), segment(OB, c)];
			expect(judge(SOURCE, objects)).toMatchObject({ status: 'correct' });
		}
	});

	it('compas ouvert sur 6,5 cm : [AC] mesure 6,5 cm', () => {
		const arc = opened(RULER_A, 65);
		const [c] = cross(SQUARE_B, arc);
		expect(judge(SOURCE, [SQUARE_B, RULER_A, arc, segment(OA, c), segment(OB, c)])).toMatchObject({
			status: 'incorrect',
			feedback: wrongRuledLengthFeedback('A', 'C', 65, { length: 60, unit: 'cm' })
		});
	});

	it('sans l’équerre : [BC] tracé à l’œil', () => {
		const [c] = crossings;
		expect(judge(SOURCE, [RULER_A, ARC_A, segment(OA, c), segment(OB, c)])).toMatchObject({
			status: 'incorrect',
			feedback: sideEyeballedFeedback('B', 'C')
		});
	});
});

describe('hypoténuse à reporter : sans équerre, deux C', () => {
	const REPORT_B = report(B, W[0], W[1]);

	it('sans l’équerre : côté tracé à l’œil', () => {
		expect(judge(HYP_W, [REPORT_B, segment(A, C), segment(B, C)])).toMatchObject({
			status: 'incorrect',
			feedback: sideEyeballedFeedback('A', 'C')
		});
	});

	it('deux C justes (un de chaque côté) : juste, comme le triangle rectangle à reporter', () => {
		const objects = [
			SQUARE_A,
			REPORT_B,
			segment(A, C),
			segment(B, C),
			segment(A, C_BELOW),
			segment(B, C_BELOW)
		];
		expect(judge(HYP_W, objects)).toMatchObject({ status: 'correct' });
	});
});
