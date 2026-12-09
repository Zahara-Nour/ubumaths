/**
 * Les quantiles du bloc ```loi (chantier lois-post-bac, PR L1c ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 2 et § 6e) : `P(X ⩽ ?) = 0,95`,
 * `P(X > ?) = 0,05`, `P(? ⩽ X ⩽ ?) = 0,95`, toutes lois ; l'aire et la
 * flèche ; `intervalle:` et `seuil:` de B(n ; p) au-delà de n = 1 000.
 *
 * Valeurs de référence : SciPy (venv du chantier, journal), recoupées par la
 * règle écrite — z₀,₉₇₅ = 1,959964, t₀,₉₇₅(10) = 2,228139, χ²₀,₀₅(4) = 9,487729,
 * χ²(4) : 0,484419 et 11,143287 à 2,5 % ; B(2000 ; 0,3) : q₀,₉₅ = 634
 * (P(X ⩽ 633) = 0,94839, P(X ⩽ 634) = 0,95330), I = [560 ; 640], P = 0,951905 ;
 * B(10⁶ ; 0,5) : plus grand k tel que P(X ⩽ k) ⩽ 0,01 = 498 836.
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

/** Les lignes de réponse seules (sans E, V, σ) */
function answers(source: string, locale: 'fr' | 'en' = 'fr'): string[] {
	return scene(`${source}\nindicateurs: aucun`, locale).indicators;
}

describe('lois à densité', () => {
	it('N(0 ; 1) : un côté, deux « ? », au millième comme les tables', () => {
		expect(
			answers('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩽ ?) = 0,95 ; P(Y > ?) = 0,05 ; P(? ⩽ Y ⩽ ?) = 0,95')
		).toEqual([
			'P(Y ⩽ a) = 0,95 pour a ≈ 1,645',
			'P(Y > a) = 0,05 pour a ≈ 1,645',
			'P(a ⩽ Y ⩽ b) = 0,95 pour a ≈ −1,960 et b ≈ 1,960',
			'autant de probabilité de chaque côté : P(Y < a) = P(Y > b) = 0,025'
		]);
	});

	it('valeur sans arrondi, ligne pour ligne', () => {
		// Les lois qui rendent leurs valeurs (Student, khi-deux, Poisson…) les rendent aussi pour un quantile
		const law = scene('T ~ T(10)\nindicateurs: aucun\nprobabilités: P(T ⩽ ?) = 0,975');
		expect(law.indicatorValues?.[0]?.float).toBeCloseTo(2.228138851986274, 10);
	});

	it('limite : P(Y ⩽ ?) = 0,5 donne μ, écrit exact', () => {
		expect(answers('Y ~ N(100 ; 225)\nprobabilités: P(Y ⩽ ?) = 0,5')).toEqual([
			'P(Y ⩽ a) = 0,5 pour a = 100'
		]);
		expect(answers('Y ~ N(100 ; 225)\nprobabilités: P(Y ⩽ ?) = 0,9')).toEqual([
			// 100 + 15 × 1,281552
			'P(Y ⩽ a) = 0,9 pour a ≈ 119,223'
		]);
	});

	it('< et ⩾ comme ⩽ et > ; deux « ? » écrits avec <', () => {
		expect(
			answers('Y ~ N(0 ; 1)\nprobabilités: P(Y < ?) = 0,95 ; P(Y ⩾ ?) = 0,05 ; P(? < Y < ?) = 0,9')
		).toEqual([
			'P(Y < a) = 0,95 pour a ≈ 1,645',
			'P(Y ⩾ a) = 0,05 pour a ≈ 1,645',
			'P(a < Y < b) = 0,9 pour a ≈ −1,645 et b ≈ 1,645',
			'autant de probabilité de chaque côté : P(Y < a) = P(Y > b) = 0,05'
		]);
	});

	it('Student et khi-deux : l’intervalle du khi-deux n’est pas centré', () => {
		expect(answers('T ~ T(10)\nprobabilités: P(? ⩽ T ⩽ ?) = 0,95 ; P(T ⩽ ?) = 0,5')).toEqual([
			'P(a ⩽ T ⩽ b) = 0,95 pour a ≈ −2,228 et b ≈ 2,228',
			'autant de probabilité de chaque côté : P(T < a) = P(T > b) = 0,025',
			'P(T ⩽ a) = 0,5 pour a = 0'
		]);
		expect(answers('K ~ χ²(4)\nprobabilités: P(K > ?) = 0,05 ; P(? ⩽ K ⩽ ?) = 0,95')).toEqual([
			'P(K > a) = 0,05 pour a ≈ 9,488',
			'P(a ⩽ K ⩽ b) = 0,95 pour a ≈ 0,484 et b ≈ 11,143',
			'autant de probabilité de chaque côté : P(K < a) = P(K > b) = 0,025'
		]);
	});

	it('exponentielle : la valeur exacte, ln(1/q) quand 1/q est entier', () => {
		expect(
			answers('T ~ E(0,5)\nprobabilités: P(T ⩽ ?) = 0,5 ; P(T ⩽ ?) = 0,95 ; P(T > ?) = 0,3')
		).toEqual([
			'P(T ⩽ a) = 0,5 pour a = ln(2)/0,5 ≈ 1,386',
			'P(T ⩽ a) = 0,95 pour a = ln(20)/0,5 ≈ 5,991',
			'P(T > a) = 0,3 pour a = −ln(0,3)/0,5 ≈ 2,408'
		]);
		expect(answers('T ~ E(1)\nprobabilités: P(T > ?) = 0,1')).toEqual([
			'P(T > a) = 0,1 pour a = ln(10) ≈ 2,303'
		]);
	});

	it('uniforme : exacte, en décimal ou en fraction', () => {
		expect(
			answers(
				'U ~ U([0 ; 10])\nprobabilités: P(U ⩽ ?) = 0,25 ; P(U > ?) = 1/3 ; P(? ⩽ U ⩽ ?) = 0,9'
			)
		).toEqual([
			'P(U ⩽ a) = 0,25 pour a = 2,5',
			'P(U > a) = 1/3 pour a = 20/3 ≈ 6,667',
			'P(a ⩽ U ⩽ b) = 0,9 pour a = 0,5 et b = 9,5',
			'autant de probabilité de chaque côté : P(U < a) = P(U > b) = 0,05'
		]);
	});

	it('arrondi: change les décimales ; « 95 % » comme 0,95', () => {
		expect(answers('Y ~ N(0 ; 1)\narrondi: 5\nprobabilités: P(Y ⩽ ?) = 95 %')).toEqual([
			'P(Y ⩽ a) = 95 % pour a ≈ 1,64485'
		]);
	});

	it('en anglais', () => {
		expect(answers('Y ~ N(0 ; 1)\nprobabilités: P(? ⩽ Y ⩽ ?) = 0.95', 'en')).toEqual([
			'P(a ⩽ Y ⩽ b) = 0.95 for a ≈ −1.960 and b ≈ 1.960',
			'the same probability on each side: P(Y < a) = P(Y > b) = 0.025'
		]);
	});
});

