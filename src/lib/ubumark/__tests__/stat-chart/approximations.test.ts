/**
 * Les approximations du bloc ```loi (chantier lois-post-bac, PR L1d ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 4, § 6d, Q-L1-5 (a)) :
 * `approximation: N`, `approximation: P` (paramètres choisis : même espérance,
 * même variance), `approximation: N(0 ; 1)` (paramètres écrits),
 * `approximation: Z ~ N(0 ; 1)` (une loi de l'élève) ; chaque probabilité
 * suivie de sa valeur approchée et de l'écart, avec et sans correction de
 * continuité ; les deux lois superposées sur le dessin.
 *
 * Valeurs de référence : SciPy (venv du chantier) —
 * B(100 ; 0,3), N(30 ; 21) : P(X ⩽ 25) = 0,163130 ; Φ((25 − 30)/√21) = 0,137617 ;
 * Φ((25,5 − 30)/√21) = 0,163055 (écart 7,5 × 10⁻⁵) ; P(X ⩽ 24) = 0,113570,
 * Φ((24 − 30)/√21) = 0,095215, Φ((24,5 − 30)/√21) = 0,115031 ; P(X = 30) = 0,086784,
 * corrigée 0,086884 ; P(25 ⩽ X ⩽ 35) = 0,770351, sans 0,724766, avec 0,769938 ;
 * P(X > 34 | X > 29) = 0,302902, sans 0,275234, avec 0,300041 ; P(|X − 30| > 5) =
 * 0,229649, sans 0,190430, avec 0,230062 ; P(X ⩽ 60) : contraires 1,42 × 10⁻¹⁰,
 * 2,94 × 10⁻¹¹ ; Poisson P(30) : P(X ⩽ 25) = 0,208357.
 * T(10) : P(T ⩽ 2,228) = 0,974994 ; N(0 ; 1,25) : 0,976857 ; N(0 ; 1) : 0,987060.
 * B(1000 ; 0,002), P(2) : P(X ⩽ 3) = 0,857304 et 0,857123.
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

/** Les lignes seules (sans E, V, σ) */
function answers(source: string, locale: 'fr' | 'en' = 'fr'): string[] {
	return scene(`${source}\nindicateurs: aucun`, locale).indicators;
}

describe('loi discrète approchée par une loi normale (nominal)', () => {
	it('B(100 ; 0,3) par N : paramètres choisis, deux valeurs approchées (Q-L1-5 (a))', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X ⩽ 25)')).toEqual([
			'Approximation : N(30 ; 21), même espérance et même variance que X',
			'P(X ⩽ 25) ≈ 0,163',
			'avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,026',
			'avec N(30 ; 21) et la correction de continuité : P(X ⩽ 25,5) ≈ 0,163, écart ≈ 7,5 × 10⁻⁵'
		]);
	});

	it('la ligne d’approximation suit E, V, σ ; les valeurs restent alignées', () => {
		const law = scene(
			'X ~ B(100 ; 0,3)\nindicateurs: espérance ; variance ; écart type\napproximation: N\nprobabilités: P(X ⩽ 25)'
		);
		expect(law.indicators.slice(0, 4)).toEqual([
			'E(X) = 30',
			'V(X) = 21',
			'σ(X) ≈ 4,58',
			'Approximation : N(30 ; 21), même espérance et même variance que X'
		]);
		// Une valeur par ligne : la probabilité exacte, rien pour les lignes ajoutées
		expect(law.indicatorValues).toHaveLength(law.indicators.length);
		expect(law.indicatorValues?.[3]).toBeNull();
		expect(law.indicatorValues?.[4]?.float).toBeCloseTo(0.16313010446635084, 12);
		expect(law.indicatorValues?.[5]).toBeNull();
		expect(law.indicatorValues?.[6]).toBeNull();
	});

	it('événement réécrit en entiers : affiché quand il change', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X < 25)').slice(1)).toEqual(
			[
				'P(X < 25) ≈ 0,114',
				'avec N(30 ; 21) : P(X ⩽ 24) ≈ 0,095, écart ≈ 0,018',
				'avec N(30 ; 21) et la correction de continuité : P(X ⩽ 24,5) ≈ 0,115, écart ≈ 0,0015'
			]
		);
	});

	it('P(X = 30) : 0 sans correction, la correction donne la valeur', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X = 30)').slice(1)).toEqual(
			[
				'P(X = 30) ≈ 0,087',
				'avec N(30 ; 21) : P(X = 30) = 0 (loi à densité)',
				'avec N(30 ; 21) et la correction de continuité : P(29,5 ⩽ X ⩽ 30,5) ≈ 0,087, écart ≈ 0,00010'
			]
		);
	});

	it('encadrement, valeur absolue, conditionnelle', () => {
		expect(
			answers(
				'X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(25 ⩽ X ⩽ 35) ; P(|X − 30| > 5) ; P(X > 34 | X > 29)'
			).slice(1)
		).toEqual([
			'P(25 ⩽ X ⩽ 35) ≈ 0,770',
			'avec N(30 ; 21) : ≈ 0,725, écart ≈ 0,046',
			'avec N(30 ; 21) et la correction de continuité : P(24,5 ⩽ X ⩽ 35,5) ≈ 0,770, écart ≈ 0,00041',
			'P(|X − 30| > 5) ≈ 0,230',
			'avec N(30 ; 21) : P(X ⩽ 24 ou X ⩾ 36) ≈ 0,190, écart ≈ 0,039',
			'avec N(30 ; 21) et la correction de continuité : P(X ⩽ 24,5 ou X ⩾ 35,5) ≈ 0,230, écart ≈ 0,00041',
			'P(X > 34 | X > 29) ≈ 0,303',
			'avec N(30 ; 21) : P(X ⩾ 35 | X ⩾ 30) ≈ 0,275, écart ≈ 0,028',
			'avec N(30 ; 21) et la correction de continuité : P(X ⩾ 34,5 | X ⩾ 29,5) ≈ 0,300, écart ≈ 0,0029'
		]);
	});

	it('près de 1 : l’écart se lit sur les événements contraires', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X ⩽ 60)').slice(1)).toEqual(
			[
				'P(X ⩽ 60) ≈ 1 (l’événement contraire a une probabilité ≈ 1,4 × 10⁻¹⁰)',
				'avec N(30 ; 21) : ≈ 1 (l’événement contraire a une probabilité ≈ 2,9 × 10⁻¹¹), écart ≈ 1,1 × 10⁻¹⁰',
				'avec N(30 ; 21) et la correction de continuité : P(X ⩽ 60,5) ≈ 1 (l’événement contraire a une probabilité ≈ 1,4 × 10⁻¹¹), écart ≈ 1,3 × 10⁻¹⁰'
			]
		);
	});

	it('un événement impossible ou certain n’a pas de valeur approchée', () => {
		expect(
			answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X > 100) ; P(X ⩾ 0)').slice(1)
		).toEqual(['P(X > 100) = 0', 'P(X ⩾ 0) = 1']);
	});

	it('paramètres écrits par l’auteur : pas de « même espérance »', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: N(30 ; 20)\nprobabilités: P(X ⩽ 25)')[0]).toBe(
			'Approximation : N(30 ; 20)'
		);
	});
});

