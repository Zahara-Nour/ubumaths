/**
 * `.poisson`, `.student`, `.khideux` dans l'Atelier et dans `pnpm math`
 * (chantier lois-post-bac, PR L1b ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md`
 * § 1, Q-L1-1) : la commande écrit le bloc ```loi, la loi est retenue, `P(X ⩽ 4)`
 * et `E(X)` tapés seuls la relisent ; les refus du bloc, sans « Ligne N : ».
 * Les quantiles tapés seuls (`P(X ⩽ ?) = 0,95`, PR L1c), en fin de fichier.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { lawQuantities } from '#lib/mathAST/cli/core/law-commands.ts';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** La dernière réponse : le texte, ou « REFUS: … », et le dessin */
function atelier(...lines: string[]) {
	const made = session();
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind === 'refus') return { text: `REFUS: ${result.message}`, chart: undefined };
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return {
		text: result.output,
		chart: 'chart' in result ? (result.chart as LawScene | undefined) : undefined
	};
}

function terminal(...lines: string[]): string {
	const made = createSession();
	let text = '';
	for (const line of lines) text = runLine(made, line).text;
	return text;
}

describe('les trois commandes dans l’Atelier', () => {
	it('.poisson X 3 : la phrase, les bâtons, E, V, σ', () => {
		const { text, chart } = atelier('.poisson X 3');
		expect(text).toBe('X suit P(3)');
		expect(chart?.indicators).toEqual(['E(X) = 3', 'V(X) = 3', 'σ(X) ≈ 1,73']);
		expect(chart?.chart?.bars).toHaveLength(11);
	});

	it('.poisson avec ses probabilités et jusqu’à', () => {
		const { chart } = atelier('.poisson X 3 P(X = 2) ; jusqu’à 15');
		expect(chart?.indicators.at(-1)).toBe('P(X = 2) ≈ 0,224');
		expect(chart?.values).toHaveLength(17);
	});

	it('.student T 10 : la courbe, V = 5/4', () => {
		const { text, chart } = atelier('.student T 10 P(T ⩽ 2,228)');
		expect(text).toBe('T suit T(10)');
		expect(chart?.indicators).toEqual([
			'E(T) = 0',
			'V(T) = 5/4 = 1,25',
			'σ(T) ≈ 1,12',
			'P(T ⩽ 2,228) ≈ 0,975'
		]);
		expect(chart?.densityChart).toBeDefined();
	});

	it('.khideux K 4 : la courbe, E = 4, V = 8', () => {
		const { text, chart } = atelier('.khideux K 4');
		expect(text).toBe('K suit χ²(4)');
		expect(chart?.indicators).toEqual(['E(K) = 4', 'V(K) = 8', 'σ(K) ≈ 2,83']);
	});

	it('la loi retenue : P(…) et E(…) tapés seuls la relisent', () => {
		expect(atelier('.poisson X 3', 'P(X ⩽ 4)').text).toBe('P(X ⩽ 4) ≈ 0,815');
		expect(atelier('.student T 1', 'E(T)').text).toBe('E(T) n’existe pas pour ν ⩽ 1');
		expect(atelier('.khideux K 4', 'P(K > 100)').text).toBe('P(K > 100) ≈ 9,8 × 10⁻²¹');
		expect(atelier('.normale Y 0 1', 'P(Y ⩽ 8)').text).toBe(
			'P(Y ⩽ 8) ≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)'
		);
	});

	it('ν non entier accepté ; un paramètre valué compte', () => {
		expect(atelier('.student T 12,4 P(T > 2)').chart?.indicators.at(-1)).toBe('P(T > 2) ≈ 0,034');
		expect(atelier('m = 10', '.student T m').text).toBe('T suit T(10)');
	});

	it('la binomiale jusqu’à n = 1 000 000', () => {
		const { text, chart } = atelier('.binomiale X 2000 0,5 P(X ⩽ 1000)');
		expect(text).toBe('X suit B(2000 ; 0,5)');
		expect(chart?.indicators.at(-1)).toBe('P(X ⩽ 1000) ≈ 0,509');
		expect(atelier('.binomiale X 1000001 0,5').text).toBe('REFUS: B(n ; p) : n au plus 1 000 000');
	});

	it('refus : paramètre, option inconnue, lettre prise', () => {
		expect(atelier('.poisson X -2').text).toBe('REFUS: P(λ) : λ est un nombre strictement positif');
		expect(atelier('.student T 0').text).toBe('REFUS: T(ν) : ν est un nombre strictement positif');
		expect(atelier('.khideux K 2000000').text).toBe('REFUS: χ²(ν) : ν au plus 1 000 000');
		expect(atelier('.student T 10 jusqu’à 5').text).toMatch(/^REFUS: « jusqu’à 5 » : écrire/);
		expect(atelier('.poisson x 3').text).toBe(
			'REFUS: La variable s’écrit en majuscule : .poisson X 3'
		);
		expect(atelier('L = 1 ; 2', '.poisson L 3').text).toMatch(/^REFUS: L est déjà/);
	});

	it('`X suit P(3)`, `X ~ P(3)` : la loi posée, comme .poisson X 3 (outil 117)', () => {
		expect(atelier('X suit P(3)').text).toBe('X suit P(3)');
		expect(atelier('X ~ P(3)').chart?.indicators).toEqual(['E(X) = 3', 'V(X) = 3', 'σ(X) ≈ 1,73']);
	});

	it('le catalogue : rubrique probabilités, noms français', () => {
		const names = commandCatalog(new WebReplEngine())
			.filter((command) => command.section === 'probabilites')
			.map((command) => command.french);
		expect(names).toEqual(expect.arrayContaining(['poisson', 'student', 'khideux']));
	});
});

