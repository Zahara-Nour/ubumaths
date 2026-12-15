/**
 * Résoudre (K9a du chantier calculatrice, décision 20 ; phase 0 validée par
 * David le 2026-12-06, § « K9 — phase 0 » du journal).
 *
 * Rien ne se résout ici : la réponse vient du registre (D1), par la ligne de
 * Calculs (`résoudre …`). Ce module dit ce que la calculatrice fait AUTOUR :
 *
 * - avant le registre, les refus qui expliquent : pas de signe, deux signes,
 *   deux inconnues sans deuxième équation, un paramètre sans valeur
 *   (décision 20 : écarté), une équation trigonométrique en degrés (K9-N3 :
 *   Résoudre travaille en radians) ; « sur » se lit « dans » ;
 * - un système 2 × 2 (K9b) : deux équations, « et » ou « ; » entre elles
 *   (Q-K9b-1) ; pas d'intervalle, pas de troisième équation ni inconnue ;
 * - sans solution exacte et sans intervalle, la même ligne entre −10 et 10,
 *   et la phrase qui le dit (Q-K9-2) ;
 * - après, l'approchée des solutions d'une équation, d'après les grandeurs
 *   rangées du registre (`quantities`, C10a ; Q-K9-4) ; trop de solutions
 *   (K9-L3) : un refus ;
 * - la ligne que l'application Résoudre envoie (l'équation, deux bornes
 *   comprises ou aucune, Q-K9-3 ; ou deux équations, Q-K9b-2).
 *
 * @module calculator/resoudre
 */

import type { AnswerQuantity } from '#lib/mathAST/cli/web/types.ts';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import { astOf } from '#lib/atelier/parse.ts';
import { shownQuantity } from './quantities';
import type { CalculsLine } from './storage';

// Types

/** Ce que l'élève a tapé dans l'application Résoudre (LaTeX des cases). */
export interface SolveRequest {
	readonly equation: string;
	/** La deuxième équation d'un système (bouton « + une équation », Q-K9b-2) ; absente ou vide : une équation */
	readonly second?: string;
	/** Les bornes de l'intervalle, comprises ; vides toutes deux : ℝ */
	readonly from: string;
	readonly to: string;
}

export type Checked =
	{ readonly ok: true; readonly latex: string } | { readonly ok: false; readonly message: string };

/** L'application Résoudre : ses résolutions et ses bornes, telles que tapées (Q-K9-6 (a)). */
export interface ResoudreSettings {
	/** De la plus ancienne à la plus récente ; `input` : la ligne envoyée (`solveLineOf`) */
	readonly lines: readonly CalculsLine[];
	readonly from: string;
	readonly to: string;
}

/** Ce que la ligne `.résoudre …` devient avant le registre. */
export type SolvePreparation =
	| {
			readonly ok: true;
			readonly text: string;
			readonly interval: boolean;
			/** Un système (K9b) : pas de recherche entre −10 et 10 */
			readonly system: boolean;
	  }
	| { readonly ok: false; readonly message: string };

// Constantes

export const SOLVE_COMMAND = 'résoudre';

export const DEFAULT_RESOUDRE: ResoudreSettings = { lines: [], from: '', to: '' };

/** Les résolutions gardées : la plus ancienne s'en va au-delà. */
export const MAX_SOLVE_LINES = 50;
/** Une borne plus longue n'est pas gardée (une borne, c'est `2\pi`, `-10`). */
export const MAX_BOUND_LENGTH = 200;

const LINE_PREFIX = `\\text{${SOLVE_COMMAND} }`;
const LINE_INTERVAL = '\\text{ dans }[';
/** Entre les deux équations d'un système, dans la ligne de l'application. */
const LINE_AND = '\\text{ et }';

/** L'intervalle de recherche sans solution exacte (Q-K9-2). */
export const SEARCH_INTERVAL = '[-10;10]';
export const SEARCH_NOTE =
	'Valeurs cherchées entre −10 et 10 ; donne un intervalle pour chercher ailleurs.';

