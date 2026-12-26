/**
 * `unitTestValuesMatch` — mêmes verdicts que l'ancienne `_chiphre_compare`
 * Python (L209 : la comparaison quitte l'interpréteur de l'élève).
 */
import { describe, expect, it } from 'vitest';
import { unitTestValuesMatch } from '../unit-test-compare.ts';

describe('unitTestValuesMatch', () => {
	it('nombres : égalité exacte sans tolérance, 2.0 vaut 2', () => {
		expect(unitTestValuesMatch(9, 9)).toBe(true);
		expect(unitTestValuesMatch(2.0, 2)).toBe(true);
		expect(unitTestValuesMatch(0.1 + 0.2, 0.3)).toBe(false);
	});

	it('nombres : tolérance absolue et relative', () => {
		expect(unitTestValuesMatch(0.1 + 0.2, 0.3, { eps_abs: 1e-9 })).toBe(true);
		expect(unitTestValuesMatch(1000.5, 1000, { eps_rel: 1e-3 })).toBe(true);
		expect(unitTestValuesMatch(1002, 1000, { eps_rel: 1e-3 })).toBe(false);
	});

	it('booléens : jamais dans la branche des tolérances, mais True == 1 comme en Python', () => {
		expect(unitTestValuesMatch(true, true)).toBe(true);
		expect(unitTestValuesMatch(true, false)).toBe(false);
		expect(unitTestValuesMatch(true, 1)).toBe(true);
		expect(unitTestValuesMatch(false, 0)).toBe(true);
		expect(unitTestValuesMatch(true, 2)).toBe(false);
		expect(unitTestValuesMatch(true, 1.0005, { eps_abs: 0.01 })).toBe(false);
	});

	it('listes (et tuples) : longueur puis éléments', () => {
		expect(unitTestValuesMatch([1, [2, 3]], [1, [2, 3]])).toBe(true);
		expect(unitTestValuesMatch([1, 2], [1, 2, 3])).toBe(false);
		expect(unitTestValuesMatch([0.30000000000000004], [0.3], { eps_abs: 1e-9 })).toBe(true);
	});

	it('dictionnaires : mêmes clés, valeurs comparées', () => {
		expect(unitTestValuesMatch({ a: 1, b: [2] }, { b: [2], a: 1 })).toBe(true);
		expect(unitTestValuesMatch({ a: 1 }, { a: 1, b: 2 })).toBe(false);
		expect(unitTestValuesMatch({ a: 1, c: 2 }, { a: 1, b: 2 })).toBe(false);
	});

	it('types différents, chaînes, None', () => {
		expect(unitTestValuesMatch('9', 9)).toBe(false);
		expect(unitTestValuesMatch([9], 9)).toBe(false);
		expect(unitTestValuesMatch({}, [])).toBe(false);
		expect(unitTestValuesMatch('abc', 'abc')).toBe(true);
		expect(unitTestValuesMatch(null, null)).toBe(true);
		expect(unitTestValuesMatch(null, 0)).toBe(false);
	});
});
