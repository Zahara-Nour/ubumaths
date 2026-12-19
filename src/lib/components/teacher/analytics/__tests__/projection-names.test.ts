import { describe, it, expect } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { projectionName, projectionNumbers, sortByProjection } from '../projection-names.ts';

const G = lore.entities.student;

/** Tirage fixe : toujours la première place restante (mélange de Fisher-Yates) */
const alwaysZero = () => 0;
/** Tirage fixe : toujours la dernière place restante, donc aucun échange */
const alwaysLast = () => 0.999;

describe('projection-names (V298)', () => {
	it('chaque élève reçoit un numéro distinct de 1 à n', () => {
		const numbers = projectionNumbers(['a', 'b', 'c', 'd']);
		expect([...numbers.values()].sort((a, b) => a - b)).toEqual([1, 2, 3, 4]);
		expect([...numbers.keys()].sort()).toEqual(['a', 'b', 'c', 'd']);
	});

	it('les numéros sont tirés au hasard, pas dans l’ordre de la liste', () => {
		const numbers = projectionNumbers(['a', 'b', 'c'], alwaysZero);
		// a, b, c → échange des places 3 et 1 (c, b, a), puis 2 et 1 (b, c, a)
		expect(projectionName(numbers, 'b', 0)).toBe(`${G} 1`);
		expect(projectionName(numbers, 'c', 0)).toBe(`${G} 2`);
		expect(projectionName(numbers, 'a', 0)).toBe(`${G} 3`);
	});

	it('tirage sans échange : l’ordre de la liste', () => {
		const numbers = projectionNumbers(['a', 'b', 'c'], alwaysLast);
		expect(projectionName(numbers, 'a', 9)).toBe(`${G} 1`);
	});

	it('élève absent de la liste : sans numéro', () => {
		expect(projectionName(projectionNumbers(['a']), 'z', 0)).toBe(`${G} ?`);
	});

	it('sans numéros de page : la place dans le bloc', () => {
		expect(projectionName(undefined, 'a', 2)).toBe(`${G} 3`);
	});

	it('range les lignes par numéro, les élèves sans numéro à la fin', () => {
		const numbers = new Map([
			['a', 2],
			['b', 1]
		]);
		const rows = [{ id: 'z' }, { id: 'a' }, { id: 'b' }];
		expect(sortByProjection(rows, (r) => r.id, numbers).map((r) => r.id)).toEqual(['b', 'a', 'z']);
		// Sans numéros : ordre inchangé, liste d'origine intacte
		expect(sortByProjection(rows, (r) => r.id, undefined).map((r) => r.id)).toEqual([
			'z',
			'a',
			'b'
		]);
		expect(rows.map((r) => r.id)).toEqual(['z', 'a', 'b']);
	});
});
