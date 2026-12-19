/**
 * `.hypergéométrique` dans l'Atelier et dans `pnpm math` (chantier
 * lois-post-bac, PR L4b-H ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md`
 * § 1) : la commande écrit le bloc ```loi, la loi est retenue (aussi par
 * `X ~ H(…)`), `P(…)`, `E(…)` et les quantiles tapés seuls la relisent ;
 * `.approcher X par B` ; la somme, les tirages et le test d'adéquation lisent
 * son tableau exact (prévus en L4c, faits ici : sans eux, H passait pour un
 * tableau vide).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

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

const SENTENCE =
	'X suit H(32 ; 4 ; 5) : 5 tirages sans remise parmi 32 individus dont 4 succès ; X compte les succès';

describe('.hypergéométrique dans l’Atelier', () => {
	it('la phrase de la phase 0, le tableau, les bâtons, E, V, σ, la probabilité', () => {
		const { text, chart } = atelier('.hypergéométrique X 32 4 5 P(X ⩾ 1)');
		expect(text).toBe(SENTENCE);
		expect(chart?.indicators).toEqual([
			'E(X) = 5/8 ≈ 0,63',
			'V(X) = 945/1984 ≈ 0,48',
			'σ(X) ≈ 0,69',
			'P(X ⩾ 1) ≈ 0,512'
		]);
		expect(chart?.values).toEqual(['0', '1', '2', '3', '4']);
		expect(chart?.chart?.bars).toHaveLength(5);
	});

	it('.hypergeometrique sans accent ; un tirage, une valeur possible', () => {
		expect(atelier('.hypergeometrique X 32 4 5').text).toBe(SENTENCE);
		expect(atelier('.hypergéométrique X 10 0 1').text).toBe(
			'X suit H(10 ; 0 ; 1) : 1 tirage sans remise parmi 10 individus dont 0 succès ; X compte les succès (X = 0 à coup sûr)'
		);
	});

	it('la loi retenue : P(…), E(…) et les quantiles tapés seuls la relisent', () => {
		expect(atelier('.hypergéométrique X 32 4 5', 'P(X = 1)').text).toBe('P(X = 1) ≈ 0,407');
		expect(atelier('.hypergéométrique X 32 4 5', 'E(X) ; V(X)').text).toBe(
			'E(X) = 5/8 ≈ 0,63\nV(X) = 945/1984 ≈ 0,48'
		);
		expect(atelier('.hypergéométrique X 32 4 5', 'P(X ⩽ ?) = 0,95').text).toMatch(/k = 2/);
	});

	it('la déclaration du cours : X ~ H(32 ; 4 ; 5)', () => {
		expect(atelier('X ~ H(32 ; 4 ; 5)').text).toBe(SENTENCE);
		expect(atelier('X ~ H(32 ; 4 ; 5)', 'P(X = 1)').text).toBe('P(X = 1) ≈ 0,407');
		expect(atelier('X ~ hypergéométrique(32 ; 4 ; 5)').text).toBe(SENTENCE);
		expect(atelier('X ~ H(32 ; 4)').text).toBe(
			'REFUS: Écris la loi ainsi : H(N ; K ; n), par exemple X ~ H(32 ; 4 ; 5)'
		);
	});

	it('un paramètre valué compte', () => {
		expect(atelier('t = 5', '.hypergéométrique X 32 4 t').text).toBe(SENTENCE);
	});

	it('refus : paramètres, N trop grand, paramètre manquant', () => {
		expect(atelier('.hypergéométrique X 10 12 5').text).toBe(
			'REFUS: H(N ; K ; n) : N, K, n entiers, K ⩽ N et n ⩽ N'
		);
		expect(atelier('.hypergéométrique X 2000 4 5').text).toBe(
			'REFUS: H(N ; K ; n) : N au plus 1000'
		);
		expect(atelier('.hypergéométrique X 32 4').text).toMatch(
			/^REFUS: .*\.hypergéométrique X 32 4 5/
		);
	});

	it('.approcher X par B : B(n ; K/N), la condition dite', () => {
		const { text, chart } = atelier('.hypergéométrique X 32 4 5', '.approcher X par B');
		expect(text).toBe('X suit H(32 ; 4 ; 5), approchée par B(5 ; 0,125)');
		expect(chart?.indicators).toContain(
			'Approximation : B(5 ; 0,125), les mêmes tirages avec remise ; condition usuelle n ⩽ N/10 non remplie (5 > 3,2)'
		);
	});

	it('les refus de .approcher citent B ; B refusé ne propose que ce qui marche', () => {
		expect(atelier('.hypergéométrique X 32 4 5', '.approcher X par Z').text).toMatch(
			/B \(loi binomiale, pour une loi hypergéométrique\)/
		);
		expect(atelier('.normale X 0 1', '.approcher X par B').text).toBe(
			'REFUS: B(n ; p) n’approche qu’une loi hypergéométrique H(N ; K ; n)'
		);
		expect(atelier('.poisson X 2', '.approcher X par B').text).toBe(
			'REFUS: B(n ; p) n’approche qu’une loi hypergéométrique H(N ; K ; n) : approche X par N'
		);
		expect(atelier('.hypergéométrique X 0 0 0').text).toBe(
			'REFUS: H(N ; K ; n) : N, le nombre d’individus, vaut au moins 1'
		);
	});

	it('P(X ⩽ 2) tapé après .approcher X par B : 0 sous H, sa valeur sous B', () => {
		expect(atelier('.hypergéométrique X 10 8 5', '.approcher X par B', 'P(X ⩽ 2)').text).toBe(
			'P(X ⩽ 2) = 0\navec B(5 ; 0,8) : ≈ 0,058, écart ≈ 0,058'
		);
	});

	it('.approcher par B une loi qui n’est pas hypergéométrique : refusé', () => {
		expect(atelier('.binomiale X 10 0,3', '.approcher X par B').text).toBe(
			'REFUS: B(n ; p) n’approche qu’une loi hypergéométrique H(N ; K ; n) : approche X par N ou P'
		);
	});

	it('le catalogue : rubrique probabilités, nom français', () => {
		const names = commandCatalog(new WebReplEngine())
			.filter((command) => command.section === 'probabilites')
			.map((command) => command.french);
		expect(names).toContain('hypergéométrique');
	});
});

describe('dans pnpm math', () => {
	it('la phrase et les lignes du dessin', () => {
		expect(terminal('.hypergéométrique X 32 4 5 P(X ⩾ 1)')).toBe(
			`${SENTENCE}\nE(X) = 5/8 ≈ 0,63\nV(X) = 945/1984 ≈ 0,48\nσ(X) ≈ 0,69\nP(X ⩾ 1) ≈ 0,512`
		);
		expect(terminal('X ~ H(32 ; 4 ; 5)', 'P(X ⩾ 1)')).toBe('P(X ⩾ 1) ≈ 0,512');
	});
});

describe('la somme et les tirages', () => {
	it('S = X + Y : la loi finie, calculée par toutes les paires (sans elle, plantage)', () => {
		const { text, chart } = atelier(
			'.hypergéométrique X 32 4 5',
			'.hypergéométrique Y 32 4 5',
			'S = X + Y'
		);
		expect(text).toBe('S = X + Y, X et Y supposées indépendantes : S prend 9 valeurs, de 0 à 8');
		// E(S) = 2 E(X) = 5/4
		expect(chart?.indicators[0]).toBe('E(S) = E(X) + E(Y) = 1,25');
	});

	it('.confiance X : des échantillons tirés par les probabilités exactes de H', () => {
		const made = session();
		runInput(made, '.hypergéométrique X 32 4 5');
		const result = runInput(made, '.confiance X ; n 50 ; 20 fois');
		expect(result.kind, JSON.stringify(result)).toBe('commande');
		const lines = (result.kind === 'commande' ? (result.output ?? '') : '').split('\n');
		expect(lines[1]).toBe('μ = E(X) = 0,625');
	});

	it('.test adéquation ; D ; X : les classes 3 à 5 de H(10 ; 8 ; 5), 2/9, 5/9, 2/9', () => {
		const made = session();
		made.atelier.create({
			kind: 'list',
			name: 'D',
			definition: '3 ; 4 ; 4 ; 5 ; 4 ; 3 ; 4 ; 4 ; 5'
		});
		runInput(made, '.hypergéométrique X 10 8 5');
		const result = runInput(made, '.test adéquation ; D ; X');
		expect(result.kind, JSON.stringify(result)).toBe('commande');
		const text = result.kind === 'commande' ? (result.output ?? '') : '';
		expect(text).toContain('Classes : 3 ; 4 ; 5');
		expect(text).toContain('Effectifs observés : 2 ; 5 ; 2   attendus sous H₀ : 2 ; 5 ; 2');
	});
});
