/**
 * Bloc ```courbe — bornes à virgule décimale (D40, tranché le 2026-11-24) :
 * `x: -2,5 ; 3` est lu -2.5 et 3, puisque le point-virgule sépare les bornes.
 */
import { describe, it, expect } from 'vitest';
import { parseCourbeContent } from '../../parser/courbe-parser';

describe('courbe — bornes à virgule (D40)', () => {
	it('x: -2,5 ; 3 et y: -1,5 ; 4,25 sont acceptés', () => {
		const node = parseCourbeContent('x: -2,5 ; 3\ny: -1,5 ; 4,25\nf(x) = x');
		expect(node.errors ?? []).toEqual([]);
		expect(node.spec?.window).toMatchObject({ xMin: -2.5, xMax: 3, yMin: -1.5, yMax: 4.25 });
	});

	it('droite: 1,5 ; 3 est lue 1.5 et 3', () => {
		const ok = parseCourbeContent('x: -4 ; 6\ny: -8 ; 12\nf(x) = x\ndroite: 1,5 ; 3');
		const ko = parseCourbeContent('x: -4 ; 6\ny: -8 ; 12\nf(x) = x\ndroite: 1.5 ; 3');
		const messages = (node: typeof ok) => (node.errors ?? []).map((e) => e.message);
		expect(messages(ok)).toEqual(messages(ko));
		expect(messages(ok).join()).not.toMatch(/attend deux valeurs/);
	});

	it('sans point-virgule, la virgule ne sépare toujours pas les bornes', () => {
		const node = parseCourbeContent('x: -2,5\ny: -1 ; 4\nf(x) = x');
		expect(JSON.stringify(node)).toMatch(/attend deux valeurs séparées par « ; »/);
	});
});
