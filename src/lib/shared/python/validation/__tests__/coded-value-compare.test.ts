import { describe, it, expect } from 'vitest';
import { codedValuesMatch } from '../coded-value-compare';

const i = (n: number | string) => ['i', String(n)];
const f = (repr: string) => ['f', repr];
const s = (texte: string) => ['s', texte];
const l = (...xs: unknown[]) => ['l', xs];
const e = (...xs: unknown[]) => ['e', xs];
const d = (...xs: [unknown, unknown][]) => ['d', xs];

describe('codedValuesMatch', () => {
	it('nombres : entier et flottant égaux, tolérance absolue et relative', () => {
		expect(codedValuesMatch(i(1), f('1.0'))).toBe(true);
		expect(codedValuesMatch(f('0.30000000000000004'), f('0.3'))).toBe(false);
		expect(codedValuesMatch(f('0.30000000000000004'), f('0.3'), { eps_abs: 1e-9 })).toBe(true);
		expect(codedValuesMatch(f('1001.0'), i(1000), { eps_rel: 0.01 })).toBe(true);
		expect(codedValuesMatch(i(2), i(1))).toBe(false);
	});

	it('grands entiers : exacts sans tolérance', () => {
		const grand = '15511210043330985984000000';
		expect(codedValuesMatch(i(grand), i(grand))).toBe(true);
		expect(codedValuesMatch(i(grand), i('15511210043330985984000001'))).toBe(false);
		expect(codedValuesMatch(i('1' + '0'.repeat(400)), i(1), { eps_rel: 0.1 })).toBe(false);
		const enorme = (chiffre: string) => i(chiffre + '0'.repeat(308));
		expect(codedValuesMatch(enorme('2'), enorme('1'), { eps_rel: 0.1 })).toBe(false);
	});

	it('nan et infini', () => {
		expect(codedValuesMatch(f('nan'), f('nan'), { eps_abs: 1 })).toBe(false);
		expect(codedValuesMatch(f('inf'), i(5), { eps_rel: 0.1 })).toBe(false);
	});

	it('booléens : True == 1, sans tolérance', () => {
		expect(codedValuesMatch(['b', true], i(1))).toBe(true);
		expect(codedValuesMatch(['b', false], i(1), { eps_abs: 5 })).toBe(false);
		expect(codedValuesMatch(['b', true], ['b', true])).toBe(true);
	});

	it('texte, None, objets', () => {
		expect(codedValuesMatch(s('25'), i(25))).toBe(false);
		expect(codedValuesMatch(s('n:1'), i(1))).toBe(false);
		expect(codedValuesMatch(['n'], ['n'])).toBe(true);
		expect(codedValuesMatch(['n'], i(0))).toBe(false);
		expect(codedValuesMatch(['o', 'Fraction', 'F(1, 3)'], ['o', 'Fraction', 'F(1, 3)'])).toBe(true);
		expect(codedValuesMatch(['c', '2.0', '0.0'], i(2))).toBe(true);
	});

	it('listes, avec tolérance dans les éléments ; tableau ≠ liste', () => {
		expect(codedValuesMatch(l(i(1), f('0.1')), l(i(1), f('0.2')), { eps_abs: 0.5 })).toBe(true);
		expect(codedValuesMatch(l(i(1)), l(i(1), i(2)))).toBe(false);
		expect(codedValuesMatch(['a', [i(1)]], l(i(1)))).toBe(false);
	});

	it('ensembles et dictionnaires : sans ordre, clés typées', () => {
		expect(codedValuesMatch(e(i(1), i(2)), e(i(2), f('1.0')))).toBe(true);
		expect(codedValuesMatch(e(i(1)), l(i(1)))).toBe(false);
		expect(codedValuesMatch(d([i(1), s('a')], [i(2), i(3)]), d([i(2), i(3)], [i(1), s('a')]))).toBe(
			true
		);
		expect(codedValuesMatch(d([i(1), s('a')]), d([s('1'), s('a')]))).toBe(false);
	});

	it('code mal formé : faux, sans lever', () => {
		for (const faux of [null, 3, [], ['i', 'abc'], ['l', 3], ['d', [1]], { a: 1 }]) {
			expect(codedValuesMatch(faux, i(0))).toBe(false);
			expect(codedValuesMatch(faux, l())).toBe(false);
			expect(codedValuesMatch(faux, d())).toBe(false);
		}
	});
});
