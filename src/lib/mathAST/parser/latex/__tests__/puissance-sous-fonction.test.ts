/**
 * Fonction écrite sans parenthèses : la puissance qui suit porte sur l'argument (écart V39).
 *
 * `\ln 5^2` se lit ln(5²), comme dans les manuels, et non (ln 5)². Décision de David du
 * 2026-11-03 pour `ln`, étendue le 2026-11-27 à toutes les fonctions nommées (`\sin x^2` =
 * sin(x²), `\cos 60^\circ` = cos(60°)). Des accolades ne changent rien (`\ln{5}^2` s'affiche
 * comme `\ln 5^2`) ; avec des parenthèses écrites, `\ln(5)^2` reste (ln 5)².
 *
 * Les deux parseurs doivent lire pareil : chaque cas passe par les deux.
 */

import { describe, it, expect } from 'vitest';
import { parsePratt } from '../parser-pratt';
import { parseRD } from '../parser-rd';
import { parseLatex } from '../../index';
import { toLatex } from '../../../latex-generator';

const PARSERS = [
	['Pratt', parsePratt],
	['RD', parseRD]
] as const;

/** L'écriture explicite (parenthèses partout) de ce que le parseur a lu. */
const UNDER_THE_FUNCTION: [source: string, read: string][] = [
	['\\ln 5^2', '\\ln\\left( 5^2 \\right)'],
	['\\ln5^2', '\\ln\\left( 5^2 \\right)'],
	['\\ln x^2', '\\ln\\left( x^2 \\right)'],
	['\\ln q^n', '\\ln\\left( q^n \\right)'],
	['\\ln e^{2x}', '\\ln\\left( \\exponentialE^{2 x} \\right)'],
	['\\log 10^{-3}', '\\log\\left( 10^{-3} \\right)'],
	['\\log_2 8^2', '\\log_2\\left( 8^2 \\right)'],
	['\\sin x^2', '\\sin\\left( x^2 \\right)'],
	['\\cos x^2', '\\cos\\left( x^2 \\right)'],
	['\\tan \\alpha^2', '\\tan\\left( \\alpha^2 \\right)'],
	['\\exp x^2', '\\exp\\left( x^2 \\right)'],
	['\\ln \\pi^2', '\\ln\\left( \\pi^2 \\right)'],
	['\\sin^2 x^3', '\\sin^2\\left( x^3 \\right)'],
	['2\\ln 3^2', '2 \\ln\\left( 3^2 \\right)'],
	['\\ln 5^2+1', '\\ln\\left( 5^2 \\right) + 1'],
	['\\ln 5^2x', '\\ln\\left( 5^2 \\right) x'],
	['\\cos 60^\\circ', '\\cos\\left( 60^\\circ \\right)'],
	// Accolades : invisibles à l'affichage, donc lues comme sans rien
	['\\ln{5}^2', '\\ln\\left( 5^2 \\right)'],
	['\\ln {-3}^2', '\\ln\\left( \\left( -3 \\right)^2 \\right)'],
	// Exposant négatif : sin(x⁻¹) ; la réciproque s'écrit `\sin^{-1} x`
	['\\sin x^{-1}', '\\sin\\left( x^{-1} \\right)'],
	['\\ln x^{-2}+1', '\\ln\\left( x^{-2} \\right) + 1'],
	['\\ln\\ln x^2', '\\ln\\left( \\ln\\left( x^2 \\right) \\right)']
];

/** Parenthèses écrites, ou pas de puissance sur l'argument : la lecture d'avant, inchangée. */
const UNCHANGED: [source: string, read: string][] = [
	['\\ln(5)^2', '\\left( \\ln\\left( 5 \\right) \\right)^2'],
	['\\ln\\left(5\\right)^2', '\\left( \\ln\\left( 5 \\right) \\right)^2'],
	['\\sin(x)^2', '\\sin\\left( x \\right)^2'],
	['\\sin^2 x', '\\sin^2\\left( x \\right)'],
	['\\ln 2x^2', '\\ln\\left( 2 \\right) x^2'],
	['\\ln 5', '\\ln\\left( 5 \\right)'],
	['\\sqrt 5^2', '\\sqrt{5}^2'],
	['x^2', 'x^2']
];

