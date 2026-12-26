import { describe, expect, it } from 'vitest';
import { initialClassTab } from '../initial-class-tab.ts';

const A = '11111111-1111-4111-8111-111111111111';
const B = '22222222-2222-4222-8222-222222222222';

describe('initialClassTab', () => {
	it('ouvre la classe demandée par ?classe= quand elle est dans la liste', () => {
		expect(initialClassTab([A, B], B)).toBe(B);
	});

	it('ouvre la première classe sans paramètre', () => {
		expect(initialClassTab([A, B], null)).toBe(A);
	});

	it('ouvre la première classe quand la classe demandée est absente de la liste', () => {
		expect(initialClassTab([A, B], '33333333-3333-4333-8333-333333333333')).toBe(A);
		expect(initialClassTab([A, B], 'pas-un-uuid')).toBe(A);
	});

	it('ne rend rien sans classe', () => {
		expect(initialClassTab([], B)).toBeUndefined();
	});
});
