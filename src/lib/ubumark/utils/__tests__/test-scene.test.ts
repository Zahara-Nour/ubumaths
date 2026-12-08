/**
 * Le dessin d'un test (lois-post-bac L2d, phase 0 du lot 2 § 3) : cadre, valeur
 * observée, aire de la p-valeur, région de rejet, flèche hors du cadre.
 */

import { describe, it, expect } from 'vitest';
import { buildTestScene, type TestDrawingInput } from '../test-scene';
import { criticalValue, pValueOf, type NullLaw } from '#lib/statistics/hypothesis-tests.ts';
import type { ScenePoint } from '../stat-chart-scene';

// =============================================================================
// Helpers
// =============================================================================

function input(overrides: Partial<TestDrawingInput> & { law: NullLaw }): TestDrawingInput {
	return {
		alternative: 'two-sided',
		statistic: 2.2,
		observedText: 't ≈ 2,2',
		pText: 'p-valeur ≈ 0,036',
		rejection: null,
		lawName: 'T(29)',
		variable: 'T',
		openLine: '.student T 29 P(|T| ⩾ 2,2)',
		...overrides
	};
}

/** L'aire d'un polygone (formule du lacet), en unités de la loi */
function areaOf(points: readonly ScenePoint[]): number {
	let sum = 0;
	for (let i = 0; i < points.length; i++) {
		const a = points[i];
		const b = points[(i + 1) % points.length];
		sum += a.x * b.y - b.x * a.y;
	}
	return Math.abs(sum) / 2;
}

const STUDENT_29: NullLaw = { kind: 'student', df: 29 };
const NORMAL: NullLaw = { kind: 'normal' };

// =============================================================================
// Tests
// =============================================================================

describe('buildTestScene — nominal', () => {
	it('Student bilatéral : la loi sous H₀, t observée, les deux queues de la p-valeur', () => {
		const scene = buildTestScene(input({ law: STUDENT_29 }));
		expect(scene.kind).toBe('densite');
		expect(scene.xMin).toBe(-scene.xMax);
		expect(scene.xMax).toBeGreaterThanOrEqual(4);
		const test = scene.test!;
		expect(test.observed).toEqual({ x: 2.2, text: 't ≈ 2,2', beyond: null });
		const area = test.pArea!;
		// Les deux queues seulement : rien entre −2,2 et 2,2 au-dessus de l'axe
		expect(area.filter((p) => p.y > 0 && Math.abs(p.x) < 2.2 - 1e-9)).toEqual([]);
		expect(area.some((p) => p.x < -2.2)).toBe(true);
		expect(area.some((p) => p.x > 2.2)).toBe(true);
		// L'aire dessinée est la p-valeur (au cadre près, qui coupe très peu)
		const p = pValueOf(STUDENT_29, 'two-sided', 2.2);
		expect(areaOf(area)).toBeCloseTo(p, 2);
		expect(test.rejection).toBeNull();
		expect(test.openLine).toBe('.student T 29 P(|T| ⩾ 2,2)');
		expect(scene.description).toContain('valeur observée t ≈ 2,2');
		expect(scene.description).toContain('p-valeur ≈ 0,036');
	});

	it('unilatéral à droite : la queue au-delà de z seulement', () => {
		const scene = buildTestScene(input({ law: NORMAL, alternative: 'greater', statistic: 1.6 }));
		const area = scene.test!.pArea!;
		expect(area.every((p) => p.x >= 1.6 - 1e-9)).toBe(true);
		expect(areaOf(area)).toBeCloseTo(pValueOf(NORMAL, 'greater', 1.6), 3);
	});

	it('unilatéral à gauche : la queue en deçà de z seulement', () => {
		const scene = buildTestScene(input({ law: NORMAL, alternative: 'less', statistic: -0.7 }));
		const area = scene.test!.pArea!;
		expect(area.every((p) => p.x <= -0.7 + 1e-9)).toBe(true);
		expect(areaOf(area)).toBeCloseTo(pValueOf(NORMAL, 'less', -0.7), 3);
	});

	it('avec un seuil : les bornes de rejet ±c et les deux zones au-delà', () => {
		const c = criticalValue(STUDENT_29, 'two-sided', 0.05);
		const scene = buildTestScene(
			input({
				law: STUDENT_29,
				rejection: {
					bounds: [
						{ x: -c, text: '−2,045' },
						{ x: c, text: '2,045' }
					],
					text: 'région de rejet au seuil 5 % : |t| > 2,045'
				}
			})
		);
		const rejection = scene.test!.rejection!;
		expect(rejection.bounds).toEqual([
			{ x: -c, text: '−2,045', beyond: null },
			{ x: c, text: '2,045', beyond: null }
		]);
		expect(rejection.area!.filter((p) => p.y > 0 && Math.abs(p.x) < c - 1e-9)).toEqual([]);
		expect(areaOf(rejection.area!)).toBeCloseTo(0.05, 2);
		expect(scene.description).toContain('région de rejet au seuil 5 % : |t| > 2,045, hachurée');
	});

	it('khi-deux : de 0 vers la droite, l’aire au-delà de la valeur observée', () => {
		const law: NullLaw = { kind: 'chi-squared', df: 3 };
		const scene = buildTestScene(input({ law, alternative: 'greater', statistic: 7.8 }));
		expect(scene.xMin).toBe(0);
		const area = scene.test!.pArea!;
		expect(area.every((p) => p.x >= 7.8 - 1e-9)).toBe(true);
		expect(areaOf(area)).toBeCloseTo(pValueOf(law, 'greater', 7.8), 2);
	});
});

