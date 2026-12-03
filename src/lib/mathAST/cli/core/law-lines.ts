/**
 * Reconnaître une ligne de loi, sans la calculer (registre-reference, étape C,
 * PR C8b) : la porte et le moteur le demandent avant toute lecture — une ligne
 * de loi s'écrit déjà dans la langue de saisie du bloc ```loi (virgule
 * décimale, « ; » entre les options), la porte ne la traduit pas.
 *
 * Module léger : le calcul (`law-commands.ts`) charge le bloc et sa scène.
 *
 * @module mathAST/cli/core/law-lines
 */

// =============================================================================
// Types
// =============================================================================

export type LawCommandName = 'binomial' | 'geometric' | 'uniform' | 'exponential' | 'gaussian';

// =============================================================================
// Constantes
// =============================================================================

/** Les cinq commandes de lois (`gaussian` : `normal` est la forme normale du moteur) */
export const LAW_COMMAND_NAMES: ReadonlySet<string> = new Set<LawCommandName>([
	'binomial',
	'geometric',
	'uniform',
	'exponential',
	'gaussian'
]);

/** Une ligne qui commence par une commande de loi */
const LAW_COMMAND_LINE = /^\s*\.(binomial|geometric|uniform|exponential|gaussian)(?=\s|$)/i;

/** Un comparateur d'événement : `⩽ ⩾ ≤ ≥ < > =`, `<=`, `>=`, `\leqslant`, `\leq`… */
const EVENT_COMPARATOR = String.raw`(?:<=|>=|[⩽⩾≤≥<>=]|\\(?:leqslant|geqslant|leq|geq|le|ge|lt|gt))`;

/**
 * La probabilité d'un événement tapée seule : `P(X ⩽ 3)`, `P(2 ⩽ X ⩽ 5)`,
 * `P(X\leqslant 3)`, `P(|Y| ⩽ 1,96)` — et aussi `P(x ⩽ 3)` ou `P(2X ⩽ 3)`,
 * que `lawEvent` refuse en français (avant : « … écrit après un facteur »).
 * Une comparaison DANS les parenthèses de `P(…)` : `P(x)<3` n'en est pas une.
 */
const EVENT_PROBABILITY = new RegExp(
	String.raw`^P\s*(?:\\left)?\((?=[^()]*${EVENT_COMPARATOR})[^()]*\)\s*$`
);

/** `X suit B(10 ; 0,5)` : la réponse de la console, recopiée comme une saisie */
const TYPED_LAW = /^\s*([A-Z])\s+suit\s+([A-Z])\s*\(([^()]*)\)\s*$/;

/** La commande de chaque loi que la console écrit `X suit L(…)` */
const TYPED_COMMANDS: Readonly<Record<string, string>> = {
	B: '.binomiale',
	G: '.geometrique',
	E: '.exponentielle',
	N: '.normale'
};

// =============================================================================
// Fonctions
// =============================================================================

/** La commande de loi d'une ligne (`.binomial X 10 0,3` → `binomial`), ou `null` */
export function lawCommandOf(line: string): LawCommandName | null {
	const match = LAW_COMMAND_LINE.exec(line);
	return match === null ? null : (match[1].toLowerCase() as LawCommandName);
}

/** `P(X ⩽ 3)` tapé seul */
export function isEventProbability(line: string): boolean {
	return EVENT_PROBABILITY.test(line.trim());
}

/** Une ligne de loi : commande de loi, ou probabilité d'un événement tapée seule */
export function isLawLine(line: string): boolean {
	return lawCommandOf(line) !== null || isEventProbability(line);
}

/**
 * `X suit B(10 ; 0,5)` tapé : c'est la RÉPONSE de `.binomiale X 10 0,5`. La
 * console dit la commande à taper (écart du lot 9 de verifs-auto, 2026-10-26),
 * au lieu de « Il manque « ) » ». `null` si la saisie n'a pas cette forme.
 */
export function typedLawRefusal(input: string): string | null {
	const match = TYPED_LAW.exec(input);
	if (match === null) return null;
	const [, variable, law, inside] = match;
	// « 10 ; 0,5 », « 10;0,5 » ou « 10, 0.5 » : séparés par « ; », sinon par « , »
	// suivie d'une espace (la virgule seule est décimale)
	const parameters = (inside.includes(';') ? inside.split(';') : inside.split(/,\s+/))
		.map((parameter) => parameter.trim())
		.filter((parameter) => parameter !== '');
	const written = `« ${variable} suit ${law}(${parameters.join(' ; ')}) » est ce que répond la console`;
	const command = TYPED_COMMANDS[law];
	if (command === undefined || parameters.length === 0) {
		return `${written} : pour définir une loi, tape une commande, par exemple .binomiale X 10 0,3`;
	}
	// N(μ ; σ²) : la commande prend l'écart type, pas la variance
	if (law === 'N' && parameters.length === 2) {
		return `${written} : pour définir la loi, tape ${command} ${variable} ${parameters[0]} σ, avec σ l’écart type (ici σ² = ${parameters[1]})`;
	}
	return `${written} : pour définir la loi, tape ${command} ${variable} ${parameters.join(' ')}`;
}
