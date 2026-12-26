/**
 * La valeur absolue quand le signe de ce qu'elle contient est connu, par la
 * conduite de l'Atelier (`pnpm math`) — écarts V151, V204, V208, décisions de
 * David du 2026-12-07 :
 *
 * - V151 : `avec` compte. Sous une hypothèse de signe, |u| vaut u ou −u :
 *   `.simplifier sqrt(x^2) avec x ≥ 0` → x, `.dériver abs(x) avec x > 0` → 1.
 * - V204 : le nombre dérivé `g'(3)` de g(x) = |x − 2| se calcule (|u| = u près
 *   de 3) ; au point anguleux (`g'(2)`), le refus dit la vraie raison.
 * - V208 : `.tangente abs(x) en -3` est exacte (y = −x), plus approchée.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine } from '../session';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';

// =============================================================================
// Functions
// =============================================================================

/** Jouer les lignes dans `pnpm math` ; le texte de la dernière. */
function last(...lines: string[]): string {
	const session = createSession();
	return lines.map((line) => runLine(session, line).text).at(-1) ?? '';
}

// =============================================================================
// Tests
// =============================================================================

describe('V151 — `avec` compte pour la valeur absolue', () => {
	it.each([
		['.simplifier sqrt(x^2) avec x ≥ 0', 'Simplified: x'],
		['.simplifier sqrt(x^2) avec x > 0', 'Simplified: x'],
		['.simplifier 3sqrt(x^2) avec x > 0', 'Simplified: 3x'],
		['.simplifier 3abs(x) avec x < 0', 'Simplified: -3x']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});

	it.each([
		['.dériver sqrt(x^2) avec x > 0', 'd/dx(sqrt(x^2)) = 1'],
		['.dériver abs(x) avec x > 0', 'd/dx(abs(x)) = 1'],
		['.dériver 3abs(x-2) avec x > 2', 'd/dx(3abs(x-2)) = 3'],
		['.dériver 3abs(x-2) avec x < 2', 'd/dx(3abs(x-2)) = -3']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});

	it('une hypothèse qui ne fixe pas le signe ne change rien : le refus reste', () => {
		expect(last('.dériver abs(x) avec x > -1')).toBe(
			"la valeur absolue n'est pas dérivable en 0 : dérive-la par morceaux, |u| = u ou −u selon le signe de u."
		);
	});

	it.each([
		['.simplify sqrt(x^2) avec x ≥ 0', 'Simplified: x', 'x'],
		['.diff 3abs(x) avec x > 0', 'd/dx(3abs(x)) = 3', '3']
	])('le registre répond de même : %s → %s', (line, firstLine, answer) => {
		const result = new WebReplEngine().execute(line);
		expect(result.success).toBe(true);
		expect(result.output.split('\n')[0]).toBe(firstLine);
		expect(result.answer).toBe(answer);
		expect(result.note).toBeUndefined();
	});

	it('sans hypothèse, rien ne change', () => {
		expect(last('.simplifier sqrt(x^2)')).toBe('Simplified: |x|');
	});
});

describe('V204 — le nombre dérivé d’une valeur absolue', () => {
	it.each([
		['g(x) = abs(x-2)', "g'(3)", '1'],
		['g(x) = abs(x-2)', "g'(-1)", '-1'],
		['g(x) = 3abs(x-2)', "g'(5)", '3']
	])('%s puis %s → %s', (definition, line, expected) => {
		expect(last(definition, line)).toBe(expected);
	});

	it('au point anguleux : le refus dit la vraie raison', () => {
		expect(last('g(x) = abs(x-2)', "g'(2)")).toBe(
			"La valeur absolue n'est pas dérivable en 2 : |u| y vaut u d'un côté, −u de l'autre."
		);
	});

	it('la partie entière hors des entiers : dérivée nulle ; à un entier, refus', () => {
		expect(last('h(x) = 2floor(x)', "h'(0.5)")).toBe('0');
		expect(last('h(x) = 2floor(x)', "h'(1)")).toBe(
			"La partie entière n'est pas dérivable en 1 : elle y saute."
		);
	});
});

