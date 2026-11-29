/**
 * Case « figure » : construire puis mesurer sa figure (outil n° 97, lot
 * `construire-mesurer`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-construire-mesurer-progress.md`).
 *
 * `verifier: triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC` : l'élève construit
 * C, puis tape chaque mesure sous la figure (`mesure(3.4)`, une part par case, en
 * dernier dans la réponse). Le triangle d'abord, avec ses messages ; juste, chaque
 * mesure, calculée sur SON C : longueur arrondie au mm, juste à 1 mm près ; angle
 * arrondi au degré, juste à 1° près. Les règles et repères posés pour mesurer ne
 * sont pas notés.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import { missingSideFeedback } from '../triangle';
import {
	measureWrongScaleFeedback,
	missingMeasureFeedback,
	wrongMeasureFeedback
} from '../measure';
import { missingSegmentMeasureFeedback, wrongSegmentMeasureFeedback } from '../segment-measure';
import { intersectTraits, repereAt, rulerGraduation, traitOf, type Trait } from '../instruments';
import { solutionRulers, solutionTriangleMeasures } from '../drawing';
import {
	serializeMeasuredAnswer,
	serializeMeasuredAnswers,
	splitMeasuredAnswers,
	type DrawnObject,
	type DrawnRegle,
	type DrawnRepere
} from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

// Functions
function checksOf(source: string) {
	const { spec, errors } = readConstructionHeader(source);
	expect(errors).toEqual([]);
	return spec.checks;
}

function judge(source: string, objects: DrawnObject[], typed: (number | null)[]) {
	return judgeConstruction(
		checksOf(source),
		constructionPositions(source),
		serializeMeasuredAnswers(objects, typed),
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

function errorsOf(source: string): string {
	return readConstructionHeader(source)
		.errors.map((e) => e.message)
		.join(' | ');
}

const segment = (p: Position, q: Position): DrawnObject => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const regle = (origin: Position, toward: Position): DrawnRegle => ({
	kind: 'regle',
	ox: origin.x,
	oy: origin.y,
	bx: toward.x,
	by: toward.y,
	sens: 1
});
const cercle = (center: Position, through: Position): DrawnObject => ({
	kind: 'cercle',
	cx: center.x,
	cy: center.y,
	x: through.x,
	y: through.y
});
const droite = (p: Position, q: Position): DrawnObject => ({
	kind: 'droite',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const opened = (ruler: DrawnRegle, mm: number): DrawnObject =>
	cercle({ x: ruler.ox, y: ruler.oy }, rulerGraduation(ruler, mm));

/** Intersections de deux objets tracés (comme l'aimantation les donne), de bas en haut */
function cross(p: DrawnObject, q: DrawnObject): Position[] {
	return intersectTraits(traitOf(p) as Trait, traitOf(q) as Trait).sort((u, v) => u.y - v.y);
}

// 6-173 : papier uni, fenêtre 12 × 9 ; A(3 ; 4), B(9 ; 4), [AB] = 6 cm, M milieu de [AB],
// D(6 ; 7) au-dessus ; C avec AC = 4 cm et BC = 5 cm (MC = √11,5 ≈ 3,391 cm)
const A = { x: 3, y: 4 };
const B = { x: 9, y: 4 };
const M = { x: 6, y: 4 };
const BODY = [
	'A = point(3, 4)',
	'B = point(9, 4)',
	's = segment(A, B)',
	'M = milieu(A, B)',
	'D = point(6, 7)'
];

function figure(verifier: string, header: string[] = [], body: string[] = BODY): string {
	return ['fenetre: 0 ; 12 ; 0 ; 9', ...header, `verifier: ${verifier}`, '---', ...body].join('\n');
}

