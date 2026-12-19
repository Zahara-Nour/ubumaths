/**
 * Statistiques — un échantillon résumé pour l'inférence : effectif, moyenne et
 * écart type d'échantillon s (division par n − 1)
 * (chantier lois-post-bac, PR L2a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 7)
 *
 * σ (division par n) reste l'écart type du programme et de `.stats` (`describe.ts`) ;
 * s est celui des tests de Student et des intervalles de confiance (décision D1).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/sample
 */

// =============================================================================
// Types
// =============================================================================

/** Ce qu'un test ou un intervalle lit d'un échantillon (tapé, ou calculé d'une liste) */
export interface SampleSummary {
	readonly count: number;
	readonly mean: number;
	/** s, division par n − 1 ; NaN pour un échantillon d'une seule valeur */
	readonly deviation: number;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * n, x̄ et s d'une liste. s en deux passes corrigées : Σ(x − x̄)² moins
 * (Σ(x − x̄))²/n, qui rattrape l'erreur d'arrondi de x̄ (pas de perte quand les
 * valeurs sont grandes et proches, 10⁹ + 0,1 ; 10⁹ + 0,2…).
 * Liste vide, valeur non finie, somme qui déborde : `RangeError` (l'appelant
 * l'a déjà refusée).
 */
export function sampleSummary(values: readonly number[]): SampleSummary {
	const count = values.length;
	if (count === 0) throw new RangeError('échantillon vide');
	for (const value of values) {
		if (!Number.isFinite(value)) throw new RangeError(`valeur non finie : ${value}`);
	}
	let sum = 0;
	for (const value of values) sum += value;
	const mean = sum / count;
	// Somme débordée (valeurs vers 10³⁰⁸) : l'appelant borne les valeurs avant
	if (!Number.isFinite(mean)) throw new RangeError('valeurs trop grandes pour leur somme');
	if (count === 1) return { count, mean, deviation: NaN };
	let squares = 0;
	let drift = 0;
	for (const value of values) {
		const gap = value - mean;
		squares += gap * gap;
		drift += gap;
	}
	const variance = Math.max(squares - (drift * drift) / count, 0) / (count - 1);
	return { count, mean, deviation: Math.sqrt(variance) };
}

/** d = L − M, valeur par valeur (test apparié) ; longueurs différentes : `RangeError` */
export function pairedDifferences(first: readonly number[], second: readonly number[]): number[] {
	if (first.length !== second.length) {
		throw new RangeError('deux listes de même longueur attendues');
	}
	return first.map((value, index) => value - second[index]);
}
