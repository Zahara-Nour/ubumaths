/**
 * π et ln 2 en virgule fixe, avec une borne de leur erreur, calculés en grands entiers.
 *
 * - π = 16 arctan(1/5) − 4 arctan(1/239) (formule de Machin) ;
 * - ln 2 = 2 artanh(1/3).
 *
 * Chaque pas d'une série tronque une division (moins d'une unité d'erreur) : l'erreur totale
 * se borne par le nombre de pas. Gardés en mémoire par précision.
 *
 * @module mathAST/eval/enclosure/constants
 */

// =============================================================================
// Types
// =============================================================================

/** Une valeur en virgule fixe : `value` × 2^-w, à `error` unités près. */
export interface Fixed {
	readonly value: bigint;
	readonly error: bigint;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, la mémoire est vidée (les précisions demandées sont peu nombreuses). */
const MAX_CACHED = 32;

// =============================================================================
// Variables
// =============================================================================

const piCache = new Map<number, Fixed>();
const ln2Cache = new Map<number, Fixed>();

// =============================================================================
// Fonctions
// =============================================================================

function remembered(cache: Map<number, Fixed>, w: number, compute: () => Fixed): Fixed {
	const known = cache.get(w);
	if (known !== undefined) return known;
	if (cache.size >= MAX_CACHED) cache.clear();
	const value = compute();
	cache.set(w, value);
	return value;
}

/**
 * Σ s^j / ((2j+1) n^(2j+1)) en virgule fixe à w bits (s = −1 : arctan(1/n), s = 1 : artanh(1/n)).
 * Chaque pas : deux divisions tronquées, moins de 2 unités d'erreur.
 */
function inverseSeries(n: bigint, w: number, alternating: boolean): Fixed {
	const n2 = n * n;
	let term = (1n << BigInt(w)) / n;
	let total = 0n;
	let steps = 0n;
	for (let j = 0n; term !== 0n; j += 1n) {
		const part = term / (2n * j + 1n);
		total += alternating && j % 2n === 1n ? -part : part;
		term /= n2;
		steps += 1n;
	}
	return { value: total, error: 2n * steps + 2n };
}

/** π à w bits. */
export function piFixed(w: number): Fixed {
	return remembered(piCache, w, () => {
		const a5 = inverseSeries(5n, w, true);
		const a239 = inverseSeries(239n, w, true);
		return {
			value: 16n * a5.value - 4n * a239.value,
			error: 16n * a5.error + 4n * a239.error
		};
	});
}

/** ln 2 à w bits. */
export function ln2Fixed(w: number): Fixed {
	return remembered(ln2Cache, w, () => {
		const series = inverseSeries(3n, w, false);
		return { value: 2n * series.value, error: 2n * series.error };
	});
}
