/**
 * Les Comptes de Mère Ubu — avancement de la campagne, dans le navigateur
 * =======================================================================
 *
 * Décision de David (phase 0, Q3, 2026-12-19) : rien en base ; sur un autre appareil, on
 * repart du registre 1. Une seule clé de `localStorage`, la liste des registres réussis.
 *
 * @module games/comptes/progression
 */

import { NOMBRE_REGISTRES } from './comptes.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Ce qu'il faut du stockage du navigateur (`localStorage`, ou un faux dans les tests) */
export type Stockage = Pick<Storage, 'getItem' | 'setItem'>;

// ============================================================================
// CONSTANTES
// ============================================================================

export const CLE_PROGRESSION = 'chiphre:comptes-mere-ubu:registres';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Les registres réussis ; une valeur illisible ou trafiquée ne garde que les numéros valides */
export function lireReussis(stockage: Stockage | null): Set<number> {
	if (stockage === null) return new Set();
	let lu: unknown;
	try {
		lu = JSON.parse(stockage.getItem(CLE_PROGRESSION) ?? '[]');
	} catch {
		return new Set();
	}
	if (!Array.isArray(lu)) return new Set();
	return new Set(
		lu.filter((n): n is number => Number.isInteger(n) && n >= 1 && n <= NOMBRE_REGISTRES)
	);
}

/** Note un registre réussi ; un stockage plein ou refusé ne casse pas la partie */
export function noterReussi(stockage: Stockage | null, numero: number): Set<number> {
	const reussis = lireReussis(stockage);
	reussis.add(numero);
	try {
		stockage?.setItem(CLE_PROGRESSION, JSON.stringify([...reussis].sort((a, b) => a - b)));
	} catch {
		// Navigation privée ou stockage plein : l'avancement ne sera pas gardé
	}
	return reussis;
}

/** Un registre est ouvert si c'est le premier ou si le précédent est réussi */
export function estOuvert(reussis: ReadonlySet<number>, numero: number): boolean {
	return numero === 1 || reussis.has(numero - 1);
}

/** Le registre libre s'ouvre quand le dernier registre de la campagne est réussi */
export function libreOuvert(reussis: ReadonlySet<number>): boolean {
	return reussis.has(NOMBRE_REGISTRES);
}
