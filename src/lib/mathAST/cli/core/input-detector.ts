/**
 * Input Format Detector
 *
 * Auto-detects whether input is LaTeX or custom syntax based on pattern matching.
 * Returns a confidence score to indicate detection certainty.
 */

import type { DetectionResult } from '../types';
import {
	FUNCTION_ALIASES,
	KNOWN_FUNCTION_NAMES,
	readFunctionCall
} from '../../parser/custom/tokenizer';

/**
 * LaTeX-specific patterns that indicate LaTeX input
 */
const LATEX_PATTERNS: readonly RegExp[] = [
	// Backslash commands: \frac, \sin, \alpha, etc.
	/\\[a-zA-Z]+/,
	// Fractions with braces
	/\\frac\s*\{/,
	// Braced superscripts or subscripts
	/\^{|_{/,
	// Square roots
	/\\sqrt\s*(\[|{)/,
	// Left/right delimiters
	/\\left\s*[([{|]/,
	/\\right\s*[)\]}|]/,
	// Text formatting commands
	/\\text(rm|bf|it)?\s*{/,
	// Color commands
	/\\(text)?color\s*{/
];

/**
 * Patterns that suggest custom (non-LaTeX) syntax
 */
const CUSTOM_PATTERNS: readonly RegExp[] = [
	// Color syntax: @red{...} or @#FF0000{...}
	/@[a-zA-Z]+\{/,
	/@#[0-9A-Fa-f]{6}\{/,
	// Units in brackets: 5[m], 1/2[m], x[kg], 20[°C], 5[€], 3[μm], etc.
	// Can have optional space before the bracket
	// Must be preceded by number, letter, or closing paren/bracket
	//
	// Le symbole n'est pas forcément une lettre ASCII : `°C`, `°F`, `°` et `€`
	// sont dans la table des unités, et `μ` est un préfixe. On accepte donc
	// toute **lettre** au sens Unicode (ce qui couvre `μ`, `Ω`, `é`) plus les
	// deux symboles qui n'en sont pas. Le premier caractère ne peut pas être un
	// chiffre : `x[1]` est un indice, `[[1,2],[3,4]]` une matrice, et ni l'un ni
	// l'autre ne doit passer pour une grandeur. `·`, `⋅` et `×` : le produit
	// d'unités que lit le parseur maison (`3[m⋅s^-1]`, 2026-10-20).
	/[\d\w)]\s*\[[\p{L}°€][\p{L}\p{N}°€^/*.·⋅×-]*\]/u,
	// Le signe du produit tapé tel quel (`2·x`, `3×4`) : le parseur maison le
	// lit `*` (décision de David, 2026-10-20) ; le parseur LaTeX y voyait une
	// lettre (`.dériver 2·x^2` → `4x·`, chantier registre-reference, 2026-11-03)
	/[·⋅×]/u,
	// Inline division: :/
	/:\/(?![/])/,
	// nth root: sqrt[3](x)
	/sqrt\[\d+\]/,
	// Absolute value in custom syntax: \|x\|
	/\\\|.*\\\|/,
	// Le reste tapé en toutes lettres, `7 mod 3` (V193) : le mot seul, sans `\` ni
	// `(` (le parseur LaTeX le lisait m·o·d)
	/(?<![\\\p{L}])mod(?![\p{L}(])/u
	// Functions without backslash: sqrt(, sin(, cos(, tan(, ln(, log(, exp(, abs(
	// These are custom syntax - LaTeX requires \sqrt, \sin, etc.
	// Also includes statistical functions: mean, median, variance, stdev, min, max, sum
	//
	// (voir BARE_FUNCTION_CALL, testé à part : il l'emporte sur le LaTeX)
];

/**
 * Un nom de fonction SANS antislash, suivi de son argument : `sin(`, `sin^2(`,
 * `log_2(`. Le parseur LaTeX le lirait lettre par lettre (`s·i·n`) : sa
 * présence désigne la syntaxe maison, même si l'entrée porte aussi du LaTeX.
 *
 * Pas de frontière de mot en tête : `2sqrt(2)`, `xsin(x)`, `3ln(x)` sont de la
 * syntaxe maison (un nom de fonction collé à un nombre ou à une lettre). Mais
 * pas derrière une commande : `\sin(`, `\arcsin(` (dont `sin(` est la fin)
 * restent du LaTeX — d'où le regard arrière sur `\lettres`.
 *
 * ⚠️ Une saisie MÊLÉE l'emporte côté maison : `cos(3x+\pi/4)` (l'atelier
 * conseille `\pi`, #896) ou `e^{sin(x)}` (l'écriture de sa substitution) — le
 * parseur maison lit `\pi` et les accolades. Envoyés au parseur LaTeX, ils
 * devenaient `c·o·s` et `e^{s·i·n·x}` (révélé par l'oracle des dérivées, #910).
 */
const BARE_FUNCTION_CALL = new RegExp(
	`(?<!\\\\[a-zA-Z]*)(${[...KNOWN_FUNCTION_NAMES]
		.filter((name) => !(name in FUNCTION_ALIASES))
		.sort((a, b) => b.length - a.length)
		.join('|')})\\s*[(^_]`
);

/**
 * Une suite de lettres collée à `(` que la notation maison lit AUTREMENT que
 * le LaTeX : un alias (`acos(`, `tg(`) ou un nom inconnu (`racine(`), qu'elle
 * refuse. Envoyés au parseur LaTeX, ils devenaient des produits de lettres,
 * sans erreur.
 */
function hasFunctionCallReading(input: string): boolean {
	for (let i = 0; i < input.length; i++) {
		if (readFunctionCall(input, i) !== null) return true;
	}
	return false;
}

/**
 * Un nom de fonction sans antislash suivi de son argument (`sin(`, `log_2(`) :
 * la marque de la syntaxe maison. L'atelier s'en sert pour reconnaître une
 * saisie mêlée de LaTeX que le parseur maison ne lit pas (`\frac{1}{2}sin(x)`).
 */
export function hasBareFunctionCall(input: string): boolean {
	return BARE_FUNCTION_CALL.test(input) || hasFunctionCallReading(input);
}

/**
 * Un nombre, une lettre ou `)` COLLÉ à une accolade : `3{x^2}/(x^3-2)`, l'écriture
 * de `toCustom` pour 3 × x²/(x³ − 2), que la vue Graphe pose au registre (écart
 * E100, décision de David du 2026-12-05). Le parseur LaTeX refuse ce collage
 * (« « { » inattendu ici ») ; le parseur maison le lit. Pas derrière une commande :
 * `\frac{`, `\sqrt{`, `\mathrm{` restent du LaTeX — d'où le regard arrière sur
 * `\lettres`, même séparé par un espace (`\frac 1{2}`). `^{`, `_{`, `}{` ne sont pas concernés, ni la virgule décimale du
 * LaTeX (`0{,}5`).
 */
const BRACE_AFTER_OPERAND = /(?<!\\[a-zA-Z]*\s*)[\p{L}\p{N})]\{(?!,\})/u;

/**
 * Detect the input format of a mathematical expression.
 *
 * Analyzes the input string for LaTeX-specific patterns to determine
 * the most likely format. Returns a confidence score between 0 and 1.
 *
 * @param input - The mathematical expression to analyze
 * @returns Detection result with format and confidence
 *
 * @example
 * ```typescript
 * detectInputFormat('\\frac{a}{b}')
 * // => { format: 'latex', confidence: 0.9 }
 *
 * detectInputFormat('x + 1')
 * // => { format: 'latex', confidence: 0.5 }
 * ```
 */
export function detectInputFormat(input: string): DetectionResult {
	const trimmed = input.trim();

	if (trimmed.length === 0) {
		return { format: 'unknown', confidence: 0 };
	}

	// Un nom de fonction sans antislash : la syntaxe maison, même mêlée de LaTeX.
	// `√` aussi : le parseur LaTeX le lisait comme une lettre (√(x+1) = 3
	// rendait x = (−√+3)/√) ; la syntaxe maison le lit comme sqrt.
	// Une accolade collée à un nombre (`3{x^2}`) : le LaTeX la refuse, même avec `^{` ailleurs.
	if (hasBareFunctionCall(trimmed) || trimmed.includes('√') || BRACE_AFTER_OPERAND.test(trimmed)) {
		return { format: 'custom', confidence: 0.9 };
	}

	// Check for LaTeX-specific patterns (high confidence)
	let hasLatexPattern = false;
	for (const pattern of LATEX_PATTERNS) {
		if (pattern.test(trimmed)) {
			hasLatexPattern = true;
			break;
		}
	}

	// Check for custom syntax patterns
	let hasCustomPattern = false;
	for (const pattern of CUSTOM_PATTERNS) {
		if (pattern.test(trimmed)) {
			hasCustomPattern = true;
			break;
		}
	}

	// Decision logic:
	// - If LaTeX patterns present (backslash commands), it's LaTeX
	// - If custom patterns present without LaTeX patterns, it's custom
	// - Otherwise, default to LaTeX for simple expressions like "x + 1"
	if (hasLatexPattern) {
		return { format: 'latex', confidence: 0.9 };
	}

	if (hasCustomPattern) {
		return { format: 'custom', confidence: 0.9 };
	}

	// Fallback: treat simple expressions as LaTeX
	// The LaTeX parser handles basic expressions like "x + 1" correctly
	return { format: 'latex', confidence: 0.5 };
}
