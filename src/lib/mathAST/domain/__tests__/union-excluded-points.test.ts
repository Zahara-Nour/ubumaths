/** Union : un point exclu d'un ensemble, absent de l'autre, reste exclu (écart V398). */

import { describe, it, expect } from 'vitest';
import { containsValue, excludePoints, union } from '../algebra';
import {
	greaterThanInterval,
	greaterThanOrEqualInterval,
	intervalDomain,
	lessThanInterval,
	UNIVERSAL_SET
} from '../factory';
import { number } from '../../factory';

const zero = number('0');
const one = number('1');
const belowOne = intervalDomain([lessThanInterval(one)]);
const aboveOne = intervalDomain([greaterThanInterval(one)]);

describe('union et points exclus', () => {
	it('0 exclu à gauche, hors de l’ensemble de droite : reste exclu, dans les deux sens', () => {
		const left = excludePoints(belowOne, [zero]);
		for (const result of [union(left, aboveOne), union(aboveOne, left)]) {
			expect(containsValue(result, 0)).toBe(false);
			expect(containsValue(result, 1)).toBe(false);
			expect(containsValue(result, -1)).toBe(true);
			expect(containsValue(result, 2)).toBe(true);
		}
	});

	it('exclu d’un côté, présent de l’autre : dans l’union', () => {
		expect(containsValue(union(excludePoints(UNIVERSAL_SET, [zero]), belowOne), 0)).toBe(true);
	});

	it('exclu des deux côtés : exclu une seule fois', () => {
		const punctured = excludePoints(UNIVERSAL_SET, [zero]);
		const result = union(punctured, punctured);
		expect(containsValue(result, 0)).toBe(false);
		expect(result.kind === 'interval_set' && result.excludedPoints?.length).toBe(1);
	});

	it('à une borne : fermée, le point est repris ; ouverte, il reste exclu', () => {
		const withoutOne = excludePoints(UNIVERSAL_SET, [one]);
		const fromOne = intervalDomain([greaterThanOrEqualInterval(one)]);
		expect(containsValue(union(withoutOne, fromOne), 1)).toBe(true);
		expect(containsValue(union(withoutOne, aboveOne), 1)).toBe(false);
	});
});
