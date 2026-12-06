/**
 * Le bloc ```loi des lois post-bac (chantier lois-post-bac, PR L1b ; phase 0 :
 * `docs/wip/lois-post-bac-phase0-lot1.md` § 1 et 3) : P(λ), T(ν), χ²(ν), la
 * loi binomiale jusqu'à n = 1 000 000, les probabilités loin du centre
 * (« ≈ 6,2 × 10⁻¹⁶ », « < 10⁻³⁰⁰ ») et « ≈ 1 » (Q-L1-4).
 *
 * Valeurs de référence : mpmath à 30 chiffres (journal du chantier), lues ici
 * au millième ou à deux chiffres significatifs, comme l'élève les voit.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene, type LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { generateStatChartTypst } from '#lib/ubumark/generators/stat-chart-typst.ts';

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

describe('loi de Poisson : X ~ P(λ)', () => {
	it('titre, E, V, σ, probabilités en flottants', () => {
		const law = scene(
			'X ~ P(3)\nindicateurs: espérance ; variance ; écart type\nprobabilités: P(X = 2) ; P(X ⩽ 4) ; P(X > 10) ; P(X = 2,5)'
		);
		expect(law.accessibleTitle).toBe('Loi de X : P(3)');
		expect(law.indicators).toEqual([
			'E(X) = 3',
			'V(X) = 3',
			'σ(X) ≈ 1,73',
			'P(X = 2) ≈ 0,224',
			'P(X ⩽ 4) ≈ 0,815',
			// 2,9 × 10⁻⁴ : s'arrondirait à 0,000
			'P(X > 10) ≈ 0,00029',
			'P(X = 2,5) = 0'
		]);
		// Les valeurs sans arrondi, ligne pour ligne
		expect(law.indicatorValues?.[3]?.float).toBeCloseTo(0.2240418076553877, 12);
	});

	it('Poisson(λ) s’écrit aussi en toutes lettres ; E par défaut', () => {
		expect(scene('X ~ Poisson(2,5)').indicators).toEqual(['E(X) = 2,5']);
	});

	it('le tableau de 0 à 10 puis « … », et les bâtons coupés au même k', () => {
		const law = scene('X ~ P(3)\ndiagramme: oui');
		expect(law.values).toEqual([...Array.from({ length: 11 }, (_, k) => String(k)), '…']);
		expect(law.probabilities[2].text).toBe('0,224');
		expect(law.chart?.bars).toHaveLength(11);
		expect(law.chartNote).toBe('valeurs suivantes non représentées');
	});

	it('jusqu’à: allonge le tableau', () => {
		expect(scene('X ~ P(3)\njusqu’à: 15').values).toHaveLength(17);
	});

	it('λ grand : ni tableau ni bâtons, un avertissement, les probabilités restent', () => {
		const node = block('X ~ P(1000)\ndiagramme: oui\nprobabilités: P(X ⩽ 1000)');
		expect(node.errors).toEqual([]);
		expect(node.warnings?.[0]?.message).toMatch(/tableau de 0 à 1127 non affiché/);
		const law = buildStatChartScene(node.spec!, { locale: 'fr' }) as LawScene;
		expect(law.tableHidden).toBe(true);
		expect(law.chart).toBeUndefined();
		expect(law.indicators[1]).toMatch(/^P\(X ⩽ 1000\) ≈ 0,50\d$/);
	});

	it('P(A | B), P(|X − 3| ⩽ 1) et une queue lointaine', () => {
		const law = scene(
			'X ~ P(3)\nindicateurs: aucun\nprobabilités: P(X > 5 | X > 2) ; P(|X − 3| ⩽ 1) ; P(X > 30)'
		);
		expect(law.indicators[0]).toMatch(/^P\(X > 5 \| X > 2\) ≈ 0,\d{3}$/);
		expect(law.indicators[1]).toMatch(/^P\(\|X − 3\| ⩽ 1\) ≈ 0,\d{3}$/);
		expect(law.indicators[2]).toBe('P(X > 30) ≈ 4,1 × 10⁻²¹');
	});

	it('refus : λ négatif ou nul, au-delà de 1 000 000', () => {
		expect(refusal('X ~ P(-2)')).toBe('Ligne 1 : P(λ) : λ est un nombre strictement positif');
		expect(refusal('X ~ P(0)')).toBe('Ligne 1 : P(λ) : λ est un nombre strictement positif');
		expect(refusal('X ~ P(2000000)')).toBe('Ligne 1 : P(λ) : λ au plus 1 000 000');
	});
});

describe('loi de Student : T ~ T(ν)', () => {
	it('E = 0, V = ν/(ν − 2), probabilités', () => {
		const law = scene(
			'T ~ T(10)\nindicateurs: espérance ; variance ; écart type\nprobabilités: P(T ⩽ 2,228) ; P(-2 ⩽ T ⩽ 2) ; P(T > 50)'
		);
		expect(law.accessibleTitle).toBe('Loi de T : T(10)');
		expect(law.indicators).toEqual([
			'E(T) = 0',
			'V(T) = 5/4 = 1,25',
			'σ(T) ≈ 1,12',
			'P(T ⩽ 2,228) ≈ 0,975',
			'P(−2 ⩽ T ⩽ 2) ≈ 0,927',
			'P(T > 50) ≈ 1,2 × 10⁻¹³'
		]);
	});

	it('Student(ν) en toutes lettres, ν non entier accepté (Q-L1-2)', () => {
		const law = scene('T ~ Student(12,4)\nindicateurs: aucun\nprobabilités: P(T > 2)');
		expect(law.indicators).toEqual(['P(T > 2) ≈ 0,034']);
	});

	it('ν ⩽ 1 : E n’existe pas ; ν ⩽ 2 : V et σ non plus', () => {
		expect(scene('T ~ T(1)\nindicateurs: espérance ; variance ; écart type').indicators).toEqual([
			'E(T) n’existe pas pour ν ⩽ 1',
			'V(T) n’existe pas pour ν ⩽ 2',
			'σ(T) n’existe pas pour ν ⩽ 2'
		]);
		const law = scene('T ~ T(1,5)\nindicateurs: espérance ; variance');
		expect(law.indicators).toEqual(['E(T) = 0', 'V(T) n’existe pas pour ν ⩽ 2']);
		expect(law.indicatorValues).toEqual([{ fraction: '0', float: 0 }, null]);
	});

	it('la courbe en cloche, symétrique, et l’aire de la première probabilité', () => {
		const law = scene('T ~ T(10)\ndiagramme: oui\nprobabilités: P(T > 2)');
		const chart = law.densityChart!;
		expect(chart.xMin).toBe(-chart.xMax);
		expect(chart.area?.[0].x).toBe(2);
	});

	it('refus : ν nul, au-delà de 1 000 000, répartition', () => {
		expect(refusal('T ~ T(0)')).toBe('Ligne 1 : T(ν) : ν est un nombre strictement positif');
		expect(refusal('T ~ T(2000000)')).toBe('Ligne 1 : T(ν) : ν au plus 1 000 000');
		expect(refusal('T ~ T(10)\nrépartition: oui')).toBe(
			'Ligne 2 : répartition : la loi de Student n’a pas de formule pour F(x)'
		);
	});
});

describe('loi du khi-deux : K ~ χ²(ν)', () => {
	it('E = ν, V = 2ν, probabilités', () => {
		const law = scene(
			'K ~ χ²(4)\nindicateurs: espérance ; variance ; écart type\nprobabilités: P(K ⩽ 9,488) ; P(K > 100) ; P(K < -1)'
		);
		expect(law.accessibleTitle).toBe('Loi de K : χ²(4)');
		expect(law.indicators).toEqual([
			'E(K) = 4',
			'V(K) = 8',
			'σ(K) ≈ 2,83',
			'P(K ⩽ 9,488) ≈ 0,950',
			'P(K > 100) ≈ 9,8 × 10⁻²¹',
			'P(K < −1) = 0'
		]);
	});

	it('khi2(ν), khideux(ν), χ2(ν) : la même loi', () => {
		for (const head of ['K ~ khi2(1)', 'K ~ khideux(1)', 'K ~ χ2(1)']) {
			expect(scene(`${head}\nindicateurs: aucun\nprobabilités: P(K ⩽ 3,841)`).indicators).toEqual([
				'P(K ⩽ 3,841) ≈ 0,950'
			]);
		}
	});

	it('ν < 2 : la courbe part de l’infini, coupée en haut, avec la mention', () => {
		const law = scene('K ~ χ²(1)\ndiagramme: oui');
		const chart = law.densityChart!;
		expect(chart.points.every((point) => Number.isFinite(point.y) && point.y <= chart.yMax)).toBe(
			true
		);
		expect(law.chartNote).toBe('la courbe monte au-delà du cadre');
		// La courbe part du bord haut du cadre, pas d'un palier plat dessous
		expect(chart.points[0].y).toBeCloseTo(chart.yMax, 6);
		// ν = 2 : la courbe part de 1/2, rien à couper
		expect(scene('K ~ χ²(2)\ndiagramme: oui').chartNote).toBeUndefined();
	});

	it('la mention sous la courbe, dans le PDF aussi', () => {
		const typst = generateStatChartTypst(block('K ~ χ²(1)\ndiagramme: oui'), { language: 'fr' });
		expect(typst).toContain('la courbe monte au-delà du cadre');
	});

	it('ν grand : la courbe autour de ν, pas depuis 0', () => {
		const chart = scene('K ~ χ²(1000)\ndiagramme: oui').densityChart!;
		expect(chart.xMin).toBeGreaterThan(800);
		expect(chart.xMax).toBeLessThan(1200);
	});

	it('refus : ν négatif ; pas de simulation', () => {
		expect(refusal('K ~ χ²(-1)')).toBe('Ligne 1 : χ²(ν) : ν est un nombre strictement positif');
		expect(parseStatChartContent('simulation', 'K ~ χ²(3)').errors[0]?.message).toBe(
			'Ligne 1 : pas encore de simulation pour les lois P(λ), T(ν) et χ²(ν)'
		);
	});
});

describe('probabilités loin du centre (Q-L1-4)', () => {
	it('N(0 ; 1) : « ≈ 6,2 × 10⁻¹⁶ », « ≈ 1 (…) », « < 10⁻³⁰⁰ »', () => {
		const law = scene(
			'Y ~ N(0 ; 1)\nindicateurs: aucun\nprobabilités: P(Y > 8) ; P(Y ⩽ 8) ; P(Y > 40) ; P(Y ⩽ 40) ; P(Y > 3,5) ; P(Y ⩽ 1,96)'
		);
		expect(law.indicators).toEqual([
			'P(Y > 8) ≈ 6,2 × 10⁻¹⁶',
			'P(Y ⩽ 8) ≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)',
			'P(Y > 40) < 10⁻³⁰⁰',
			'P(Y ⩽ 40) ≈ 1 (l’événement contraire a une probabilité < 10⁻³⁰⁰)',
			'P(Y > 3,5) ≈ 0,00023',
			'P(Y ⩽ 1,96) ≈ 0,975'
		]);
	});

	it('en anglais : point décimal, phrase anglaise', () => {
		const law = scene('Y ~ N(0 ; 1)\nindicateurs: aucun\nprobabilités: P(Y ⩽ 8)', 'en');
		expect(law.indicators).toEqual([
			'P(Y ⩽ 8) ≈ 1 (the complementary event has probability ≈ 6.2 × 10⁻¹⁶)'
		]);
	});

	it('loi binomiale exacte : « ≈ 9,3 × 10⁻³⁰² », « ≈ 1 (…) », sans perdre la fraction', () => {
		const law = scene(
			'X ~ B(1000 ; 0,5)\nindicateurs: aucun\nprobabilités: P(X = 0) ; P(X ⩽ 999) ; P(X ⩽ 500)'
		);
		expect(law.indicators).toEqual([
			'P(X = 0) ≈ 9,3 × 10⁻³⁰²',
			'P(X ⩽ 999) ≈ 1 (l’événement contraire a une probabilité ≈ 9,3 × 10⁻³⁰²)',
			'P(X ⩽ 500) ≈ 0,513'
		]);
	});

	it('loi binomiale jusqu’à n = 1 000 : rien d’autre ne change (fractions exactes)', () => {
		const law = scene('X ~ B(10 ; 0,5)\nindicateurs: aucun\nprobabilités: P(X ⩽ 5) ; P(X = 0)');
		expect(law.indicators).toEqual(['P(X ⩽ 5) ≈ 0,623', 'P(X = 0) ≈ 0,001']);
		expect(law.indicatorValues?.[0]).toEqual({ fraction: '319/512', float: 319 / 512 });
	});
});

describe('loi binomiale au-delà de n = 1 000', () => {
	it('E et V exacts, probabilités approchées, sans tableau', () => {
		const law = scene(
			'X ~ B(2000 ; 0,5)\nindicateurs: espérance ; variance ; écart type\nprobabilités: P(X ⩽ 1000) ; P(X ⩽ 900)'
		);
		expect(law.accessibleTitle).toBe('Loi de X : B(2000 ; 0,5)');
		expect(law.indicators).toEqual([
			'E(X) = 1000',
			'V(X) = 500',
			'σ(X) ≈ 22,36',
			'P(X ⩽ 1000) ≈ 0,509',
			'P(X ⩽ 900) ≈ 4,2 × 10⁻⁶'
		]);
		expect(law.tableHidden).toBe(true);
		expect(law.values).toEqual([]);
	});

	it('jusqu’à n = 1 000 000', () => {
		const law = scene('X ~ B(1000000 ; 0,3)\nindicateurs: espérance\nprobabilités: P(X ⩽ 300000)');
		expect(law.indicators[0]).toBe('E(X) = 300000');
		expect(law.indicators[1]).toMatch(/^P\(X ⩽ 300000\) ≈ 0,50\d$/);
	});

	it('refus : n au-delà de 1 000 000 ; intervalle et seuil au-delà de 1 000', () => {
		expect(refusal('X ~ B(1000001 ; 0,3)')).toBe('Ligne 1 : B(n ; p) : n au plus 1 000 000');
		expect(refusal('X ~ B(2000 ; 0,3)\nintervalle: 95 %')).toMatch(
			/^Ligne 2 : intervalle : seulement jusqu’à n = 1 000/
		);
		expect(refusal('X ~ B(2000 ; 0,3)\nseuil: P(X > k) ⩽ 0,05')).toMatch(
			/^Ligne 2 : seuil : seulement jusqu’à n = 1 000/
		);
	});
});

describe('cas limites relevés à la revue', () => {
	it('χ²(ν) avec ν minuscule : pas de courbe (elle tournerait sans fin), le calcul reste', () => {
		expect(refusal('K ~ χ²(0,00001)\ndiagramme: oui')).toMatch(
			/diagramme : χ²\(ν\) avec ν si petit/
		);
		expect(scene('K ~ χ²(0,00001)\nprobabilités: P(K ⩽ 1)').indicators.at(-1)).toMatch(
			/^P\(K ⩽ 1\) ≈ 1 /
		);
		// ν = 0,01 : quantile 99,9 % ≈ 2,1, la courbe se dessine
		expect(scene('K ~ χ²(0,01)\ndiagramme: oui').densityChart?.points.length).toBeGreaterThan(0);
	});

	it('P(A | B) dont P(B) est sous les flottants : non calculée, jamais « < 10⁻³⁰⁰ »', () => {
		const law = scene('X ~ P(1000000)\nprobabilités: P(X = 0 | X ⩽ 1)');
		expect(law.indicators.at(-1)).toBe(
			'P(X = 0 | X ⩽ 1) non calculée (la condition a une probabilité < 10⁻³⁰⁰)'
		);
		expect(law.indicatorValues?.at(-1)).toBeNull();
		expect(scene('Y ~ N(0 ; 1)\nprobabilités: P(Y > 40 | Y > 39)').indicators.at(-1)).toMatch(
			/non calculée/
		);
	});

	it('une borne au-delà des flottants est refusée', () => {
		expect(refusal(`X ~ P(3)\nprobabilités: P(X ⩾ ${'9'.repeat(400)})`)).toMatch(
			/borne trop grande/
		);
	});

	it('bâtons de Poisson, texte lu : jamais « ≈ 0,000 » pour une valeur possible', () => {
		const law = scene("X ~ P(3)\njusqu'à: 14\ndiagramme: oui");
		// P(X = 14) = e⁻³·3¹⁴/14! ≈ 2,73 × 10⁻⁶
		expect(law.chart?.description).toContain('P(X = 14) ≈ 2,7 × 10⁻⁶');
		expect(law.chart?.description).not.toMatch(/0,000[ ;.]/);
	});
});
