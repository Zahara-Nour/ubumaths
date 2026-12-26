/**
 * Demi-droite et segment tracés avec une droite, point placé sous condition (outil n° 85,
 * chantier `outil-demi-droite`, phase 0 validée par David le 2026-11-29,
 * `docs/wip/outil-demi-droite-progress.md` § 1).
 *
 * Dans une figure composée : `droite_par A ; B` (la droite (AB)), `segment [AC]`,
 * `demidroite [CD)` (outil demi-droite : l'origine, puis un point de passage),
 * `point E = intersection(droite(A, B), demidroite(C, D))` (place exacte) et
 * `point F sur (AB) hors de [AB]` (sur quadrillage, n'importe quel nœud qui remplit la
 * condition). Sur quadrillage, une figure composée faite de ces traits et de points se
 * prend désormais.
 */
import { describe, it, expect } from 'vitest';
import '../positions-setup';
import { constructionExpected, constructionPositions, constructionShapes } from '../positions';
import { ConstructionAuthorError, assertConstructionChecks, judgeConstruction } from '../judge';
import {
	pointNotOnFeedback,
	pointOnNamedFeedback,
	pointOnMissingFeedback,
	pointInsideFeedback,
	rayAsLineFeedback,
	rayAsSegmentFeedback,
	rayMissingFeedback,
	rayReversedFeedback
} from '../ray';
import { solutionLines } from '../drawing';
import { compositeSteps } from '../composite';
import { parseConstructionAnswer, serializeConstructionAnswer, type DrawnObject } from '../answer';
import type { Position } from '../judge';
import { readConstructionHeader } from '#lib/ubumark/parser/construction-parser.ts';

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

const line = (
	kind: 'droite' | 'segment' | 'demidroite',
	p: Position,
	q: Position
): DrawnObject => ({
	kind,
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});
const point = (p: Position): DrawnObject => ({ kind: 'point', ...p });

// Quadrillage 0..10 × 0..8 ; (AB) : y = 2 ; [CD) part de C(5 ; 6) vers le bas, coupe (AB) en
// E(5 ; 2), au-delà de D
const A = { x: 1, y: 2 };
const B = { x: 3, y: 2 };
const C = { x: 5, y: 6 };
const D = { x: 5, y: 4 };
const E = { x: 5, y: 2 };
const F = { x: 7, y: 2 };

const BODY = ['A = point(1, 2)', 'B = point(3, 2)', 'C = point(5, 6)', 'D = point(5, 4)'];

function figure(
	verifiers: string[],
	{ grid = true, tools = 'droite, segment, demidroite, point', extra = [] as string[] } = {}
) {
	return [
		'fenetre: 0 ; 10 ; 0 ; 8',
		...(grid ? ['grille: 1'] : []),
		`outils: ${tools}`,
		...verifiers.map((v) => `verifier: ${v}`),
		'---',
		...BODY,
		...extra
	].join('\n');
}

const PROGRAMME = figure([
	'droite_par A ; B',
	'segment [AC]',
	'demidroite [CD)',
	'point E = intersection(droite(A, B), demidroite(C, D))',
	'point F sur (AB) hors de [AB]'
]);

const ALL_RIGHT: DrawnObject[] = [
	line('droite', A, B),
	line('segment', A, C),
	line('demidroite', C, D),
	point(E),
	point(F)
];

/** La réponse juste, l'objet n° `index` remplacé (ou retiré : null) */
function withObject(index: number, object: DrawnObject | null): DrawnObject[] {
	return ALL_RIGHT.flatMap((o, i) => (i !== index ? [o] : object ? [object] : []));
}

describe('demi-droite : la réponse', () => {
	it('se lit et s’écrit comme les autres traits (l’origine en premier)', () => {
		const answer = serializeConstructionAnswer([line('demidroite', C, D)]);
		expect(answer).toBe('demidroite(5;6;5;4)');
		expect(parseConstructionAnswer(answer)).toEqual([line('demidroite', C, D)]);
	});

	it('refuse une demi-droite sans direction (deux fois le même point)', () => {
		expect(parseConstructionAnswer('demidroite(5;6;5;6)')).toBeNull();
	});
});