describe('dans pnpm math', () => {
	it('la phrase et les lignes du dessin', () => {
		expect(terminal('.khideux K 4 P(K ⩽ 9,488)')).toBe(
			'K suit χ²(4)\nE(K) = 4\nV(K) = 8\nσ(K) ≈ 2,83\nP(K ⩽ 9,488) ≈ 0,950'
		);
		expect(terminal('.poisson X 3', 'P(X > 30)')).toBe('P(X > 30) ≈ 4,1 × 10⁻²¹');
	});
});

describe('quantiles tapés seuls (L1c)', () => {
	it('dans l’Atelier : P(Y ⩽ ?) = 0,95 relit la loi retenue', () => {
		expect(atelier('.normale Y 0 1', 'P(Y ⩽ ?) = 0,95').text).toBe(
			'P(Y ⩽ a) = 0,95 pour a ≈ 1,645'
		);
		expect(atelier('.poisson X 4', 'P(X ⩽ ?) = 0,95').text).toBe(
			'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95)'
		);
	});

	it('écrit en LaTeX, comme le rend le clavier mathématique', () => {
		expect(atelier('.normale Y 0 1', 'P\\left(Y\\le?\\right)=0{,}975').text).toBe(
			'P(Y ⩽ a) = 0,975 pour a ≈ 1,960'
		);
	});

	it('deux « ? » : deux lignes', () => {
		expect(atelier('.student T 10', 'P(? ⩽ T ⩽ ?) = 0,95').text).toBe(
			'P(a ⩽ T ⩽ b) = 0,95 pour a ≈ −2,228 et b ≈ 2,228\nautant de probabilité de chaque côté : P(T < a) = P(T > b) = 0,025'
		);
	});

	it('mêlés à d’autres questions, dans l’ordre', () => {
		expect(atelier('.khideux K 4', 'P(K > ?) = 0,05 ; E(K)').text).toBe(
			'P(K > a) = 0,05 pour a ≈ 9,488\nE(K) = 4'
		);
	});

	it('refus en français, sans « Ligne N : »', () => {
		expect(atelier('.normale Y 0 1', 'P(Y = ?) = 0,2').text).toBe(
			'REFUS: « P(Y = ?) = 0,2 » : un quantile se cherche avec ⩽, <, ⩾ ou >'
		);
		expect(atelier('P(Z ⩽ ?) = 0,95').text).toMatch(/^REFUS: Z n’a pas de loi/);
	});

	it('dans pnpm math', () => {
		expect(terminal('.binomiale X 10 0,5', 'P(X ⩽ ?) = 0,623046875')).toBe(
			'P(X ⩽ k) = 0,623\u202f046\u202f875 pour k = 5'
		);
		expect(terminal('.exponentielle T 0,5', 'P(T ⩽ ?) = 0,5')).toBe(
			'P(T ⩽ a) = 0,5 pour a = ln(2)/0,5 ≈ 1,386'
		);
	});

	it('B(n ; p) au-delà de 1 000 : intervalle et seuil dans la commande', () => {
		expect(terminal('.binomiale X 2000 0,3 intervalle 0,95 ; seuil P(X > k) ⩽ 0,05')).toContain(
			'I = [560 ; 640] : P(X ∈ I) ≈ 0,952 ⩾ 0,95'
		);
	});
});

