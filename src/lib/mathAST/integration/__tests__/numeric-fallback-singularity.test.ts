/**
 * Repli numérique de `integrateDefinite` (primitive refusée, `allowNumeric`) :
 * la détection de singularité de #947 s'applique à f elle-même.
 *
 * Sans primitive, aucune F à contrôler : Simpson rendait une valeur à travers
 * un pôle de f (ou NaN, présenté comme une approximation). Une singularité
 * prolongeable (sin x / x en 0) reste calculée.
 */

import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { integrateDefinite } from '../integrate';

// =============================================================================
// Outils
// =============================================================================

function definite(latex: string, lower: string, upper: string) {
	return integrateDefinite(parseLatex(latex), parseLatex(lower), parseLatex(upper), {
		variable: 'x'
	});
}

// =============================================================================
// Refus : pôle de f dans [a ; b]
// =============================================================================

describe('repli numérique : pôle de f dans [a ; b] → refus', () => {
	it.each([
		['\\frac{e^x}{x}', '-1', '1'],
		['\\frac{e^x}{x}', '0', '1'],
		['\\frac{\\sin x}{x^2}', '-1', '1'],
		['\\frac{\\sin x}{x^2}', '0', '1'],
		['\\frac{\\cos x}{x}', '0', '1'],
		['\\frac{\\cos x}{x-1}', '0', '2'],
		['\\frac{e^x}{x^2-1}', '0', '2'],
		['\\frac{\\cos x}{x-\\frac{1}{3}}', '0', '1'],
		['\\frac{1}{\\ln x}', '0', '2']
	])('%s sur [%s ; %s] : aucune valeur', (latex, lower, upper) => {
		const result = definite(latex, lower, upper);
		expect(result.value).toBeNull();
		expect(result.approximate).toBeUndefined();
		expect(result.status).toBe('unsupported');
		expect(result.error).toMatch(/^L'intégrale diverge ou n'est pas définie sur \[/);
	});
});

// =============================================================================
// Non-régressions : valeurs approchées justes
// =============================================================================

describe('repli numérique : f continue (ou prolongeable) sur [a ; b] → valeur', () => {
	it.each([
		// 2·Si(1) : sin x / x se prolonge par 1 en 0 (point de la grille et milieu de Simpson)
		['\\frac{\\sin x}{x}', '-1', '1', 1.892166140734366],
		// Si(1)
		['\\frac{\\sin x}{x}', '0', '1', 0.9460830703671831],
		// √π/2 · erf(1), e lue comme la constante d'Euler
		['e^{-x^2}', '0', '1', 0.7468241328124271],
		['e^{-x^2}', '-1', '1', 1.493648265624854],
		// Bornes non entières : π
		['\\frac{\\sin x}{x}', '0', '\\pi', 1.8519370519824663],
		// Fresnel : le Simpson adaptatif rendait 0,77362 (vu en C10b-3) ;
		// référence : Simpson composé à 800 000 pas
		['\\sin(x^2)', '0', '3', 0.773562526894]
	])('%s sur [%s ; %s] ≈ %d', (latex, lower, upper, expected) => {
		const result = definite(latex, lower, upper);
		expect(result.status).toBe('approximate');
		expect(result.technique).toBe('numeric');
		expect(result.approximate).toBeCloseTo(expected, 6);
	});
});

// =============================================================================
// Refus sans « diverge » : saut ou f infinie sans pôle (V205, V206, V210)
// =============================================================================

describe('repli numérique : intégrale possible mais non calculée → jamais « diverge »', () => {
	it.each([
		// V205 : partie entière, un saut en 1 (l'intégrale vaut 2)
		['\\lfloor x \\rfloor', '0', '2.5', "la fonction n'est pas continue en x ≈ 1"],
		// V206 : 1/√x en 0, intégrable (≈ 1,49)
		['\\frac{e^{-x^2}}{\\sqrt{x}}', '0', '1', "la fonction n'est pas définie en x = 0"],
		// V210 : 1/√|x − 1,3| vaut ∞ exactement sur la grille (≈ 2,77)
		['\\frac{1}{\\sqrt{|x-1.3|}}', '1', '2', "la fonction n'y est pas définie (x ≈ 1,3)"]
	])('%s sur [%s ; %s] : « Je ne sais pas calculer »', (latex, lower, upper, reason) => {
		const result = definite(latex, lower, upper);
		expect(result.status).toBe('unsupported');
		expect(result.value).toBeNull();
		expect(result.error).toBe(
			`Je ne sais pas calculer cette intégrale sur [${lower} ; ${upper}] : ${reason}`
		);
	});
});

describe('repli numérique : un saut avant un pôle ne le masque pas', () => {
	it.each([
		['\\lfloor x \\rfloor + \\frac{1}{x-2.17}', '0.5', '3'],
		['\\lfloor x \\rfloor + \\frac{1}{(x-2.1734)^2}', '0.5', '3'],
		['\\lfloor x \\rfloor + \\tan x', '0.5', '3']
	])('%s sur [%s ; %s] : « diverge », pas « Je ne sais pas »', (latex, lower, upper) => {
		const result = definite(latex, lower, upper);
		expect(result.value).toBeNull();
		expect(result.status).toBe('unsupported');
		expect(result.error).toMatch(/^L'intégrale diverge ou n'est pas définie sur \[/);
	});
});