/** Le refus du registre quand il ne trouve pas de solution exacte (`EQUATION_UNSOLVED`). */
const UNSOLVED = /^Je ne sais pas la résoudre exactement/;

/** Au-delà, la liste ne se lit plus (K9-L3) : le registre en accepte bien plus. */
export const MAX_SOLUTIONS = 20;

const MISSING_SIGN = 'Il manque le signe = (ou <, >, ≤, ≥) : résoudre x² = 4.';
const TWO_SIGNS = 'Un seul signe = ou < par ligne.';
const SECOND_EQUATION = 'Deux inconnues : ajoute une deuxième équation (… et x − y = 1).';
const TWO_BY_TWO = 'Cette calculatrice résout les systèmes de deux équations à deux inconnues.';
const SYSTEM_INTERVAL = 'Pas d’intervalle pour un système.';
const SYSTEM_INEQUALITY = 'Les systèmes d’inéquations ne sont pas dans cette calculatrice.';
const DEGREES = 'Résoudre travaille en radians : passe en RAD.';
const TOO_MANY = 'Trop de solutions dans cet intervalle : prends-le plus petit.';
const NOTHING_FOUND =
	'Je n’ai trouvé aucune solution entre −10 et 10 ; donne un intervalle pour chercher ailleurs.';

/** Les refus du registre après la recherche : rien trouvé, ou une liste qu'il tronque. */
const NO_SOLUTION_FOUND = /aucune solution/;
const NOT_YET_SOLVED = /^Je ne sais pas encore résoudre/;