describe('outil n° 85 : le parseur', () => {
	it('lit le programme entier, sur quadrillage', () => {
		const checks = checksOf(PROGRAMME);
		expect(checks.map((c) => c.kind)).toEqual([
			'droite_par',
			'segment_par',
			'demidroite_par',
			'point',
			'point_sur'
		]);
		expect(checks[2]).toMatchObject({ kind: 'demidroite_par', points: ['C', 'D'] });
		expect(checks[4]).toMatchObject({
			kind: 'point_sur',
			name: 'F',
			on: { kind: 'droite', points: ['A', 'B'] },
			off: { kind: 'segment', points: ['A', 'B'] }
		});
	});

	it('lit les trois objets d’une condition, et « hors de » est facultatif', () => {
		const [onRay] = checksOf(figure(['point G sur [AB)'], { tools: 'point' }));
		expect(onRay).toMatchObject({ kind: 'point_sur', on: { kind: 'demidroite' } });
		expect(onRay).not.toHaveProperty('off');
		const [onSegment] = checksOf(figure(['point G sur [AB]'], { tools: 'point' }));
		expect(onSegment).toMatchObject({ on: { kind: 'segment', points: ['A', 'B'] } });
	});

	it('refuse une demi-droite mal écrite', () => {
		expect(errorsOf(figure(['demidroite CD'], { tools: 'demidroite' }))[0]).toContain(
			'demidroite [CD)'
		);
		expect(errorsOf(figure(['demidroite [CC)'], { tools: 'demidroite' }))[0]).toContain(
			'deux points différents'
		);
	});

	it('refuse une condition mal écrite', () => {
		expect(errorsOf(figure(['point F sur AB'], { tools: 'point' }))[0]).toContain(
			'point F sur (AB)'
		);
		expect(errorsOf(figure(['point F sur (AB) hors [AB]'], { tools: 'point' }))[0]).toContain(
			'hors de'
		);
	});

	it('demande l’outil de chaque trait', () => {
		expect(errorsOf(figure(['demidroite [CD)'], { tools: 'segment' })).join(' ')).toContain(
			'outils: demidroite'
		);
	});

	it('refuse un point sous condition sur papier uni', () => {
		expect(
			errorsOf(figure(['point F sur (AB)'], { grid: false, tools: 'point' })).join(' ')
		).toContain('quadrillage');
	});

	it('trace une demi-droite seule, sur papier uni aussi', () => {
		expect(errorsOf(figure(['demidroite [CD)'], { grid: false, tools: 'demidroite' }))).toEqual([]);
	});

	it('garde le papier uni pour une figure composée à la règle graduée', () => {
		const source = figure(['segment AB = 6 cm', 'point F sur (AB)'], {
			tools: 'regle, segment, point'
		});
		expect(errorsOf(source).join(' ')).toContain('papier uni');
	});
});

