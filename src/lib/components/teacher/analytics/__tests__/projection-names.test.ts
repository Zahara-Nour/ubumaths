import { describe, it, expect } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { projectionName, projectionNumbers } from '../projection-names.ts';

const G = lore.entities.student;

describe('projection-names (V298)', () => {
	it('numérote dans l’ordre de la liste, à partir de 1', () => {
		const numbers = projectionNumbers(['a', 'b', 'c']);
		expect(projectionName(numbers, 'a', 7)).toBe(`${G} 1`);
		expect(projectionName(numbers, 'c', 0)).toBe(`${G} 3`);
	});

	it('le numéro ne dépend pas de la place dans le bloc', () => {
		const numbers = projectionNumbers(['a', 'b']);
		expect(projectionName(numbers, 'b', 0)).toBe(`${G} 2`);
	});

	it('élève absent de la liste : sans numéro', () => {
		expect(projectionName(projectionNumbers(['a']), 'z', 0)).toBe(`${G} ?`);
	});

	it('sans numéros de page : la place dans le bloc', () => {
		expect(projectionName(undefined, 'a', 2)).toBe(`${G} 3`);
	});
});
