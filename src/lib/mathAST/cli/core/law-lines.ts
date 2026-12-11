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
	| 'fisher'
	| 'gamma'
	| 'beta'
	| 'hypergeometric'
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
	// F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b) (lot 4, L4b)
	'fisher',
	'gamma',
	'beta',
	// H(N ; K ; n) (lot 4, L4b-H)
	'hypergeometric',
	// `.approcher X par N` (L1d) : réécrit la loi retenue de X, approchée
	'approximate'
]);

/** Une ligne qui commence par une commande de loi */
const LAW_COMMAND_LINE =
	/^\s*\.(binomial|geometric|uniform|exponential|gaussian|distribution|poisson|student|chisquared|fisher|gamma|beta|hypergeometric|approximate)(?=\s|$)/i;

/** La tête retenue d'une loi donnée par un tableau : `X = 1 ; 2 ; 3`, puis `P = …` (K12b) */
const TABLE_HEAD = /^([A-Z]) = (.*)\nP = (.*)$/;

/** La tête retenue d'une somme (L1e) : `S = X + Y`, puis les lois de X et de Y */
const SUM_HEAD = /^([A-Z] = ([A-Z]) \+ ([A-Z]))\n/;

/** La tête retenue d'une loi approchée (L1d) : la loi, puis `approximation: …` */
const APPROXIMATED_HEAD = /^([\s\S]*)\napproximation: (.*)$/;

