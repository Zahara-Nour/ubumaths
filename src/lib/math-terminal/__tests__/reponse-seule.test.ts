/**
 * V326, V327 — `.simplifier`, `.taylor` et `.intégrer` : `pnpm math` écrit la
 * réponse seule, comme l'Atelier (phase 0 validée par David, 2026-12-27) : ni
 * anglais, ni rappel de la question, ni primitive d'une intégrale bornée. Les
 * accolades (`{1/4}x^2`) sont la notation voulue : elles restent.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine } from '../session';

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

describe('V327 — `.simplifier` : la formule seule', () => {
	it.each([
		['.s (x+1)^2-x^2', '2x+1'],
		['.simplifier 2(x+3)', '2(x+3)'],
		['.simplifier 0,1+0,2', '0,3'],
		['.simplifier cos(20°)', 'cos(20°)'],
		['.simplifier abs(x) avec x < 0', '-x'],
		['.simplifier x/x avec x ≠ 0', '1']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});

	it('une fonction de la session', () => {
		expect(last('f(x) = x^2+x^2', '.simplifier f')).toBe('2x^2');
	});

	it('le conseil sur le domaine reste, sous la formule', () => {
		expect(last('.s x/x')).toBe(
			'x/x\nOn peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » (ou « dans ℝ \\ {0} »).'
		);
	});
});

describe('V326 — `.taylor` : le polynôme seul', () => {
	it.each([
		['.taylor exp(x) 2', '1+x+{1/2}x^2'],
		['.taylor ln(x) 2 1', '(x-1)-{1/2}(x-1)^2']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});
});

describe('V326 — `.intégrer` : la primitive ou la valeur seule', () => {
	it.each([
		['.intégrer x^2', '{1/3}x^3 + C'],
		// Les nombres dans l'écriture de la ligne tapée, comme l'Atelier
		['.intégrer 0,5x', '0,25x^2 + C'],
		['.intégrer cos(20°)', 'xcos(20°) + C'],
		// La condition que le calcul introduit reste dite
		['.intégrer x^a', '{x^{a+1}}/{a+1} + C (a ≠ -1)'],
		['.intégrer x^2 de 0 à 1', '1/3'],
		['.intégrer x^2 de 0 à a', '{1/3}a^3'],
		['.intégrer exp(-x^2) de 0 à 1', '≈ 0,7468']
	])('%s → %s', (line, expected) => {
		expect(last(line)).toBe(expected);
	});

	it('un refus ne change pas', () => {
		expect(last('.intégrer 1/(x^2-2)')).toBe('Je ne sais pas calculer cette intégrale');
	});
});