describe('lois discrètes : le plus petit k, et les deux probabilités qui le justifient', () => {
	it('P(4) : l’exemple de la phase 0', () => {
		expect(answers('X ~ P(4)\nprobabilités: P(X ⩽ ?) = 0,95 ; P(X > ?) = 0,05')).toEqual([
			'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95)',
			'plus petit k tel que P(X > k) ⩽ 0,05 : k = 8 (P(X > 7) ≈ 0,051 > 0,05 et P(X > 8) ≈ 0,021 ⩽ 0,05)'
		]);
	});

	it('B(n ; p) exacte : « = » quand une valeur tombe pile', () => {
		expect(
			answers(
				'X ~ B(10 ; 0,5)\nprobabilités: P(X ⩽ ?) = 0,5 ; P(X ⩽ ?) = 0,623046875 ; P(X ⩾ ?) = 0,05 ; P(X < ?) = 0,95'
			)
		).toEqual([
			'plus petit k tel que P(X ⩽ k) ⩾ 0,5 : k = 5 (P(X ⩽ 4) ≈ 0,377 < 0,5 et P(X ⩽ 5) ≈ 0,623 ⩾ 0,5)',
			'P(X ⩽ k) = 0,623046875 pour k = 5',
			'plus petit k tel que P(X ⩾ k) ⩽ 0,05 : k = 9 (P(X ⩾ 8) ≈ 0,055 > 0,05 et P(X ⩾ 9) ≈ 0,011 ⩽ 0,05)',
			'plus petit k tel que P(X < k) ⩾ 0,95 : k = 9 (P(X < 8) ≈ 0,945 < 0,95 et P(X < 9) ≈ 0,989 ⩾ 0,95)'
		]);
	});

	it('k au début du support : une seule probabilité', () => {
		expect(answers('X ~ B(10 ; 0,1)\nprobabilités: P(X ⩽ ?) = 0,3')).toEqual([
			'plus petit k tel que P(X ⩽ k) ⩾ 0,3 : k = 0 (P(X ⩽ 0) ≈ 0,349 ⩾ 0,3)'
		]);
	});

	it('assez de décimales pour ne pas écrire p : « 0,9496 < 0,95 », jamais « 0,950 < 0,95 »', () => {
		// P(X ⩽ 4) = 0,9496715625 pour B(5 ; 0,55) (au millième : 0,950)
		const [line] = answers('X ~ B(5 ; 0,55)\nprobabilités: P(X ⩽ ?) = 0,95');
		expect(line).toBe(
			'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 5 (P(X ⩽ 4) ≈ 0,9497 < 0,95 et P(X ⩽ 5) = 1 ⩾ 0,95)'
		);
	});

	it('deux « ? » : la règle de intervalle:, mêmes a et b', () => {
		const law = scene(
			'X ~ B(100 ; 0,5)\nindicateurs: aucun\nintervalle: 0,95\nprobabilités: P(? ⩽ X ⩽ ?) = 0,95'
		);
		expect(law.indicators).toEqual([
			'I = [40 ; 60] : P(X ∈ I) ≈ 0,965 ⩾ 0,95',
			'a et b choisis pour que P(X < a) ⩽ 0,025 et P(X > b) ⩽ 0,025',
			'P(a ⩽ X ⩽ b) ≈ 0,965 ⩾ 0,95 pour a = 40 et b = 60',
			'a et b choisis pour que P(X < a) ⩽ 0,025 et P(X > b) ⩽ 0,025'
		]);
	});

	it('G(p) : à partir de 1 ; « = » pile pour G(0,5)', () => {
		expect(answers('X ~ G(0,2)\nprobabilités: P(X ⩽ ?) = 0,9')).toEqual([
			'plus petit k tel que P(X ⩽ k) ⩾ 0,9 : k = 11 (P(X ⩽ 10) ≈ 0,893 < 0,9 et P(X ⩽ 11) ≈ 0,914 ⩾ 0,9)'
		]);
		expect(answers('X ~ G(0,5)\nprobabilités: P(X ⩽ ?) = 0,5')).toEqual([
			'P(X ⩽ k) = 0,5 pour k = 1'
		]);
	});

	it('G(p) loin : k au-delà de 1 000, en flottants', () => {
		// ln(0,05)/ln(0,999) = 2 994,2 → k = 2 995
		expect(answers('X ~ G(0,001)\nprobabilités: P(X ⩽ ?) = 0,95')[0]).toMatch(
			/^plus petit k tel que P\(X ⩽ k\) ⩾ 0,95 : k = 2995 \(/
		);
	});

	it('U(a ; b) discrète', () => {
		expect(answers('X ~ U(1 ; 6)\nprobabilités: P(X ⩽ ?) = 0,5 ; P(X > ?) = 0,1')).toEqual([
			'P(X ⩽ k) = 0,5 pour k = 3',
			'plus petit k tel que P(X > k) ⩽ 0,1 : k = 6 (P(X > 5) ≈ 0,167 > 0,1 et P(X > 6) = 0 ⩽ 0,1)'
		]);
	});

	it('loi donnée par un tableau : valeurs rangées, « x » au lieu de « k »', () => {
		expect(
			answers(
				'Z = 4 ; 1 ; 2,5\nP = 0,3 ; 0,2 ; 0,5\nprobabilités: P(Z ⩽ ?) = 0,7 ; P(Z ⩽ ?) = 0,6 ; P(Z ⩾ ?) = 0,2'
			)
		).toEqual([
			'P(Z ⩽ x) = 0,7 pour x = 2,5',
			'plus petite valeur x telle que P(Z ⩽ x) ⩾ 0,6 : x = 2,5 (P(Z ⩽ 1) = 0,2 < 0,6 et P(Z ⩽ 2,5) = 0,7 ⩾ 0,6)',
			'aucune valeur de Z ne vérifie P(Z ⩾ x) ⩽ 0,2'
		]);
	});

	it('B(n ; p) au-delà de n = 1 000, P(λ) grand : en flottants', () => {
		expect(
			answers('X ~ B(2000 ; 0,3)\nprobabilités: P(X ⩽ ?) = 0,95 ; P(? ⩽ X ⩽ ?) = 0,95')
		).toEqual([
			'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 634 (P(X ⩽ 633) ≈ 0,948 < 0,95 et P(X ⩽ 634) ≈ 0,953 ⩾ 0,95)',
			'P(a ⩽ X ⩽ b) ≈ 0,952 ⩾ 0,95 pour a = 560 et b = 640',
			'a et b choisis pour que P(X < a) ⩽ 0,025 et P(X > b) ⩽ 0,025'
		]);
		expect(answers('X ~ P(100000)\nprobabilités: P(X ⩽ ?) = 0,99')[0]).toMatch(/: k = 100736 \(/);
	});
});

describe('ordre écrit et refus', () => {
	it('les quantiles répondent à leur place parmi les probabilités', () => {
		expect(answers('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩽ 1) ; P(Y ⩽ ?) = 0,95 ; P(Y > 2)')).toEqual([
			'P(Y ⩽ 1) ≈ 0,841',
			'P(Y ⩽ a) = 0,95 pour a ≈ 1,645',
			'P(Y > 2) ≈ 0,023'
		]);
	});

	it('refus en français', () => {
		const law = 'Y ~ N(0 ; 1)\nprobabilités: ';
		expect(refusal(`${law}P(Y = ?) = 0,2`)).toBe(
			'Ligne 2 : probabilités : « P(Y = ?) = 0,2 » : un quantile se cherche avec ⩽, <, ⩾ ou >'
		);
		expect(refusal(`${law}P(? ⩽ Y ⩽ 3) = 0,4`)).toMatch(/un seul « \? » dans un encadrement/);
		expect(refusal(`${law}P(Y ⩽ ?) = 1`)).toMatch(/la probabilité est strictement entre 0 et 1$/);
		expect(refusal(`${law}P(Y ⩽ ?) = 0`)).toMatch(/strictement entre 0 et 1$/);
		expect(refusal(`${law}P(Y ⩽ ?) = 1,2`)).toMatch(/strictement entre 0 et 1$/);
		expect(refusal(`${law}P(X ⩽ ?) = 0,9`)).toMatch(/parle de X, la variable est Y$/);
		expect(refusal(`${law}P(Y ⩽ ?)`)).toMatch(/écrire P\(Y ⩽ \?\) = 0,95/);
		expect(refusal(`${law}P(? ⩽ Y < ?) = 0,9`)).toMatch(/écrire P\(\? ⩽ Y ⩽ \?\) = 0,95/);
		// Une loi donnée par un tableau avec une probabilité inconnue
		expect(
			refusal('X = 1 ; 2\nP = ? ; 0,5\nindicateurs: aucun\nprobabilités: P(X ⩽ ?) = 0,5')
		).toMatch(/probabilité « \? »/);
	});
});

describe('le dessin : l’aire du quantile et la flèche (phase 0 § 6e)', () => {
	it('loi à densité : l’aire jusqu’à a, la probabilité dedans, la flèche vers a', () => {
		const law = scene('Y ~ N(0 ; 1)\ndiagramme: oui\nprobabilités: P(Y ⩽ ?) = 0,95 ; P(Y ⩽ 1)');
		const chart = law.densityChart!;
		expect(chart.area?.[0]).toEqual({ x: -4, y: 0 });
		expect(chart.area?.at(-1)?.x).toBeCloseTo(1.6448536, 6);
		expect(chart.quantile?.probability.text).toBe('0,95');
		expect(chart.quantile?.marks).toEqual([
			{ x: expect.closeTo(1.6448536, 6), text: 'a ≈ 1,645', side: 'right' }
		]);
		expect(chart.description).toContain('0,95 (a ≈ 1,645)');
	});

	it('deux « ? » : l’aire entre a et b, deux flèches', () => {
		const chart = scene(
			'T ~ T(10)\ndiagramme: oui\nprobabilités: P(? ⩽ T ⩽ ?) = 0,95'
		).densityChart!;
		expect(chart.quantile?.marks.map((mark) => [mark.text, mark.side])).toEqual([
			['a ≈ −2,228', 'left'],
			['b ≈ 2,228', 'right']
		]);
	});

	it('une probabilité d’abord : son aire, pas de flèche ; aire: l’emporte', () => {
		const first = scene('Y ~ N(0 ; 1)\ndiagramme: oui\nprobabilités: P(Y ⩽ 1) ; P(Y ⩽ ?) = 0,95');
		expect(first.densityChart?.quantile).toBeUndefined();
		expect(first.densityChart?.area?.at(-1)?.x).toBe(1);
		const chosen = scene(
			'Y ~ N(0 ; 1)\ndiagramme: oui\naire: P(Y ⩽ 2)\nprobabilités: P(Y ⩽ ?) = 0,95'
		);
		expect(chosen.densityChart?.quantile).toBeUndefined();
		expect(chosen.densityChart?.area?.at(-1)?.x).toBe(2);
	});

	it('loi discrète : les bâtons de l’événement en couleur, la flèche sur k', () => {
		const law = scene('X ~ P(4)\ndiagramme: oui\nprobabilités: P(X ⩽ ?) = 0,95');
		const bars = law.chart!.bars;
		expect(bars.filter((bar) => bar.highlighted).map((bar) => bar.label)).toEqual([
			'0',
			'1',
			'2',
			'3',
			'4',
			'5',
			'6',
			'7',
			'8'
		]);
		expect(bars.find((bar) => bar.mark !== undefined)).toMatchObject({ label: '8', mark: 'k = 8' });
	});

	it('loi discrète, P(X > ?) : les bâtons au-delà de k', () => {
		const bars = scene('X ~ B(10 ; 0,5)\ndiagramme: oui\nprobabilités: P(X > ?) = 0,05').chart!
			.bars;
		expect(bars.filter((bar) => bar.highlighted).map((bar) => bar.label)).toEqual(['9', '10']);
		expect(bars.find((bar) => bar.mark)?.label).toBe('8');
	});

	it('le PDF dessine la flèche et écrit la valeur', () => {
		const typst = generateStatChartTypst(
			block('Y ~ N(0 ; 1)\ndiagramme: oui\nprobabilités: P(Y > ?) = 0,05'),
			{ language: 'fr' }
		);
		expect(typst).toContain('// quantile');
		expect(typst).toContain('a ≈ 1,645');
		expect(typst).toMatch(/mark: \(end: ">", fill: black\)\)\n {2}content\(\(/);
		const bars = generateStatChartTypst(
			block('X ~ P(4)\ndiagramme: oui\nprobabilités: P(X ⩽ ?) = 0,95'),
			{ language: 'fr' }
		);
		expect(bars).toContain('k = 8');
	});
});

describe('B(n ; p) au-delà de n = 1 000 : intervalle: et seuil: approchés', () => {
	it('mêmes lignes que jusqu’à 1 000, valeurs approchées', () => {
		expect(
			scene('X ~ B(2000 ; 0,3)\nindicateurs: aucun\nintervalle: 0,95\nseuil: P(X > k) ⩽ 0,05')
				.indicators
		).toEqual([
			'I = [560 ; 640] : P(X ∈ I) ≈ 0,952 ⩾ 0,95',
			'a et b choisis pour que P(X < a) ⩽ 0,025 et P(X > b) ⩽ 0,025',
			'plus petit k tel que P(X > k) ⩽ 0,05 : k = 634 (P(X > 634) ≈ 0,047)'
		]);
	});

	it('jusqu’à 10⁶ : le plus grand k quand la probabilité croît', () => {
		const law = scene(
			'X ~ B(1000000 ; 0,5)\nindicateurs: aucun\nintervalle: 0,99\nseuil: P(X ⩽ k) ⩽ 0,01'
		);
		expect(law.indicators[0]).toBe('I = [498712 ; 501288] : P(X ∈ I) ≈ 0,990 ⩾ 0,99');
		expect(law.indicators[2]).toBe(
			'plus grand k tel que P(X ⩽ k) ⩽ 0,01 : k = 498836 (P(X ⩽ 498836) ≈ 0,010)'
		);
	});
});

describe('revue de L1c : encadrement strict, extrêmes, hors du support', () => {
	it('P(? < X < ?) discrète : a et b décalés d’un cran, l’événement strict est vrai', () => {
		// P(39 < X < 61) = P(40 ⩽ X ⩽ 60) ≈ 0,965 ; P(X ⩽ 39) = P(X ⩾ 61) ≈ 0,0176 ⩽ 0,025
		expect(answers('X ~ B(100 ; 0,5)\nprobabilités: P(? < X < ?) = 0,95')).toEqual([
			'P(a < X < b) ≈ 0,965 ⩾ 0,95 pour a = 39 et b = 61',
			'a et b choisis pour que P(X ⩽ a) ⩽ 0,025 et P(X ⩾ b) ⩽ 0,025'
		]);
		// B(20 ; 0,5) : P(X ⩽ 5) ≈ 0,021, P(X ⩽ 6) ≈ 0,058 → bâtons 6 à 14 coloriés, flèches sur 5 et 15
		const bars = scene('X ~ B(20 ; 0,5)\ndiagramme: oui\nprobabilités: P(? < X < ?) = 0,95').chart!
			.bars;
		const highlighted = bars.filter((bar) => bar.highlighted).map((bar) => bar.label);
		expect([highlighted[0], highlighted[highlighted.length - 1]]).toEqual(['6', '14']);
		expect(bars.filter((bar) => bar.mark).map((bar) => bar.mark)).toEqual(['a = 5', 'b = 15']);
	});

	it('P(? < X < ?) d’un tableau : point d’avant, point d’après, une valeur de plus hors du tableau', () => {
		expect(answers('Z = 1 ; 2 ; 3\nP = 0,1 ; 0,8 ; 0,1\nprobabilités: P(? < Z < ?) = 0,8')).toEqual(
			[
				'P(a < Z < b) = 0,8 ⩾ 0,8 pour a = 1 et b = 3',
				'a et b choisis pour que P(Z ⩽ a) ⩽ 0,1 et P(Z ⩾ b) ⩽ 0,1'
			]
		);
		expect(answers('Z = 1 ; 2,5\nP = 0,5 ; 0,5\nprobabilités: P(? < Z < ?) = 0,9')[0]).toBe(
			'P(a < Z < b) = 1 ⩾ 0,9 pour a = 0 et b = 3,5'
		);
	});

	it('quantile ⩽ près de 1 en flottants : le bon k, des probabilités qui ne s’écrivent pas comme p', () => {
		// mpmath : 1 − q^k avec q = 1 − 10⁻⁵ ; q^3223603 ≈ 1,0000001 × 10⁻¹⁴, q^3223604 ≈ 9,9999012 × 10⁻¹⁵
		const contrary = (text: string) => `≈ 1 (l’événement contraire a une probabilité ≈ ${text})`;
		expect(answers('X ~ G(0,00001)\nprobabilités: P(X ⩽ ?) = 0,99999999999999')).toEqual([
			`plus petit k tel que P(X ⩽ k) ⩾ 0,99999999999999 : k = 3223604 (P(X ⩽ 3223603) ${contrary('1,0000001 × 10⁻¹⁴')} < 0,99999999999999 et P(X ⩽ 3223604) ${contrary('9,9999012 × 10⁻¹⁵')} ⩾ 0,99999999999999)`
		]);
	});

	it('P(X > ?) tout petit : écriture scientifique assez précise', () => {
		expect(answers('X ~ G(0,00001)\nprobabilités: P(X > ?) = 0,00000000000001')).toEqual([
			'plus petit k tel que P(X > k) ⩽ 0,00000000000001 : k = 3223604 (P(X > 3223603) ≈ 1,0000001 × 10⁻¹⁴ > 0,00000000000001 et P(X > 3223604) ≈ 9,9999012 × 10⁻¹⁵ ⩽ 0,00000000000001)'
		]);
	});

	it('p à plus de 15 chiffres : le refus dit pourquoi', () => {
		expect(refusal('Y ~ N(0 ; 1)\nprobabilités: P(Y ⩽ ?) = 0,9500000000000001')).toMatch(
			/la probabilité a au plus 15 chiffres$/
		);
	});

	it('hors du support : aucune valeur, comme pour un tableau', () => {
		// P(X ⩾ 2) = 0,25 > 0,2 ; P(X < 2) = 0,75 < 0,9
		expect(
			answers('X ~ B(2 ; 0,5)\ndiagramme: oui\nprobabilités: P(X ⩾ ?) = 0,2 ; P(X < ?) = 0,9')
		).toEqual([
			'aucune valeur de X ne vérifie P(X ⩾ k) ⩽ 0,2',
			'aucune valeur de X ne vérifie P(X < k) ⩾ 0,9'
		]);
	});
});