describe('loi binomiale approchée par une loi de Poisson', () => {
	it('par P : même espérance, aucune correction', () => {
		expect(answers('X ~ B(100 ; 0,3)\napproximation: P\nprobabilités: P(X ⩽ 25)')).toEqual([
			'Approximation : P(30), même espérance que X',
			'P(X ⩽ 25) ≈ 0,163',
			'avec P(30) : ≈ 0,208, écart ≈ 0,045'
		]);
	});

	it('B(1000 ; 0,002) : un écart à deux chiffres significatifs', () => {
		expect(
			answers('X ~ B(1000 ; 0,002)\napproximation: P\nprobabilités: P(X ⩽ 3)').slice(1)
		).toEqual(['P(X ⩽ 3) ≈ 0,857', 'avec P(2) : ≈ 0,857, écart ≈ 0,00018']);
	});
});

describe('loi à densité approchée par une autre', () => {
	it('T(10) par N : N(0 ; 5/4)', () => {
		expect(answers('T ~ T(10)\napproximation: N\nprobabilités: P(T ⩽ 2,228)')).toEqual([
			'Approximation : N(0 ; 5/4), même espérance et même variance que T',
			'P(T ⩽ 2,228) ≈ 0,975',
			'avec N(0 ; 5/4) : ≈ 0,977, écart ≈ 0,0019'
		]);
	});

	it('T(10) par une loi de l’élève : Z ~ N(0 ; 1)', () => {
		expect(answers('T ~ T(10)\napproximation: Z ~ N(0 ; 1)\nprobabilités: P(T ⩽ 2,228)')).toEqual([
			'Approximation : Z ~ N(0 ; 1)',
			'P(T ⩽ 2,228) ≈ 0,975',
			'avec Z ~ N(0 ; 1) : ≈ 0,987, écart ≈ 0,012'
		]);
	});
});

