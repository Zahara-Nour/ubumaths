/**
 * La fonction de répartition dessinée à côté de la loi (chantier lois-post-bac,
 * PR L1f-a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6b et § 6e) :
 * `répartition: oui` avec `diagramme: oui` → la courbe de F (lois à densité)
 * ou l'escalier (lois discrètes), sur le même axe horizontal que la loi ; le
 * quantile qui ouvre `probabilités:` se lit aussi sur F (de p sur l'axe
 * vertical à la courbe, puis jusqu'à a).
 *
 * Valeurs de référence : Φ(0) = 0,5 ; Φ(1,644854) = 0,95 ; t₀,₉₇₅(10) = 2,228139 ;
 * B(10 ; 0,3) : P(X ⩽ 2) = 0,3827828 ; B(10 ; 0,5) : q₀,₉₅ = 8.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	buildStatChartScene,
	type CdfScene,
	type LawScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';
import { generateStatChartTypst } from '#lib/ubumark/generators/stat-chart-typst.ts';

const block = (source: string) => parseStatChartContent('loi', source);

function scene(source: string, locale: 'fr' | 'en' = 'fr'): LawScene {
	const node = block(source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale }) as LawScene;
}

function cdf(source: string, locale: 'fr' | 'en' = 'fr'): CdfScene {
	const chart = scene(`${source}\ndiagramme: oui\nrépartition: oui`, locale).cdfChart;
	expect(chart).toBeDefined();
	return chart!;
}

function refusal(source: string): string {
	const node = block(source);
	expect(node.spec).toBeNull();
	return node.errors[0]?.message ?? '';
}

/** La hauteur de la courbe de F en x (interpolée entre deux points) */
function curveAt(chart: CdfScene, x: number): number {
	const points = chart.points!;
	const i = points.findIndex((point) => point.x >= x);
	if (points[i].x === x || i === 0) return points[i].y;
	const [a, b] = [points[i - 1], points[i]];
	return a.y + ((b.y - a.y) * (x - a.x)) / (b.x - a.x);
}

describe('lois à densité : la courbe de F', () => {
	it('N(0 ; 1) : F dessinée sur le cadre de la densité, de 0 à 1, F(0) = 0,5', () => {
		const law = scene('Y ~ N(0 ; 1)\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui');
		const chart = law.cdfChart!;
		expect(chart.kind).toBe('repartition');
		expect(chart.xMin).toBe(law.densityChart!.xMin);
		expect(chart.xMax).toBe(law.densityChart!.xMax);
		expect(chart.xTicks).toEqual(law.densityChart!.xTicks);
		expect(chart.yMax).toBe(1);
		expect(chart.steps).toBeNull();
		expect(chart.points![0].y).toBeLessThan(1e-4);
		expect(chart.points!.at(-1)!.y).toBeGreaterThan(1 - 1e-4);
		expect(curveAt(chart, 0)).toBeCloseTo(0.5, 10);
		// Croissante
		for (let i = 1; i < chart.points!.length; i++) {
			expect(chart.points![i].y).toBeGreaterThanOrEqual(chart.points![i - 1].y);
		}
		// Pas de formule : aucune ligne « F(x) = … »
		expect(law.indicators).toEqual([]);
		expect(chart.axisTitles.y).toBe('F(x)');
		expect(chart.accessibleTitle).toBe('Fonction de répartition');
	});

	it('Student et khi-deux : F dessinée, le khi-deux part de 0', () => {
		const student = cdf('T ~ T(10)');
		expect(curveAt(student, 0)).toBeCloseTo(0.5, 10);
		const chi = cdf('K ~ χ²(4)');
		expect(chi.points![0]).toEqual({ x: 0, y: 0 });
	});

	it('U([0 ; 10]) : la formule reste, la courbe est exacte (0 jusqu’à a, 1 dès b)', () => {
		const law = scene('X ~ U([0 ; 10])\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui');
		expect(law.indicators).toEqual(['F(x) = x/10 pour x ∈ [0 ; 10] ; 0 avant, 1 après']);
		const chart = law.cdfChart!;
		expect(chart.points).toContainEqual({ x: 0, y: 0 });
		expect(chart.points).toContainEqual({ x: 10, y: 1 });
		expect(chart.points!.at(-1)).toEqual({ x: chart.xMax, y: 1 });
	});

	it('E(0,5) : F(2) = 1 − e⁻¹', () => {
		expect(curveAt(cdf('T ~ E(0,5)'), 2)).toBeCloseTo(1 - Math.exp(-1), 2);
	});

	it('sans `diagramme: oui` : la formule seule (U, E), comme avant', () => {
		const law = scene('T ~ E(0,5)\nindicateurs: aucun\nrépartition: oui');
		expect(law.indicators).toEqual(['F(x) = 1 − e^(−0,5x) pour x ⩾ 0']);
		expect(law.cdfChart).toBeUndefined();
	});

	it('sans `répartition: oui` : pas de F', () => {
		expect(scene('Y ~ N(0 ; 1)\ndiagramme: oui').cdfChart).toBeUndefined();
	});
});