/** `approximation: N` : paramètres choisis par le bloc, la famille seule se dit */
const APPROXIMATING_NAMES: Readonly<Record<string, string>> = {
	N: 'une loi normale',
	P: 'une loi de Poisson',
	B: 'une loi binomiale'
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

/**
 * Une loi déclarée par l'écriture du cours (outil 117, David, 2026-12-07) :
 * `X ~ B(10 ; 0,5)`, `X ~ binomiale(10 ; 0,5)`, `X suit B(10 ; 0,5)` (la réponse
 * de la console, recopiée). Groupes : la variable, le lien, la loi, les paramètres.
 */
const DECLARED_LAW =
	/^([A-Za-z])\s*(~|∼|\bsuit\b|=)\s*([\p{L}²-]+)\s*\(((?:[^()]|\([^()]*\))*)\)$/u;

/** Les noms d'une loi : la lettre du cours et le mot (sans accent ni majuscule) */
const DECLARED_FAMILIES: Readonly<Record<string, LawCommandName>> = {
	B: 'binomial',
	binomiale: 'binomial',
	G: 'geometric',
	geometrique: 'geometric',
	U: 'uniform',
	uniforme: 'uniform',
	E: 'exponential',
	exponentielle: 'exponential',
	N: 'gaussian',
	normale: 'gaussian',
	P: 'poisson',
	poisson: 'poisson',
	T: 'student',
	student: 'student',
	'χ²': 'chisquared',
	khideux: 'chisquared',
	'khi-deux': 'chisquared',
	// Lot 4 (L4b) : `F ~ F(3 ; 20)`, `G ~ Γ(2 ; 3)`, `Y ~ Bêta(2 ; 5)` — jamais B(a ; b), la binomiale
	F: 'fisher',
	fisher: 'fisher',
	Γ: 'gamma',
	gamma: 'gamma',
	beta: 'beta',
	// L4b-H : `X ~ H(32 ; 4 ; 5)`
	H: 'hypergeometric',
	hypergeometrique: 'hypergeometric'
};

/** L'écriture du cours de chaque loi, pour les refus */
const DECLARED_FORMS: Readonly<Partial<Record<LawCommandName, string>>> = {
	binomial: 'B(n ; p), par exemple X ~ B(10 ; 0,5)',
	geometric: 'G(p), par exemple X ~ G(0,2)',
	uniform: 'U(a ; b) ou U([a ; b]), par exemple X ~ U(1 ; 6)',
	exponential: 'E(λ), par exemple T ~ E(0,5)',
	gaussian: 'N(μ ; σ²), par exemple Y ~ N(0 ; 1)',
	poisson: 'P(λ), par exemple X ~ P(3)',
	student: 'T(ν), par exemple T ~ T(10)',
	chisquared: 'χ²(ν), par exemple K ~ χ²(4)',
	fisher: 'F(d₁ ; d₂), par exemple F ~ F(3 ; 20)',
	gamma: 'Γ(k ; λ), par exemple G ~ Γ(2 ; 3)',
	beta: 'Bêta(a ; b), par exemple Y ~ Bêta(2 ; 5)',
	hypergeometric: 'H(N ; K ; n), par exemple X ~ H(32 ; 4 ; 5)'
};

/** Le nombre de paramètres de chaque loi déclarée (un intervalle compte pour un) */
const DECLARED_ARITY: Readonly<Partial<Record<LawCommandName, number>>> = {
	binomial: 2,
	geometric: 1,
	uniform: 2,
	exponential: 1,
	gaussian: 2,
	poisson: 1,
	student: 1,
	chisquared: 1,
	fisher: 2,
	gamma: 2,
	beta: 2,
	hypergeometric: 3
};

/** Les commandes de la console, en français (`.binomiale X 10 0,5`) */
export const FRENCH_LAW_COMMANDS: Readonly<Partial<Record<LawCommandName, string>>> = {
	binomial: 'binomiale',
	geometric: 'geometrique',
	uniform: 'uniforme',
	exponential: 'exponentielle',
	gaussian: 'normale',
	poisson: 'poisson',
	student: 'student',
	chisquared: 'khideux',
	fisher: 'fisher',
	gamma: 'gamma',
	beta: 'beta',
	hypergeometric: 'hypergeometrique'
};

/** Une comparaison dans un paramètre : `X ~ P(X ⩽ 3)` n'est pas une loi */
const COMPARISON = /[⩽⩾≤≥<>=]/;

/** Un paramètre qui n'est qu'un nombre (ou un intervalle de nombres) : `X = B(10 ; 0,5)` */
const NUMERIC_PARAMETERS = /^[\d\s,.;/[\]+−-]+$/;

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
 * L'écriture du champ ramenée à celle du cours : `\left(`, `{,}`, `\sim`,
 * `\text{binomiale}`, `\chi^2`, `\mathcal{B}`, `\Gamma` (L4b).
 */
function courseWriting(input: string): string {
	return input
		.trim()
		.replace(/\\left\s*\(/g, '(')
		.replace(/\\right\s*\)/g, ')')
		.replace(/\{,\}/g, ',')
		.replace(/\\(?:text|mathrm|operatorname|mathcal)\{([^{}]*)\}/g, '$1')
		.replace(/\\chi\s*\^\s*(?:2|\{2\})/g, 'χ²')
		.replace(/χ\s*\^\s*(?:2|\{2\})/g, 'χ²')
		.replace(/\\Gamma(?![a-zA-Z])\s*/g, 'Γ')
		.replace(/\\sim(?![a-z])|\\~/g, ' ~ ')
		.replace(/\s+/g, ' ')
		.trim();
}

/** Le mot d'une loi, sans accent ni majuscule (`Géométrique` → `geometrique`) */
function familyOf(name: string): LawCommandName | undefined {
	const letter = DECLARED_FAMILIES[name];
	if (letter !== undefined && name.length <= 2) return letter;
	const word = name.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
	return word.length > 2 ? DECLARED_FAMILIES[word] : undefined;
}

/** `10 ; 0,5`, `10, 0.5`, `[0 ; 10]` : les paramètres, un intervalle d'un seul tenant */
function declaredParameters(inside: string): string[] {
	const trimmed = inside.trim();
	if (/^\[[^\]]*\]$/.test(trimmed)) return [trimmed.replace(/\s+/g, ' ')];
	// « 10 ; 0,5 », « 10;0,5 » ou « 10, 0.5 » : « ; », sinon « , » suivie d'une
	// espace (la virgule seule est décimale)
	return (trimmed.includes(';') ? trimmed.split(';') : trimmed.split(/,\s+/))
		.map((parameter) => parameter.trim())
		.filter((parameter) => parameter !== '');
}

