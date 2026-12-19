/**
 * La somme `S = X + Y` du bloc ```loi (chantier lois-post-bac, PR L1e ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 5 ; plafonds tranchés par David le
 * 2026-12-06 : jusqu'à 1 000 valeurs, tableau jusqu'à 12, bâtons jusqu'à 60).
 *
 * Valeurs de référence : SciPy et fractions exactes de Python (venv du chantier) —
 * deux dés : P(S ⩾ 10) = 1/6 ; B(10 ; 0,3) + B(5 ; 0,5) : P(S = 0) =
 * 282475249/320000000000, P(S ⩽ 4) = 0,298748, P(S ⩽ 7) = 0,862504,
 * P(S ⩽ 8) = 0,947211 ; B(15 ; 0,3) : P(S ⩽ 4) = 0,515491 ;
 * B(500 ; 0,3) + B(499 ; 0,5) : P(S ⩽ 400) = 0,527096 (convolution numpy).
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene, type LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { generateStatChartTypst } from '#lib/ubumark/generators/stat-chart-typst.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { finiteLawSum } from '#lib/statistics/law-sum.ts';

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

const DICE = 'S = X + Y\nX ~ U(1 ; 6)\nY ~ U(1 ; 6)';
const INDICATORS = 'indicateurs: espérance ; variance ; écart type';

describe('deux lois finies : la loi de S par toutes les paires (nominal)', () => {
	it('deux dés : tableau de 2 à 12 en fractions exactes, bâtons, E et V décomposées', () => {
		const law = scene(`${DICE}\n${INDICATORS}\ndiagramme: oui\nprobabilités: P(S ⩾ 10)`);
		expect(law.accessibleTitle).toBe('Loi de S = X + Y (X et Y supposées indépendantes)');
		expect(law.values).toEqual(['2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']);
		expect(law.probabilities.map((cell) => cell.text)).toEqual([
			'1/36',
			'1/18',
			'1/12',
			'1/9',
			'5/36',
			'1/6',
			'5/36',
			'1/9',
			'1/12',
			'1/18',
			'1/36'
		]);
		expect(law.indicators).toEqual([
			'E(S) = E(X) + E(Y) = 7',
			'V(S) = V(X) + V(Y) = 35/6 ≈ 5,83',
			'σ(S) ≈ 2,42',
			'P(S ⩾ 10) = 1/6 ≈ 0,17'
		]);
		expect(law.indicatorValues?.[0]).toEqual({ fraction: '7', float: 7 });
		expect(law.chart?.bars).toHaveLength(11);
		expect(law.tableHidden).toBe(false);
		expect(law.vertical).toBe(false);
	});

	it('une loi donnée par un tableau sur une ligne, valeurs décimales : E et V en décimal', () => {
		const law = scene(
			'S = X + Y\nX = 0 ; 1 : 0,5 ; 0,5\nY = 1 ; 2,5 ; 4 : 0,2 ; 0,5 ; 0,3\nindicateurs: espérance ; variance'
		);
		expect(law.values).toEqual(['1', '2', '2,5', '3,5', '4', '5']);
		expect(law.probabilities.map((cell) => cell.text)).toEqual([
			'1/10',
			'1/10',
			'1/4',
			'1/4',
			'3/20',
			'3/20'
		]);
		expect(law.indicators).toEqual(['E(S) = E(X) + E(Y) = 3,15', 'V(S) = V(X) + V(Y) = 1,3525']);
	});

	it('B(10 ; 0,3) + B(5 ; 0,5) : 16 valeurs, pas de tableau, bâtons, probabilités arrondies', () => {
		const law = scene(
			'S = X + Y\nX ~ B(10 ; 0,3)\nY ~ B(5 ; 0,5)\nindicateurs: espérance\ndiagramme: oui\nprobabilités: P(S ⩽ 4) ; P(S = 0) ; P(S ⩽ ?) = 0,9'
		);
		expect(law.tableHidden).toBe(true);
		expect(law.chart?.bars).toHaveLength(16);
		expect(law.indicators).toEqual([
			'E(S) = E(X) + E(Y) = 5,5',
			'P(S ⩽ 4) ≈ 0,299',
			'P(S = 0) ≈ 0,001',
			'plus petite valeur x telle que P(S ⩽ x) ⩾ 0,9 : x = 8 (P(S ⩽ 7) ≈ 0,863 < 0,9 et P(S ⩽ 8) ≈ 0,947 ⩾ 0,9)'
		]);
		// La valeur sans arrondi reste exacte : 0,7¹⁰ × 0,5⁵
		expect(law.indicatorValues?.[2]).toEqual({
			fraction: '282475249/320000000000',
			float: 282475249 / 320000000000
		});
	});

	it('plus de 60 valeurs : aucun bâton, la mention le dit', () => {
		const law = scene(
			'S = X + Y\nX ~ B(40 ; 0,3)\nY ~ B(30 ; 0,5)\nindicateurs: espérance\ndiagramme: oui'
		);
		expect(law.chart).toBeUndefined();
		expect(law.chartNote).toBe(
			'trop de valeurs à dessiner (71) : seules les probabilités sont données'
		);
	});

	it('1 000 valeurs : calculées sans attendre, probabilité juste', () => {
		const start = performance.now();
		const law = scene(
			'S = X + Y\nX ~ B(500 ; 0,3)\nY ~ B(499 ; 0,5)\nindicateurs: espérance\nprobabilités: P(S ⩽ 400)'
		);
		expect(law.indicators).toEqual(['E(S) = E(X) + E(Y) = 399,5', 'P(S ⩽ 400) ≈ 0,527']);
		expect(law.indicatorValues?.[1]?.float).toBeCloseTo(0.5270961066545811, 12);
		expect(performance.now() - start).toBeLessThan(3000);
	});
});

describe('familles reconnues : S suit une loi nommée', () => {
	it.each([
		[
			'X ~ B(10 ; 0,3)\nY ~ B(5 ; 3/10)',
			'B(15 ; 0,3)',
			['E(S) = E(X) + E(Y) = 4,5', 'V(S) = V(X) + V(Y) = 3,15']
		],
		['X ~ P(2)\nY ~ P(3,5)', 'P(5,5)', ['E(S) = E(X) + E(Y) = 5,5', 'V(S) = V(X) + V(Y) = 5,5']],
		[
			'X ~ N(1 ; 4)\nY ~ N(2 ; 0,25)',
			'N(3 ; 4,25)',
			['E(S) = E(X) + E(Y) = 3', 'V(S) = V(X) + V(Y) = 4,25']
		],
		['X ~ χ²(3)\nY ~ χ²(4)', 'χ²(7)', ['E(S) = E(X) + E(Y) = 7', 'V(S) = V(X) + V(Y) = 14']]
	])('%s → %s', (laws, name, moments) => {
		const law = scene(`S = X + Y\n${laws}\nindicateurs: espérance ; variance`);
		expect(law.accessibleTitle).toBe(`Loi de S = X + Y (X et Y supposées indépendantes) : ${name}`);
		expect(law.indicators).toEqual(moments);
	});

	it('B(15 ; 0,3) reconnue : ses probabilités sont celles de la loi binomiale', () => {
		const law = scene(
			'S = X + Y\nX ~ B(10 ; 0,3)\nY ~ B(5 ; 0,3)\nindicateurs: aucun\nprobabilités: P(S ⩽ 4)'
		);
		expect(law.indicators).toEqual(['P(S ⩽ 4) ≈ 0,515']);
	});

	it('en anglais', () => {
		const law = scene(`S = X + Y\nX ~ P(2)\nY ~ P(3)\nindicateurs: espérance`, 'en');
		expect(law.accessibleTitle).toBe(
			'Distribution of S = X + Y (X and Y assumed independent): Pois(5)'
		);
	});
});

describe('refus (limite et erreur)', () => {
	it('S = X + X', () => {
		expect(refusal('S = X + X\nX ~ U(1 ; 6)')).toBe(
			'Ligne 1 : X + X = 2X, ce n’est pas la somme de deux tirages : définis une deuxième variable Y de même loi'
		);
	});

	it('somme qu’on ne sait pas calculer : E(S) et V(S) quand même', () => {
		expect(refusal('S = X + Y\nX ~ G(0,2)\nY ~ B(10 ; 0,3)')).toBe(
			'Ligne 1 : Je ne sais pas encore donner la loi de cette somme ; E(S) = E(X) + E(Y) = 8 et V(S) = V(X) + V(Y) = 22,1'
		);
		expect(refusal('S = X + Y\nX ~ U([0 ; 1])\nY ~ E(2)')).toBe(
			'Ligne 1 : Je ne sais pas encore donner la loi de cette somme ; E(S) = E(X) + E(Y) = 1 et V(S) = V(X) + V(Y) = 1/3'
		);
		expect(refusal('S = X + Y\nX ~ T(1)\nY ~ T(2)')).toBe(
			'Ligne 1 : Je ne sais pas encore donner la loi de cette somme ; E(S) n’existe pas et V(S) n’existe pas'
		);
	});

	it('plus de 1 000 valeurs', () => {
		expect(refusal('S = X + Y\nX ~ B(600 ; 0,3)\nY ~ B(500 ; 0,5)')).toBe(
			'Ligne 1 : la loi de S aurait 1101 valeurs : au plus 1000'
		);
	});

	it('loi de Y absente, loi de X illisible', () => {
		expect(refusal('S = X + Y\nX ~ U(1 ; 6)')).toBe(
			'Ligne 1 : S = X + Y : écrire la loi de Y sur une des deux lignes suivantes, par exemple Y ~ B(10 ; 0,3) ou Y = 1 ; 2 : 0,5 ; 0,5'
		);
		expect(refusal('S = X + Y\nX ~ B(10 ; 2)\nY ~ U(1 ; 6)')).toMatch(/^Ligne 2 : X : /);
	});

	it('X − Y, 2X + 1 : hors lot 1', () => {
		expect(refusal('S = X - Y\nX ~ U(1 ; 6)\nY ~ U(1 ; 6)')).toBe(
			'Ligne 1 : S = X − Y : seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y'
		);
		expect(refusal('S = 2X + 1\nX ~ U(1 ; 6)')).toMatch(/^Ligne 1 : S = 2X \+ 1 : seule la somme/);
	});

	it('une loi en plus de celle de S', () => {
		expect(refusal(`${DICE}\nZ ~ U(1 ; 6)`)).toBe('Ligne 1 : une seule loi par bloc : celle de S');
	});
});

describe('PDF', () => {
	it('deux dés : le tableau et les bâtons ; 16 valeurs : les bâtons seuls', () => {
		const dice = generateStatChartTypst(block(`${DICE}\n${INDICATORS}\ndiagramme: oui`), {});
		expect(dice).toContain('Loi de S = X + Y (X et Y supposées indépendantes)');
		expect(dice).toContain('1/36');
		const wide = generateStatChartTypst(
			block('S = X + Y\nX ~ B(10 ; 0,3)\nY ~ B(5 ; 0,5)\nindicateurs: espérance\ndiagramme: oui'),
			{}
		);
		expect(wide).toContain('E(S) = E(X) + E(Y) = 5,5');
		expect(wide).not.toContain('1/36');
	});
});

describe('statistics/law-sum', () => {
	const law = (values: number[], probabilities: string[]) => ({
		values: values.map((v) => new Fraction(BigInt(v))),
		probabilities: probabilities.map((p) => Fraction.parse(p)!)
	});

	it('les valeurs de probabilité nulle disparaissent', () => {
		const outcome = finiteLawSum(law([0, 1], ['1', '0']), law([0, 1], ['1/2', '1/2']), 1000);
		expect(outcome.ok && outcome.law.values.map(String)).toEqual(['0', '1']);
	});

	it('trop de valeurs : le nombre, rien de calculé', () => {
		const wide = law(
			Array.from({ length: 10 }, (_, i) => i * 10),
			Array.from({ length: 10 }, () => '1/10')
		);
		expect(finiteLawSum(wide, law([0, 1, 2], ['1/3', '1/3', '1/3']), 20)).toEqual({
			ok: false,
			count: 30
		});
	});
});
