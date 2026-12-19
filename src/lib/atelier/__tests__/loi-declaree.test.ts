/**
 * Déclarer une loi par l'écriture du cours (outil 117, David, 2026-12-07) :
 * `X ~ B(10 ; 0,5)`, `X ~ binomiale(10 ; 0,5)`, `X suit B(10 ; 0,5)` posent la
 * loi comme `.binomiale X 10 0,5`. N(μ ; σ²) donne la variance (Q117-2bis).
 * `X = B(10 ; 0,5)` est refusé : « = » donne une valeur.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type LineSession } from '#lib/conduite/line.ts';

function session(): LineSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** La réponse de la ligne (refus compris), lignes jointes */
function answer(line: string, on: LineSession = session()): string {
	const result = runInput(on, line);
	if (result.kind === 'refus') return `REFUS ${result.message}`;
	if (result.kind === 'commande') {
		const indicators = result.chart?.kind === 'loi' ? result.chart.indicators : [];
		return [result.output, ...indicators].join('\n');
	}
	return 'output' in result ? String(result.output) : result.kind;
}

describe('X ~ L(…) : la loi posée, comme sa commande', () => {
	it.each([
		['X ~ B(10 ; 0,5)', '.binomiale X 10 0,5'],
		['X ~ B(10;0,5)', '.binomiale X 10 0,5'],
		['X ~ binomiale(10 ; 0,5)', '.binomiale X 10 0,5'],
		['X\\sim B\\left(10;0{,}5\\right)', '.binomiale X 10 0,5'],
		['X suit B(10 ; 0,5)', '.binomiale X 10 0,5'],
		['X ~ G(0,2)', '.geometrique X 0,2'],
		['X ~ géométrique(0,2)', '.geometrique X 0,2'],
		['X ~ U(1 ; 6)', '.uniforme X 1 6'],
		['V ~ U([0 ; 10])', '.uniforme V [0 ; 10]'],
		['T ~ E(0,5)', '.exponentielle T 0,5'],
		['X ~ P(3)', '.poisson X 3'],
		['T ~ T(10)', '.student T 10'],
		['K ~ χ²(4)', '.khideux K 4'],
		['K\\sim\\chi^2\\left(4\\right)', '.khideux K 4'],
		// Lot 4 (L4b)
		['F ~ F(3 ; 20)', '.fisher F 3 20'],
		['F ~ Fisher(3 ; 20)', '.fisher F 3 20'],
		['G ~ Γ(2 ; 3)', '.gamma G 2 3'],
		['G ~ gamma(2 ; 0,5)', '.gamma G 2 0,5'],
		['G\\sim\\Gamma\\left(2;3\\right)', '.gamma G 2 3'],
		['Y ~ Bêta(2 ; 5)', '.bêta Y 2 5'],
		['Y suit beta(2 ; 5)', '.beta Y 2 5']
	])('%s répond comme %s', (declared, command) => {
		expect(answer(declared)).toBe(answer(command));
		expect(answer(declared)).not.toContain('REFUS');
	});

	it('la loi est retenue : P(X = 3) la relit', () => {
		const on = session();
		answer('X ~ B(10 ; 0,5)', on);
		expect(answer('P(X = 3)', on)).toBe('P(X = 3) ≈ 0,117');
	});
});

describe('N(μ ; σ²) : la variance, comme le cours (Q117-2bis)', () => {
	it('Y ~ N(30 ; 21) : V(Y) = 21, σ ≈ 4,58', () => {
		const shown = answer('Y ~ N(30 ; 21)');
		expect(shown).toContain('Y suit N(30 ; 21)');
		expect(shown).toContain('V(Y) = 21');
		expect(shown).toContain('σ(Y) ≈ 4,58');
	});

	it('Y ~ N(0 ; 4) : σ = 2, comme .normale Y 0 2', () => {
		expect(answer('Y ~ N(0 ; 4)')).toBe(answer('.normale Y 0 2'));
	});

	it('Y ~ normale(0 ; 0,25) : σ = 0,5', () => {
		expect(answer('Y ~ normale(0 ; 0,25)')).toBe(answer('.normale Y 0 0,5'));
	});

	it('une variance nulle ou négative : refusée', () => {
		expect(answer('Y ~ N(0 ; 0)')).toBe('REFUS σ² est un nombre strictement positif');
		expect(answer('Y ~ N(0 ; -4)')).toBe('REFUS σ² est un nombre strictement positif');
	});
});

describe('les erreurs', () => {
	it('p hors de [0 ; 1] : le refus de la commande', () => {
		expect(answer('X ~ B(10 ; 1,5)')).toBe(answer('.binomiale X 10 1,5'));
	});

	it('un paramètre manque : l’écriture de la loi', () => {
		expect(answer('X ~ B(10)')).toBe(
			'REFUS Écris la loi ainsi : B(n ; p), par exemple X ~ B(10 ; 0,5)'
		);
		expect(answer('Y ~ N(0)')).toBe(
			'REFUS Écris la loi ainsi : N(μ ; σ²), par exemple Y ~ N(0 ; 1)'
		);
	});

	it('X = B(10 ; 0,5) : « = » donne une valeur', () => {
		expect(answer('X = B(10 ; 0,5)')).toBe(
			'REFUS Écris X ~ B(10 ; 0,5) : « = » donne une valeur à X.'
		);
	});

	it('x ~ B(…) : la variable en majuscule', () => {
		expect(answer('x ~ B(10 ; 0,5)')).toBe(
			'REFUS La variable aléatoire s’écrit en majuscule : X ~ B(10 ; 0,5)'
		);
	});

	it('une loi inconnue : les lettres des lois', () => {
		expect(answer('X ~ Z(3)')).toBe(
			'REFUS « Z » n’est pas une loi : écris B, G, U, H, E, N, P, T, χ², F, Γ ou Bêta, par exemple X ~ B(10 ; 0,5)'
		);
	});
});

describe('ce qui n’est pas une loi déclarée', () => {
	it('A = P(X ⩽ 3) range la probabilité', () => {
		const on = session();
		answer('X ~ B(10 ; 0,5)', on);
		expect(answer('A = P(X ⩽ 3)', on)).not.toContain('« = » donne une valeur');
	});

	it('V = U(3) avec une suite U : pas une loi (revue)', () => {
		const on = session();
		answer('U(n) = 2n + 1', on);
		expect(answer('V = U(3)', on)).not.toContain('donne une valeur');
	});

	it('C = T(2 ; 3) : pas le nombre de paramètres de T, pas une loi (revue)', () => {
		expect(answer('C = T(2 ; 3)')).not.toContain('donne une valeur');
	});

	it('X ~ P(X ⩽ 3) : une comparaison n’est pas un paramètre (revue)', () => {
		expect(answer('X ~ P(X ⩽ 3)')).toBe('REFUS Écris la loi ainsi : P(λ), par exemple X ~ P(3)');
	});

	it('y = f(2) reste un calcul', () => {
		expect(answer('y = f(2)')).not.toContain('loi');
	});
});
