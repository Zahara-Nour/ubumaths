/**
 * Juge d'une case « figure » : triangle par un côté, un angle adjacent et l'angle
 * opposé (`verifier: triangle ABC : CAB = 40 ; ACB = 75`) — outil n° 1, § 1c,
 * chantier `outil-figure-controles`, phase 0 validée par David le 2026-11-30
 * (`docs/archive/wip/outil-figure-controles/outil-figure-controles-progress.md` § 1c).
 *
 * L'élève calcule d'abord l'angle en B (180 − 40 − 75 = 65°), puis construit comme
 * pour un côté et deux angles. Erreur typique : 75° posé en B.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { assertConstructionChecks, judgeConstruction } from '../judge';
import { thirdAngleFeedback, wrongAngleTriangleFeedback } from '../triangle';
import { intersectTraits, repereAt, traitOf, type Trait } from '../instruments';
import { solutionTriangle } from '../drawing';
import { serializeConstructionAnswer, type DrawnObject, type DrawnRepere } from '../answer';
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

function figure(verifier: string, body: string[] = BODY, header: string[] = []): string {
	return ['fenetre: 0 ; 12 ; 0 ; 8', ...header, `verifier: ${verifier}`, '---', ...body].join('\n');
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
const droite = (p: Position, q: Position): DrawnObject => ({
	kind: 'droite',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});

const A = { x: 3, y: 3 };
const B = { x: 9, y: 3 };
const RADIUS = 2.8;
const BODY = ['A = point(3, 3)', 'B = point(9, 3)', 's = segment(A, B)'];
const OPPOSITE = figure('triangle ABC : CAB = 40 ; ACB = 75');

const repere = (center: Position, base: Position, deg: number, sens: 1 | -1): DrawnRepere => ({
	kind: 'repere',
	vx: center.x,
	vy: center.y,
	ax: base.x,
	ay: base.y,
	r: RADIUS,
	deg,
	sens
});

/** Le triangle construit avec ces repères : droites, puis côtés jusqu'à leur croisement */
function built(markA: DrawnRepere, markB: DrawnRepere): DrawnObject[] {
	const lineA = droite(A, repereAt(markA));
	const lineB = droite(B, repereAt(markB));
	const [c] = intersectTraits(traitOf(lineA) as Trait, traitOf(lineB) as Trait);
	return [markA, lineA, markB, lineB, segment(A, c), segment(B, c)];
}

const MARK_A = repere(A, B, 40, 1);

describe('triangle par un angle opposé : lecture de l’en-tête', () => {
	it('calcule l’angle en B, garde l’angle en C donné', () => {
		expect(checksOf(OPPOSITE)).toEqual([
			{
				kind: 'triangle',
				points: ['A', 'B', 'C'],
				lengths: [],
				angles: [
					{ vertex: 'A', base: 'B', measure: 40 },
					{ vertex: 'B', base: 'A', measure: 65, thirdAngle: 75 }
				],
				line: 2
			}
		]);
	});

	it('l’angle en C avec l’angle en B : calcule l’angle en A ; BCA admis, « ° »', () => {
		expect(checksOf(figure('triangle ABC : BCA = 75° ; ABC = 65'))[0]).toMatchObject({
			angles: [
				{ vertex: 'A', base: 'B', measure: 40, thirdAngle: 75 },
				{ vertex: 'B', base: 'A', measure: 65 }
			]
		});
	});

	it('refuse deux angles dont la somme atteint 180°', () => {
		expect(errorOf(figure('triangle ABC : CAB = 100 ; ACB = 80'))).toMatch(
			/ne font pas un triangle .*180°/
		);
	});

	it('revue : l’angle calculé serait droit : message propre, pas « l’angle droit en B … »', () => {
		const message = errorOf(figure('triangle ABC : CAB = 40 ; ACB = 50'));
		expect(message).toMatch(/l’angle en B vaut 180 − 40 − 50 = 90°/);
		expect(message).not.toMatch(/pas avec un autre angle/);
	});

	it('refuse l’angle en C avec une longueur', () => {
		expect(
			errorOf(
				figure('triangle ABC : AC = u ; ACB = 75', [
					...BODY,
					'u = segment(point(1, 7), point(5, 7))'
				])
			)
		).toMatch(/angle en C se donne avec un angle en A ou en B/);
	});
});

describe('triangle par un angle opposé : erreurs d’auteur', () => {
	it('le triangle nominal se publie', () => {
		expect(() => assertChecks(OPPOSITE)).not.toThrow();
	});

	it('le message d’auteur redit la ligne écrite (ACB, pas ABC)', () => {
		expect(() => assertChecks(figure('triangle ABC : CAB = 80 ; ACB = 20'))).toThrow(
			/triangle ABC : CAB = 80 ; ACB = 20/
		);
	});
});

describe('triangle par un angle opposé : verdict', () => {
	it('juste : 40° en A, 65° en B', () => {
		expect(judge(OPPOSITE, built(MARK_A, repere(B, A, 65, -1)))).toEqual({ status: 'correct' });
	});

	it('faux : 75° posé en B, « c’est l’angle en C »', () => {
		expect(judge(OPPOSITE, built(MARK_A, repere(B, A, 75, -1)))).toEqual({
			status: 'incorrect',
			feedback: thirdAngleFeedback(75, 'C', 'B')
		});
	});

	it('faux : une autre mesure en B, le message d’aujourd’hui', () => {
		expect(judge(OPPOSITE, built(MARK_A, repere(B, A, 70, -1)))).toEqual({
			status: 'incorrect',
			feedback: wrongAngleTriangleFeedback('ABC', 70, 65)
		});
	});

	it('revue : l’angle en C avec l’angle en B, 75° posé en A : « calcule d’abord l’angle en A »', () => {
		const source = figure('triangle ABC : ABC = 65 ; BCA = 75');
		expect(judge(source, built(repere(A, B, 75, 1), repere(B, A, 65, -1)))).toEqual({
			status: 'incorrect',
			feedback: thirdAngleFeedback(75, 'C', 'A')
		});
	});

	it('le message', () => {
		expect(thirdAngleFeedback(75, 'C', 'B')).toBe(
			'75°, c’est l’angle en C : calcule d’abord l’angle en B.'
		);
	});

	it('correction : les angles codés 40° et 65° (l’angle calculé)', () => {
		const correction = solutionTriangle(
			checksOf(OPPOSITE),
			constructionPositions(OPPOSITE),
			constructionShapes(OPPOSITE),
			[]
		);
		expect(correction?.angles.map((g) => [g.center, g.measure, g.sens])).toEqual([
			[A, 40, 1],
			[B, 65, -1]
		]);
	});
});
