/**
 * Porte du journal des requêtes lentes
 * ====================================
 *
 * Au plus une écriture dans `error_logs` toutes les 10 s par serveur ; les requêtes lentes
 * non écrites entre-temps sont comptées dans la ligne suivante.
 *
 * Pourquoi (2026-12-11, 16 h 51 à 16 h 54) : Supabase répondait en 1 à 23 s ; chaque
 * requête lente écrivait sa ligne (58 écritures en 2 min 30, 2,8 s chacune) et chargeait
 * encore la base qui peinait. Décision de David du 2026-12-12 (chantier base-lente).
 *
 * Doc : docs/systeme/serveur.md
 */

// Types
export type SlowRequestDecision = { write: true; skippedBefore: number } | { write: false };

// Constantes
export const SLOW_REQUEST_LOG_INTERVAL_MS = 10_000;

// Functions
/** Rend une porte : `gate(now)` dit si la requête lente arrivée à `now` (ms) est écrite */
export function createSlowRequestGate(
	intervalMs: number = SLOW_REQUEST_LOG_INTERVAL_MS
): (now: number) => SlowRequestDecision {
	let lastWrite = Number.NEGATIVE_INFINITY;
	let skipped = 0;

	return (now) => {
		if (now - lastWrite < intervalMs) {
			skipped += 1;
			return { write: false };
		}
		lastWrite = now;
		const skippedBefore = skipped;
		skipped = 0;
		return { write: true, skippedBefore };
	};
}
