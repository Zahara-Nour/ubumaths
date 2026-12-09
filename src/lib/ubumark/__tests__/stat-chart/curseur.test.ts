/**
 * Le curseur qui relie la loi et sa fonction de répartition (chantier
 * lois-post-bac, PR L1f-b ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md`
 * § 6f, validée le 2026-12-06) : les positions où il s'arrête sont calculées
 * avec la scène, chacune avec F(x) et sa phrase « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 ».
 *
 * - loi à densité : un pas rond (puissance de 10 la plus proche du centième de
 *   la largeur du dessin), du bord gauche au bord droit ;
 * - loi discrète : les valeurs des bâtons dessinés ;
 * - départ : la médiane (la position la plus proche de F = 0,5 ; loi discrète :
 *   la première valeur où F atteint 0,5) ;
 * - pas de curseur pour deux lois superposées (Q-F-2).
 *
 * Valeurs de référence : Φ(1,2) = 0,8849303 ; Φ(4) = 1 − 3,167 × 10⁻⁵ ;
 * B(10 ; 0,5) : P(X ⩽ 4) = 386/1024 = 0,3769531, P(X ⩽ 5) = 0,6230469 ;
 * E(0,5) : F(1,4) = 1 − e^(−0,7) = 0,5034147, F(1,3) = 0,4780432 ;
 * G(0,2) : F(3) = 0,488, F(4) = 0,5904 ; P(3) : F(2) = 0,4231901, F(3) = 0,6472319.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	buildStatChartScene,
	type CdfScene,
	type LawScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';

function scene(source: string, locale: 'fr' | 'en' = 'fr'): LawScene {
	const node = parseStatChartContent('loi', source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale }) as LawScene;
}

function cursorOf(head: string, locale: 'fr' | 'en' = 'fr') {
	const chart: CdfScene | undefined = scene(
		`${head}\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui`,
		locale
	).cdfChart;
	expect(chart?.cursor).toBeDefined();
	return chart!.cursor!;
}

function stopAt(cursor: NonNullable<CdfScene['cursor']>, x: number) {
	const stop = cursor.stops.find((s) => Math.abs(s.x - x) < 1e-9);
	expect(stop, `position ${x}`).toBeDefined();
	return stop!;
}

describe('loi à densité', () => {
	it('N(0 ; 1) : pas de 0,1 de −4 à 4, départ en 0', () => {
		const cursor = cursorOf('Y ~ N(0 ; 1)');
		expect(cursor.stops).toHaveLength(81);
		expect(cursor.stops[0].x).toBe(-4);
		expect(cursor.stops.at(-1)!.x).toBe(4);
		expect(cursor.stops[cursor.start].x).toBe(0);
		expect(cursor.stops[cursor.start].text).toBe('F(0) = P(Y ⩽ 0) ≈ 0,500');
	});

	it('N(0 ; 1) en 1,2 : la phrase, la hauteur, la valeur courte pour l’axe', () => {
		const stop = stopAt(cursorOf('Y ~ N(0 ; 1)'), 1.2);
		expect(stop.xText).toBe('1,2');
		expect(stop.level).toBeCloseTo(0.8849303, 6);
		expect(stop.levelText).toBe('0,885');
		expect(stop.text).toBe('F(1,2) = P(Y ⩽ 1,2) ≈ 0,885');
	});

	it('N(0 ; 1) : vrai signe moins, et « ≈ 1 » au bord (même écriture que P(Y ⩽ 4) tapé)', () => {
		const cursor = cursorOf('Y ~ N(0 ; 1)');
		expect(stopAt(cursor, -1.5).text).toBe('F(−1,5) = P(Y ⩽ −1,5) ≈ 0,067');
		const edge = stopAt(cursor, 4);
		expect(edge.text).toBe(
			'F(4) = P(Y ⩽ 4) ≈ 1 (l’événement contraire a une probabilité ≈ 3,2 × 10⁻⁵)'
		);
		expect(edge.levelText).toBe('1');
		expect(stopAt(cursor, -4).levelText).toBe('3,2 × 10⁻⁵');
	});

	it('N(100 ; 225) : pas de 1, départ en 100', () => {
		const cursor = cursorOf('Y ~ N(100 ; 225)');
		expect(cursor.stops[1].x - cursor.stops[0].x).toBe(1);
		expect(cursor.stops[cursor.start].x).toBe(100);
	});

	it('E(0,5) : départ à la position la plus proche de la médiane ln(2)/0,5 ≈ 1,386', () => {
		const cursor = cursorOf('T ~ E(0,5)');
		expect(cursor.stops[1].x - cursor.stops[0].x).toBeCloseTo(0.1, 12);
		expect(cursor.stops[cursor.start].x).toBeCloseTo(1.4, 12);
		expect(stopAt(cursor, 1.4).text).toBe('F(1,4) = P(T ⩽ 1,4) ≈ 0,503');
	});

	it('U([0 ; 3]) : valeur exacte, comme P(U ⩽ 1,2) tapé', () => {
		const cursor = cursorOf('U ~ U([0 ; 3])');
		expect(stopAt(cursor, 1.2).text).toBe('F(1,2) = P(U ⩽ 1,2) = 2/5 = 0,4');
		expect(stopAt(cursor, 1.2).levelText).toBe('0,4');
		expect(cursor.stops.at(-1)!.text).toMatch(/= 1$/);
		expect(cursor.stops[0].text).toBe('F(0) = P(U ⩽ 0) = 0');
	});

	it('T(10) et χ²(4) : un curseur aussi', () => {
		expect(stopAt(cursorOf('T ~ T(10)'), 1.2).text).toBe('F(1,2) = P(T ⩽ 1,2) ≈ 0,871');
		const chi = cursorOf('K ~ χ²(4)');
		expect(chi.stops[0].x).toBe(0);
		expect(stopAt(chi, 4).text).toBe('F(4) = P(K ⩽ 4) ≈ 0,594');
	});

	it('anglais : point décimal', () => {
		expect(stopAt(cursorOf('Y ~ N(0 ; 1)', 'en'), 1.2).text).toBe('F(1.2) = P(Y ⩽ 1.2) ≈ 0.885');
	});
});

describe('loi discrète', () => {
	it('B(10 ; 0,5) : une position par bâton, départ à la médiane 5', () => {
		const cursor = cursorOf('X ~ B(10 ; 0,5)');
		expect(cursor.stops.map((s) => s.x)).toEqual([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
		expect(cursor.stops[cursor.start].x).toBe(5);
		expect(stopAt(cursor, 4).text).toBe('F(4) = P(X ⩽ 4) ≈ 0,377');
		expect(stopAt(cursor, 4).level).toBeCloseTo(0.3769531, 6);
		expect(stopAt(cursor, 10).text).toBe('F(10) = P(X ⩽ 10) = 1');
	});

	it('G(0,2) : jusqu’au dernier bâton dessiné, départ en 4', () => {
		const cursor = cursorOf('G ~ G(0,2)');
		expect(cursor.stops[0].x).toBe(1);
		expect(cursor.stops.at(-1)!.x).toBe(10);
		expect(cursor.stops[cursor.start].x).toBe(4);
		expect(stopAt(cursor, 3).text).toBe('F(3) = P(G ⩽ 3) ≈ 0,488');
	});

	it('G(0,01) : bâtons coupés avant la médiane, départ au dernier bâton dessiné', () => {
		const cursor = cursorOf('G ~ G(0,01)');
		expect(cursor.stops[cursor.start].x).toBe(cursor.stops.at(-1)!.x);
		expect(cursor.stops[cursor.start].level).toBeLessThan(0.5);
	});

	it('P(3) : départ en 3', () => {
		const cursor = cursorOf('N ~ P(3)');
		expect(cursor.stops[cursor.start].x).toBe(3);
		expect(stopAt(cursor, 2).text).toBe('F(2) = P(N ⩽ 2) ≈ 0,423');
	});
});

describe('pas de curseur', () => {
	it('deux lois superposées (une approximation, Q-F-2) : les dessins, sans curseur', () => {
		const law = scene(
			'X ~ B(20 ; 0,1)\nindicateurs: aucun\napproximation: P\ndiagramme: oui\nrépartition: oui'
		);
		expect(law.cdfChart).toBeDefined();
		expect(law.cdfChart!.cursor).toBeUndefined();
	});
});
