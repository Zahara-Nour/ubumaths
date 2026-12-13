/**
 * Des étapes pour les lignes que fabrique `.simplifier` sur une suite
 * (chantier fusion-moteurs, § 3.7 du journal, comportements validés par David
 * le 2026-12-13). Avant : zéro étape du moteur pédagogique, le repli
 * répondait sans rien expliquer. Entrées PARSÉES (les mêmes, fabriquées par la
 * session, sont dans `atelier/__tests__/simplifier-suites-etapes.test.ts`).
 *
 * 1. `(3(n+1) − 5)/(3n − 5)` (u_{n+1}/u_n, u(n) = 3n − 5) : on développe le
 *    numérateur, on réduit ; le quotient n'est pas touché autrement.
 * 2. `1 − 1/(n+1) − (1 − 1/n)` (u_{n+1} − u_n, u(n) = 1 − 1/n) : on enlève la
 *    parenthèse, les 1 s'annulent, puis le même dénominateur (en produit).
 * 3. `4 − 3 × 0,8^{n+1} − (4 − 3 × 0,8ⁿ)` : on enlève la parenthèse, les 4
 *    s'annulent, et on s'arrête (`auto` ne factorise pas, ADR 0007).
 *
 * Et sans étape, l'expression écrite garde l'ordre tapé de ses termes
 * (`writtenKeepingDomain`) : `tidy` rangeait `− 1/(n+1)` à la fin (un terme
 * à somme passe derrière les autres, puis degré décroissant, `tidy/order.ts`).
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { divide, subtract } from '../../factory';
import { substitute } from '../../eval/substitute';
import type { MathNode } from '../../types';
import { simplifiedKeepingDomain, writtenKeepingDomain } from '../keep-domain';

/**
 * Le terme de rang `rank` d'une suite explicite, fabriqué comme la session le
 * fait (`withSessionFunctions` : la formule, n remplacé, sans nœud de
 * parenthèse) : `u(n) = 3n − 5`, rang `n + 1` → `3·(n+1) − 5`, somme nue.
 */
function term(formula: string, rank: string): MathNode {
	return substitute(parseLatex(formula), { n: parseLatex(rank) }, { maxIterations: 1 });
}

/** `u_{n+1} − u_n` et `u_{n+1}/u_n`, tels que la session les fabrique. */
const difference = (formula: string) => subtract(term(formula, 'n+1'), term(formula, 'n'));
const ratio = (formula: string) => divide(term(formula, 'n+1'), term(formula, 'n'), 'fraction');

/** La réponse de `.simplifier` (domaine gardé), ses règles et ses images. */
function kept(
	input: string | MathNode
): { answer: string; rules: string[]; images: string[] } | null {
	const simplified = simplifiedKeepingDomain(typeof input === 'string' ? parseLatex(input) : input);
	if (simplified === null) return null;
	const { steps } = simplified.domain.kept;
	return {
		answer: toLatex(simplified.answer),
		rules: steps.map((step) => step.rule),
		images: steps.map((step) => toLatex(step.globalAfter ?? step.after))
	};
}

describe('1 — le numérateur d’un quotient se développe, le quotient reste', () => {
	it.each([
		['\\frac{3(n+1)-5}{3n-5}', '\\dfrac{3 n - 2}{3 n - 5}'],
		['\\frac{2(n+1)+7}{2n+7}', '\\dfrac{2 n + 9}{2 n + 7}'],
		['\\frac{5(n+1)-2}{5n-2}', '\\dfrac{5 n + 3}{5 n - 2}']
	])('%s → %s, avec étapes', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toContain('expand-distribute-factor');
	});

	it('(3(n+1) − 5)/(3n − 5) : on distribue, puis on réduit, sous la barre inchangée', () => {
		const result = kept('\\frac{3(n+1)-5}{3n-5}');
		expect(result?.images).toEqual(['\\dfrac{3 n + 3 - 5}{3 n - 5}', '\\dfrac{3 n - 2}{3 n - 5}']);
	});

	it('le dénominateur aussi, s’il a une parenthèse à développer', () => {
		expect(kept('\\frac{3n-5}{3(n-1)-5}')?.answer).toBe('\\dfrac{3 n - 5}{3 n - 8}');
	});

	it('rien à développer : le quotient reste sans étape', () => {
		expect(kept('\\frac{3n-2}{3n-5}')).toBeNull();
	});
});