describe('lois discrètes : l’escalier', () => {
	it('B(10 ; 0,3) : un palier par valeur, plus celui d’avant 0', () => {
		const chart = cdf('X ~ B(10 ; 0,3)');
		expect(chart.points).toBeNull();
		const steps = chart.steps!;
		expect(steps).toHaveLength(12);
		expect(chart.xMin).toBe(-1);
		expect(chart.xMax).toBe(11);
		expect(steps[0]).toEqual({ from: -1, to: 0, y: 0 });
		expect(steps[3].from).toBe(2);
		expect(steps[3].to).toBe(3);
		expect(steps[3].y).toBeCloseTo(0.3827828, 6);
		expect(steps[11]).toMatchObject({ from: 10, to: 11 });
		expect(steps[11].y).toBeCloseTo(1, 12);
	});

	it('G(0,2), bâtons coupés : le dernier palier reste sous 1', () => {
		const chart = cdf('X ~ G(0,2)');
		expect(chart.steps!.at(-1)!.y).toBeLessThan(1);
		expect(chart.steps![0]).toMatchObject({ from: 0, to: 1, y: 0 });
	});

	it('P(3) : de 0 à la dernière valeur dessinée', () => {
		const chart = cdf('X ~ P(3)');
		expect(chart.steps![1].from).toBe(0);
		expect(chart.steps![1].y).toBeCloseTo(Math.exp(-3), 12);
	});

	it('U(1 ; 6) : marches de 1/6', () => {
		const steps = cdf('X ~ U(1 ; 6)').steps!;
		expect(steps).toHaveLength(7);
		steps.forEach((step, k) => expect(step.y).toBeCloseTo(k / 6, 12));
	});

	it('S = X + Y à valeurs non entières : marge de l’écart le plus petit', () => {
		const chart = cdf('S = X + Y\nX = 0 ; 1 : 0,5 ; 0,5\nY = 1 ; 2,5 ; 4 : 0,2 ; 0,5 ; 0,3');
		// S ∈ {1 ; 2 ; 2,5 ; 3,5 ; 4 ; 5} : écart le plus petit 0,5
		expect(chart.xMin).toBe(0.5);
		expect(chart.xMax).toBe(5.5);
		expect(chart.steps!.map((step) => step.from)).toEqual([0.5, 1, 2, 2.5, 3.5, 4, 5]);
	});

	it('B(20 ; 0,1) approchée par P(2) : l’escalier suit X seule, pas les bâtons hachurés', () => {
		const law = scene('X ~ B(20 ; 0,1)\ndiagramme: oui\napproximation: P\nrépartition: oui');
		const own = law.chart!.bars.filter((bar) => bar.series !== 1);
		expect(own.length).toBeLessThan(law.chart!.bars.length);
		const steps = law.cdfChart!.steps!;
		expect(steps).toHaveLength(own.length + 1);
		// F(0) = 0,9²⁰ : la loi binomiale, pas e⁻²
		expect(steps[1].y).toBeCloseTo(0.9 ** 20, 12);
	});

	it('B(100 ; 0,3) : ni bâtons ni escalier, sans refus', () => {
		const law = scene('X ~ B(100 ; 0,3)\ndiagramme: oui\nrépartition: oui');
		expect(law.chart).toBeUndefined();
		expect(law.cdfChart).toBeUndefined();
	});
});

describe('refus', () => {
	it('sans formule et sans `diagramme: oui` : le dire', () => {
		const message = 'Ligne 2 : répartition : F se dessine à côté de la loi, avec diagramme: oui';
		expect(refusal('Y ~ N(0 ; 1)\nrépartition: oui')).toBe(message);
		expect(refusal('T ~ T(10)\nrépartition: oui')).toBe(message);
		expect(refusal('X ~ B(10 ; 0,3)\nrépartition: oui')).toBe(message);
	});

	it('loi donnée par un tableau : pas de dessin, donc pas de F', () => {
		expect(refusal('X = 1 ; 2 ; 3\nP = 0,2 ; 0,5 ; 0,3\nrépartition: oui')).toBe(
			'Ligne 3 : répartition : seulement avec une loi nommée (B(n ; p), G(p), U, P(λ), E(λ), N(μ ; σ²), T(ν), χ²(ν), F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b)) ou la loi d’une somme'
		);
	});
});