/** `f(x)`, `g(t)` : une fonction citée (une seule lettre de fonction, pas `x(x + 1)`). */
const FUNCTION_CALL = /(?<![A-Za-z\\])([fghuvw])\s*\(/g;

/**
 * Les signes d'une équation ou d'une inéquation, en LaTeX ou en texte. `\le`
 * ne doit pas prendre `\left` : la lettre qui suit l'exclut.
 */
const RELATION =
	/\\(?:leqslant|geqslant|leq|geq|le|ge|neq|ne|lt|gt)(?![A-Za-z])|<=|>=|!=|[=<>≤≥≠]/g;

/** sin, cos, tan et leurs réciproques, en LaTeX (`\cos`) ou en texte. */
const TRIGONOMETRY = /(?<![A-Za-z])(?:arc)?(?:sin|cos|tan)(?![A-Za-z])/;

/** « et » entre deux équations (texte de `calcTextOf`). */
const AND_WORD = /\s+et\s+/;

/** `dans …` ou `sur …` après l'équation (texte de `calcTextOf`). */
const INTERVAL_WORD = /\s(dans|sur)\s/;

/** Des lettres qui ne sont jamais une inconnue : e (Euler, toujours), π, i. */
const NOT_UNKNOWNS: ReadonlySet<string> = new Set(['e', 'pi', 'π', 'i']);

/** Les solutions rangées par le registre (C10a) : `solution1`, `solution2`… */
const SOLUTION_ID = /^solution\d+$/;

/** La réponse d'un système : un couple dans l'ensemble (`S = {(2 ; 1)}`). */
const COUPLE_ANSWER = 'S = \\left\\{ \\left(';

/** Des inconnues autres que x et y : la réponse dit l'ordre (« Couples (a ; b) : S = … »). */
const COUPLES_NAMED = '\\text{Couples }';

/** Le séparateur des solutions d'une réponse `S = {…}`. */
const SOLUTION_SEPARATOR = '\\,;\\,';

// Fonctions

/**
 * La ligne de Calculs que l'application Résoudre envoie : l'équation, puis
 * `dans [de ; à]` quand les deux bornes sont données (Q-K9-3 (a)).
 */
export function solveLineOf(request: SolveRequest): Checked {
	const equation = request.equation.trim();
	const from = request.from.trim();
	const to = request.to.trim();
	const second = request.second?.trim() ?? '';
	if (equation === '') {
		// Un système dont la première manque : la case est nommée (V234)
		return {
			ok: false,
			message: second === '' ? 'Tape une équation ou une inéquation.' : 'Tape la première équation.'
		};
	}
	// Deux équations : un système, sans intervalle (les cases « de / à » disparaissent)
	if (second !== '') {
		return { ok: true, latex: `${LINE_PREFIX}${equation}${LINE_AND}${second}` };
	}
	if ((from === '') !== (to === '')) {
		return { ok: false, message: 'Donne les deux bornes, ou aucune.' };
	}
	const interval = from === '' ? '' : `\\text{ dans }[${from};${to}]`;
	return { ok: true, latex: `\\text{${SOLVE_COMMAND} }${equation}${interval}` };
}

/**
 * La demande d'une ligne de l'application (« reprendre », l'inverse de
 * `solveLineOf`) ; `null` : une ligne qui n'en vient pas.
 */
export function requestOf(latex: string): SolveRequest | null {
	if (!latex.startsWith(LINE_PREFIX)) return null;
	const rest = latex.slice(LINE_PREFIX.length);
	const at = rest.lastIndexOf(LINE_INTERVAL);
	if (at === -1 || !rest.endsWith(']')) {
		const and = rest.indexOf(LINE_AND);
		if (and === -1) return { equation: rest, from: '', to: '' };
		return {
			equation: rest.slice(0, and),
			second: rest.slice(and + LINE_AND.length),
			from: '',
			to: ''
		};
	}
	// Les bornes, coupées au « ; » hors des accolades et crochets (`\sqrt[3]{2}`)
	const inside = rest.slice(at + LINE_INTERVAL.length, -1);
	const cut = topLevelSemicolon(inside);
	if (cut === -1) return { equation: rest, from: '', to: '' };
	return { equation: rest.slice(0, at), from: inside.slice(0, cut), to: inside.slice(cut + 1) };
}

function topLevelSemicolon(text: string): number {
	let depth = 0;
	for (let index = 0; index < text.length; index++) {
		const char = text[index];
		if (char === '{' || char === '[' || char === '(') depth++;
		else if (char === '}' || char === ']' || char === ')') depth--;
		else if (char === ';' && depth === 0) return index;
	}
	return -1;
}

/** Une résolution de plus ; la plus ancienne s'en va au-delà de 50. */
export function withSolveLine(settings: ResoudreSettings, line: CalculsLine): ResoudreSettings {
	return { ...settings, lines: [...settings.lines, line].slice(-MAX_SOLVE_LINES) };
}

/**
 * La ligne `.résoudre …` (texte de `calcTextOf`) avant le registre : ses refus,
 * et « sur » lu comme « dans ». `valueNames` / `functionNames` : les noms de la
 * calculatrice, qui ne sont pas des inconnues.
 */
export function prepareSolveLine(
	text: string,
	settings: {
		readonly degrees: boolean;
		readonly valueNames: readonly string[];
		readonly functionNames: readonly string[];
	}
): SolvePreparation {
	const argument = text.replace(/^\.\S+\s*/, '');
	const word = INTERVAL_WORD.exec(argument);
	const equation = (word === null ? argument : argument.slice(0, word.index)).trim();
	const interval = word === null ? '' : argument.slice(word.index + word[0].length).trim();

	const equations = equationsOf(equation);
	for (const one of equations) {
		const refused = equationRefusal(one, settings);
		if (refused !== null) return { ok: false, message: refused };
	}

	// Un système (K9b) : le registre le résout ; la calculatrice dit ce qu'elle n'a pas
	if (equations.length > 1) {
		if (equations.length > 2) return { ok: false, message: TWO_BY_TWO };
		if (interval !== '') return { ok: false, message: SYSTEM_INTERVAL };
		if (equations.some((one) => one.match(RELATION)?.[0] !== '=')) {
			return { ok: false, message: SYSTEM_INEQUALITY };
		}
		const unknowns = [...new Set(equations.flatMap((one) => unknownLetters(one, settings)))].sort();
		const others = unknowns.filter((letter) => letter !== 'x' && letter !== 'y');
		// x, y et z : trois inconnues ; x, y et a : un paramètre sans valeur
		if (others.includes('z') && unknowns.length > 2) return { ok: false, message: TWO_BY_TWO };
		if (unknowns.includes('x') && unknowns.includes('y') && others.length > 0) {
			return { ok: false, message: parameterRefusal(others) };
		}
		if (unknowns.length > 2) return { ok: false, message: TWO_BY_TWO };
		const text = `.${SOLVE_COMMAND} ${equations.join(' et ')}`;
		return { ok: true, text, interval: false, system: true };
	}

	const unknowns = unknownLetters(equation, settings);
	if (unknowns.length > 1) {
		if (unknowns.includes('x') && unknowns.includes('y')) {
			return { ok: false, message: SECOND_EQUATION };
		}
		const unknown = unknowns.includes('x') ? 'x' : unknowns[0];
		return { ok: false, message: parameterRefusal(unknowns.filter((l) => l !== unknown)) };
	}

	const written = interval === '' ? equation : `${equation} dans ${interval}`;
	return {
		ok: true,
		text: `.${SOLVE_COMMAND} ${written}`,
		interval: interval !== '',
		system: false
	};
}

/**
 * Les équations d'une ligne : coupées aux « et », puis aux « ; » de premier
 * niveau (Q-K9b-1) ; une seule le plus souvent. Un morceau sans signe après
 * un « ; » nomme l'inconnue (`x^2 = 4 ; t`) : il reste avec son équation,
 * comme au registre (`systemEquations`).
 */
function equationsOf(equation: string): string[] {
	return equation
		.split(AND_WORD)
		.flatMap((part) => withNamedUnknowns(splitTopLevel(part)))
		.map((part) => part.trim());
}

function withNamedUnknowns(pieces: readonly string[]): string[] {
	const glued: string[] = [];
	for (const piece of pieces) {
		const hasSign = piece.match(RELATION) !== null;
		if (glued.length > 0 && !hasSign) glued[glued.length - 1] += `;${piece}`;
		else glued.push(piece);
	}
	return glued;
}

function splitTopLevel(text: string): string[] {
	const parts: string[] = [];
	let rest = text;
	let cut = topLevelSemicolon(rest);
	while (cut !== -1) {
		parts.push(rest.slice(0, cut));
		rest = rest.slice(cut + 1);
		cut = topLevelSemicolon(rest);
	}
	return [...parts, rest];
}

/** Les refus d'une équation seule : signe, degrés, fonction non définie ; `null` sinon. */
function equationRefusal(
	equation: string,
	settings: { readonly degrees: boolean; readonly functionNames: readonly string[] }
): string | null {
	const signs = equation.match(RELATION)?.length ?? 0;
	if (signs === 0) return MISSING_SIGN;
	if (signs > 1) return TWO_SIGNS;
	if (settings.degrees && TRIGONOMETRY.test(equation)) return DEGREES;
	for (const [, name] of equation.matchAll(FUNCTION_CALL)) {
		if (!settings.functionNames.includes(name)) {
			return `« ${name} » n’est pas définie : définis-la d’abord, comme ${name}(x) = 2x + 3.`;
		}
	}
	return null;
}

/** La même ligne, entre −10 et 10 (Q-K9-2). */
export function searchLineOf(text: string): string {
	return `${text} dans ${SEARCH_INTERVAL}`;
}

/** Le registre n'a pas trouvé de solution exacte : on cherchera entre −10 et 10. */
export function isUnsolved(message: string): boolean {
	return UNSOLVED.test(message);
}

/**
 * Le refus de la recherche entre −10 et 10 (revue de K9a) : il parle d'un
 * intervalle que l'élève n'a pas donné, la calculatrice le dit.
 */
export function searchRefusal(message: string): string {
	return NO_SOLUTION_FOUND.test(message) ? NOTHING_FOUND : `${message} ${SEARCH_NOTE}`;
}

/**
 * Un intervalle donné à une équation trigonométrique : le registre renonce à une
 * liste trop longue (`[0 ; 100000]`) ; c'est « trop de solutions » (K9-L3).
 */
export function intervalRefusal(message: string, text: string): string {
	return NOT_YET_SOLVED.test(message) && TRIGONOMETRY.test(text) ? TOO_MANY : message;
}

/** Trop de solutions pour une liste lisible (K9-L3) : le refus, sinon `null`. */
export function tooManySolutions(answer: string): string | null {
	if (!/^S (?:=|\\approx) \\left\\\{/.test(answer)) return null;
	const count = answer.split(SOLUTION_SEPARATOR).length;
	return count > MAX_SOLUTIONS ? TOO_MANY : null;
}

/**
 * L'approchée des solutions d'une équation (Q-K9-4, décision 14) :
 * `\left\{ -0{,}4494897 \,;\, 4{,}449490 \right\}`, 7 chiffres significatifs,
 * `=` si toutes tombent juste. Rien pour des entiers (la réponse les dit déjà),
 * ni quand le registre a déjà écrit l'approchée (`S ≈ …`), ni sans grandeurs
 * (inéquation, famille périodique). Un système (K9b-N2) : le couple,
 * `\left\{ \left( 2{,}2 \,;\, -0{,}6 \right) \right\}`, `solution1` puis `solution2`.
 */
export function solutionsApprox(
	answer: string,
	quantities: readonly AnswerQuantity[] | undefined
): { relation: '=' | '≈'; approx: string } | null {
	const couple =
		answer.startsWith(COUPLE_ANSWER) ||
		(answer.startsWith(COUPLES_NAMED) && answer.includes(` : ${COUPLE_ANSWER}`));
	if (quantities === undefined || (!answer.startsWith('S = ') && !couple)) return null;
	const solutions = quantities.filter((quantity) => SOLUTION_ID.test(quantity.id));
	if (solutions.length === 0) return null;
	if (solutions.every((quantity) => quantity.exact && /^-?\d+$/.test(quantity.fraction ?? ''))) {
		return null;
	}
	const shown = solutions.map((quantity) => shownQuantity(quantity));
	const relation = shown.every((value) => value.relation === '=') ? '=' : '≈';
	const list = shown.map((value) => value.latex).join(` ${SOLUTION_SEPARATOR} `);
	if (couple) {
		return { relation, approx: `\\left\\{ \\left( ${list} \\right) \\right\\}` };
	}
	return { relation, approx: `\\left\\{ ${list} \\right\\}` };
}

/** Les lettres de l'équation qui n'ont pas de valeur dans la calculatrice, triées. */
function unknownLetters(
	equation: string,
	names: { readonly valueNames: readonly string[]; readonly functionNames: readonly string[] }
): string[] {
	const ast = astOf(equation.replace(RELATION, '='), 'text', names.functionNames);
	if (ast === null) return [];
	const known = new Set([...names.valueNames, ...names.functionNames]);
	return [...getVariables(ast)]
		.filter((name) => !known.has(name) && !NOT_UNKNOWNS.has(name))
		.sort();
}

function parameterRefusal(letters: readonly string[]): string {
	const [first] = letters;
	if (letters.length === 1) {
		return `« ${first} » n’a pas de valeur : définis d’abord ${first} (${first} = 5).`;
	}
	const quoted = letters.map((letter) => `« ${letter} »`).join(' et ');
	return `${quoted} n’ont pas de valeur : définis-les d’abord (${first} = 5).`;
}