describe('grandeurs rangées des quantiles (L1c)', () => {
	const byId = (lines: string[]) =>
		Object.fromEntries(lawQuantities(lines).map((quantity) => [quantity.id, quantity]));

	it('a, k, et b pour deux « ? »', () => {
		expect(byId(['P(Y ⩽ a) = 0,95 pour a ≈ 1,645']).quantile).toMatchObject({
			label: 'a',
			text: '1,645',
			exact: false
		});
		const between = byId(['P(a ⩽ T ⩽ b) = 0,95 pour a ≈ −2,228 et b ≈ 2,228']);
		expect(between.quantile.value).toBeCloseTo(-2.228, 10);
		expect(between.quantileHigh.value).toBeCloseTo(2.228, 10);
		expect(
			byId([
				'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95)'
			]).quantile
		).toMatchObject({ label: 'k', value: 8, exact: true });
		expect(byId(['P(T ⩽ a) = 0,5 pour a = ln(2)/0,5 ≈ 1,386']).quantile.text).toBe('1,386');
		// Le seuil reste un seuil
		expect(
			byId(['plus petit k tel que P(X > k) ⩽ 0,05 : k = 14 (P(X > 14) ≈ 0,044)']).threshold.value
		).toBe(14);
	});
});

describe('approximations : .approcher X par N | P | Y (L1d)', () => {
	it('par N : la phrase, la ligne d’approximation, les deux lois dessinées', () => {
		const { text, chart } = atelier('.binomiale X 100 0,3', '.approcher X par N');
		expect(text).toBe('X suit B(100 ; 0,3), approchée par N(30 ; 21)');
		expect(chart?.indicators).toEqual([
			'E(X) = 30',
			'V(X) = 21',
			'σ(X) ≈ 4,58',
			'Approximation : N(30 ; 21), même espérance et même variance que X'
		]);
		expect(chart?.chart?.overlay?.legend).toEqual(['B(100 ; 0,3)', 'N(30 ; 21)']);
	});

	it('P(X ⩽ 25) tapé seul : exacte, puis sans et avec la correction de continuité', () => {
		expect(atelier('.binomiale X 100 0,3', '.approcher X par N', 'P(X ⩽ 25)').text).toBe(
			[
				'P(X ⩽ 25) ≈ 0,163',
				'avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,026',
				'avec N(30 ; 21) et la correction de continuité : P(X ⩽ 25,5) ≈ 0,163, écart ≈ 7,5 × 10⁻⁵'
			].join('\n')
		);
		// Les grandeurs de la loi ne changent pas
		expect(atelier('.binomiale X 100 0,3', '.approcher X par N', 'E(X)').text).toBe('E(X) = 30');
	});

	it('par P, et par une loi de l’élève', () => {
		expect(atelier('.binomiale X 100 0,3', '.approcher X par P').text).toBe(
			'X suit B(100 ; 0,3), approchée par P(30)'
		);
		expect(
			atelier('.student T 10', '.normale Z 0 1', '.approcher T par Z', 'P(T ⩽ 2,228)').text
		).toBe('P(T ⩽ 2,228) ≈ 0,975\navec Z ~ N(0 ; 1) : ≈ 0,987, écart ≈ 0,012');
	});

	it('une seconde approximation remplace la première ; retaper la loi la retire', () => {
		expect(
			atelier('.binomiale X 100 0,3', '.approcher X par N', '.approcher X par P', 'P(X ⩽ 25)').text
		).toBe('P(X ⩽ 25) ≈ 0,163\navec P(30) : ≈ 0,208, écart ≈ 0,045');
		expect(
			atelier('.binomiale X 100 0,3', '.approcher X par N', '.binomiale X 100 0,3', 'P(X ⩽ 25)')
				.text
		).toBe('P(X ⩽ 25) ≈ 0,163');
	});

	it('refus en français', () => {
		expect(atelier('.approcher X par N').text).toBe(
			'REFUS: X n’a pas de loi : écris d’abord sa loi, par exemple .binomiale X 100 0,3'
		);
		expect(atelier('.binomiale X 100 0,3', '.approcher X par Q').text).toBe(
			'REFUS: Q n’a pas de loi : approche X par N (loi normale), P (loi de Poisson), B (loi binomiale, pour une loi hypergéométrique) ou une variable aléatoire qui a déjà une loi, par exemple .approcher X par Z'
		);
		expect(atelier('.normale Y 0 1', '.approcher Y par N').text).toBe(
			'REFUS: Y suit déjà une loi normale'
		);
		expect(atelier('.binomiale X 100 0,3', '.geometrique G 0,2', '.approcher X par G').text).toBe(
			'REFUS: G suit G(0,2) : approche par une loi normale, de Poisson, de Student ou du khi-deux (une loi hypergéométrique : par B)'
		);
		expect(atelier('.binomiale X 100 0,3', '.approcher X N').text).toBe(
			'REFUS: Écris la commande ainsi : .approcher X par N'
		);
	});

	it('dans pnpm math, et au catalogue', () => {
		expect(terminal('.binomiale X 100 0,3', '.approcher X par P')).toBe(
			'X suit B(100 ; 0,3), approchée par P(30)\nE(X) = 30\nV(X) = 21\nσ(X) ≈ 4,58\nApproximation : P(30), même espérance que X'
		);
		const names = commandCatalog(new WebReplEngine())
			.filter((command) => command.section === 'probabilites')
			.map((command) => command.french);
		expect(names).toContain('approcher');
	});
});

