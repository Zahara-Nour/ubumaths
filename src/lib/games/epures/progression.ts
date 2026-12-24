/**
 * Les Épures d'Achras — avancement de la campagne, dans le navigateur
 * ===================================================================
 *
 * Décision de David (Q3, 2026-12-23) : rien en base ; sur un autre appareil, on repart de
 * l'épure 1. Deux listes sous une seule clé de `localStorage` : les épures gagnées, et celles
 * construites juste mais avec trop de gestes (elles ouvrent la suivante sans être gagnées).
 *
 * @module games/epures/progression
 */

import { NOMBRE_EPURES, type VerdictEpure } from './campagne.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Ce qu'il faut du stockage du navigateur (`localStorage`, ou un faux dans les tests) */
export type Stockage = Pick<Storage, 'getItem' | 'setItem'>;

export interface Avancement {
	gagnees: ReadonlySet<number>;
	/** Construites juste, jamais dans le budget */
	justes: ReadonlySet<number>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const CLE_PROGRESSION = 'chiphre:epures-achras:epures';

export const AVANCEMENT_VIDE: Avancement = { gagnees: new Set(), justes: new Set() };

// ============================================================================
// FONCTIONS
// ============================================================================

function numerosDe(lu: unknown): Set<number> {
	if (!Array.isArray(lu)) return new Set();
	return new Set(
		lu.filter((n): n is number => Number.isInteger(n) && n >= 1 && n <= NOMBRE_EPURES)
	);
}

/** L'avancement ; une valeur illisible ou trafiquée ne garde que les numéros valides */
export function lireAvancement(stockage: Stockage | null): Avancement {
	if (stockage === null) return AVANCEMENT_VIDE;
	try {
		const lu: unknown = JSON.parse(stockage.getItem(CLE_PROGRESSION) ?? 'null');
		if (typeof lu !== 'object' || lu === null) return AVANCEMENT_VIDE;
		return {
			gagnees: numerosDe('gagnees' in lu ? lu.gagnees : null),
			justes: numerosDe('justes' in lu ? lu.justes : null)
		};
	} catch {
		return AVANCEMENT_VIDE;
	}
}

/** Avancement après un verdict ; une épure gagnée le reste */
export function avancer(avancement: Avancement, numero: number, verdict: VerdictEpure): Avancement {
	if (verdict === 'fausse') return avancement;
	const gagnees = new Set(avancement.gagnees);
	const justes = new Set(avancement.justes);
	if (verdict === 'gagnee') {
		gagnees.add(numero);
		justes.delete(numero);
	} else if (!gagnees.has(numero)) {
		justes.add(numero);
	}
	return { gagnees, justes };
}

/** Garde l'avancement ; un stockage plein ou refusé ne casse pas la partie */
export function garderAvancement(stockage: Stockage | null, avancement: Avancement): void {
	const trier = (numeros: ReadonlySet<number>) => [...numeros].sort((a, b) => a - b);
	try {
		stockage?.setItem(
			CLE_PROGRESSION,
			JSON.stringify({ gagnees: trier(avancement.gagnees), justes: trier(avancement.justes) })
		);
	} catch {
		// Navigation privée ou stockage plein : l'avancement ne sera pas gardé
	}
}

/**
 * Une épure est ouverte si c'est la première, si elle est déjà construite, ou si la précédente
 * l'est. Une épure indisponible (modèle dépublié) ne bloque pas : on regarde celle d'avant.
 */
export function estOuverte(
	avancement: Avancement,
	numero: number,
	indisponibles: ReadonlySet<number> = new Set()
): boolean {
	const construite = (n: number) => avancement.gagnees.has(n) || avancement.justes.has(n);
	if (construite(numero)) return true;
	let precedente = numero - 1;
	while (precedente >= 1 && indisponibles.has(precedente)) precedente--;
	return precedente < 1 || construite(precedente);
}
