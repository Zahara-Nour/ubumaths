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

export type LawCommandName =
	| 'binomial'
	| 'geometric'
	| 'uniform'
	| 'exponential'
	| 'gaussian'
	| 'distribution'
	| 'poisson'
	| 'student'
	| 'chisquared'
	| 'approximate';

// =============================================================================
// Constantes
// =============================================================================

/**
 * Les commandes de lois (`gaussian` : `normal` est la forme normale du moteur ;
 * `distribution` : la loi donnée par un tableau, K12b du chantier calculatrice ;
 * `poisson`, `student`, `chisquared` : chantier lois-post-bac, L1b)
 */
export const LAW_COMMAND_NAMES: ReadonlySet<string> = new Set<LawCommandName>([
	'binomial',
	'geometric',
	'uniform',
	'exponential',
	'gaussian',
	'distribution',
	'poisson',
	'student',
	'chisquared',
	// `.approcher X par N` (L1d) : réécrit la loi retenue de X, approchée
	'approximate'
]);

/** Une ligne qui commence par une commande de loi */
const LAW_COMMAND_LINE =
	/^\s*\.(binomial|geometric|uniform|exponential|gaussian|distribution|poisson|student|chisquared|approximate)(?=\s|$)/i;

/** La tête retenue d'une loi donnée par un tableau : `X = 1 ; 2 ; 3`, puis `P = …` (K12b) */
const TABLE_HEAD = /^([A-Z]) = (.*)\nP = (.*)$/;

/** La tête retenue d'une somme (L1e) : `S = X + Y`, puis les lois de X et de Y */
const SUM_HEAD = /^([A-Z] = ([A-Z]) \+ ([A-Z]))\n/;

/** La tête retenue d'une loi approchée (L1d) : la loi, puis `approximation: …` */
const APPROXIMATED_HEAD = /^([\s\S]*)\napproximation: (.*)$/;

/** `approximation: N` : paramètres choisis par le bloc, la famille seule se dit */
const APPROXIMATING_NAMES: Readonly<Record<string, string>> = {
	N: 'une loi normale',
	P: 'une loi de Poisson'
};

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

/**
 * Un quantile tapé seul (L1c) : `P(X ⩽ ?) = 0,95`, `P(? ⩽ X ⩽ ?) = 0,95`,
 * `P\left(X\le?\right)=0{,}95` — un « ? » dans les parenthèses, puis « = p ».
 * Les formes refusées (`P(X = ?) = 0,2`) passent aussi : `lawEvent` dit pourquoi.
 */
const QUANTILE_PROBABILITY = /^P\s*(?:\\left)?\((?=[^()]*\?)[^()]*\)\s*=\s*[^=;]+$/;

/**
 * Une grandeur de la loi tapée seule : `E(X)`, `V(X)`, `σ(X)`, `\sigma(X)`,
 * `E\left(X\right)` (V187, 2026-12-04). Groupe 1 : la lettre ; groupe 2 : la variable.
 */
const LAW_MOMENT = /^(E|V|σ|\\sigma)\s*(?:\\left)?\(\s*([A-Z])\s*(?:\\right)?\)$/;

/** `X suit B(10 ; 0,5)` : la réponse de la console, recopiée comme une saisie */
const TYPED_LAW = /^\s*([A-Z])\s+suit\s+([A-Z])\s*\(([^()]*)\)\s*$/;

/** La commande de chaque loi que la console écrit `X suit L(…)` */
const TYPED_COMMANDS: Readonly<Record<string, string>> = {
	B: '.binomiale',
	G: '.geometrique',
	E: '.exponentielle',
	N: '.normale',
	P: '.poisson',
	T: '.student'
};

// =============================================================================
// Fonctions
// =============================================================================

/** La commande de loi d'une ligne (`.binomial X 10 0,3` → `binomial`), ou `null` */
export function lawCommandOf(line: string): LawCommandName | null {
	const match = LAW_COMMAND_LINE.exec(line);
	return match === null ? null : (match[1].toLowerCase() as LawCommandName);
}

/** `P(X ⩽ 3)` tapé seul, ou un quantile (`P(X ⩽ ?) = 0,95`, L1c) */
export function isEventProbability(line: string): boolean {
	const trimmed = line.trim();
	return EVENT_PROBABILITY.test(trimmed) || QUANTILE_PROBABILITY.test(trimmed);
}

/**
 * `E(X)` tapé seul : la lettre de la grandeur (`E`, `V`, `σ`) et la variable, ou
 * `null`. ⚠️ Une fonction `E` de l'appelant gagne : c'est à lui de le vérifier.
 */
export function lawMomentOf(line: string): { letter: 'E' | 'V' | 'σ'; variable: string } | null {
	const match = LAW_MOMENT.exec(line.trim());
	if (match === null) return null;
	const letter = match[1] === 'E' || match[1] === 'V' ? match[1] : 'σ';
	return { letter, variable: match[2] };
}

/**
 * Les questions sur des lois tapées seules, séparées par « ; » :
 * `P(X ⩽ 3) ; P(X ⩽ 4) ; E(X)` (V191, 2026-12-04) — ou `null` si un seul
 * morceau n'est ni une probabilité d'événement, ni une grandeur de la loi.
 */
export function lawQueriesOf(line: string): string[] | null {
	// `P(X ⩽ 3 ; X ⩽ 4)` : une probabilité, que `lawEvent` refuse en disant pourquoi (revue)
	if (isEventProbability(line)) return [line.trim()];
	const pieces = line.split(';').map((piece) => piece.trim());
	const read = pieces.every(
		(piece) => piece !== '' && (isEventProbability(piece) || lawMomentOf(piece) !== null)
	);
	return read ? pieces : null;
}

/** Une ligne de loi : commande de loi, ou questions sur des lois tapées seules */
export function isLawLine(line: string): boolean {
	return lawCommandOf(line) !== null || lawQueriesOf(line) !== null;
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

/**
 * La tête retenue d'une loi, dite en français (K12b) : `X ~ B(10 ; 0,3)` →
 * « X suit B(10 ; 0,3) » ; la tête d'un tableau (deux lignes du bloc) →
 * « X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3 ».
 */
export function lawHeadSentence(head: string): string {
	// Une loi approchée (L1d) : « X suit B(100 ; 0,3), approchée par N(30 ; 21) »
	const approximated = APPROXIMATED_HEAD.exec(head);
	if (approximated !== null) {
		const by = APPROXIMATING_NAMES[approximated[2]] ?? approximated[2];
		return `${lawHeadSentence(approximated[1])}, approchée par ${by}`;
	}
	// Une somme (L1e) : « S = X + Y, X et Y supposées indépendantes »
	const sum = SUM_HEAD.exec(head);
	if (sum !== null) return `${sum[1]}, ${sum[2]} et ${sum[3]} supposées indépendantes`;
	const table = TABLE_HEAD.exec(head);
	if (table === null) return head.replace(' ~ ', ' suit ');
	return `${table[1]} prend les valeurs ${table[2]} avec les probabilités ${table[3]}`;
}

/** La tête retenue est-elle celle d'une loi donnée par un tableau ? */
export function isTableHead(head: string): boolean {
	return TABLE_HEAD.test(head);
}