describe('revue de L1d (Atelier)', () => {
	it('famille inconnue écrite en mot : la liste des choix', () => {
		expect(atelier('.binomiale X 100 0,3', '.approcher X par Poisson').text).toBe(
			'REFUS: approche X par N (loi normale), P (loi de Poisson), B (loi binomiale, pour une loi hypergéométrique) ou une variable aléatoire qui a déjà une loi, par exemple .approcher X par Z'
		);
	});
});

describe('somme S = X + Y (L1e)', () => {
	const DICE = ['.uniforme X 1 6', '.uniforme Y 1 6'];

	it('deux dés : la phrase dit l’indépendance, le bloc donne la loi, E et V décomposées', () => {
		const { text, chart } = atelier(...DICE, 'S = X + Y');
		expect(text).toBe('S = X + Y, X et Y supposées indépendantes : S prend 11 valeurs, de 2 à 12');
		expect(chart?.indicators).toEqual([
			'E(S) = E(X) + E(Y) = 7',
			'V(S) = V(X) + V(Y) = 35/6 ≈ 5,83',
			'σ(S) ≈ 2,42'
		]);
		expect(chart?.chart?.bars).toHaveLength(11);
	});

	it('la loi de S est retenue : P(S = 7), E(S), un quantile la relisent', () => {
		expect(atelier(...DICE, 'S=X+Y', 'P(S = 7)').text).toBe('P(S = 7) = 1/6 ≈ 0,17');
		expect(atelier(...DICE, 'S = X + Y', 'E(S)').text).toBe('E(S) = E(X) + E(Y) = 7');
		expect(atelier(...DICE, 'S = X + Y', 'P(S ⩽ ?) = 0,9').text).toBe(
			'plus petite valeur x telle que P(S ⩽ x) ⩾ 0,9 : x = 10 (P(S ⩽ 9) ≈ 0,833 < 0,9 et P(S ⩽ 10) ≈ 0,917 ⩾ 0,9)'
		);
	});

	it('famille reconnue, loi .loi en opérande, approximation de S', () => {
		expect(atelier('.binomiale X 10 0,3', '.binomiale Y 5 0,3', 'S = X + Y').text).toBe(
			'S = X + Y, X et Y supposées indépendantes : S suit B(15 ; 0,3)'
		);
		expect(atelier('.loi X 0 ; 1 : 0,5 ; 0,5', '.uniforme Y 1 6', 'S = X + Y').text).toBe(
			'S = X + Y, X et Y supposées indépendantes : S prend 7 valeurs, de 1 à 7'
		);
		const approached = atelier(
			'.binomiale X 100 0,3',
			'.binomiale Y 50 0,3',
			'S = X + Y',
			'.approcher S par N'
		);
		expect(approached.chart?.indicators).toContain(
			'Approximation : N(45 ; 31,5), même espérance et même variance que S'
		);
	});

	it('refus : X + X, sans loi, X − Y, 2X + 1, X × Y, trois variables, lettre déjà prise', () => {
		expect(atelier('.uniforme X 1 6', 'S = X + X').text).toBe(
			'REFUS: X + X = 2X, ce n’est pas la somme de deux tirages : définis une deuxième variable Y de même loi'
		);
		expect(atelier('.uniforme X 1 6', 'S = X + Z').text).toBe(
			'REFUS: Z n’a pas de loi : écris d’abord sa loi, par exemple .uniforme Z 1 6'
		);
		const notYet =
			' : seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y';
		expect(atelier(...DICE, 'S = X - Y').text).toBe(`REFUS: S = X − Y${notYet}`);
		expect(atelier('.uniforme X 1 6', 'S = 2X+1').text).toBe(`REFUS: S = 2X+1${notYet}`);
		expect(atelier(...DICE, 'S = X\\times Y').text).toBe(`REFUS: S = X × Y${notYet}`);
		expect(atelier(...DICE, 'S = X + Y', 'T = S + X').text).toBe(
			'REFUS: S est déjà une somme : la somme de trois variables n’est pas encore prise en charge'
		);
		expect(atelier(...DICE, 'X = X + Y').text).toBe(
			'REFUS: X = X + Y : choisis une autre lettre pour la somme'
		);
		expect(atelier(...DICE, 'S = X + Y', 'S = 5').text).toBe(
			'REFUS: S est déjà une variable aléatoire (S = X + Y, X et Y supposées indépendantes) : choisis une autre lettre'
		);
	});

	it('somme non calculée : E(S) et V(S)', () => {
		expect(atelier('.geometrique X 0,2', '.binomiale Y 10 0,3', 'S = X + Y').text).toBe(
			'REFUS: Je ne sais pas encore donner la loi de cette somme ; E(S) = E(X) + E(Y) = 8 et V(S) = V(X) + V(Y) = 22,1'
		);
	});

	it('C = B + X, B une valeur : le refus dit que B n’est pas une variable aléatoire', () => {
		expect(atelier('.uniforme X 1 6', 'B = 2', 'C = B + X').text).toBe(
			'REFUS: C = B + X : B est déjà une valeur, pas une variable aléatoire ; seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y'
		);
	});

	// Revue de L1e, message 4 : l'élève n'a écrit aucun tableau
	it('.approcher sur une somme calculée : un refus propre à la somme', () => {
		expect(
			atelier('.uniforme X 1 6', '.uniforme Y 1 6', 'S = X + Y', '.approcher S par N').text
		).toBe(
			'REFUS: pas encore pour la loi de S = X + Y : seules les sommes binomiales, de Poisson, normales ou du khi-deux s’approchent'
		);
	});

	it('sans variable aléatoire, une définition reste une définition', () => {
		const made = session();
		runInput(made, 'A = 3');
		expect(runInput(made, 'B = A + 1').kind).toBe('definition');
	});

	it('pnpm math : la phrase, puis E, V, σ', () => {
		expect(terminal(...DICE, 'S = X + Y')).toBe(
			[
				'S = X + Y, X et Y supposées indépendantes : S prend 11 valeurs, de 2 à 12',
				'E(S) = E(X) + E(Y) = 7',
				'V(S) = V(X) + V(Y) = 35/6 ≈ 5,83',
				'σ(S) ≈ 2,42'
			].join('\n')
		);
	});
});

