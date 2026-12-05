/**
 * Les refus d'un calcul hors de l'ensemble de définition (V192, PR C10c du
 * chantier `registre-reference`, Q-C10c-2 (a)) : `ln(0)`, `sqrt(-1)`,
 * `arcsin(2)` n'ont pas de valeur. Le moteur garde ces écritures telles quelles
 * en exact ; c'est son calcul DÉCIMAL qui dit pourquoi, en anglais. Une seule
 * phrase pour Calcul, `pnpm math` et la grille de l'Atelier — celles que la
 * grille disait déjà.
 */

// =============================================================================
// Constantes
// =============================================================================

export const LOG_DOMAIN_MESSAGE =
	'Le logarithme n’est défini que pour un nombre strictement positif.';
export const NOT_REAL_MESSAGE = 'Le résultat n’est pas un nombre réel.';
export const DIVISION_BY_ZERO_MESSAGE = 'Division par zéro.';

/** Les raisons du moteur, et la phrase de chacune (la première qui convient). */
const REASONS: readonly (readonly [RegExp, (match: RegExpExecArray) => string])[] = [
	[/^(ln|log)\b.*positive/i, () => LOG_DOMAIN_MESSAGE],
	[
		/^(arcsin|arccos)\b.*\[-1, 1\]/i,
		(match) => `${match[1]} n’est défini que pour un nombre entre -1 et 1.`
	],
	// `tan n’est pas définie en cette valeur (division par zéro)` : déjà en français
	[/^(\S+) n’est pas définie en cette valeur \(division par zéro\)$/, (match) => `${match[0]}.`],
	// Pas « complex » : `2i`, `(1+i)^2` sont des calculs de Calcul (nombres complexes)
	[/non-negative|non-integer power of negative/i, () => NOT_REAL_MESSAGE],
	[/division by zero|0 raised to negative power/i, () => DIVISION_BY_ZERO_MESSAGE]
];

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La phrase d'un calcul hors du domaine, d'après la raison du moteur, ou `null` :
 * la raison n'en est pas une (résultat trop grand pour rester exact, forme non
 * calculée…).
 *
 * @example
 * valueRefusalOf('ln argument must be positive')       // 'Le logarithme n’est défini…'
 * valueRefusalOf('arcsin argument must be in [-1, 1]') // 'arcsin n’est défini que pour…'
 * valueRefusalOf('factorial: result too large…')       // null
 */
export function valueRefusalOf(reason: string): string | null {
	for (const [pattern, phrase] of REASONS) {
		const match = pattern.exec(reason);
		if (match !== null) return phrase(match);
	}
	return null;
}