describe('limites et refus', () => {
	it('déjà normale, déjà de Poisson', () => {
		expect(refusal('Y ~ N(0 ; 1)\napproximation: N')).toBe(
			'Ligne 2 : approximation : Y suit déjà une loi normale'
		);
		expect(refusal('X ~ P(3)\napproximation: P')).toBe(
			'Ligne 2 : approximation : X suit déjà une loi de Poisson'
		);
	});

	it('une loi à densité ne s’approche pas par une loi de Poisson', () => {
		expect(refusal('T ~ E(0,5)\napproximation: P')).toBe(
			'Ligne 2 : approximation : une loi à densité ne s’approche pas par une loi discrète'
		);
	});

	it('espérance négative ou nulle : pas de loi de Poisson', () => {
		expect(refusal('X ~ U(-3 ; 1)\napproximation: P')).toBe(
			'Ligne 2 : approximation : P(λ) demande une espérance strictement positive (E(X) = −1)'
		);
	});

	it('T(2) : pas de variance, donc pas de N choisie', () => {
		expect(refusal('T ~ T(2)\napproximation: N')).toBe(
			'Ligne 2 : approximation : V(T) n’existe pas pour ν ⩽ 2 : écris la loi, par exemple approximation: N(0 ; 1)'
		);
	});

	it('loi donnée par un tableau : pas encore', () => {
		expect(refusal('X = 1 ; 2 ; 3\nP = 0,2 ; 0,5 ; 0,3\napproximation: N')).toBe(
			'Ligne 3 : approximation : pas encore pour une loi donnée par un tableau'
		);
	});

	it('famille inconnue, paramètres faux', () => {
		expect(refusal('X ~ B(100 ; 0,3)\napproximation: Q')).toBe(
			'Ligne 2 : approximation : écrire N, P, ou une loi N(μ ; σ²), P(λ), T(ν), χ²(ν)'
		);
		expect(refusal('X ~ B(100 ; 0,3)\napproximation: N(30 ; 0)')).toBe(
			'Ligne 2 : approximation : N(μ ; σ²) : σ² est un nombre strictement positif'
		);
	});
});

describe('deux lois superposées (§ 6d)', () => {
	it('bâtons de B(100 ; 0,3) autour de l’espérance, courbe de N(30 ; 21), légende', () => {
		const law = scene('X ~ B(100 ; 0,3)\ndiagramme: oui\napproximation: N');
		const chart = law.chart!;
		// μ ± 4σ : de 11 à 49 (101 valeurs : la loi seule n'aurait pas de bâtons)
		expect(chart.bars.map((bar) => bar.label)).toEqual(
			Array.from({ length: 39 }, (_, i) => String(11 + i))
		);
		expect(chart.overlay?.legend).toEqual(['B(100 ; 0,3)', 'N(30 ; 21)']);
		// La courbe passe au centre du bâton de 30, à la hauteur de la densité
		const center = chart.bars[30 - 11];
		const middle = (center.left + center.right) / 2;
		const near = chart.overlay!.points.reduce((a, b) =>
			Math.abs(b.x - middle) < Math.abs(a.x - middle) ? b : a
		);
		expect(near.x).toBeCloseTo(middle, 1);
		expect(near.y).toBeCloseTo(1 / Math.sqrt(2 * Math.PI * 21), 2);
		expect(chart.yMax).toBeGreaterThanOrEqual(1 / Math.sqrt(2 * Math.PI * 21));
	});

	it('par P : deux séries de bâtons, la seconde hachurée', () => {
		const law = scene('X ~ B(20 ; 0,1)\ndiagramme: oui\napproximation: P');
		const chart = law.chart!;
		expect(chart.legend).toEqual(['B(20 ; 0,1)', 'P(2)']);
		expect(chart.secondColor).not.toBeNull();
		expect(chart.bars.filter((bar) => bar.series === 1)).toHaveLength(
			chart.bars.filter((bar) => bar.series !== 1).length
		);
	});

	it('T(10) et N(0 ; 5/4) : deux courbes, légende', () => {
		const law = scene('T ~ T(10)\ndiagramme: oui\napproximation: N');
		const density = law.densityChart!;
		expect(density.legend).toEqual(['T(10)', 'N(0 ; 5/4)']);
		expect(density.second?.points.length).toBeGreaterThan(10);
		expect(density.yMax).toBeGreaterThanOrEqual(1 / Math.sqrt(2 * Math.PI * 1.25));
	});

	it('trop de valeurs : pas de bâtons, les lignes restent', () => {
		const law = scene(
			'X ~ B(1000000 ; 0,5)\ndiagramme: oui\napproximation: N\nprobabilités: P(X ⩽ 500000)'
		);
		expect(law.chart).toBeUndefined();
		expect(law.indicators.some((line) => line.startsWith('avec N(500000 ; 250000)'))).toBe(true);
	});

	it('la fiche PDF dessine la courbe et la légende', () => {
		const node = block('X ~ B(100 ; 0,3)\ndiagramme: oui\napproximation: N');
		const typst = generateStatChartTypst(node);
		expect(typst).toContain('// courbe de la loi qui approche');
		expect(typst).toContain('N(30 ; 21)');
	});
});