const SIDES = 'triangle ABC : AC = 4 cm ; BC = 5 cm';
const MC = figure(`${SIDES} · mesure MC`);
const RULER_A = regle(A, { x: 3, y: 8 });
const RULER_B = regle(B, { x: 5, y: 4 });
const ARC_A = opened(RULER_A, 40);
const ARC_B = opened(RULER_B, 50);
const [C_BELOW, C] = cross(ARC_A, ARC_B);
const BUILT: DrawnObject[] = [RULER_A, ARC_A, RULER_B, ARC_B, segment(A, C), segment(B, C)];
/** La règle posée de M vers C, pour mesurer (jamais notée) */
const MEASURING = regle(M, C);
const NOMINAL = [...BUILT, MEASURING];

describe('lecture de « triangle … · mesure … »', () => {
	it('lit le triangle puis la mesure ; palette du triangle (la règle y est déjà)', () => {
		const { spec, errors } = readConstructionHeader(MC);
		expect(errors).toEqual([]);
		expect(spec.checks.map((c) => c.kind)).toEqual(['triangle', 'mesure_segment']);
		expect(spec.checks[1]).toEqual({
			kind: 'mesure_segment',
			points: ['M', 'C'],
			unit: 'cm',
			line: 2
		});
		expect(spec.tools).toEqual(['segment', 'compas', 'regle']);
	});

	it('triangle par deux angles, puis longueurs et angle : la règle graduée s’ajoute', () => {
		const { spec, errors } = readConstructionHeader(
			figure('triangle ABC : CAB = 40 ; ABC = 65 · mesure AC · mesure BC · mesure ACB')
		);
		expect(errors).toEqual([]);
		expect(spec.checks.map((c) => c.kind)).toEqual([
			'triangle',
			'mesure_segment',
			'mesure_segment',
			'mesure'
		]);
		expect(spec.tools).toEqual(['rapporteur', 'droite', 'segment', 'regle']);
	});

	it('triangle de trois longueurs reportées, angle à mesurer : le rapporteur s’ajoute', () => {
		const { spec, errors } = readConstructionHeader(
			figure('triangle ABC : AC = AB ; BC = AB · mesure ACB')
		);
		expect(errors).toEqual([]);
		expect(spec.tools).toEqual(['segment', 'compas', 'report', 'droite', 'rapporteur']);
	});

	it('triangle rectangle : la règle graduée s’ajoute à l’équerre', () => {
		const { spec, errors } = readConstructionHeader(figure('triangle ABC : CAB = 90 · mesure BC'));
		expect(errors).toEqual([]);
		expect(spec.tools).toEqual(['segment', 'equerre', 'regle']);
	});

	it('outils: écrit sans la règle graduée : refusé', () => {
		expect(errorsOf(figure(`${SIDES} · mesure MC`, ['outils: segment, compas']))).toMatch(
			/compas ouvert sur la règle|règle graduée/
		);
		expect(
			errorsOf(
				figure('triangle ABC : CAB = 40 ; ABC = 65 · mesure AC', [
					'outils: rapporteur, droite, segment'
				])
			)
		).toContain('mesure AC : la longueur se lit à la règle graduée');
	});

	it('mesure MC en mm', () => {
		const { spec } = readConstructionHeader(figure(`${SIDES} · mesure MC en mm`));
		expect(spec.checks[1]).toMatchObject({ kind: 'mesure_segment', unit: 'mm' });
	});
});

describe('refus de l’auteur à la lecture', () => {
	it('mesure avec une autre vérification que le triangle', () => {
		expect(errorsOf(figure('mesure MC', ['verifier: droite_par A ; B']))).toContain(
			'mesure MC : une mesure ne se mêle pas à d’autres vérifications, sauf après un triangle à construire'
		);
	});

	it('plus d’une construction', () => {
		expect(errorsOf(figure(`${SIDES} · mesure MC`, ['verifier: droite_par A ; B']))).toContain(
			'mesure MC : une seule construction avant les mesures'
		);
	});

	it('plus de trois mesures', () => {
		expect(errorsOf(figure(`${SIDES} · mesure MC · mesure AC · mesure BC · mesure DC`))).toContain(
			'mesure DC : 3 mesures au plus après le triangle'
		);
	});

	it('la mesure avant le triangle', () => {
		expect(errorsOf(figure(`mesure MC · ${SIDES}`))).toContain(
			'mesure MC : écrire les mesures après le triangle'
		);
	});

	it('angle sans trois points distincts, segment de deux points identiques', () => {
		expect(errorsOf(figure(`${SIDES} · mesure ACA`))).toContain(
			'mesure ACA : trois points différents'
		);
		expect(errorsOf(figure(`${SIDES} · mesure CC`))).toContain(
			'mesure CC : deux points différents'
		);
	});

	it('rapporteur posé après un triangle', () => {
		expect(errorsOf(figure(`${SIDES} · mesure ACB, rapporteur posé`))).toContain(
			'après un triangle, l’élève pose le rapporteur lui-même'
		);
	});
});