describe('buildTestScene — limites', () => {
	it('t = 40 : le cadre ne s’étire pas jusque-là, la valeur est montrée au bord', () => {
		const scene = buildTestScene(input({ law: STUDENT_29, statistic: 40 }));
		expect(scene.xMax).toBeLessThan(40);
		expect(scene.test!.observed.beyond).toBe('right');
		expect(scene.test!.pArea).toBeNull();
		expect(scene.description).toContain('p-valeur ≈ 0,036, hors du dessin');
	});

	it('z = −50 : flèche au bord gauche', () => {
		const scene = buildTestScene(input({ law: NORMAL, alternative: 'less', statistic: -50 }));
		expect(scene.test!.observed.beyond).toBe('left');
		expect(scene.test!.pArea).toBeNull();
	});

	it('z = 5 : le cadre s’étire un peu pour la montrer', () => {
		const scene = buildTestScene(input({ law: NORMAL, statistic: 5 }));
		expect(scene.xMax).toBeGreaterThan(5);
		expect(scene.test!.observed.beyond).toBeNull();
	});

	it('une borne de rejet très loin (T(1), 1 %) : au bord, pas de zone dans le cadre', () => {
		const law: NullLaw = { kind: 'student', df: 1 };
		const c = criticalValue(law, 'greater', 0.01);
		const scene = buildTestScene(
			input({
				law,
				alternative: 'greater',
				statistic: 1,
				rejection: { bounds: [{ x: c, text: '31,821' }], text: 'région de rejet' }
			})
		);
		expect(scene.test!.rejection!.bounds[0].beyond).toBe('right');
		expect(scene.test!.rejection!.area).toBeNull();
	});

	it('χ²(1) : la courbe partie de l’infini reste dans le cadre', () => {
		const law: NullLaw = { kind: 'chi-squared', df: 1 };
		const scene = buildTestScene(input({ law, alternative: 'greater', statistic: 0.5 }));
		expect(scene.points.every((p) => p.y <= scene.yMax + 1e-12)).toBe(true);
		expect(scene.test!.pArea!.every((p) => p.y <= scene.yMax + 1e-12)).toBe(true);
	});

	it('Welch, ν non entier : la loi se dessine', () => {
		const scene = buildTestScene(input({ law: { kind: 'student', df: 14.63 } }));
		expect(scene.points.every((p) => Number.isFinite(p.y))).toBe(true);
	});
});

describe('buildTestScene — le cadre ne s’étire pas pour une valeur qu’il ne montrera pas', () => {
	it('t = 40 : le cadre de base (±4 pour T(29)), pas ±6', () => {
		const scene = buildTestScene(input({ law: STUDENT_29, statistic: 40 }));
		expect(scene.xMax).toBe(4);
	});
});
