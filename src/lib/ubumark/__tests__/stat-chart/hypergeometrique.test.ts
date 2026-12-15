/**
 * Le bloc ```loi de la loi hypergéométrique `X ~ H(N ; K ; n)` (chantier
 * lois-post-bac, PR L4b-H ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md`
 * § 1) : valeurs possibles, probabilités exactes, E et V, quantile, bâtons,
 * approximation par B(n ; K/N), refus.
 *
 * H(32 ; 4 ; 5), sur C(32, 5) = 201 376 : P(X = k) = 1 755/3 596, 2 925/7 192,
 * 351/3 596, 27/3 596, 1/7 192 (calculées à la main, somme 7 192/7 192) ;
 * E = 5/8, V = 945/1 984.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene, type LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { generateStatChartTypst } from '#lib/ubumark/generators/stat-chart-typst.ts';

const ALL = 'indicateurs: espérance ; variance ; écart type';

const block = (source: string, kind: 'loi' | 'simulation' = 'loi') =>
	parseStatChartContent(kind, source);

function scene(source: string, locale: 'fr' | 'en' = 'fr'): LawScene {
	const node = block(source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale }) as LawScene;
}

function refusal(source: string, kind: 'loi' | 'simulation' = 'loi'): string {
	const node = block(source, kind);
	expect(node.spec).toBeNull();
	return node.errors[0]?.message ?? '';
}

describe('loi hypergéométrique : X ~ H(N ; K ; n)', () => {
	it('titre, valeurs 0 à 4, tableau arrondi, E et V exactes', () => {
		const law = scene(`X ~ H(32 ; 4 ; 5)\n${ALL}`);
		expect(law.accessibleTitle).toBe('Loi de X : H(32 ; 4 ; 5)');
		expect(law.values).toEqual(['0', '1', '2', '3', '4']);
		expect(law.probabilities.map((cell) => cell.text)).toEqual([
			'0,488',
			'0,407',
			'0,098',
			'0,008',
			'0,000'
		]);
		expect(law.indicators[0]).toMatch(/^E\(X\) = 5\/8/);
		expect(law.indicators[1]).toMatch(/^V\(X\) = 945\/1984/);
		expect(law.indicatorValues?.[0]).toMatchObject({ fraction: '5/8' });
		expect(law.indicatorValues?.[1]).toMatchObject({ fraction: '945/1984' });
	});

	it('les probabilités sont exactes : P(X = 1) = 2 925/7 192, P(X ⩾ 1) = 1 841/3 596', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\nprobabilités: P(X = 1) ; P(X ⩾ 1) ; P(X = 4)');
		expect(law.indicators.slice(1)).toEqual([
			'P(X = 1) ≈ 0,407',
			'P(X ⩾ 1) ≈ 0,512',
			'P(X = 4) ≈ 0,00014'
		]);
		expect(law.indicatorValues?.slice(1)).toMatchObject([
			{ fraction: '2925/7192' },
			{ fraction: '1841/3596' },
			{ fraction: '1/7192' }
		]);
	});

	it('Hypergéométrique(…) en toutes lettres, « , » suivie d’une espace', () => {
		expect(scene('X ~ Hypergéométrique(32, 4, 5)').accessibleTitle).toBe(
			'Loi de X : H(32 ; 4 ; 5)'
		);
		expect(scene('X suit hypergeometrique(32 ; 4 ; 5)').accessibleTitle).toBe(
			'Loi de X : H(32 ; 4 ; 5)'
		);
	});

	it('les valeurs possibles vont de max(0, n − (N − K)) à min(n, K) : H(10 ; 8 ; 5) de 3 à 5', () => {
		const law = scene('X ~ H(10 ; 8 ; 5)\nprobabilités: P(X ⩽ 2) ; P(X = 3)');
		expect(law.values).toEqual(['3', '4', '5']);
		// C(8, 3) C(2, 2) / C(10, 5) = 56/252 = 2/9
		expect(law.indicators.slice(1)).toEqual(['P(X ⩽ 2) = 0', 'P(X = 3) ≈ 0,222']);
		expect(law.indicatorValues?.[2]).toMatchObject({ fraction: '2/9' });
	});

	it('une seule valeur possible (K = 0, K = N, n = N) : dite dans le titre', () => {
		expect(scene('X ~ H(10 ; 0 ; 5)').accessibleTitle).toBe(
			'Loi de X : H(10 ; 0 ; 5), X = 0 à coup sûr'
		);
		expect(scene('X ~ H(10 ; 10 ; 5)').accessibleTitle).toBe(
			'Loi de X : H(10 ; 10 ; 5), X = 5 à coup sûr'
		);
		expect(scene('X ~ H(10 ; 4 ; 10)').accessibleTitle).toBe(
			'Loi de X : H(10 ; 4 ; 10), X = 4 à coup sûr'
		);
	});

	it('les bâtons, avec diagramme: oui', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\ndiagramme: oui');
		expect(law.chart?.bars.map((bar) => bar.label ?? bar.value)).toHaveLength(5);
		expect(law.chart?.bars[1].value).toBeCloseTo(2925 / 7192, 12);
	});

	it('P(A | B) et masquer:', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\nprobabilités: P(X ⩾ 2 | X ⩾ 1)\nmasquer: 1');
		// (351 + 27 + 1/2)/(1 841/2) en 7 192es : (702 + 54 + 1)/(3 682) = 757/3 682
		expect(law.indicatorValues?.[1]).toMatchObject({ fraction: '757/3682' });
		expect(law.probabilities[1]).toMatchObject({ hidden: true });
	});

	it('le quantile P(X ⩽ ?) = 0,95 : le plus petit k, 2', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\nprobabilités: P(X ⩽ ?) = 0,95');
		expect(law.indicators.at(-1)).toMatch(/k = 2/);
	});

	it('N jusqu’à 1 000 : tableau caché au-delà de 30 valeurs, probabilités données', () => {
		const node = block('X ~ H(1000 ; 500 ; 100)\nprobabilités: P(X ⩽ 50)');
		expect(node.errors).toEqual([]);
		const law = buildStatChartScene(node.spec!, { locale: 'fr' }) as LawScene;
		expect(law.tableHidden).toBe(true);
		// Symétrique autour de 50 : un peu plus de la moitié
		expect(law.indicators.at(-1)).toMatch(/^P\(X ⩽ 50\) ≈ 0,5\d\d$/);
	});

	it('en anglais', () => {
		expect(scene('X ~ H(32 ; 4 ; 5)', 'en').accessibleTitle).toBe(
			'Distribution of X: Hypergeometric(32, 4, 5)'
		);
	});

	it('le Typst porte le tableau et les probabilités', () => {
		const typst = generateStatChartTypst(
			block('X ~ H(32 ; 4 ; 5)\ndiagramme: oui\nprobabilités: P(X = 1)')
		);
		expect(typst).toContain('0,407');
		expect(typst).toContain('H(32 ; 4 ; 5)');
	});
});

describe('loi hypergéométrique : refus', () => {
	it('paramètres non entiers, K > N, n > N : la phrase de la phase 0', () => {
		const phrase = 'Ligne 1 : H(N ; K ; n) : N, K, n entiers, K ⩽ N et n ⩽ N';
		expect(refusal('X ~ H(10 ; 12 ; 5)')).toBe(phrase);
		expect(refusal('X ~ H(10 ; 4 ; 11)')).toBe(phrase);
		expect(refusal('X ~ H(10,5 ; 4 ; 5)')).toBe(phrase);
		expect(refusal('X ~ H(10 ; -1 ; 5)')).toBe(phrase);
	});

	it('N au plus 1 000', () => {
		expect(refusal('X ~ H(1001 ; 4 ; 5)')).toBe('Ligne 1 : H(N ; K ; n) : N au plus 1000');
	});

	it('seuil:, intervalle:, jusqu’à: refusés', () => {
		expect(refusal('X ~ H(32 ; 4 ; 5)\nintervalle: 0,95')).toMatch(/intervalle/);
		expect(refusal('X ~ H(32 ; 4 ; 5)\nseuil: P(X > k) ⩽ 0,05')).toMatch(/seuil/);
		expect(refusal('X ~ H(32 ; 4 ; 5)\njusqu’à: 3')).toMatch(/jusqu'à/);
	});

	it('pas encore de simulation', () => {
		expect(refusal('X ~ H(32 ; 4 ; 5)', 'simulation')).toMatch(/H\(N ; K ; n\)/);
	});
});

describe('approximation de H(N ; K ; n) par B(n ; K/N)', () => {
	it('B(5 ; 0,125) : l’annonce, la condition non remplie, la valeur et l’écart', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\nprobabilités: P(X ⩾ 1)\napproximation: B');
		expect(law.indicators).toEqual([
			'E(X) = 5/8 ≈ 0,63',
			'Approximation : B(5 ; 0,125), les mêmes tirages avec remise ; condition usuelle n ⩽ N/10 non remplie (5 > 3,2)',
			'P(X ⩾ 1) ≈ 0,512',
			// 1 − 0,875⁵ = 0,48709 ; écart 0,51196 − 0,48709
			'avec B(5 ; 0,125) : ≈ 0,487, écart ≈ 0,025'
		]);
	});

	it('la condition remplie, rappelée : H(1 000 ; 300 ; 20) par B(20 ; 0,3)', () => {
		const law = scene('X ~ H(1000 ; 300 ; 20)\nprobabilités: P(X ⩽ 5)\napproximation: B');
		expect(law.indicators[1]).toBe(
			'Approximation : B(20 ; 0,3), les mêmes tirages avec remise (n ⩽ N/10 : 20 ⩽ 100)'
		);
		expect(law.indicators[3]).toMatch(/^avec B\(20 ; 0,3\) : ≈ 0,41\d, écart ≈ /);
	});

	it('K/N qui ne tombe pas juste en décimal : en fraction', () => {
		const law = scene('X ~ H(30 ; 4 ; 2)\napproximation: B');
		expect(law.indicators[1]).toMatch(/^Approximation : B\(2 ; 2\/15\)/);
	});

	it('les deux lois superposées : bâtons de H, bâtons hachurés de B jusqu’à n', () => {
		const law = scene('X ~ H(10 ; 8 ; 5)\ndiagramme: oui\napproximation: B');
		const exact = law.chart!.bars.filter((bar) => bar.series !== 1);
		const binomial = law.chart!.bars.filter((bar) => bar.series === 1);
		// B(5 ; 0,8) va de 0 à 5 ; H(10 ; 8 ; 5) de 3 à 5
		expect(binomial).toHaveLength(6);
		expect(exact.slice(0, 3).every((bar) => bar.value === 0)).toBe(true);
		expect(binomial[5].value).toBeCloseTo(0.8 ** 5, 12);
	});

	it('un événement impossible ou certain sous H garde sa valeur sous B (David, 2026-12-09)', () => {
		// H(10 ; 8 ; 5) va de 3 à 5 ; B(5 ; 0,8) : P(Y ⩽ 2) = 1 − 0,94208 = 0,05792
		const law = scene(
			'X ~ H(10 ; 8 ; 5)\nprobabilités: P(X ⩽ 2) ; P(X ⩾ 3) ; P(X > 5)\napproximation: B'
		);
		expect(law.indicators.slice(2)).toEqual([
			'P(X ⩽ 2) = 0',
			'avec B(5 ; 0,8) : ≈ 0,058, écart ≈ 0,058',
			'P(X ⩾ 3) = 1',
			'avec B(5 ; 0,8) : ≈ 0,942, écart ≈ 0,058',
			// Impossible sous les deux lois : rien à comparer
			'P(X > 5) = 0'
		]);
	});

	it('les autres lois gardent la règle du lot 1 : G(0,5) par P, P(X = 0) sans ligne', () => {
		const law = scene('X ~ G(0,5)\nprobabilités: P(X = 0)\napproximation: P');
		expect(law.indicators.at(-1)).toMatch(/^P\(X = 0\) = 0/);
	});

	it('B n’approche qu’une loi hypergéométrique', () => {
		expect(refusal('X ~ B(10 ; 0,3)\napproximation: B')).toBe(
			'Ligne 2 : approximation : B(n ; p) n’approche qu’une loi hypergéométrique H(N ; K ; n) : approche X par N ou P'
		);
	});

	it('N et P approchent aussi H', () => {
		const law = scene('X ~ H(32 ; 4 ; 5)\napproximation: N');
		expect(law.indicators[1]).toBe(
			'Approximation : N(5/8 ; 945/1984), même espérance et même variance que X'
		);
		expect(scene('X ~ H(32 ; 4 ; 5)\napproximation: P').indicators[1]).toMatch(
			/^Approximation : P\(5\/8\)/
		);
	});
});