describe('refus de l’auteur à la publication', () => {
	it('accepte la figure nominale', () => {
		expect(() => assertChecks(MC)).not.toThrow();
	});

	it('point inconnu', () => {
		expect(() => assertChecks(figure(`${SIDES} · mesure NC`))).toThrow(ConstructionAuthorError);
		expect(() => assertChecks(figure(`${SIDES} · mesure NC`))).toThrow(
			'verifier: mesure NC : le point N n’existe pas dans la figure'
		);
	});

	it('point invisible', () => {
		const body = [...BODY.slice(0, 3), 'M = milieu(A, B, visible=faux)', 'D = point(6, 7)'];
		expect(() => assertChecks(figure(`${SIDES} · mesure MC`, [], body))).toThrow(
			/n’est pas visible/
		);
	});

	it('le triangle reste vérifié (triangle impossible)', () => {
		expect(() => assertChecks(figure('triangle ABC : AC = 1 cm ; BC = 2 cm · mesure MC'))).toThrow(
			/ne font pas un triangle/
		);
	});
});

describe('réponse : tracés puis une part par case', () => {
	it('écrit et relit plusieurs mesures, case vide comprise', () => {
		const text = serializeMeasuredAnswers([segment(A, B)], [3.4, null, 75]);
		expect(text).toBe('segment(3;4;9;4)|mesure(3.4)|mesure()|mesure(75)');
		expect(splitMeasuredAnswers(text, 3)).toEqual({
			drawn: 'segment(3;4;9;4)',
			measures: [3.4, null, 75]
		});
	});

	it('rien de tapé : aucune part, toutes les cases vides', () => {
		expect(serializeMeasuredAnswers([segment(A, B)], [null, null])).toBe('segment(3;4;9;4)');
		expect(splitMeasuredAnswers('segment(3;4;9;4)', 2)).toEqual({
			drawn: 'segment(3;4;9;4)',
			measures: [null, null]
		});
	});

	it('la réponse ancienne à une mesure se relit', () => {
		const old = serializeMeasuredAnswer([segment(A, B)], 6);
		expect(splitMeasuredAnswers(old, 1)).toEqual({ drawn: 'segment(3;4;9;4)', measures: [6] });
	});

	it('pas autant de parts que de cases, ou une mesure au milieu : illisible', () => {
		expect(splitMeasuredAnswers('mesure(3)|mesure(4)', 3)).toBeNull();
		expect(splitMeasuredAnswers('mesure(3)|segment(3;4;9;4)', 1)).toBeNull();
	});
});

