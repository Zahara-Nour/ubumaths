/**
 * Détection de format : un nombre, une lettre ou `)` COLLÉ à une accolade
 * (`3{x^2}/(x^3-2)`) est de la syntaxe maison — c'est l'écriture de `toCustom`
 * pour 3 × x²/(x³ − 2), que la vue Graphe pose au registre (écart E100).
 *
 * Le parseur LaTeX refuse ce collage (« « { » inattendu ici ») ; le parseur
 * maison le lit. La règle passe avant les marques LaTeX : `3{x^{-1}}/(x-2)`
 * porte `^{` et reste de la syntaxe maison. Décision de David du 2026-12-05.
 */

import { describe, it, expect } from 'vitest';
import { detectInputFormat } from '../core/input-detector';
import { parse } from '../core/pipeline';
import { WebReplEngine } from '../web/web-repl-engine';
import { toCustom } from '../../custom-generator';
import { parseCustom } from '../../parser/custom';
import { evaluateNumeric } from '../../common/numeric';

describe('detectInputFormat — accolade collée à un nombre, une lettre ou `)`', () => {
	it.each([
		['3{x^2}/(x^3-2)', '3x^2/(x^3-2)'],
		['-3{x^2}/(x^3-2)', '-3x^2/(x^3-2)'],
		['x^2+3{x^2}/(x-1)', 'x^2+3x^2/(x-1)'],
		['3{x^{-1}}/(x-2)', '3x^(-1)/(x-2)'],
		['2{x+1}/3', '2(x+1)/3'],
		['(x+1){x^2}/3', '(x+1)x^2/3']
	])('%s : syntaxe maison, lue comme %s', (input, expected) => {
		expect(detectInputFormat(input).format).toBe('custom');
		const result = parse(input);
		expect(result.errors).toEqual([]);
		// même valeur en x = 3 que la lecture attendue (l'écriture varie selon l'arbre)
		const value = result.ast && evaluateNumeric(result.ast, 'x', 3);
		expect(value).toBeCloseTo(evaluateNumeric(parseCustom(expected), 'x', 3) ?? NaN, 12);
	});

	it.each([
		'\\frac{1}{2}',
		'\\frac 1{2}',
		'\\dfrac 1{x}',
		'\\sqrt{x}+1',
		'e^{x}',
		'x_{12}',
		'\\mathrm{km}',
		'\\left\\{1;2\\right\\}',
		'2\\cdot{x}',
		'0{,}5x+3=1',
		'{x^2}/(x^3-2)'
	])('%s : reste du LaTeX', (input) => {
		expect(detectInputFormat(input).format).toBe('latex');
	});
});

describe('E100 — la vue Graphe écrit au registre une ligne qu’il sait relire', () => {
	// `.integrate <toCustom(f)> de a à b` (C10b-3) : 3x^2/(x^3-2) s'écrit `3{x^2}/(x^3-2)`
	const integrate = (input: string) => {
		const result = new WebReplEngine().execute(
			`.integrate ${toCustom(parseCustom(input))} de 1 à 2`
		);
		return result.success ? 'ok' : result.error?.code;
	};

	it('3x^2/(x^3-2) : le pôle est dit, pas une ligne illisible', () => {
		expect(integrate('3x^2/(x^3-2)')).toBe('INTEGRAL_UNDEFINED');
	});

	it('témoin : x^2/(x^3-2), sans le facteur, dit le pôle', () => {
		expect(integrate('x^2/(x^3-2)')).toBe('INTEGRAL_UNDEFINED');
	});
});
