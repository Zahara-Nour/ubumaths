/**
 * Le bloc ```loi des lois à densité du lot 4 (chantier lois-post-bac, PR L4b ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1) : F(d₁ ; d₂),
 * Γ(k ; λ), Bêta(a ; b) — moments exacts, probabilités par les queues,
 * quantiles, courbe et ses bords infinis, refus.
 *
 * Valeurs de référence : SciPy (`tests/fixtures/lois/scipy-reference.json`,
 * L4a) ou formes closes (Γ(2 ; 3) : 1 − 4e⁻³ ; Bêta(2 ; 5) : 57/64), lues au
 * millième, comme l'élève les voit.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene, type LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { generateStatChartTypst } from '#lib/ubumark/generators/stat-chart-typst.ts';

const ALL = 'indicateurs: espérance ; variance ; écart type';

const block = (source: string) => parseStatChartContent('loi', source);

function scene(source: string, locale: 'fr' | 'en' = 'fr'): LawScene {
	const node = block(source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale }) as LawScene;
}

function refusal(source: string): string {
	const node = block(source);
	expect(node.spec).toBeNull();
	return node.errors[0]?.message ?? '';
}

describe('loi de Fisher : F ~ F(d₁ ; d₂)', () => {
	it('titre, E = 10/9, V = 175/162, probabilité par la queue', () => {
		const law = scene(`F ~ F(3 ; 20)\n${ALL}\nprobabilités: P(F > 3,1)`);
		expect(law.accessibleTitle).toBe('Loi de F : F(3 ; 20)');
		expect(law.indicators[0]).toMatch(/^E\(F\) = 10\/9/);
		expect(law.indicators[1]).toMatch(/^V\(F\) = 175\/162/);
		// SciPy : 0,04992
		expect(law.indicators[3]).toBe('P(F > 3,1) ≈ 0,050');
		expect(law.indicatorValues?.[0]).toMatchObject({ fraction: '10/9' });
	});

	it('Fisher(…) en toutes lettres, « , » suivie d’une espace', () => {
		expect(scene('F ~ Fisher(3, 20)').accessibleTitle).toBe('Loi de F : F(3 ; 20)');
	});

	it('E n’existe pas pour d₂ ⩽ 2, V pour d₂ ⩽ 4', () => {
		expect(scene(`F ~ F(5 ; 2)\n${ALL}`).indicators).toEqual([
			'E(F) n’existe pas pour d₂ ⩽ 2',
			'V(F) n’existe pas pour d₂ ⩽ 4',
			'σ(F) n’existe pas pour d₂ ⩽ 4'
		]);
		const law = scene(`F ~ F(5 ; 4)\n${ALL}`);
		expect(law.indicators[0]).toBe('E(F) = 2');
		expect(law.indicators[1]).toBe('V(F) n’existe pas pour d₂ ⩽ 4');
		expect(law.indicatorValues?.[1]).toBeNull();
	});

	it('le quantile P(F ⩽ ?) = 0,95 : 3,098 (SciPy 3,0984)', () => {
		const law = scene('F ~ F(3 ; 20)\nprobabilités: P(F ⩽ ?) = 0,95');
		expect(law.indicators.at(-1)).toMatch(/3,098/);
	});

	it('degrés non entiers acceptés', () => {
		expect(scene('F ~ F(12,4 ; 7,5)').accessibleTitle).toBe('Loi de F : F(12,4 ; 7,5)');
	});

	it('la courbe : de 0, coupée à 20 fois la médiane quand la queue est lourde', () => {
		const chart = scene('F ~ F(3 ; 20)\ndiagramme: oui').densityChart!;
		expect(chart.xMin).toBe(0);
		// Le quantile 99,9 % de F(3 ; 20) : 8,1 (sous 20 × 0,816)
		expect(chart.xMax).toBeCloseTo(8.1, 1);
		const heavy = scene('F ~ F(1 ; 1)\ndiagramme: oui');
		expect(heavy.densityChart!.xMax).toBeCloseTo(20, 6);
	});

	it('d₁ < 2 : la courbe monte au-delà du cadre en 0, dite', () => {
		const law = scene('F ~ F(1 ; 10)\ndiagramme: oui');
		expect(law.chartNote).toBe('la courbe monte au-delà du cadre');
		const chart = law.densityChart!;
		expect(chart.points.every((point) => point.y <= chart.yMax + 1e-12)).toBe(true);
		expect(chart.points[0].x).toBeGreaterThan(0);
		expect(scene('F ~ F(3 ; 20)\ndiagramme: oui').chartNote).toBeUndefined();
	});

	it('d₁ minuscule : refus sur la borne du cadre, 20 × médiane (revue L4b)', () => {
		// F(0,1 ; 20) : quantile 99,9 % au-dessus de 0,5, mais 20 × médiane ≈ 0,0002 —
		// le cadre aurait été [0 ; 0,0002], presque vide
		expect(refusal('F ~ F(0,1 ; 20)\ndiagramme: oui')).toBe(
			'Ligne 2 : diagramme : F(d₁ ; d₂) avec d₁ si petit est collée à 0, pas de courbe à dessiner'
		);
		// Sans dessin, la loi se calcule
		expect(scene('F ~ F(0,1 ; 20)').indicators).toEqual(['E(F) ≈ 1,11']);
		// d₁ = 1 : 20 × médiane ≈ 9, la courbe se dessine
		expect(scene('F ~ F(1 ; 20)\ndiagramme: oui').densityChart!.xMax).toBeGreaterThan(0.5);
	});

	it('approximation: N refusée sans variance : « pour d₂ ⩽ 4 » (revue L4b)', () => {
		expect(refusal('F ~ F(3 ; 4)\napproximation: N')).toBe(
			'Ligne 2 : approximation : V(F) n’existe pas pour d₂ ⩽ 4 : écris la loi, par exemple approximation: N(0 ; 1)'
		);
	});
});

describe('loi gamma : G ~ Γ(k ; λ), forme et intensité', () => {
	it('E = k/λ = 2/3, V = k/λ² = 2/9', () => {
		const law = scene(`G ~ Γ(2 ; 3)\n${ALL}\nprobabilités: P(G ⩽ 1)`);
		expect(law.accessibleTitle).toBe('Loi de G : Γ(2 ; 3)');
		expect(law.indicators[0]).toMatch(/^E\(G\) = 2\/3/);
		expect(law.indicators[1]).toMatch(/^V\(G\) = 2\/9/);
		// 1 − 4e⁻³ = 0,80085…
		expect(law.indicators[3]).toBe('P(G ⩽ 1) ≈ 0,801');
		expect(law.indicatorValues?.[3]?.float).toBeCloseTo(1 - 4 * Math.exp(-3), 12);
	});

	it('gamma(…) en toutes lettres', () => {
		expect(scene('G ~ gamma(2 ; 3)').accessibleTitle).toBe('Loi de G : Γ(2 ; 3)');
	});

	it('Γ(1 ; λ) est la loi exponentielle E(λ), Γ(ν/2 ; 1/2) le khi-deux χ²(ν)', () => {
		expect(scene('G ~ Γ(1 ; 3)').accessibleTitle).toBe('Loi de G : Γ(1 ; 3), c’est-à-dire E(3)');
		expect(scene('G ~ Γ(2 ; 0,5)').accessibleTitle).toBe(
			'Loi de G : Γ(2 ; 0,5), c’est-à-dire χ²(4)'
		);
		expect(scene('G ~ Γ(1,5 ; 1/2)').accessibleTitle).toBe(
			'Loi de G : Γ(1,5 ; 1/2), c’est-à-dire χ²(3)'
		);
	});

	it('P(G ⩽ ?) = 0,5 : la médiane, par la queue', () => {
		// Γ(0,5 ; 1) : médiane 0,2275 (SciPy, quantile 0,5)
		const law = scene('G ~ Γ(0,5 ; 1)\nprobabilités: P(G ⩽ ?) = 0,5');
		expect(law.indicators.at(-1)).toMatch(/0,227/);
	});

	it('k < 1 : la courbe monte au-delà du cadre ; k = 1 : elle part de λ', () => {
		expect(scene('G ~ Γ(0,5 ; 1)\ndiagramme: oui').chartNote).toBe(
			'la courbe monte au-delà du cadre'
		);
		const exponential = scene('G ~ Γ(1 ; 3)\ndiagramme: oui');
		expect(exponential.chartNote).toBeUndefined();
		expect(exponential.densityChart!.points[0]).toEqual({ x: 0, y: 3 });
	});

	it('k minuscule : toute la masse collée à 0, pas de courbe', () => {
		expect(refusal('G ~ Γ(0,001 ; 1)\ndiagramme: oui')).toBe(
			'Ligne 2 : diagramme : Γ(k ; λ) avec k si petit est collée à 0, pas de courbe à dessiner'
		);
		// Sans dessin, la loi se calcule
		expect(scene('G ~ Γ(0,001 ; 1)').indicators).toEqual(['E(G) = 0,001']);
	});
});

describe('loi bêta : Y ~ Bêta(a ; b)', () => {
	it('E = a/(a + b) = 2/7, V = ab/((a + b)²(a + b + 1)) = 5/196', () => {
		const law = scene(`Y ~ Bêta(2 ; 5)\n${ALL}\nprobabilités: P(Y ⩽ 0,5)`);
		expect(law.accessibleTitle).toBe('Loi de Y : Bêta(2 ; 5)');
		expect(law.indicators[0]).toMatch(/^E\(Y\) = 2\/7/);
		expect(law.indicators[1]).toMatch(/^V\(Y\) = 5\/196/);
		// 57/64 = 0,890625
		expect(law.indicators[3]).toBe('P(Y ⩽ 0,5) ≈ 0,891');
	});

	it('beta(…) et Beta(…) aussi', () => {
		expect(scene('Y ~ beta(2 ; 5)').accessibleTitle).toBe('Loi de Y : Bêta(2 ; 5)');
		expect(scene('Y ~ Beta(2 ; 5)').accessibleTitle).toBe('Loi de Y : Bêta(2 ; 5)');
	});

	it('Bêta(1 ; 1) est la loi uniforme sur [0 ; 1]', () => {
		expect(scene('Y ~ Bêta(1 ; 1)').accessibleTitle).toBe(
			'Loi de Y : Bêta(1 ; 1), c’est-à-dire loi uniforme sur [0 ; 1]'
		);
	});

	it('Bêta(a ; a) : la médiane vaut 1/2 exactement', () => {
		const law = scene('Y ~ Bêta(3 ; 3)\nprobabilités: P(Y ⩽ ?) = 0,5');
		expect(law.indicators.at(-1)).toMatch(/= 0,5\b/);
	});

	it('la courbe sur [0 ; 1] ; hors de [0 ; 1], 0 avec un avertissement', () => {
		const chart = scene('Y ~ Bêta(2 ; 5)\ndiagramme: oui').densityChart!;
		expect(chart.xMin).toBe(0);
		expect(chart.xMax).toBe(1);
		const node = block('Y ~ Bêta(2 ; 5)\nprobabilités: P(Y > 2)');
		expect(node.warnings?.[0]?.message).toMatch(/Y prend ses valeurs dans \[0 ; 1\]/);
	});

	it('a < 1 et b < 1 : la courbe en U sort du cadre par les deux bords', () => {
		const law = scene('Y ~ Bêta(0,5 ; 0,5)\ndiagramme: oui\nprobabilités: P(Y ⩽ 0,1)');
		expect(law.chartNote).toBe('la courbe monte au-delà du cadre');
		const chart = law.densityChart!;
		expect(chart.points[0].x).toBeGreaterThan(0);
		expect(chart.points.at(-1)!.x).toBeLessThan(1);
		expect(chart.points.every((point) => point.y <= chart.yMax + 1e-12)).toBe(true);
		// L'aire, coupée au haut du cadre
		expect(chart.area!.every((point) => point.y <= chart.yMax + 1e-12)).toBe(true);
		// SciPy : 0,20483
		expect(law.indicators.at(-1)).toBe('P(Y ⩽ 0,1) ≈ 0,205');
	});

	it('b < 1 seulement : par le bord droit', () => {
		const chart = scene('Y ~ Bêta(2 ; 0,5)\ndiagramme: oui').densityChart!;
		expect(chart.points[0]).toEqual({ x: 0, y: 0 });
		expect(chart.points.at(-1)!.x).toBeLessThan(1);
	});
});

describe('les refus et les autres options', () => {
	it('un paramètre nul, négatif ou qui n’est pas un nombre', () => {
		expect(refusal('G ~ Γ(0 ; 3)')).toBe(
			'Ligne 1 : Γ(k ; λ) : k et λ sont des nombres strictement positifs'
		);
		expect(refusal('F ~ F(3 ; -2)')).toBe(
			'Ligne 1 : F(d₁ ; d₂) : d₁ et d₂ sont des nombres strictement positifs'
		);
		expect(refusal('Y ~ Bêta(a ; 2)')).toBe(
			'Ligne 1 : Bêta(a ; b) : a et b sont des nombres strictement positifs'
		);
	});

	it('au-delà de 1 000 000 : la borne dite', () => {
		expect(refusal('G ~ Γ(2 ; 2000000)')).toBe('Ligne 1 : Γ(k ; λ) : k et λ au plus 1 000 000');
	});

	it('pas de simulation', () => {
		const node = parseStatChartContent('simulation', 'G ~ Γ(2 ; 3)\ntirages: 100');
		expect(node.spec).toBeNull();
		expect(node.errors[0]?.message).toMatch(/pas encore de simulation .*Γ\(k ; λ\)/);
	});

	it('répartition: oui dessine F ; aire: hachure l’événement choisi', () => {
		const law = scene(
			'G ~ Γ(2 ; 3)\ndiagramme: oui\nrépartition: oui\naire: P(G > 1)\nprobabilités: P(G ⩽ 1)'
		);
		expect(law.densityChart?.area).not.toBeNull();
		// F dessinée : croissante de 0 à presque 1
		const cdf = law.cdfChart!.points!;
		expect(cdf[0].y).toBe(0);
		expect(cdf.at(-1)!.y).toBeGreaterThan(0.99);
		expect(law.densityChart?.description).toMatch(/P\(G > 1\) ≈ 0,199/);
	});

	it('la somme : refusée, E et V dites', () => {
		const node = block('S = X + Y\nX ~ Γ(2 ; 3)\nY ~ Γ(1 ; 3)');
		expect(node.spec).toBeNull();
		expect(node.errors[0]?.message).toMatch(
			/Je ne sais pas encore donner la loi de cette somme ; E\(S\) = E\(X\) \+ E\(Y\) = 1 et V\(S\) = V\(X\) \+ V\(Y\) = 1\/3/
		);
	});

	it('en anglais, et au PDF', () => {
		expect(scene('G ~ Γ(1 ; 3)', 'en').accessibleTitle).toBe(
			'Distribution of G: Gamma(1, 3), i.e. Exp(3)'
		);
		const node = block('F ~ F(3 ; 20)\ndiagramme: oui\nprobabilités: P(F > 3,1)');
		expect(generateStatChartTypst(node)).toContain('0,050');
	});
});
