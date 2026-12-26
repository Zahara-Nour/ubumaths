/**
 * Le Polonais masqué : tirage de la grille (selon le pack) et des deux Polonais.
 *
 * Le hasard est injecté (`rng`, comme Math.random) pour que les tests soient rejouables.
 */

import { drawCurveGrid } from './curves.ts';
import { drawFigureGrid } from './figures.ts';
import { drawFractionGrid } from './fractions.ts';
import { DEFAULT_PACK, GRID_SIZE, type PackId } from './pack-id.ts';

export { GRID_SIZE };

// ============================================================================
// Constantes
// ============================================================================

const MIN = 2;
const MAX = 99;

// ============================================================================
// Fonctions
// ============================================================================

/** Les 24 cartes d'une grille du pack ; pour les entiers, 24 entiers distincts de 2 à 99 rangés. */
export function drawGrid(rng: () => number, pack: PackId = DEFAULT_PACK): number[] {
	if (pack === 'fractions') return drawFractionGrid(rng);
	if (pack === 'figures') return drawFigureGrid(rng);
	if (pack === 'courbes') return drawCurveGrid(rng);
	const pool = Array.from({ length: MAX - MIN + 1 }, (_, i) => i + MIN);
	// Fisher-Yates partiel : les GRID_SIZE premières cases sont tirées sans remise
	for (let i = 0; i < GRID_SIZE; i++) {
		const j = i + Math.floor(rng() * (pool.length - i));
		[pool[i], pool[j]] = [pool[j], pool[i]];
	}
	return pool.slice(0, GRID_SIZE).sort((a, b) => a - b);
}

/** Deux cartes différentes de la grille : le Polonais du joueur 0, puis celui du joueur 1. */
export function drawSecrets(grid: readonly number[], rng: () => number): [number, number] {
	if (grid.length < 2) throw new Error('Il faut au moins deux cartes pour tirer deux Polonais.');
	const first = Math.floor(rng() * grid.length);
	// décalage de 1 à length-1 : jamais la même case
	const second = (first + 1 + Math.floor(rng() * (grid.length - 1))) % grid.length;
	return [grid[first], grid[second]];
}
