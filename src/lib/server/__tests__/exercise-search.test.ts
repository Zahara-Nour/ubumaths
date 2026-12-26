import { describe, it, expect } from 'vitest';
import { foldForSearch, searchTextPattern } from '#lib/server/exercise-search.ts';

describe('foldForSearch — pendant de public.search_fold (L222)', () => {
	it('retire accents et majuscules', () => {
		expect(foldForSearch('Équation du Second Degré')).toBe('equation du second degre');
		expect(foldForSearch('ÇA, NOËL, où, Ÿ')).toBe('ca, noel, ou, y');
	});

	it('garde ^, ` et · : « x^2 » reste « x^2 »', () => {
		expect(foldForSearch('Dériver x^2 · `a`')).toBe('deriver x^2 · `a`');
	});

	it('déplie œ et æ', () => {
		expect(foldForSearch('Cœur et ÆTHER')).toBe('coeur et aether');
	});
});

describe('searchTextPattern', () => {
	it('« contient », replié et sans espaces autour', () => {
		expect(searchTextPattern('  Pythag ')).toBe('%pythag%');
	});

	it('%, _ et \\ cherchés tels quels', () => {
		expect(searchTextPattern('100 %')).toBe('%100 \\%%');
		expect(searchTextPattern('a_b\\c')).toBe('%a\\_b\\\\c%');
	});
});
