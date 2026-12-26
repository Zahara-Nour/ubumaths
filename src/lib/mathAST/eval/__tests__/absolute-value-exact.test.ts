/** |a| d'une constante irrationnelle : `a` ou `−a`, jamais la fraction d'un flottant (V397). */

import { describe, it, expect } from 'vitest';
import type { MathNode } from '../../types';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import { evaluate, guaranteedSign } from '../evaluate';
import { exactValueToShow } from '../exact-value';

function read(input: string): MathNode {
	const { ast } = parse(input);
	if (!ast) throw new Error(`illisible : ${input}`);
	return ast;
}

function shown(input: string): string {
	const source = read(input);
	const result = evaluate(source, { mode: 'exact' });
	if (result.status !== 'value') throw new Error(`pas de valeur : ${input}`);
	return toCustom(exactValueToShow(result.node, { source }));
}

describe('valeur absolue exacte', () => {
	it.each([
		['e^(-|1/e-3|)', 'e^{1/e-3}'],
		['e^(|sqrt(2)-2|)', 'e^{2-sqrt(2)}'],
		['e^(-|1/2-3|)', 'e^{-5/2}'],
		['|3-5|', '2'],
		['e^(|sqrt(8)-2sqrt(2)|)', '1'],
		['cos(|2-π|)', '-cos(2)'],
		// Un entier flottant n'est pas la valeur exacte
		['|e^40|', 'e^40']
	])('%s → %s', (input, expected) => {
		expect(shown(input)).toBe(expected);
	});

	it('guaranteedSign : tranché, ou null', () => {
		expect(guaranteedSign(read('1/e-3'))).toBe(-1);
		expect(guaranteedSign(read('sqrt(2)-1'))).toBe(1);
		expect(guaranteedSign(read('x'))).toBeNull();
	});
});