describe('revue de L1d', () => {
	it('une condition qui couvre tout le support ne s’écrit pas', () => {
		const lines = answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X ⩽ 25 | X ⩾ 0)');
		expect(lines[2]).toBe('avec N(30 ; 21) : P(X ⩽ 25) ≈ 0,138, écart ≈ 0,026');
	});

	it('événement ponctuel avec condition : écrit, « loi à densité »', () => {
		const lines = answers('X ~ B(100 ; 0,3)\napproximation: N\nprobabilités: P(X = 30 | X ⩾ 25)');
		expect(lines[2]).toBe('avec N(30 ; 21) : P(X = 30 | X ⩾ 25) = 0 (loi à densité)');
	});

	it('quantile dessiné avec P : seuls les bâtons de la loi exacte sont marqués', () => {
		const chart = scene(
			'X ~ B(20 ; 0,1)\ndiagramme: oui\napproximation: P\nprobabilités: P(X ⩽ ?) = 0,9'
		).chart!;
		expect(chart.bars.filter((bar) => bar.series === 1 && bar.mark !== undefined)).toEqual([]);
		expect(chart.bars.filter((bar) => bar.series === 1 && bar.highlighted !== undefined)).toEqual(
			[]
		);
		expect(chart.bars.filter((bar) => bar.mark !== undefined)).toHaveLength(1);
	});

	it('paramètre décimal long : écrit en entier', () => {
		expect(answers('X ~ B(7 ; 0,1234567)\napproximation: N')[0]).toBe(
			'Approximation : N(0,8641969 ; 0,75750600257577), même espérance et même variance que X'
		);
	});

	it('G par P : la valeur 0 est dessinée', () => {
		const chart = scene('X ~ G(0,5)\ndiagramme: oui\napproximation: P').chart!;
		expect(chart.bars[0].label).toBe('0');
	});
});

/**
 * L1d-bis : la mention sous un dessin coupé ou absent (David, 2026-12-06).
 * SciPy : G(0,2), P(X > 23) = 0,0059 ; B(100 ; 0,3), P(X < 11) = 1,6 × 10⁻⁶,
 * P(X > 49) = 2,2 × 10⁻⁵ ; B(200 ; 0,3) par P(60) : 29 à 91, 63 valeurs.
 */
describe('mention du dessin coupé ou absent (L1d-bis)', () => {
	it('loi dissymétrique coupée à μ + 4σ : valeurs au-delà non représentées', () => {
		const law = scene('X ~ G(0,2)\ndiagramme: oui\napproximation: N');
		expect(law.chart).toBeDefined();
		expect(law.chartNote).toBe('valeurs au-delà de 23 non représentées (P(X > 23) ≈ 0,006)');
	});

	it('coupée des deux côtés : les deux mentions', () => {
		const law = scene('X ~ B(100 ; 0,3)\ndiagramme: oui\napproximation: N');
		expect(law.chartNote).toBe(
			'valeurs en deçà de 11 non représentées (P(X < 11) ≈ 1,6 × 10⁻⁶) ; ' +
				'valeurs au-delà de 49 non représentées (P(X > 49) ≈ 2,2 × 10⁻⁵)'
		);
	});

	it('tout le support dessiné : aucune mention', () => {
		expect(scene('X ~ B(10 ; 0,5)\ndiagramme: oui\napproximation: N').chartNote).toBeUndefined();
	});

	it('trop de valeurs : aucun dessin, la mention le dit', () => {
		const law = scene('X ~ B(200 ; 0,3)\ndiagramme: oui\napproximation: P');
		expect(law.chart).toBeUndefined();
		expect(law.chartNote).toBe(
			'trop de valeurs à dessiner (63) : seules les probabilités sont données'
		);
	});

	it('en anglais', () => {
		expect(scene('X ~ G(0,2)\ndiagramme: oui\napproximation: N', 'en').chartNote).toBe(
			'values beyond 23 not shown (P(X > 23) ≈ 0.006)'
		);
		expect(scene('X ~ B(200 ; 0,3)\ndiagramme: oui\napproximation: P', 'en').chartNote).toBe(
			'too many values to draw (63): only the probabilities are given'
		);
	});

	it('sans dessin demandé : aucune mention', () => {
		expect(scene('X ~ B(200 ; 0,3)\napproximation: P').chartNote).toBeUndefined();
	});

	it('la fiche PDF écrit la mention, avec ou sans dessin', () => {
		const cut = generateStatChartTypst(block('X ~ G(0,2)\ndiagramme: oui\napproximation: N'));
		expect(cut).toContain('valeurs au-delà de 23 non représentées');
		const none = generateStatChartTypst(
			block('X ~ B(200 ; 0,3)\ndiagramme: oui\napproximation: P')
		);
		expect(none).toContain('trop de valeurs à dessiner (63)');
	});
});