/** Une loi déclarée par l'écriture du cours, lue */
export type LawDeclaration = {
	readonly variable: string;
	readonly family: LawCommandName;
	readonly parameters: readonly string[];
};

/**
 * `X ~ B(10 ; 0,5)`, `X ~ binomiale(10 ; 0,5)`, `Y ~ N(30 ; 21)`, `X suit G(0,2)` :
 * la loi déclarée (outil 117), un refus en français, ou `null` si la ligne n'a pas
 * cette forme. `X = B(10 ; 0,5)` est refusé : « = » donne une valeur (Q-S-4a) —
 * sauf quand `isFunction` dit que la lettre est une fonction de l'élève.
 */
export function lawDeclarationOf(
	input: string,
	isFunction: (name: string) => boolean = () => false
): LawDeclaration | { readonly refusal: string } | null {
	const match = DECLARED_LAW.exec(courseWriting(input));
	if (match === null) return null;
	const [, variable, link, name, inside] = match;
	const family = familyOf(name);
	const parameters = declaredParameters(inside);
	const written = `${variable.toUpperCase()} ~ ${name}(${parameters.join(' ; ')})`;
	if (link === '=') {
		// `A = P(X ⩽ 3)`, `m = E(X)`, `y = f(2)` : pas des lois
		const numeric = parameters.length > 0 && parameters.every((p) => NUMERIC_PARAMETERS.test(p));
		const random = variable === variable.toUpperCase();
		// `C = T(2 ; 3)` : pas le nombre de paramètres de la loi, pas une loi (revue)
		const arity = family !== undefined && hasArity(family, parameters);
		if (family === undefined || !random || !numeric || !arity || isFunction(name)) return null;
		return { refusal: `Écris ${written} : « = » donne une valeur à ${variable}.` };
	}
	if (family === undefined) {
		return {
			refusal: `« ${name} » n’est pas une loi : écris B, G, U, H, E, N, P, T, χ², F, Γ ou Bêta, par exemple ${variable.toUpperCase()} ~ B(10 ; 0,5)`
		};
	}
	if (variable !== variable.toUpperCase()) {
		return { refusal: `La variable aléatoire s’écrit en majuscule : ${written}` };
	}
	if (!hasArity(family, parameters) || parameters.some((p) => COMPARISON.test(p))) {
		return { refusal: `Écris la loi ainsi : ${DECLARED_FORMS[family]}` };
	}
	return { variable, family, parameters };
}

/** Le nombre de paramètres de la loi ; `U([0 ; 10])`, la loi uniforme à densité, en a un */
function hasArity(family: LawCommandName, parameters: readonly string[]): boolean {
	if (family === 'uniform' && parameters.length === 1) return parameters[0].startsWith('[');
	return parameters.length === DECLARED_ARITY[family];
}

/**
 * La commande d'une loi déclarée : `.binomiale X 10 0,5`. `names` : le nom de la
 * commande de chaque loi (le nom du moteur sinon, `.binomial`). N(μ ; σ²) donne la
 * variance (Q117-2bis, David, 2026-12-07) : la commande la reçoit écrite `√σ²`.
 */
export function declaredLawLine(
	declaration: LawDeclaration,
	names: Readonly<Partial<Record<LawCommandName, string>>> = {}
): string {
	const { variable, family, parameters } = declaration;
	// Un paramètre calculé (`1 - p`) s'écrit sans espace dans la commande
	const written = parameters.map((p) => (p.startsWith('[') ? p : p.replace(/\s+/g, '')));
	const read = family === 'gaussian' ? [written[0], `√${written[1]}`] : written;
	return `.${names[family] ?? family} ${variable} ${read.join(' ')}`;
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
