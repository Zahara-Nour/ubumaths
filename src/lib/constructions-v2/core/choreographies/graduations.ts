/**
 * Lectures sur les instruments gradués : règle (au millimètre) et
 * rapporteur (au degré), écrites à la française. Partagé par les voies
 * `@mesure` (milieu, médiatrice, bissectrice, gestes du lot 2).
 */

/** Longueur de la règle (`Ruler.svelte`, `length = 15`), en unités = cm. */
export const RULER_LENGTH = 15;

/** Tolérance des lectures (6,35 se lit 6,4 malgré l'écriture binaire). */
const READ_EPS = 1e-9;

/** Longueur lue sur la règle, au millimètre. */
export function readMm(length: number): number {
	return Math.round(length * 10 + READ_EPS) / 10;
}

/** Nombre écrit à la française, sans zéro inutile : 6,4 · 3,15 · 6. */
export function formatCm(value: number): string {
	return value
		.toFixed(2)
		.replace(/\.?0+$/, '')
		.replace('.', ',');
}

/** Degrés écrits à la française, au dixième au plus : 50 · 37,5. */
export function formatDeg(value: number): string {
	return value
		.toFixed(1)
		.replace(/\.?0+$/, '')
		.replace('.', ',');
}