describe('V208 — la tangente à une valeur absolue est exacte hors du point anguleux', () => {
	it.each([
		['.tangente abs(x) en -3', 'Tangente en -3 : y = -x'],
		['.tangente 3abs(x-2) en 3', 'Tangente en 3 : y = 3x-6']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});
});

describe('V204, revue — en un point où u s’annule, les deux côtés décident', () => {
	it.each([
		['g(x) = 3x*abs(x)', "g'(0)", '0'],
		['g(x) = 3abs(x)^3', "g'(0)", '0'],
		['g(x) = 3abs(x^2)', "g'(0)", '0'],
		['g(x) = 3abs(x^3)', "g'(0)", '0'],
		['g(x) = 2floor(x^2)', "g'(0)", '0'],
		// Le point se lit exactement : pas de tolérance flottante
		['g(x) = 2floor(x)', "g'(0.9999999999)", '0'],
		['g(x) = 2floor(3x)', "g'(0.3333333333)", '0'],
		['g(x) = 2abs(x-0.0000000001)', "g'(0)", '-2']
	])('%s puis %s → %s', (definition, line, expected) => {
		expect(last(definition, line)).toBe(expected);
	});

	it.each([
		['g(x) = 3abs(x)', "g'(0)", 'La valeur absolue n’est pas dérivable en 0'],
		['g(x) = 3abs(2x-1)', "g'(1/2)", 'La valeur absolue n’est pas dérivable en 1/2'],
		['g(x) = 2ceil(x)', "g'(1)", 'La partie entière supérieure n’est pas dérivable en 1']
	])('%s puis %s : refus « %s »', (definition, line, start) => {
		expect(last(definition, line).replace(/'/g, '’')).toMatch(new RegExp(`^${start} :`));
	});
});

describe('V204, seconde revue — chaque ordre compte, le saut de ⌊u⌋ se compare', () => {
	const NEUTRAL = 'La dérivée de « g » ne se calcule pas.';

	it.each([
		// g' n'existe pas en 0 : ni g'' ni g'''
		['g(x) = 3abs(x)', "g''(0)", NEUTRAL],
		['g(x) = 3abs(x)', "g'''(0)", NEUTRAL],
		['g(x) = 3abs(x) + x^2', "g''(0)", NEUTRAL],
		// ⌊u⌋ saute, g reste dérivable
		['g(x) = 3x^2*floor(x)', "g'(0)", '0'],
		['g(x) = 3floor(x)*(x-1)^2', "g'(1)", '0'],
		['g(x) = 3x^3*floor(x)', "g''(0)", '0'],
		// Déjà justes : restent justes
		['g(x) = 3x*abs(x)', "g'(0)", '0'],
		['g(x) = 3abs(x)^3', "g''(0)", '0'],
		['g(x) = 3abs(x^3)', "g''(0)", '0'],
		['g(x) = 2floor(x^2)', "g'(0)", '0']
	])('%s puis %s → %s', (definition, line, expected) => {
		expect(last(definition, line)).toBe(expected);
	});

	it.each([
		['g(x) = 2floor(-x^2)', "g'(0)"],
		['g(x) = 2sin(abs(x))', "g'(0)"],
		// Une pente qui diffère de 10⁻¹³ diffère quand même
		['g(x) = x + abs(x)/10^13', "g'(0)"]
	])('%s puis %s : refus', (definition, line) => {
		expect(last(definition, line)).toMatch(/dérivable|ne se calcule pas/);
	});

	it('tangente : la pente exacte fait foi (|x − 10⁻¹⁰| en 0 → pente −1)', () => {
		expect(last('.tangente abs(x-0.0000000001) en 0')).toBe(
			'Tangente en 0 : y = -x+0,000\u202f000\u202f000\u202f1'
		);
	});
});
