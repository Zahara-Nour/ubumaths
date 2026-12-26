/**
 * La valeur approchée garantie (PR 2 de `ecarts-mathast-refus-valeurs`, V170 à V173 ; phase 0 bis
 * validée par David le 2026-12-06) : juste au dernier chiffre affiché, « = » seulement pour une
 * valeur prouvée exacte, refus plutôt qu'un nombre faux.
 *
 * Valeurs de référence vérifiées par `bc -l` (scale=70 à 120), un calcul indépendant.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { guaranteedApproximationOf } from '#lib/mathAST/cli/approximation.ts';

// =============================================================================
// Fonctions
// =============================================================================

/** La réponse du registre (valeur approchée comprise), contexte vide. */
function typed(line: string) {
	return new WebReplEngine().executeTyped(line, {
		values: new Map(),
		functions: {},
		names: new Map()
	});
}

/** Le texte d'une réponse de l'Atelier, dans une session neuve. */
function textOf(input: string): string {
	const result: CalcResult = runInput(
		{ atelier: new Atelier(), engine: new WebReplEngine() },
		input
	);
	if ('output' in result && result.output) return result.output;
	return 'message' in result ? result.message : '';
}

// =============================================================================
// Tests
// =============================================================================

describe('point 1 — les bons chiffres', () => {
	it('V170 : ln(1+10^(-12)) ≈ 1,0000 × 10⁻¹² (le flottant de 1 + 10⁻¹² donnait 1,0001)', () => {
		expect(typed('ln(1+10^(-12))').decimal).toBe('1{,}0000 \\times 10^{-12}');
	});

	it('V172 : tan(1,5707963) ≈ 37320539,5867 (bc : 37320539,58671…)', () => {
		expect(typed('tan(1.5707963)').decimal).toBe('37320539{,}5867');
	});

	it('V173 : floor(e^40) = 235385266837019985 (le flottant : …168)', () => {
		expect(textOf('floor(e^40)')).toBe('235\u202f385\u202f266\u202f837\u202f019\u202f985');
	});

	it('V173 : floor(1 − π·10^(-20)) = 0 (le flottant : 1)', () => {
		expect(textOf('floor(1-π*10^(-20))')).toBe('0');
	});

	it('cos(10^30) ≈ −0,9959 (bc : −0,99593…, le flottant donnait −1,0000)', () => {
		expect(typed('cos(10^30)').decimal).toBe('-0{,}9959');
	});

	it('sin(10^22) ≈ −0,8522', () => {
		expect(typed('sin(10^22)').decimal).toBe('-0{,}8522');
	});

	it.each([
		['ln(2)', '0{,}6931'],
		['sqrt(34)', '5{,}8310'],
		['tan(1.5)', '14{,}1014'],
		['e^20', '485165195{,}4098'],
		['π', '3{,}1416'],
		['arccos(-1/3)', '1{,}9106']
	])('un calcul courant ne change pas : %s ≈ %s', (input, expected) => {
		const result = typed(input);
		expect(result.decimal).toBe(expected);
		expect(result.decimalExact).toBe(false);
	});
});

describe('point 2 — « = » seulement pour une valeur prouvée exacte', () => {
	it('V171 : e^(10^(-10)) − 1 est arrondie (bc : 1,00000000005 × 10⁻¹⁰)', () => {
		const result = typed('e^(10^(-10))-1');
		expect(result.decimal).toBe('1{,}0000 \\times 10^{-10}');
		expect(result.decimalExact).toBe(false);
	});

	it.each([
		['1/4', '0{,}25'],
		['0.3^3', '0{,}027'],
		['floor(sqrt(2)*1000)', '1414']
	])('une valeur exacte garde son « = » : %s = %s', (input, expected) => {
		const result = typed(input);
		expect(result.decimal).toBe(expected);
		expect(result.decimalExact).toBe(true);
	});
});

describe('point 3 — une valeur nulle que le calcul exact n’a pas reconnue', () => {
	it('cos(π/5) − (1+√5)/4 : « ≈ 0 », plus « = 0 »', () => {
		const result = typed('cos(π/5)-(1+sqrt(5))/4');
		expect(result.decimal).toBe('0');
		expect(result.decimalExact).toBe(false);
	});
});

describe('point 4 — une partie entière pile sur un entier non reconnu', () => {
	it('floor(4 sin(π/10) − √5) (vaut −1) : refusée', () => {
		expect(typed('floor(4*sin(π/10)-sqrt(5))').output).toBe(
			'Valeur trop proche d’un entier pour en donner la partie entière sûrement.'
		);
	});

	it('une partie entière qui se tranche reste calculée : floor(ln(8)/ln(2)) = 3', () => {
		expect(typed('floor(ln(8)/ln(2))').output).toBe('3');
	});
});

describe('revue Opus de la PR 2 : contre-exemples, sur l’arbre brut (sans normalize)', () => {
	it('une somme dont un terme a plus de bits que la précision reste encadrée', () => {
		// floor(2^1000) + 2^1000·π = 2^1000 (1 + π) ≈ 4,4378 × 10³⁰¹ (avant : 3,3662 × 10³⁰¹)
		expect(guaranteedApproximationOf(parseCustom('floor(2^1000)+2^1000*π'))).toEqual({
			digits: '4.4378',
			exponent: 301,
			exact: false
		});
	});

	it('min et max se calculent sur les rationnels : pas de faux « = »', () => {
		expect(guaranteedApproximationOf(parseCustom('min(1/3,1)*3-1'))).toEqual({
			digits: '0',
			exponent: null,
			exact: true
		});
		expect(guaranteedApproximationOf(parseCustom('min(1/3,1/2,1)*3-1+π-π'))).toMatchObject({
			digits: '0'
		});
	});

	it('racine d’indice impair au-delà de 64 d’un négatif : (−2)^(1/65) ≈ −1,0107', () => {
		expect(typed('(-2)^(1/65)').decimal).toBe('-1{,}0107');
	});

	it('une valeur hors du flottant se lit sur l’encadrement : ln(10^400) ≈ 921,0340', () => {
		// bc : 921,03403719761827360719…
		expect(guaranteedApproximationOf(parseCustom('ln(10^400)'))).toEqual({
			digits: '921.0340',
			exponent: null,
			exact: false
		});
	});
});

// Après la revue : écrire une borne de 20 millions de bits par sa fraction exacte coûtait
// 660 ms (`exact-trop-long.test.ts`) ; au-delà de 2^±4096, la mantisse se lit après division
// par 10^k
describe('valeur hors d’échelle : écrite sans fraction exacte', () => {
	it.each([
		// bc : 5000·log₁₀ π = 2485,74936… ; 10^0,74936… = 5,61517…
		['-(π^5000)', '-5.6152', 2485],
		// bc : −20000 / ln 10 = −8685,88963… ; 10^0,11036… = 1,28932…
		['e^(-20000)', '1.2893', -8686],
		// le chemin exact (lent) : 8,1899 × 10⁶⁰²⁰⁵⁹⁹, et son inverse
		['sqrt(2)^40000000', '8.1899', 6020599],
		['sqrt(2)^(-40000000)', '1.2210', -6020600]
	])('%s ≈ %s × 10^%i, vite', (input, digits, exponent) => {
		const start = performance.now();
		const value = guaranteedApproximationOf(parseCustom(input));
		expect(performance.now() - start).toBeLessThan(100);
		expect(value).toEqual({ digits, exponent, exact: false });
	});
});