describe('quantile lu sur F (§ 6e)', () => {
	it('N(0 ; 1), P(Y ⩽ ?) = 0,95 : de 0,95 sur l’axe à la courbe, puis jusqu’à a', () => {
		const chart = cdf('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩽ ?) = 0,95');
		expect(chart.readings).toHaveLength(1);
		const [reading] = chart.readings!;
		expect(reading.level).toBe(0.95);
		expect(reading.levelText).toBe('0,95');
		expect(reading.x).toBeCloseTo(1.644854, 5);
		expect(reading.text).toBe('a ≈ 1,645');
	});

	it('P(Y ⩾ ?) = 0,95 : F(a) = 0,05', () => {
		const [reading] = cdf('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩾ ?) = 0,95').readings!;
		expect(reading.levelText).toBe('0,05');
		expect(reading.x).toBeCloseTo(-1.644854, 5);
	});

	it('T(10), deux « ? » : F(a) = 0,025 et F(b) = 0,975', () => {
		const readings = cdf('T ~ T(10)\nprobabilités: P(? ⩽ T ⩽ ?) = 0,95').readings!;
		expect(readings.map((reading) => reading.levelText)).toEqual(['0,025', '0,975']);
		expect(readings[1].x).toBeCloseTo(2.228139, 5);
	});

	it('B(10 ; 0,5), P(X ⩽ ?) = 0,95 : le saut en k = 8 franchit 0,95', () => {
		const [reading] = cdf('X ~ B(10 ; 0,5)\nprobabilités: P(X ⩽ ?) = 0,95').readings!;
		expect(reading).toEqual({ x: 8, level: 0.95, levelText: '0,95', text: 'k = 8' });
	});

	it('G(0,2), P(X ⩽ ?) = 0,95 : k = 14 hors des bâtons, ni flèche ni lecture, comme les bâtons (L1c)', () => {
		const law = scene(
			'X ~ G(0,2)\nprobabilités: P(X ⩽ ?) = 0,95\ndiagramme: oui\nrépartition: oui'
		);
		expect(law.indicators.join(' ')).toContain('k = 14');
		expect(law.chart!.bars.some((bar) => bar.mark !== undefined)).toBe(false);
		expect(law.cdfChart!.xMax).toBeLessThan(14);
		expect(law.cdfChart!.readings).toBeUndefined();
	});

	it('loi discrète, autre forme que ⩽ : pas de lecture sur F', () => {
		expect(cdf('X ~ B(10 ; 0,5)\nprobabilités: P(X ⩾ ?) = 0,95').readings).toBeUndefined();
	});

	it('un quantile qui n’ouvre pas `probabilités:` : pas de lecture', () => {
		expect(cdf('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩽ 1) ; P(Y ⩽ ?) = 0,95').readings).toBeUndefined();
	});
});

describe('anglais', () => {
	it('titre et axe', () => {
		const chart = cdf('Y ~ N(0 ; 1)', 'en');
		expect(chart.accessibleTitle).toBe('Cumulative distribution function');
		expect(chart.axisTitles.y).toBe('F(x)');
	});
});

describe('PDF', () => {
	it('les deux dessins côte à côte, F en second', () => {
		const typst = generateStatChartTypst(
			block('Y ~ N(0 ; 1)\ndiagramme: oui\nrépartition: oui\nprobabilités: P(Y ⩽ ?) = 0,95')
		);
		expect(typst).toContain('// côte à côte : la loi, sa fonction de répartition');
		expect(typst).toContain('// fonction de répartition');
		expect(typst.indexOf('// courbe de densité')).toBeLessThan(
			typst.indexOf('// fonction de répartition')
		);
		expect(typst).toContain('// lecture sur F');
	});

	it('lecture dans la moitié droite : l’écriture de k à gauche de k', () => {
		const right = generateStatChartTypst(
			block('X ~ B(10 ; 0,5)\ndiagramme: oui\nrépartition: oui\nprobabilités: P(X ⩽ ?) = 0,95')
		);
		expect(right).toMatch(/anchor: "south-east", box\([^\n]*k = 8/);
		const left = generateStatChartTypst(
			block('X ~ B(10 ; 0,5)\ndiagramme: oui\nrépartition: oui\nprobabilités: P(X ⩽ ?) = 0,05')
		);
		expect(left).toMatch(/anchor: "south-west", box\([^\n]*k = 2/);
	});

	it('l’escalier d’une loi discrète', () => {
		const typst = generateStatChartTypst(block('X ~ B(4 ; 0,5)\ndiagramme: oui\nrépartition: oui'));
		expect(typst).toContain('// fonction de répartition');
		expect(typst).toContain('// paliers');
	});
});