describe.each(PARSERS)('V39, parseur %s : puissance sous la fonction', (_name, parse) => {
	it.each(UNDER_THE_FUNCTION)('%s se lit %s', (source, read) => {
		expect(toLatex(parse(source))).toBe(read);
	});

	it.each(UNCHANGED)('%s reste %s', (source, read) => {
		expect(toLatex(parse(source))).toBe(read);
	});

	it('l’argument de \\ln 5^2 est une puissance, le ln est en tête', () => {
		const node = parse('\\ln 5^2');

		expect(node.type).toBe('function');
		if (node.type !== 'function') return;
		expect(node.name).toBe('ln');
		expect(node.args[0]?.type).toBe('superscript');
	});

	it('la couleur de l’argument suit : \\ln \\textcolor{red}{5}^2 est ln(5²)', () => {
		const node = parse('\\ln \\textcolor{red}{5}^2');

		expect(node.type).toBe('function');
		if (node.type !== 'function') return;
		expect(node.args[0]?.type).toBe('superscript');
	});

	it('deux exposants de suite restent refusés', () => {
		expect(() => parse('\\ln 5^2^3')).toThrow(/Two exponents in a row/);
	});
});

describe('V39, entrée de prod parseLatex', () => {
	it.each(['pratt', 'rd'] as const)('parseur %s : \\ln 5^2 est ln(5²)', (parser) => {
		expect(toLatex(parseLatex('\\ln 5^2', { parser }))).toBe('\\ln\\left( 5^2 \\right)');
	});
});

/**
 * Même règle pour l'indice et la factorielle (écarts L138, L139) : `\ln x!` est ln(x!),
 * `\ln u_n` est ln(uₙ), comme `\ln x^2` est ln(x²). Lecture comparée à l'écriture avec
 * parenthèses autour de l'argument, lue par le même parseur.
 */
const SUFFIX_UNDER_THE_FUNCTION: [source: string, explicit: string][] = [
	['\\ln x!', '\\ln(x!)'],
	['\\ln 3!', '\\ln(3!)'],
	['\\ln x^2!', '\\ln(x^2!)'],
	['\\ln u_n', '\\ln(u_n)'],
	['\\ln u_{n+1}', '\\ln(u_{n+1})'],
	['\\ln u_n^2', '\\ln(u_n^2)'],
	['\\ln x^2_1', '\\ln(x^2_1)'],
	['3\\ln u_n+1', '3\\ln(u_n)+1'],
	['\\sin x!', '\\sin(x!)'],
	['\\sin x_1', '\\sin(x_1)']
];

/** Parenthèses ou racine écrites : la lecture d'avant, inchangée. */
const SUFFIX_UNCHANGED: [source: string, read: string][] = [
	['\\ln(x)!', '\\ln\\left( x \\right)!'],
	['(\\ln x)!', '\\ln\\left( x \\right)!'],
	['\\ln(u)_n', '\\ln\\left( u \\right)_n'],
	['\\sqrt{x}!', '\\sqrt{x}!']
];

describe.each(PARSERS)(
	'L138-L139, parseur %s : indice et factorielle sous la fonction',
	(_name, parse) => {
		it.each(SUFFIX_UNDER_THE_FUNCTION)('%s se lit %s', (source, explicit) => {
			expect(toLatex(parse(source))).toBe(toLatex(parse(explicit)));
		});

		it.each(SUFFIX_UNCHANGED)('%s reste %s', (source, read) => {
			expect(toLatex(parse(source))).toBe(read);
		});

		it('\\ln x! a le ln en tête et la factorielle dessous', () => {
			const node = parse('\\ln x!');

			expect(node.type).toBe('function');
			if (node.type !== 'function') return;
			expect(node.name).toBe('ln');
			const arg = node.args[0];
			expect(arg?.type === 'function' && arg.name).toBe('factorial');
		});

		it('\\ln u_n a le ln en tête et l’indice dessous', () => {
			const node = parse('\\ln u_n');

			expect(node.type).toBe('function');
			if (node.type !== 'function') return;
			expect(node.args[0]?.type).toBe('subscript');
		});

		it.each(['(\\ln x)!', '\\ln(x)!'])('%s garde la factorielle en tête', (source) => {
			const node = parse(source);

			expect(node.type === 'function' && node.name).toBe('factorial');
		});

		it('double factorielle sous la fonction refusée', () => {
			expect(() => parse('\\ln x!!')).toThrow();
		});
	}
);