/**
 * `A = P(X ⩽ 3)`, `M = E(X)`, `D = V(X)` : le calcul rangé dans la lettre (validé par
 * David le 2026-12-06, après #3724). Loi exacte : la fraction ; loi en flottants : la
 * valeur sans arrondi, la note dit l'arrondi montré.
 */
describe('ranger une probabilité, une espérance, une variance', () => {
	function stored(...lines: string[]) {
		const made = session();
		let result = runInput(made, lines[0]);
		for (const line of lines.slice(1, -1)) result = runInput(made, line);
		const defined = runInput(made, lines[lines.length - 1]);
		void result;
		if (defined.kind !== 'definition') throw new Error(`reçu ${defined.kind}`);
		return { note: defined.note, value: (line: string) => runInput(made, line) };
	}
	const output = (result: ReturnType<typeof runInput>) =>
		result.kind === 'calcul' || result.kind === 'commande' ? result.output : result.kind;
	// V341 : l'Atelier groupe les chiffres, la valeur rangée reste entière
	const ungrouped = (s: string): string => s.replace(/(?<=\d)(?:\\,|\u202f)(?=\d)/g, '');

	it('loi exacte : la fraction, sans note quand elle est montrée telle quelle', () => {
		const a = stored('.uniforme X 1 6', 'A = P(X <= 3)');
		expect(a.note).toBeUndefined();
		expect(output(a.value('A'))).toBe('1/2');
		expect(output(a.value('1 - A'))).toBe('1/2');
		expect(output(stored('.uniforme X 1 6', 'M = E(X)').value('M'))).toBe('7/2');
		expect(output(stored('.uniforme X 1 6', 'D = V(X)').value('D'))).toBe('35/12');
	});

	it('dans une expression : B = 1 − P(X ⩽ 2)', () => {
		expect(output(stored('.uniforme X 1 6', 'B = 1 - P(X <= 2)').value('B'))).toBe('2/3');
	});

	it('binomiale : la fraction exacte rangée, la note dit l’arrondi montré', () => {
		const a = stored('.binomiale X 10 0,3', 'A = P(X <= 3)');
		expect(a.note).toBe('P(X ⩽ 3) ≈ 0,650, rangée sans arrondi');
		expect(output(a.value('A'))).toBe('406\u202f006\u202f699/625\u202f000\u202f000');
	});

	// Plafond validé par David le 2026-12-06 : au-delà de ~15 chiffres, le flottant entier
	it('binomiale à grand n : fraction trop longue, le flottant entier rangé', () => {
		const a = stored('.binomiale X 100 0,3', 'A = P(X <= 30)');
		expect(a.note).toBe('P(X ⩽ 30) ≈ 0,549, rangée sans arrondi');
		expect(ungrouped(String(output(a.value('A'))))).toMatch(/^0,54912360076/);
		expect(ungrouped(String(output(a.value('1 - A'))))).toMatch(/^0,45087639923/);
	});

	it('normale : la valeur sans arrondi', () => {
		const a = stored('.normale X 0 1', 'A = P(X <= 1)');
		expect(a.note).toBe('P(X ⩽ 1) ≈ 0,841, rangée sans arrondi');
		expect(ungrouped(String(output(a.value('A'))))).toMatch(/^0,84134474606854/);
	});

	it('une valeur minuscule (10⁻³⁰⁵) se range aussi', () => {
		const a = stored('.binomiale X 2000 0,3', 'A = P(X <= 2)');
		expect(a.note).toBe('P(X ⩽ 2) ≈ 5,8 × 10⁻³⁰⁵, rangée sans arrondi');
		expect(output(a.value('A > 0'))).not.toBe('refus');
		expect(output(a.value('A \\times 10^{305}'))).toMatch(/^5,78/);
	});

	it('exponentielle, uniforme continue, LaTeX de MathLive, deux fois la même question', () => {
		expect(
			ungrouped(String(output(stored('.exponentielle T 0,5', 'A = P(T > 2)').value('A'))))
		).toMatch(/^0,36787944117144/);
		expect(output(stored('.uniforme X 1 6', 'A=P\\left(X\\leqslant 2\\right)').value('A'))).toBe(
			'1/3'
		);
		const twice = stored('.exponentielle T 0,5', 'A = P(T <= 2) + P(T <= 2)');
		expect(twice.note).toBe('P(T ⩽ 2) ≈ 0,632, rangée sans arrondi');
	});

	// Revue : sans ces refus, `A = P(T <= 2) = 0,5` rangeait « false »
	it('refus : égalité enchaînée, quantile, parenthèses dans l’événement', () => {
		expect(atelier('.exponentielle T 0,5', 'A = P(T <= 2) = 0,5').text).toBe(
			'REFUS: A = P(T <= 2) = 0,5 : à droite du « = », écris seulement le calcul à ranger, par exemple A = P(T ⩽ 2)'
		);
		expect(atelier('.normale X 0 1', 'A = P(X <= ?) = 0,95').text).toBe(
			'REFUS: un quantile ne se range pas encore dans une lettre : tape P(X <= ?) = 0,95 seul'
		);
		expect(atelier('.binomiale X 10 0,3', 'A = P(X <= (1+2))').text).toBe(
			'REFUS: A = P(X <= (1+2)) : écris l’événement sans parenthèses, par exemple P(X ⩽ 3)'
		);
	});

	it('une fonction E de l’élève reste la sienne', () => {
		const made = session();
		runInput(made, '.uniforme X 1 6');
		runInput(made, 'E(x) = 2x');
		const defined = runInput(made, 'M = E(3)');
		expect(defined.kind).toBe('definition');
		expect(output(runInput(made, 'M'))).toBe('6');
	});
});