describe('juge : triangle puis [MC] (6-173)', () => {
	it('3,4 cm : juste ; la règle posée pour mesurer n’est pas notée', () => {
		expect(judge(MC, NOMINAL, [3.4])).toEqual({ status: 'correct' });
	});

	it('3,3 ; 3,5 ; 3,39 : justes (à 1 mm de 3,4)', () => {
		for (const typed of [3.3, 3.5, 3.39]) {
			expect(judge(MC, NOMINAL, [typed])).toEqual({ status: 'correct' });
		}
	});

	it('3,2 : faux, « Le segment [MC] mesure 3,4 cm, pas 3,2 cm. »', () => {
		expect(judge(MC, NOMINAL, [3.2])).toEqual({
			status: 'incorrect',
			feedback: wrongSegmentMeasureFeedback('MC', 3.2, 3.4, 'cm')
		});
		expect(wrongSegmentMeasureFeedback('MC', 3.2, 3.4, 'cm')).toBe(
			'Le segment [MC] mesure 3,4 cm, pas 3,2 cm.'
		);
	});

	it('en mm : 34 et 33 justes, 32 faux', () => {
		const mm = figure(`${SIDES} · mesure MC en mm`);
		expect(judge(mm, NOMINAL, [34])).toEqual({ status: 'correct' });
		expect(judge(mm, NOMINAL, [33])).toEqual({ status: 'correct' });
		expect(judge(mm, NOMINAL, [32])).toMatchObject({ status: 'incorrect' });
	});

	it('case vide : « Tape la longueur du segment [MC], en cm. »', () => {
		expect(judge(MC, NOMINAL, [null])).toEqual({
			status: 'incorrect',
			feedback: missingSegmentMeasureFeedback('MC', 'cm')
		});
		expect(missingSegmentMeasureFeedback('MC', 'cm')).toBe(
			'Tape la longueur du segment [MC], en cm.'
		);
	});

	it('triangle faux : le message du triangle, la mesure n’est pas jugée', () => {
		const missing = [RULER_A, ARC_A, RULER_B, ARC_B, segment(A, C), MEASURING];
		expect(judge(MC, missing, [3.4])).toEqual({
			status: 'incorrect',
			feedback: missingSideFeedback('B', 'C')
		});
	});

	it('rien de tracé, la mesure tapée : il manque les côtés', () => {
		expect(judge(MC, [], [3.4])).toMatchObject({ status: 'incorrect' });
	});

	it('rien du tout : vide', () => {
		expect(
			judgeConstruction(
				checksOf(MC),
				constructionPositions(MC),
				'',
				constructionShapes(MC),
				constructionExpected(MC)
			)
		).toEqual({ status: 'empty' });
	});

	it('C construit de l’autre côté de [AB] : la mesure suit le C de l’élève', () => {
		const DC = figure(`${SIDES} · mesure DC`);
		const above = [...BUILT, regle({ x: 6, y: 7 }, C)];
		const below = [RULER_A, ARC_A, RULER_B, ARC_B, segment(A, C_BELOW), segment(B, C_BELOW)];
		// C au-dessus : DC ≈ 0,81 cm ; au-dessous : DC ≈ 6,35 cm
		expect(judge(DC, above, [0.8])).toEqual({ status: 'correct' });
		expect(judge(DC, below, [6.4])).toEqual({ status: 'correct' });
		expect(judge(DC, below, [0.8])).toEqual({
			status: 'incorrect',
			feedback: 'Le segment [DC] mesure 6,4 cm, pas 0,8 cm.'
		});
	});

	it('la réponse ancienne à une mesure (`mesure(3)`) se juge', () => {
		expect(
			judgeConstruction(
				checksOf(MC),
				constructionPositions(MC),
				serializeMeasuredAnswer(NOMINAL, 3),
				constructionShapes(MC),
				constructionExpected(MC)
			)
		).toEqual({
			status: 'incorrect',
			feedback: 'Le segment [MC] mesure 3,4 cm, pas 3 cm.'
		});
	});
});

