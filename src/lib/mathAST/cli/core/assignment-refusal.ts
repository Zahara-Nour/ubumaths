/**
 * Le refus d'une affectation écrite `:=` ou `<-` : une seule écriture définit,
 * `a = 2` (V166, tranché par David le 2026-12-02). Le registre la rangeait dans
 * son sac ; le sac est retiré (PR C9b, Q-C9-2 (a)), la phrase est celle de
 * l'Atelier, au registre comme dans l'Atelier.
 *
 * @module mathAST/cli/core/assignment-refusal
 */

// =============================================================================
// Constantes
// =============================================================================

/**
 * `b <- 5`, `a := 2`, `f(x) := x^2`. Entre parenthèses, seulement des
 * PARAMÈTRES (des noms) : `f(2)<-1` est une comparaison (revue de C1).
 */
const ASSIGNMENT =
	/^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\(\s*[A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*\s*\))?\s*(:=|<-)\s*(.+)$/s;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La phrase qui dit d'écrire « = », ou `null` : ce n'est pas une affectation.
 * `b<-5` peut aussi être une comparaison collée : la phrase dit les deux.
 *
 * @example
 * assignmentRefusal('a := 2') // Pour définir « a », écris a = 2.
 */
export function assignmentRefusal(input: string): string | null {
	const match = ASSIGNMENT.exec(input);
	if (match === null) return null;
	const [, name, parameters = '', sign, typedValue] = match;
	const value = typedValue.trim();
	const head = `${name}${parameters.replace(/\s+/g, '')}`;
	const define = `Pour définir « ${name} », écris ${head} = ${value}.`;
	return sign === '<-'
		? `${define} Pour comparer, laisse une espace : ${head} < -${value}.`
		: define;
}