describe('outil n° 85 : le juge', () => {
	it('juge juste le programme bien tracé', () => {
		expect(judge(PROGRAMME, ALL_RIGHT)).toEqual({ status: 'correct' });
	});

	it('juge juste [CD) tracée par C et un nœud au-delà de D', () => {
		expect(judge(PROGRAMME, withObject(2, line('demidroite', C, { x: 5, y: 3 })))).toEqual({
			status: 'correct'
		});
	});

	it('juste aussi avec F de l’autre côté, avant A', () => {
		expect(judge(PROGRAMME, withObject(4, point({ x: 0, y: 2 })))).toEqual({ status: 'correct' });
	});

	it('la droite (AB) qui manque : le message de droite_par, à l’étape 1', () => {
		const verdict = judge(PROGRAMME, withObject(0, null));
		expect(verdict.status).toBe('incorrect');
		expect(verdict.feedback).toMatch(/^Étape 1 : /);
	});

	it('la droite (CD) au lieu de [CD)', () => {
		expect(judge(PROGRAMME, withObject(2, line('droite', C, D)))).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${rayAsLineFeedback(['C', 'D'])}`
		});
		expect(rayAsLineFeedback(['C', 'D'])).toBe(
			'Tu as tracé la droite (CD) : [CD) s’arrête en C, son origine.'
		);
	});

	it('[DC) au lieu de [CD)', () => {
		expect(judge(PROGRAMME, withObject(2, line('demidroite', D, C)))).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${rayReversedFeedback(['C', 'D'])}`
		});
		expect(rayReversedFeedback(['C', 'D'])).toBe(
			'Ta demi-droite part de D : [CD) part de C et passe par D.'
		);
	});

	it('le segment [CD] au lieu de [CD)', () => {
		expect(judge(PROGRAMME, withObject(2, line('segment', C, D)))).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${rayAsSegmentFeedback(['C', 'D'])}`
		});
		expect(rayAsSegmentFeedback(['C', 'D'])).toBe(
			'Tu as tracé le segment [CD] : la demi-droite [CD) continue après D.'
		);
	});

	it('aucune demi-droite', () => {
		expect(judge(PROGRAMME, withObject(2, null))).toEqual({
			status: 'incorrect',
			feedback: `Étape 3 : ${rayMissingFeedback(['C', 'D'])}`
		});
	});

	it('F entre A et B', () => {
		expect(judge(PROGRAMME, withObject(4, point({ x: 2, y: 2 })))).toEqual({
			status: 'incorrect',
			feedback: `Étape 5 : ${pointInsideFeedback('F', { kind: 'droite', points: ['A', 'B'] }, { kind: 'segment', points: ['A', 'B'] })}`
		});
		expect(
			pointInsideFeedback(
				'F',
				{ kind: 'droite', points: ['A', 'B'] },
				{ kind: 'segment', points: ['A', 'B'] }
			)
		).toBe('F est sur le segment [AB] : place-le sur la droite (AB), mais pas entre A et B.');
	});

	it('F posé sur B : faux (les bouts font partie du segment)', () => {
		expect(judge(PROGRAMME, withObject(4, point(B))).feedback).toBe(
			`Étape 5 : ${pointInsideFeedback('F', { kind: 'droite', points: ['A', 'B'] }, { kind: 'segment', points: ['A', 'B'] })}`
		);
	});

	it('F hors de (AB)', () => {
		expect(judge(PROGRAMME, withObject(4, point({ x: 7, y: 3 })))).toEqual({
			status: 'incorrect',
			feedback: `Étape 5 : ${pointNotOnFeedback('F', { kind: 'droite', points: ['A', 'B'] })}`
		});
		expect(pointNotOnFeedback('F', { kind: 'droite', points: ['A', 'B'] })).toBe(
			'F n’est pas sur la droite (AB).'
		);
	});

	it('F qui manque', () => {
		expect(judge(PROGRAMME, withObject(4, null))).toEqual({
			status: 'incorrect',
			feedback: `Étape 5 : ${pointOnMissingFeedback('F')}`
		});
	});

	it('une demi-droite tracée sans l’outil dans outils: : réponse forgée', () => {
		const source = figure(['droite_par A ; B', 'point F sur (AB) hors de [AB]'], {
			tools: 'droite, point'
		});
		expect(judge(source, [line('droite', A, B), line('demidroite', C, D), point(F)])).toEqual({
			status: 'incorrect'
		});
	});

	it('F posé sur un point de la figure : faux, F est un nouveau point (revue)', () => {
		const source = figure(['droite_par A ; B', 'point F sur (AB) hors de [AB]'], {
			tools: 'droite, point',
			extra: ['G = point(6, 2)']
		});
		expect(judge(source, [line('droite', A, B), point({ x: 6, y: 2 })])).toEqual({
			status: 'incorrect',
			feedback: `Étape 2 : ${pointOnNamedFeedback('F', 'G')}`
		});
		expect(pointOnNamedFeedback('F', 'G')).toBe(
			'F est un nouveau point : ne le pose pas sur le point G.'
		);
		// Posé sur un nœud libre de (AB) hors de [AB] : juste
		expect(judge(source, [line('droite', A, B), point(F)])).toEqual({ status: 'correct' });
	});

	it('une demi-droite hors d’une figure composée : réponse forgée (revue)', () => {
		const source = figure(['droite_par A ; B'], { grid: false, tools: 'droite' });
		expect(judge(source, [line('droite', A, B)])).toEqual({ status: 'correct' });
		expect(judge(source, [line('droite', A, B), line('demidroite', C, D)])).toEqual({
			status: 'incorrect'
		});
	});

	it('une demi-droite seule, sur papier uni', () => {
		const source = figure(['demidroite [CD)'], { grid: false, tools: 'demidroite' });
		expect(judge(source, [line('demidroite', C, { x: 5, y: 1.5 })])).toEqual({
			status: 'correct'
		});
		expect(judge(source, [line('demidroite', D, C)]).feedback).toBe(
			rayReversedFeedback(['C', 'D'])
		);
	});
});

describe('outil n° 85 : la garde de l’auteur', () => {
	it('prend le programme', () => {
		expect(() => assertChecks(PROGRAMME)).not.toThrow();
	});

	it('refuse une condition qu’aucun nœud de la fenêtre ne remplit', () => {
		const source = figure(['point F sur [AB] hors de (AB)'], { tools: 'point' });
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
	});

	it('refuse une intersection qui n’existe pas (la demi-droite part dans l’autre sens)', () => {
		const source = figure(
			[
				'droite_par A ; B',
				'demidroite [DC)',
				'point E = intersection(droite(A, B), demidroite(D, C))'
			],
			{ tools: 'droite, demidroite, point' }
		);
		expect(() => assertChecks(source)).toThrow(ConstructionAuthorError);
	});

	it('refuse une intersection avec une demi-droite nommée qui ne coupe pas (revue)', () => {
		const source = figure(
			['droite_par A ; B', 'demidroite [DC)', 'point E = intersection(droite(A, B), x)'],
			{ tools: 'droite, demidroite, point', extra: ['x = demidroite(D, C)'] }
		);
		expect(() => assertChecks(source)).toThrow(/ne coupe pas/);
	});

	it('sur quadrillage, refuse un point de trait hors d’un nœud ou hors de la fenêtre (revue)', () => {
		const extra = ['G = point(1.5, 1.5)', 'H = point(12, 1)'];
		const cases: [string, string, string][] = [
			['demidroite [CG)', 'G', 'demidroite'],
			['segment [AH]', 'H', 'segment'],
			['droite_par A ; G', 'G', 'droite']
		];
		for (const [check, name, tool] of cases) {
			const source = figure([check, 'point F sur (AB) hors de [AB]'], {
				extra,
				tools: `${tool}, point`
			});
			expect(() => assertChecks(source)).toThrow(
				new RegExp(`${name} (n’est pas sur un nœud|est hors de la fenêtre)`)
			);
		}
	});

	it('refuse un point sous condition déjà dans la figure (revue)', () => {
		const source = figure(['droite_par A ; B', 'point F sur (AB) hors de [AB]'], {
			tools: 'droite, point',
			extra: ['F = point(8, 1)']
		});
		expect(() => assertChecks(source)).toThrow(/le point F existe déjà dans la figure/);
	});
});

describe('outil n° 85 : la correction', () => {
	it('trace (AB), [AC] et [CD), et place F sur un nœud qui remplit la condition', () => {
		const steps = compositeSteps(checksOf(PROGRAMME), PROGRAMME, [
			'droite',
			'segment',
			'demidroite',
			'point'
		]);
		const lines = steps.flatMap((s) => solutionLines([s.check], s.points));
		expect(lines).toEqual([line('droite', A, B), line('segment', A, C), line('demidroite', C, D)]);
		const f = steps[4].expected.positions.get('F');
		expect(f).toBeDefined();
		// Sur (AB), hors de [AB]
		expect(f?.y).toBe(2);
		expect((f?.x ?? 0) < 1 || (f?.x ?? 0) > 3).toBe(true);
	});
});
