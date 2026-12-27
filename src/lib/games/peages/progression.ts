/**
 * Les Péages d'Empoche-les-Bains — avancement des deux campagnes, dans le navigateur
 * ==================================================================================
 *
 * Décision de David (Q18, 2026-12-27) : rien en base ; sur un autre appareil, on repart du
 * début. Une clé de `localStorage` par campagne, la liste des grilles réussies.
 *
 * @module games/peages/progression
 */

import { NOMBRE_GRILLES, type Campagne } from './peages.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Ce qu'il faut du stockage du navigateur (`localStorage`, ou un faux dans les tests) */
export type Stockage = Pick<Storage, 'getItem' | 'setItem'>;

// ============================================================================
// FONCTIONS
// ============================================================================

const cleDe = (campagne: Campagne): string => `chiphre:peages:${campagne}`;

/** Les grilles réussies ; une valeur illisible ou trafiquée ne garde que les numéros valides */
export function lireReussies(stockage: Stockage | null, campagne: Campagne): Set<number> {
	if (stockage === null) return new Set();
	let lu: unknown;
	try {
		lu = JSON.parse(stockage.getItem(cleDe(campagne)) ?? '[]');
	} catch {
		return new Set();
	}
	if (!Array.isArray(lu)) return new Set();
	return new Set(
		lu.filter((n): n is number => Number.isInteger(n) && n >= 1 && n <= NOMBRE_GRILLES[campagne])
	);
}

/** Note une grille réussie ; un stockage plein ou refusé ne casse pas la partie */
export function noterReussie(
	stockage: Stockage | null,
	campagne: Campagne,
	numero: number
): Set<number> {
	const reussies = lireReussies(stockage, campagne);
	reussies.add(numero);
	try {
		stockage?.setItem(cleDe(campagne), JSON.stringify([...reussies].sort((a, b) => a - b)));
	} catch {
		// Navigation privée ou stockage plein : l'avancement ne sera pas gardé
	}
	return reussies;
}

/** Une grille est ouverte si c'est la première ou si la précédente est réussie */
export function estOuverte(reussies: ReadonlySet<number>, numero: number): boolean {
	return numero === 1 || reussies.has(numero - 1);
}

/** La grille libre s'ouvre quand la dernière grille de la campagne est réussie */
export function libreOuverte(reussies: ReadonlySet<number>, campagne: Campagne): boolean {
	return reussies.has(NOMBRE_GRILLES[campagne]);
}
