/**
 * V225 : `round(x)` arrondit la moitié loin de zéro sur tous les chemins —
 * `normalize` (l'Atelier), `evaluate`, la partie entière sûre, l'encadrement et le
 * calcul compilé. Avant, les quatre derniers envoyaient la moitié vers +∞
 * (`round(-2,5)` = −2 là où l'Atelier répondait −3). Phase 0 de David, 2026-12-07.
 */

import { describe, it, expect } from 'vitest';
import { evaluateNodeToRational, sureIntegerPart } from '../evaluate';
import { encloseNode } from '../enclosure/enclosure';
import { compile } from '../compile';
import { parseCustom } from '../../parser/custom';
import { normalize } from '../../normal/normalize';
import { denormalize } from '../../normal/denormalize';
import { toCustom } from '../../index';
import { getDomainViolations } from '../../domain/validate';

const CASES: readonly (readonly [string, number])[] = [
	['-5/2', -3],
	['5/2', 3],
	['-1/2', -1],
	['-7/2', -4],
	['-12/5', -2],
	['13/5', 3]
];

function valueOf(expression: string): number {
	const r = evaluateNodeToRational(parseCustom(expression));
	return Number(r.n) / Number(r.d);
}

describe('V225 : round, la moitié loin de zéro', () => {
	it.each(CASES)('evaluate : round(%s) = %d', (argument, expected) => {
		expect(valueOf(`round(${argument})`)).toBe(expected);
	});

	it.each(CASES)('sureIntegerPart : round(%s) = %d', (argument, expected) => {
		expect(sureIntegerPart('round', parseCustom(argument))).toBe(BigInt(expected));
	});

	it.each(CASES)('encadrement : round(%s) = %d', (argument, expected) => {
		const box = encloseNode(parseCustom(`round(${argument})`), {
			p: 256,
			deadline: Number.POSITIVE_INFINITY
		});
		expect(box === null ? null : Number(box.lo.m) * 2 ** box.lo.e).toBe(expected);
	});

	it.each(CASES)('compilé : round(%s) = %d', (argument, expected) => {
		expect(compile(parseCustom('round(x)'))({ x: valueOf(argument) })).toBe(expected);
	});

	it.each(CASES)('normalize : round(%s) = %d', (argument, expected) => {
		expect(toCustom(denormalize(normalize(parseCustom(`round(${argument})`))))).toBe(
			String(expected)
		);
	});

	it('domaine : 1/(round(x)+3) interdit en x = −2,5, pas en x = −3,5', () => {
		const expression = parseCustom('1/(round(x)+3)');
		expect(getDomainViolations(expression, { x: -2.5 })).not.toHaveLength(0);
		expect(getDomainViolations(expression, { x: -3.5 })).toHaveLength(0);
	});
});