describe('juge : triangle par deux angles, puis le troisième angle (6G6A-6)', () => {
	// A(3 ; 3), B(9 ; 3), fenêtre 12 × 8 : le rapporteur (rayon 2,8) tient en A et en B
	const A2 = { x: 3, y: 3 };
	const B2 = { x: 9, y: 3 };
	const body = ['A = point(3, 3)', 'B = point(9, 3)', 's = segment(A, B)'];
	const source = (verifier: string) =>
		['fenetre: 0 ; 12 ; 0 ; 8', `verifier: ${verifier}`, '---', ...body].join('\n');
	const repere = (center: Position, base: Position, deg: number, sens: 1 | -1): DrawnRepere => ({
		kind: 'repere',
		vx: center.x,
		vy: center.y,
		ax: base.x,
		ay: base.y,
		r: 2.8,
		deg,
		sens
	});
	const MARK_A = repere(A2, B2, 40, 1);
	const MARK_B = repere(B2, A2, 65, -1);
	const LINE_A = droite(A2, repereAt(MARK_A));
	const LINE_B = droite(B2, repereAt(MARK_B));
	const [C2] = cross(LINE_A, LINE_B);
	const ANGLES: DrawnObject[] = [MARK_A, LINE_A, MARK_B, LINE_B, segment(A2, C2), segment(B2, C2)];
	const ACB = source('triangle ABC : CAB = 40 ; ABC = 65 · mesure ACB');

	it('75 : juste ; 74 et 76 : justes', () => {
		for (const typed of [75, 74, 76]) {
			expect(judge(ACB, ANGLES, [typed])).toEqual({ status: 'correct' });
		}
	});

	it('77 : faux, « L’angle mesure 75°, pas 77°. »', () => {
		expect(judge(ACB, ANGLES, [77])).toEqual({
			status: 'incorrect',
			feedback: wrongMeasureFeedback(77, 75)
		});
	});

	it('105 : la mauvaise graduation du rapporteur', () => {
		expect(judge(ACB, ANGLES, [105])).toEqual({
			status: 'incorrect',
			feedback: measureWrongScaleFeedback(105, 75)
		});
	});

	it('case vide : « Tape la mesure de l’angle ACB, en degrés. »', () => {
		expect(judge(ACB, ANGLES, [null])).toEqual({
			status: 'incorrect',
			feedback: missingMeasureFeedback('ACB')
		});
	});

	it('trois mesures : AC ≈ 5,6 cm, BC ≈ 4 cm, ACB = 75° ; la première fausse parle', () => {
		const all = source('triangle ABC : CAB = 40 ; ABC = 65 · mesure AC · mesure BC · mesure ACB');
		const ruled = [...ANGLES, regle(A2, C2)];
		expect(judge(all, ruled, [5.6, 4, 75])).toEqual({ status: 'correct' });
		expect(judge(all, ruled, [5.6, 4.2, 75])).toEqual({
			status: 'incorrect',
			feedback: 'Le segment [BC] mesure 4 cm, pas 4,2 cm.'
		});
		expect(judge(all, ruled, [5.6, null, 70])).toEqual({
			status: 'incorrect',
			feedback: missingSegmentMeasureFeedback('BC', 'cm')
		});
	});

	it('angle faux du triangle : son message, les mesures ne sont pas jugées', () => {
		const wrong = [repere(A2, B2, 140, 1), droite(A2, repereAt(repere(A2, B2, 140, 1)))];
		expect(judge(ACB, wrong, [75])).toMatchObject({ status: 'incorrect' });
		expect(judge(ACB, wrong, [75]).feedback).not.toContain('75°');
	});
});

describe('correction', () => {
	it('la longueur écrite le long de [MC], vers le C de l’élève ; les règles du triangle', () => {
		const source = MC;
		const checks = checksOf(source);
		const corrections = solutionTriangleMeasures(
			checks,
			constructionPositions(source),
			constructionShapes(source),
			NOMINAL
		);
		expect(corrections.segments).toEqual([{ from: M, to: C, text: '3,4 cm' }]);
		expect(corrections.angles).toEqual([]);
		// Les règles de la correction : celles du triangle coté en cm, pas celle de la mesure
		expect(
			solutionRulers(checks, constructionPositions(source), constructionShapes(source), NOMINAL)
		).toHaveLength(2);
	});

	it('l’angle ACB : l’arc codé de 75°', () => {
		const source = [
			'fenetre: 0 ; 12 ; 0 ; 8',
			'verifier: triangle ABC : CAB = 40 ; ABC = 65 · mesure ACB',
			'---',
			'A = point(3, 3)',
			'B = point(9, 3)',
			's = segment(A, B)'
		].join('\n');
		const corrections = solutionTriangleMeasures(
			checksOf(source),
			constructionPositions(source),
			constructionShapes(source),
			[]
		);
		expect(corrections.angles).toHaveLength(1);
		expect(corrections.angles[0]).toMatchObject({ measure: 75 });
	});
});