describe('2 — u_{n+1} − u_n d’une suite en 1/n', () => {
	it.each([
		['1-\\frac{1}{n+1}-\\left(1-\\frac{1}{n}\\right)', '\\dfrac{1}{n \\left( n + 1 \\right)}'],
		['2-\\frac{1}{n+1}-\\left(2-\\frac{1}{n}\\right)', '\\dfrac{1}{n \\left( n + 1 \\right)}']
	])('%s → %s', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		expect(result?.rules[0]).toBe('expand-remove-parentheses');
		expect(result?.rules).toContain('same-denominator-merge');
	});

	it('on enlève la parenthèse, les 1 s’annulent, puis le même dénominateur', () => {
		const result = kept('1-\\frac{1}{n+1}-\\left(1-\\frac{1}{n}\\right)');
		expect(result?.images[0]).toBe('1 - \\dfrac{1}{n + 1} - 1 + \\dfrac{1}{n}');
		expect(result?.images[1]).toBe('\\dfrac{1}{n} - \\dfrac{1}{n + 1}');
	});

	it('sans 1 qui s’annule, développer allonge : 1/(n+1) − (1 − 1/n) reste', () => {
		// Développé, `1/(n+1) − 1 + 1/n` a un terme de plus (revue fusion-moteurs)
		expect(kept('\\frac{1}{n+1}-\\left(1-\\frac{1}{n}\\right)')).toBeNull();
	});

	it('une racine d’une somme à développer ne se rédige toujours pas', () => {
		expect(kept('\\sqrt{2(x+1)}-(x-1)')).toBeNull();
	});
});

describe('3 — u_{n+1} − u_n d’une suite géométrique décalée', () => {
	it.each([
		[
			'4-3\\times0.8^{n+1}-\\left(4-3\\times0.8^n\\right)',
			'3 \\times 0.8^n - 3 \\times 0.8^{n + 1}'
		],
		[
			'5+2\\times0.9^{n+1}-\\left(5+2\\times0.9^n\\right)',
			'2 \\times 0.9^{n + 1} - 2 \\times 0.9^n'
		]
	])('%s → %s, sans factoriser', (input, answer) => {
		const result = kept(input);
		expect(result?.answer).toBe(answer);
		// `5 + 2 × 0,9ⁿ` est d'abord rangé `2 × 0,9ⁿ + 5` par `tidy` (une étape d'ordre)
		expect(result?.rules).toContain('expand-remove-parentheses');
		expect(result?.answer).not.toContain('0.6');
		expect(result?.answer).not.toContain('0.2');
	});
});

describe('les mêmes lignes fabriquées par la session (sans nœud de parenthèse)', () => {
	it.each([
		['3n-5', '\\dfrac{3 n - 2}{3 n - 5}'],
		['2n+7', '\\dfrac{2 n + 9}{2 n + 7}']
	])('u(n) = %s, u_{n+1}/u_n → %s', (formula, answer) => {
		const result = kept(ratio(formula));
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toContain('expand-distribute-factor');
	});

	it.each(['1-\\frac{1}{n}', '2-\\frac{1}{n}'])('u(n) = %s, u_{n+1} − u_n', (formula) => {
		const result = kept(difference(formula));
		expect(result?.answer).toBe('\\dfrac{1}{n \\left( n + 1 \\right)}');
		expect(result?.rules[0]).toBe('expand-remove-parentheses');
		expect(result?.rules).toContain('same-denominator-merge');
	});

	it.each([
		['4-3\\times0{,}8^n', '3 \\times 0.8^n - 3 \\times 0.8^{n + 1}'],
		['5+2\\times0{,}9^n', '2 \\times 0.9^{n + 1} - 2 \\times 0.9^n']
	])('u(n) = %s, u_{n+1} − u_n → %s', (formula, answer) => {
		const result = kept(difference(formula));
		expect(result?.answer).toBe(answer);
		expect(result?.rules).toContain('expand-remove-parentheses');
	});
});

describe('sans étape, l’expression écrite garde l’ordre tapé des termes', () => {
	it.each([
		[
			'1-\\frac{1}{n+1}-\\left(1-\\frac{1}{n}\\right)',
			'1 - \\dfrac{1}{n + 1} - \\left( 1 - \\dfrac{1}{n} \\right)'
		],
		['5+x', '5 + x'],
		['\\frac{1}{x+1}+x^2', '\\dfrac{1}{x + 1} + x^2']
	])('%s s’écrit %s', (input, written) => {
		expect(toLatex(writtenKeepingDomain(parseLatex(input)))).toBe(written);
	});
});
