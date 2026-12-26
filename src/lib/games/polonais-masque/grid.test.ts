import { describe, expect, it } from 'vitest';

import { drawGrid, drawSecrets, GRID_SIZE } from './grid.ts';

// Générateur pseudo-aléatoire déterministe (mulberry32) pour les tests
function seeded(seed: number): () => number {
	let a = seed;
	return () => {
		a = (a + 0x6d2b79f5) | 0;
		let t = Math.imul(a ^ (a >>> 15), 1 | a);
		t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
}

describe('drawGrid', () => {
	it('tire 24 entiers distincts entre 2 et 99', () => {
		for (let seed = 1; seed <= 50; seed++) {
			const grid = drawGrid(seeded(seed));
			expect(grid).toHaveLength(GRID_SIZE);
			expect(new Set(grid).size).toBe(GRID_SIZE);
			for (const n of grid) {
				expect(Number.isInteger(n)).toBe(true);
				expect(n).toBeGreaterThanOrEqual(2);
				expect(n).toBeLessThanOrEqual(99);
			}
		}
	});

	it('rend la grille rangée dans l’ordre croissant', () => {
		const grid = drawGrid(seeded(7));
		expect([...grid].sort((a, b) => a - b)).toEqual(grid);
	});
});

describe('drawSecrets', () => {
	it('tire deux Polonais différents, pris dans la grille', () => {
		for (let seed = 1; seed <= 50; seed++) {
			const rng = seeded(seed);
			const grid = drawGrid(rng);
			const [a, b] = drawSecrets(grid, rng);
			expect(grid).toContain(a);
			expect(grid).toContain(b);
			expect(a).not.toBe(b);
		}
	});

	it('refuse une grille de moins de deux cartes', () => {
		expect(() => drawSecrets([5], Math.random)).toThrow();
	});
});
