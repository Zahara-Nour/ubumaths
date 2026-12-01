/**
 * Générateur LaTeX de MathAST.
 *
 * Écrit un arbre en AMS-LaTeX (délimiteurs `\left( … \right)`). Contrat : le
 * LaTeX produit se RELIT par `parseLatex` au même arbre, ou au moins à la même
 * valeur. D'où des parenthèses posées selon le contexte (`common/sign-parentheses.ts` :
 * somme sous un signe, facteur qui commence par un signe, base d'une puissance,
 * portée de `\lim`…), un `\times` entre deux chiffres juxtaposés, et la
 * réécriture des nombres en notation scientifique JS (`1e-7` → `10^{-7}`), que
 * le parseur LaTeX ne lit pas.
 */

import type {
	MathNode,
	NumberNode,
	VariableNode,
	GreekLetterNode,
	SymbolNode,
	HoleNode,
	AdditionNode,
	SubtractionNode,
	MultiplicationNode,
	DivisionNode,
	OppositeNode,
	PositiveNode,
	PercentageNode,
	FunctionNode,
	DelimiterNode,
	SubscriptNode,
	SuperscriptNode,
	RelationNode,
	UnitNode,
	CompositionNode,
	MatrixNode,
	ComplexNode,
	InfinityNode,
	SignedZeroNode,
	LimitNode,
	MathSymbol,
	RelationType,
	GreekLetter,
	NodeMetadata
} from './types';
import { formatPointNames } from './common/point-names';
import { indexedVariableLatex } from './common/indexed-names';
import { flattenRelationChain } from './flatten';
import { divide, multiply, number, opposite, parentheses, superscript } from './factory';
import { transformAST } from './visitor';
import { format } from './units/formatter';
import { agreeUnitWriting } from './units/plural';
import { isLimit, isMultiplication, isNumber, isUnit } from './guards';
import { juxtaposedTerms } from './parser/juxtaposed-quantities';
import {
	needsParenthesesAsPowerBase,
	needsParenthesesAsRightFactor,
	needsParenthesesAsRightTerm,
	needsParenthesesUnderFactorial,
	needsParenthesesUnderOpposite,
	needsParenthesesUnderPercent,
	needsParenthesesUnderSign
} from './common/sign-parentheses';

// =============================================================================
// Types
// =============================================================================

/**
 * A styled span for coalescence-based rendering.
 * Adjacent spans with the same color are merged before final output.
 * Style (bold/italic) is applied per-span independently.
 */
type ColoredSpan = {
	text: string;
	color?: string;
	style?: 'normal' | 'bold' | 'italic';
};

// =============================================================================
// Options
// =============================================================================

export interface LatexGeneratorOptions {
	readonly renderMetadata?: boolean; // default: false
	/**
	 * When true, emit `?` instead of `\placeholder[N]{}` for HoleNodes.
	 *
	 * Why: the custom parser creates HoleNodes with local 1-based indices
	 * (each parseCustomSafe call restarts its counter at 1). But the question
	 * generation pipeline needs global 0-based indices across the entire statement
	 * (including text blanks and expression answerFormat blanks). The module
	 * assignBlankIndices handles this — it expects raw `?` characters and replaces
	 * them with `\placeholder[N]{}` using a single global counter.
	 *
	 * Without this option, the pipeline would need to revert \placeholder[N]{} → ?
	 * after every toLatex call, doing work only to undo it.
	 */
	readonly preserveHoles?: boolean; // default: false
}

// =============================================================================
// Symbol Mappings
// =============================================================================

const SYMBOL_MAP: Record<MathSymbol, string> = {
	infinity: '\\infty',
	emptyset: '\\emptyset',
	partial: '\\partial',
	nabla: '\\nabla',
	forall: '\\forall',
	exists: '\\exists',
	nexists: '\\nexists',
	in: '\\in',
	notin: '\\notin',
	subset: '\\subset',
	supset: '\\supset',
	subseteq: '\\subseteq',
	supseteq: '\\supseteq',
	union: '\\cup',
	intersection: '\\cap',
	setminus: '\\setminus',
	therefore: '\\therefore',
	because: '\\because',
	qed: '\\blacksquare',
	aleph: '\\aleph',
	beth: '\\beth',
	ell: '\\ell',
	wp: '\\wp',
	Re: '\\Re',
	Im: '\\Im',
	hbar: '\\hbar',
	degree: '^\\circ',
	prime: "'",
	dprime: "''",
	approx: '\\approx',
	simeq: '\\simeq',
	cong: '\\cong',
	propto: '\\propto',
	perp: '\\perp',
	parallel: '\\parallel',
	angle: '\\angle',
	measuredangle: '\\measuredangle',
	triangle: '\\triangle',
	square: '\\square',
	diamond: '\\diamond',
	star: '\\star',
	circ: '\\circ',
	bullet: '\\bullet',
	cdot: '\\cdot',
	times: '\\times',
	div: '\\div',
	pm: '\\pm',
	mp: '\\mp',
	ast: '\\ast',
	oplus: '\\oplus',
	ominus: '\\ominus',
	otimes: '\\otimes',
	odot: '\\odot'
};

export const RELATION_MAP: Record<RelationType, string> = {
	'=': '=',
	'<': '<',
	'>': '>',
	'<=': '\\leqslant',
	'>=': '\\geqslant',
	'!=': '\\neq',
	'≡': '\\equiv',
	'≢': '\\not\\equiv',
	'≈': '\\approx',
	'≃': '\\simeq',
	'∼': '\\sim',
	'≺': '\\prec',
	'≻': '\\succ',
	'⊂': '\\subset',
	'⊃': '\\supset',
	'⊆': '\\subseteq',
	'⊇': '\\supseteq',
	'∈': '\\in',
	'∉': '\\notin',
	'⟹': '\\Rightarrow',
	'⟺': '\\Leftrightarrow',
	'⟸': '\\Leftarrow'
};

// Uppercase Greek letters that are just roman letters in LaTeX
// NOTE: We only support lowercase Greek letters (pi, alpha, beta, gamma, theta)
// This set is kept for potential future expansion but is currently empty
const GREEK_ROMAN_UPPERCASE = new Set<GreekLetter>([]);

const GREEK_ROMAN_MAP: Record<string, string> = {
	// Empty - we only support lowercase Greek letters
};

// Known functions that should use \name syntax
const KNOWN_FUNCTIONS = new Set([
	'sin',
	'cos',
	'tan',
	'cot',
	'sec',
	'csc',
	'arcsin',
	'arccos',
	'arctan',
	'sinh',
	'cosh',
	'tanh',
	'ln',
	'log',
	'exp',
	'lim',
	'min',
	'max',
	'sup',
	'inf',
	'det',
	'dim',
	'ker',
	'deg',
	'gcd',
	'lcm',
	'arg',
	'mod'
]);

/** `factorial(x)` sans puissance, base ni dérivée : s'écrit `x!` */
function isPlainFactorial(node: FunctionNode): boolean {
	return (
		node.name === 'factorial' &&
		node.args.length === 1 &&
		!node.power &&
		!node.base &&
		!node.derivativeOrder &&
		!node.isInverse
	);
}

/** `binom(n, k)` sans puissance, base ni dérivée : s'écrit `\binom{n}{k}` */
function isPlainBinom(node: FunctionNode): boolean {
	return (
		node.name === 'binom' &&
		node.args.length === 2 &&
		!node.power &&
		!node.base &&
		!node.derivativeOrder &&
		!node.isInverse
	);
}

// =============================================================================
// Notation scientifique JS → puissance de 10
// =============================================================================

/**
 * Chaîne d'un nombre en notation scientifique JS : `String(1e-7)` = '1e-7',
 * `String(1e21)` = '1e+21', `String(1.5e-7)` = '1.5e-7'.
 */
const SCIENTIFIC_NUMBER = /^(\d+(?:\.\d+)?)[eE]([+-]?)(\d+)$/;

/**
 * Le parseur LaTeX ne lit pas la notation scientifique (`e` = constante
 * d'Euler, décision de David du 2026-10-10) : `1e-7` écrit tel quel se
 * relirait 1·e − 7. Un tel nombre s'écrit donc `10^{-7}`, ou
 * `1.5 \times 10^{-7}` quand la mantisse n'est pas 1 (même forme que ce que
 * le parseur rend pour `1{,}5\times10^{-7}`).
 */
function expandScientificNumber(node: NumberNode): MathNode | undefined {
	const match = SCIENTIFIC_NUMBER.exec(node.value);
	if (!match) return undefined;
	const [, mantissa, sign, digits] = match;
	const exponentDigits = number(String(Number(digits)));
	const exponent = sign === '-' ? opposite(exponentDigits) : exponentDigits;
	if (Number(mantissa) === 1) return superscript(number('10'), exponent, node.metadata);
	return multiply(number(mantissa), superscript(number('10'), exponent), 'cross', {
		metadata: node.metadata
	});
}

/**
 * L'arbre contient-il un nombre en notation scientifique ? Parcours générique
 * des champs (tous types de nœuds), sans allocation : `toLatex` est appelé
 * très souvent, la réécriture ne se paie que si elle sert.
 */
function containsScientificNumber(value: unknown): boolean {
	if (Array.isArray(value)) return value.some(containsScientificNumber);
	if (typeof value !== 'object' || value === null) return false;
	if ('type' in value && value.type === 'number' && 'value' in value) {
		return typeof value.value === 'string' && SCIENTIFIC_NUMBER.test(value.value);
	}
	for (const child of Object.values(value)) {
		if (containsScientificNumber(child)) return true;
	}
	return false;
}

/**
 * Remplace chaque nombre en notation scientifique par sa puissance de 10.
 *
 * L'écriture réécrite doit se relire à la même valeur dans TOUT contexte. Les
 * règles de parenthèses du générateur (base d'une puissance, facteur qui
 * commence par un signe…) s'appliquent seules à la forme réécrite ; trois
 * contextes restent, où l'ancienne écriture `1.5e-7` était un atome et la
 * nouvelle ne l'est plus :
 * - facteur de DROITE d'un produit implicite : `\pi 10^{-7}` serait refusé
 *   (« nombre écrit après un facteur ») → `\pi \left( 10^{-7} \right)` ;
 * - facteur de GAUCHE d'un produit implicite dont le droit commence par un chiffre :
 *   `10^{-7} 2` serait refusé → `10^{-7} \times 2` ;
 * - dénominateur d'une division EN LIGNE : `\pi / 1.5 \times 10^{-7}` se
 *   relirait (π/1,5)·10⁻⁷ → `\pi / \left( 1.5 \times 10^{-7} \right)`.
 * Ces retouches ne portent que sur un nombre réécrit : le reste de
 * l'arbre garde exactement son écriture.
 */
export function withoutScientificNumbers(node: MathNode): MathNode {
	if (!containsScientificNumber(node)) return node;
	const expanded = new WeakSet<MathNode>();
	return transformAST(node, {
		leaveNumber: (n) => {
			const written = expandScientificNumber(n);
			if (written) expanded.add(written);
			return written;
		},
		leaveMultiplication: (n) => {
			if (n.displayStyle !== 'implicit') return undefined;
			// Réécrit à GAUCHE, nombre à droite : `10^{-7} 2` serait refusé → `10^{-7} \times 2`
			const leftCore = n.left.type === 'opposite' ? n.left.operand : n.left;
			if (expanded.has(leftCore) && startsWithNumber(n.right)) {
				return multiply(n.left, n.right, 'cross', {
					operatorMetadata: n.operatorMetadata,
					metadata: n.metadata
				});
			}
			if (!expanded.has(n.right)) return undefined;
			return multiply(n.left, parentheses(n.right), n.displayStyle, {
				operatorMetadata: n.operatorMetadata,
				metadata: n.metadata
			});
		},
		leaveDivision: (n) => {
			if (n.displayStyle === 'fraction') return undefined;
			const denominator = n.denominator;
			const core = denominator.type === 'opposite' ? denominator.operand : denominator;
			if (!expanded.has(core) || core.type !== 'multiplication') return undefined;
			return divide(n.numerator, parentheses(denominator), n.displayStyle, {
				operatorMetadata: n.operatorMetadata,
				metadata: n.metadata
			});
		}
	});
}

// =============================================================================
// Portée de \lim
// =============================================================================

/**
 * `\lim` sans parenthèses porte sur toute l'expression qui suit (décision du
 * 2026-10-07) : le parseur n'arrête son argument qu'à la fin du groupe, devant
 * une relation, ou devant un opérateur (ou une juxtaposition) suivi d'un autre
 * `\lim`. Règle d'écriture qui en découle : toute limite non FINALE — suivie,
 * au même niveau, d'autre chose qu'un `\lim` — est parenthésée, et le corps
 * d'une limite qui contient lui-même « opérateur + \lim » aussi.
 *
 * Les décisions d'un nœud ne dépendent que de son sous-arbre (nœuds
 * immuables) : elles sont mémorisées, sinon les parcours de bords gauche et
 * droit se répètent à chaque niveau.
 */
export interface OperandWraps {
	readonly left: boolean;
	readonly right: boolean;
}

const containsLimitCache = new WeakMap<MathNode, boolean>();
const operandWrapsCache = new WeakMap<MathNode, OperandWraps | null>();

/** Le sous-arbre contient-il une limite (ailleurs que dans un délimiteur) ? */
function containsExposedLimit(node: MathNode): boolean {
	const cached = containsLimitCache.get(node);
	if (cached !== undefined) return cached;
	let result: boolean;
	switch (node.type) {
		case 'limit':
			result = true;
			break;
		case 'addition':
		case 'subtraction':
		case 'multiplication':
			result = containsExposedLimit(node.left) || containsExposedLimit(node.right);
			break;
		case 'division':
			result =
				node.displayStyle !== 'fraction' &&
				(containsExposedLimit(node.numerator) || containsExposedLimit(node.denominator));
			break;
		case 'opposite':
		case 'positive':
			result = containsExposedLimit(node.operand);
			break;
		default:
			result = false;
	}
	containsLimitCache.set(node, result);
	return result;
}

/**
 * Le numérateur ou le dénominateur d'un `\\dfrac`, sans la parenthèse de
 * groupement qui l'enveloppe tout entier : la barre groupe déjà. `(x^2-1)/(x+1)`
 * tapé en ligne a besoin de ses parenthèses pour le `/`, pas sa fraction
 * (E9 du chantier ecarts-verifs). L'arbre les garde — la réécriture en ligne
 * et les unités (`1/(2[s])`) en ont besoin ; seul le LaTeX les tait. Un
 * crochet de calcul (`shape: 'square'`) reste : c'est un choix d'écriture.
 */
function fractionPart(node: MathNode): MathNode {
	if (node.type !== 'delimiter' || node.delimiters !== 'parentheses') return node;
	if (node.semantic !== 'grouping' || node.shape !== undefined) return node;
	return node.content;
}

/**
 * Parenthèses des deux opérandes d'un opérateur binaire écrit EN LIGNE (somme,
 * différence, produit, quotient `/` ou `:`), limites comprises. Null pour tout
 * autre nœud (`\dfrac` groupe déjà).
 */
export function binaryOperandWraps(node: MathNode): OperandWraps | null {
	const cached = operandWrapsCache.get(node);
	if (cached !== undefined) return cached;
	let left: MathNode;
	let right: MathNode;
	let wrapLeft: boolean;
	let wrapRight: boolean;
	switch (node.type) {
		case 'addition':
		case 'subtraction':
			left = node.left;
			right = node.right;
			wrapLeft = false;
			wrapRight = needsParenthesesAsRightTerm(right, node.type);
			break;
		case 'multiplication':
			left = node.left;
			right = node.right;
			wrapLeft = needsParenthesesUnderSign(left);
			wrapRight = needsParenthesesAsRightFactor(right);
			break;
		case 'division':
			if (node.displayStyle === 'fraction') {
				operandWrapsCache.set(node, null);
				return null;
			}
			left = node.numerator;
			right = node.denominator;
			wrapLeft = needsParenthesesUnderSign(left);
			wrapRight = needsParenthesesUnderSign(right);
			break;
		default:
			operandWrapsCache.set(node, null);
			return null;
	}
	if (!wrapLeft && endsWithLimit(left) && (wrapRight || !startsWithLimit(right))) {
		wrapLeft = true;
	}
	const wraps = { left: wrapLeft, right: wrapRight };
	operandWrapsCache.set(node, wraps);
	return wraps;
}

/** Le rendu de `node` commence-t-il par un `\lim` non parenthésé ? */
function startsWithLimit(node: MathNode): boolean {
	if (isLimit(node)) return true;
	if (!containsExposedLimit(node)) return false;
	const wraps = binaryOperandWraps(node);
	if (wraps === null || wraps.left) return false;
	return startsWithLimit(node.type === 'division' ? node.numerator : binaryLeft(node));
}

/** Le rendu de `node` finit-il par une limite non parenthésée ? */
function endsWithLimit(node: MathNode): boolean {
	if (isLimit(node)) return true;
	if (!containsExposedLimit(node)) return false;
	if (node.type === 'opposite') {
		return !needsParenthesesUnderOpposite(node.operand) && endsWithLimit(node.operand);
	}
	if (node.type === 'positive') return endsWithLimit(node.operand);
	const wraps = binaryOperandWraps(node);
	if (wraps === null || wraps.right) return false;
	return endsWithLimit(node.type === 'division' ? node.denominator : binaryRight(node));
}

/**
 * Le rendu de `node` contient-il, à son niveau, un opérateur (ou une
 * juxtaposition) suivi d'un `\lim` ? Corps d'une limite : il faut alors le
 * parenthéser, sinon la limite extérieure s'arrêterait devant.
 */
function hasLimitBreak(node: MathNode): boolean {
	if (!containsExposedLimit(node)) return false;
	if (node.type === 'opposite') {
		return !needsParenthesesUnderOpposite(node.operand) && hasLimitBreak(node.operand);
	}
	if (node.type === 'positive') return hasLimitBreak(node.operand);
	const wraps = binaryOperandWraps(node);
	if (wraps === null) return false;
	const left = node.type === 'division' ? node.numerator : binaryLeft(node);
	const right = node.type === 'division' ? node.denominator : binaryRight(node);
	return (
		(!wraps.right && (startsWithLimit(right) || hasLimitBreak(right))) ||
		(!wraps.left && hasLimitBreak(left))
	);
}

function binaryLeft(node: MathNode): MathNode {
	return node.type === 'addition' || node.type === 'subtraction' || node.type === 'multiplication'
		? node.left
		: node;
}

function binaryRight(node: MathNode): MathNode {
	return node.type === 'addition' || node.type === 'subtraction' || node.type === 'multiplication'
		? node.right
		: node;
}

// =============================================================================
// Delimiter Metadata Helpers
// =============================================================================

/**
 * Gets the metadata for the left delimiter of a DelimiterNode or FunctionNode.
 * Falls back to delimiterMetadata if leftDelimiterMetadata is not present.
 */
function getLeftDelimiterMetadata(node: DelimiterNode | FunctionNode): NodeMetadata | undefined {
	return node.leftDelimiterMetadata ?? node.delimiterMetadata;
}

/**
 * Gets the metadata for the right delimiter of a DelimiterNode or FunctionNode.
 * Falls back to delimiterMetadata if rightDelimiterMetadata is not present.
 */
function getRightDelimiterMetadata(node: DelimiterNode | FunctionNode): NodeMetadata | undefined {
	return node.rightDelimiterMetadata ?? node.delimiterMetadata;
}

// =============================================================================
// Generator Class
// =============================================================================

export class LatexGenerator {
	private readonly options: Required<LatexGeneratorOptions>;
	private spans: ColoredSpan[] = [];

	constructor(options?: LatexGeneratorOptions) {
		this.options = {
			renderMetadata: options?.renderMetadata ?? false,
			preserveHoles: options?.preserveHoles ?? false
		};
	}

	generate(input: MathNode): string {
		// Les parenthèses se décident sur la forme écrite : `(10^{-7})^2`.
		const node = withoutScientificNumbers(input);
		if (!this.options.renderMetadata) {
			// Mode simple (existing behavior): generate without coalescence
			return this.generateNode(node);
		}
		// Mode coalescence: use spans and merge adjacent colors
		this.spans = [];
		this.visitWithSpans(node);
		return this.coalesceAndRender();
	}

	// =========================================================================
	// Coalescence Mode: Span-based Rendering
	// =========================================================================

	/**
	 * Emits a span with optional color and style metadata.
	 */
	private emit(text: string, metadata?: NodeMetadata): void {
		this.spans.push({ text, color: metadata?.color, style: metadata?.style });
	}

	/**
	 * Coalesces adjacent spans with the same color and style, then renders to LaTeX.
	 */
	private coalesceAndRender(): string {
		// Merge adjacent spans with the same color AND style
		const coalesced = this.spans.reduce((acc, span) => {
			const last = acc[acc.length - 1];
			if (last && last.color === span.color && last.style === span.style) {
				last.text += span.text;
			} else {
				acc.push({ ...span });
			}
			return acc;
		}, [] as ColoredSpan[]);

		// Render to LaTeX
		return coalesced
			.map((s) => {
				let result = s.text;

				// Apply style first (innermost)
				if (s.style === 'bold') {
					result = `\\mathbf{${result}}`;
				} else if (s.style === 'italic') {
					result = `\\mathit{${result}}`;
				}

				// Apply color (outermost)
				if (s.color) {
					result = `\\textcolor{${s.color}}{${result}}`;
				}

				return result;
			})
			.join('');
	}

	/**
	 * Traverses the AST and emits colored spans for each component.
	 * Uses extended metadata (operatorMetadata, delimiterMetadata, etc.)
	 * to color individual parts of the expression.
	 */
	private visitWithSpans(node: MathNode): void {
		switch (node.type) {
			case 'number':
				this.emit(node.value, node.metadata);
				break;

			case 'variable':
				if ([...node.name].length === 1) {
					this.emit(node.name, node.metadata);
				} else {
					// `x_1` : un nom indicé, rendu comme un indice (`indexedVariableLatex`)
					this.emit(indexedVariableLatex(node.name) ?? `\\mathit{${node.name}}`, node.metadata);
				}
				break;

			case 'greek':
				if (GREEK_ROMAN_UPPERCASE.has(node.letter)) {
					this.emit(GREEK_ROMAN_MAP[node.letter], node.metadata);
				} else {
					this.emit(`\\${node.letter}`, node.metadata);
				}
				break;

			case 'symbol':
				this.emit(SYMBOL_MAP[node.symbol], node.metadata);
				break;

			case 'addition':
			case 'subtraction': {
				// Durée composée : `2~\unit{h}~30~\unit{min}`, sans `+`
				const juxtaposed = node.type === 'addition' ? juxtaposedTerms(node) : null;
				if (juxtaposed) {
					juxtaposed.forEach((term, i) => {
						if (i > 0) this.emit('~', node.operatorMetadata ?? node.metadata);
						this.visitWithSpans(term);
					});
					break;
				}
				// Mêmes parenthèses que generateAddition / generateSubtraction
				const wrapRight = needsParenthesesAsRightTerm(node.right, node.type);
				const wrapLeft = binaryOperandWraps(node)?.left ?? false;
				if (wrapLeft) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.left);
				if (wrapLeft) this.emit(' \\right)', node.metadata);
				this.emit(node.type === 'addition' ? ' + ' : ' - ', node.operatorMetadata ?? node.metadata);
				if (wrapRight) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.right);
				if (wrapRight) this.emit(' \\right)', node.metadata);
				break;
			}

			case 'multiplication': {
				// Mêmes parenthèses que generateMultiplication
				const wrapLeft = binaryOperandWraps(node)?.left ?? false;
				const wrapRight = needsParenthesesAsRightFactor(node.right);
				if (wrapLeft) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.left);
				if (wrapLeft) this.emit(' \\right)', node.metadata);
				this.visitMultiplicationOperatorSpan(node);
				if (wrapRight) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.right);
				if (wrapRight) this.emit(' \\right)', node.metadata);
				break;
			}

			case 'division':
				this.visitDivisionSpans(node);
				break;

			case 'opposite': {
				// Même parenthésage que generateOpposite : sans lui, −(x + 2) s'écrivait
				// `-x + 2` dans les étapes pédagogiques (mesuré, revues de #838).
				const wrap = needsParenthesesUnderOpposite(node.operand);
				this.emit('-', node.operatorMetadata ?? node.metadata);
				if (wrap) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.operand);
				if (wrap) this.emit(' \\right)', node.metadata);
				break;
			}

			case 'positive':
				this.emit('+', node.operatorMetadata ?? node.metadata);
				this.visitWithSpans(node.operand);
				break;

			case 'percentage': {
				const wrap = needsParenthesesUnderPercent(node.operand);
				if (wrap) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.operand);
				if (wrap) this.emit(' \\right)', node.metadata);
				this.emit('\\,\\%', node.metadata);
				break;
			}

			case 'function':
				this.visitFunctionSpans(node);
				break;

			case 'delimiter':
				this.visitDelimiterSpans(node);
				break;

			case 'subscript':
				this.visitWithSpans(node.base);
				this.emit('_', node.metadata);
				this.emit('{', node.metadata);
				this.visitWithSpans(node.subscript);
				this.emit('}', node.metadata);
				break;

			case 'superscript':
				// Base à parenthéser (somme, opposé, quotient, grandeur) : voir generateSuperscript
				if (wrapsAsLatexPowerBase(node.base)) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.base);
				if (wrapsAsLatexPowerBase(node.base)) this.emit(' \\right)', node.metadata);
				this.emit('^', node.metadata);
				this.emit('{', node.metadata);
				this.visitWithSpans(node.superscript);
				this.emit('}', node.metadata);
				break;

			case 'relation':
				this.visitRelationSpans(node);
				break;

			case 'unit':
				this.visitUnitSpans(node);
				break;

			case 'hole':
				this.emit(
					this.options.preserveHoles ? '?' : `\\placeholder[${node.index}]{}`,
					node.metadata
				);
				break;

			case 'constant':
				this.emit(node.constant === 'euler' ? '\\exponentialE' : '\\pi', node.metadata);
				break;

			case 'segmentLength':
			case 'figureName':
				this.emit(formatPointNames(node.points), node.metadata);
				break;

			case 'composition':
				this.visitCompositionSpans(node);
				break;

			case 'matrix':
				this.visitMatrixSpans(node);
				break;

			case 'complex':
				this.visitComplexSpans(node);
				break;

			case 'infinity':
				this.visitInfinitySpans(node);
				break;

			case 'signed-zero':
				this.visitSignedZeroSpans(node);
				break;

			case 'limit':
				this.visitLimitSpans(node);
				break;

			case 'boolean':
				this.emit(node.value ? '\\text{vrai}' : '\\text{faux}', node.metadata);
				break;

			case 'logical':
				this.visitWithSpans(node.left);
				this.emit(
					node.operator === 'and' ? ' \\land ' : ' \\lor ',
					node.operatorMetadata ?? node.metadata
				);
				this.visitWithSpans(node.right);
				break;

			case 'logical-not':
				this.emit('\\lnot ', node.operatorMetadata ?? node.metadata);
				this.visitWithSpans(node.operand);
				break;

			case 'piecewise': {
				this.emit('\\begin{cases} ', node.metadata);
				const total = node.pieces.length + (node.otherwise !== undefined ? 1 : 0);
				let i = 0;
				for (const p of node.pieces) {
					this.visitWithSpans(p.value);
					this.emit(' & ', undefined);
					this.visitWithSpans(p.condition);
					if (++i < total) this.emit(' \\\\ ', undefined);
				}
				if (node.otherwise !== undefined) {
					this.visitWithSpans(node.otherwise);
					this.emit(' & \\text{sinon}', undefined);
				}
				this.emit(' \\end{cases}', undefined);
				break;
			}

			default: {
				const exhaustive: never = node;
				throw new Error(`Unknown node type: ${(exhaustive as MathNode).type}`);
			}
		}
	}

	/**
	 * Emits the multiplication operator span based on display style.
	 */
	private visitMultiplicationOperatorSpan(node: MultiplicationNode): void {
		const opMeta = node.operatorMetadata ?? node.metadata;
		switch (node.displayStyle) {
			case 'implicit':
				if (juxtaposesDigits(node) || juxtaposesQuantities(node)) this.emit(' \\times ', opMeta);
				else this.emit(' ', opMeta);
				break;
			case 'dot':
				this.emit(' \\cdot ', opMeta);
				break;
			case 'cross':
				this.emit(' \\times ', opMeta);
				break;
			case 'star':
				this.emit(' * ', opMeta);
				break;
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown multiplication style: ${exhaustive}`);
			}
		}
	}

	/**
	 * Emits spans for a division node.
	 */
	private visitDivisionSpans(node: DivisionNode): void {
		const opMeta = node.operatorMetadata ?? node.metadata;
		switch (node.displayStyle) {
			case 'fraction':
				this.emit('\\dfrac{', opMeta);
				this.visitWithSpans(fractionPart(node.numerator));
				this.emit('}{', opMeta);
				this.visitWithSpans(fractionPart(node.denominator));
				this.emit('}', opMeta);
				break;
			case 'inline':
			case 'ratio': {
				// Limite non finale : parenthésée (voir binaryOperandWraps)
				const wrapLeft = endsWithLimit(node.numerator) && !startsWithLimit(node.denominator);
				if (wrapLeft) this.emit('\\left( ', node.metadata);
				this.visitWithSpans(node.numerator);
				if (wrapLeft) this.emit(' \\right)', node.metadata);
				this.emit(node.displayStyle === 'inline' ? ' / ' : ' : ', opMeta);
				this.visitWithSpans(node.denominator);
				break;
			}
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown division style: ${exhaustive}`);
			}
		}
	}

	/**
	 * Emits spans for a delimiter node.
	 */
	private visitDelimiterSpans(node: DelimiterNode): void {
		const leftMeta = getLeftDelimiterMetadata(node) ?? node.metadata;
		const rightMeta = getRightDelimiterMetadata(node) ?? node.metadata;

		switch (node.delimiters) {
			case 'parentheses': {
				// Crochet de calcul (`shape: 'square'`) : \left[ … \right]
				const square = node.shape === 'square';
				this.emit(square ? '\\left[ ' : '\\left( ', leftMeta);
				this.visitWithSpans(node.content);
				this.emit(square ? ' \\right]' : ' \\right)', rightMeta);
				break;
			}
			default: {
				const exhaustive: never = node.delimiters;
				throw new Error(`Unknown delimiter type: ${exhaustive}`);
			}
		}
	}

	/**
	 * Emits spans for a function node.
	 * Special cases:
	 * - abs(x) is rendered as |x| using \left| \right|
	 * - floor(x) is rendered as \lfloor x \rfloor
	 * - ceil(x) is rendered as \lceil x \rceil
	 * - sqrt(x) is rendered as \sqrt{x} (not sqrt\left( x \right))
	 * - cbrt(x) is rendered as \sqrt[3]{x}
	 * - root(x, n) is rendered as \sqrt[n]{x}
	 * Handles derivativeOrder (f', f'', f^{(n)}) and isInverse (f^{-1})
	 */
	private visitFunctionSpans(node: FunctionNode): void {
		// Special case: abs function renders as |x|
		if (node.name === 'abs' && node.args.length === 1 && !node.power && !node.base) {
			const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			this.emit('\\left| ', leftMeta);
			this.visitWithSpans(node.args[0]);
			this.emit(' \\right|', rightMeta);
			return;
		}

		// Special case: floor function renders as \lfloor x \rfloor
		if (node.name === 'floor' && node.args.length === 1 && !node.power && !node.base) {
			const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			this.emit('\\lfloor ', leftMeta);
			this.visitWithSpans(node.args[0]);
			this.emit(' \\rfloor', rightMeta);
			return;
		}

		// Special case: ceil function renders as \lceil x \rceil
		if (node.name === 'ceil' && node.args.length === 1 && !node.power && !node.base) {
			const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			this.emit('\\lceil ', leftMeta);
			this.visitWithSpans(node.args[0]);
			this.emit(' \\rceil', rightMeta);
			return;
		}

		// Factorielle `n!` et coefficient binomial `\binom{n}{k}` : la notation du
		// tableau, relue par les deux parseurs LaTeX (cf. parser/factorial-notation)
		if (isPlainFactorial(node)) {
			const wrap = needsParenthesesUnderFactorial(node.args[0]);
			if (wrap) this.emit('\\left( ', node.metadata);
			this.visitWithSpans(node.args[0]);
			if (wrap) this.emit(' \\right)', node.metadata);
			this.emit('!', node.nameMetadata ?? node.metadata);
			return;
		}
		if (isPlainBinom(node)) {
			this.emit('\\binom{', node.nameMetadata ?? node.metadata);
			this.visitWithSpans(node.args[0]);
			this.emit('}{', node.metadata);
			this.visitWithSpans(node.args[1]);
			this.emit('}', node.metadata);
			return;
		}

		// Special case: sqrt, cbrt, root functions use \sqrt{} syntax instead of function call syntax.
		// This is necessary for LaTeX round-trip compatibility:
		// - LaTeX parser expects \sqrt{x} or \sqrt[n]{x}
		// - Without this, we would generate "sqrt\left( x \right)" which fails to parse back
		// - sqrt uses: \sqrt{radicand}
		// - sqrt with base (nth root) uses: \sqrt[index]{radicand}
		// - cbrt (cube root) uses: \sqrt[3]{radicand}
		// - root(radicand, index) uses: \sqrt[index]{radicand}
		if (node.name === 'sqrt' && node.args.length === 1 && !node.power) {
			if (node.base) {
				// Nth root: \sqrt[n]{x} - the index is stored in node.base
				this.emit('\\sqrt[', node.nameMetadata ?? node.metadata);
				this.visitWithSpans(node.base);
				this.emit(']{', node.metadata);
				this.visitWithSpans(node.args[0]);
				this.emit('}', node.metadata);
			} else {
				// Square root: \sqrt{x}
				this.emit('\\sqrt{', node.nameMetadata ?? node.metadata);
				this.visitWithSpans(node.args[0]);
				this.emit('}', node.metadata);
			}
			return;
		}

		if (node.name === 'cbrt' && node.args.length === 1 && !node.power && !node.base) {
			// Cube root: \sqrt[3]{x}
			this.emit('\\sqrt[3]{', node.nameMetadata ?? node.metadata);
			this.visitWithSpans(node.args[0]);
			this.emit('}', node.metadata);
			return;
		}

		if (node.name === 'root' && node.args.length === 2 && !node.power && !node.base) {
			// General nth root: root(radicand, index) → \sqrt[index]{radicand}
			this.emit('\\sqrt[', node.nameMetadata ?? node.metadata);
			this.visitWithSpans(node.args[1]); // index is second argument
			this.emit(']{', node.metadata);
			this.visitWithSpans(node.args[0]); // radicand is first argument
			this.emit('}', node.metadata);
			return;
		}

		const isKnown = KNOWN_FUNCTIONS.has(node.name);
		const funcName = isKnown ? `\\${node.name}` : indexedNameLatex(node.name);

		// Emit function name
		this.emit(funcName, node.nameMetadata ?? node.metadata);

		// Emit derivative notation (takes priority over power)
		if (node.derivativeOrder !== undefined && node.derivativeOrder > 0) {
			if (node.derivativeOrder <= 3) {
				// Use prime notation: f', f'', f'''
				this.emit("'".repeat(node.derivativeOrder), node.metadata);
			} else {
				// Use parenthetical notation: f^{(n)}
				this.emit(`^{(${node.derivativeOrder})}`, node.metadata);
			}
		}

		// Emit inverse notation (f^{-1}) - only if no derivative
		if (node.isInverse && !node.derivativeOrder) {
			this.emit('^{-1}', node.metadata);
		}

		// Emit power if present (only if no derivative and no inverse)
		if (node.power && !node.derivativeOrder && !node.isInverse) {
			this.emit('^{', node.metadata);
			this.visitWithSpans(node.power);
			this.emit('}', node.metadata);
		}

		// Emit base subscript if present (e.g., log_2)
		if (node.base) {
			this.emit('_{', node.metadata);
			this.visitWithSpans(node.base);
			this.emit('}', node.metadata);
		}

		// Emit parentheses and arguments
		// Skip parentheses for functions with no arguments (generic functions like f', f^{-1})
		if (node.args.length === 0) {
			return;
		}

		const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
		const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;

		this.emit('\\left( ', leftMeta);
		for (let i = 0; i < node.args.length; i++) {
			if (i > 0) {
				this.emit(', ', node.metadata);
			}
			this.visitWithSpans(node.args[i]);
		}
		this.emit(' \\right)', rightMeta);
	}

	/**
	 * Emits spans for a relation node (including chained relations).
	 */
	private visitRelationSpans(node: RelationNode): void {
		// Flatten the chain (works for both binary and nested relations)
		const flat = flattenRelationChain(node);

		// Build spans: operand0 relation0 operand1 relation1 operand2 ...
		// We need to walk the original nested structure to get relationMetadata
		this.visitRelationChainSpans(node, flat.operands.length);
	}

	/**
	 * Helper to recursively emit relation chain spans while preserving metadata.
	 */
	private visitRelationChainSpans(node: RelationNode, totalOperands: number): void {
		// If left is a relation, recurse into it first (left-associative nesting)
		if (node.left.type === 'relation') {
			this.visitRelationChainSpans(node.left, totalOperands - 1);
		} else {
			// Base case: emit the leftmost operand
			this.visitWithSpans(node.left);
		}

		// Emit the relation operator
		const relMeta = node.relationMetadata ?? node.metadata;
		this.emit(` ${RELATION_MAP[node.relation]} `, relMeta);

		// Emit the right operand
		this.visitWithSpans(node.right);
	}

	/**
	 * Emits spans for a unit node.
	 * When the UnitNode has metadata, it applies to the entire expression+unit.
	 * The unitMetadata can override just the unit part if specified.
	 */
	private visitUnitSpans(node: UnitNode): void {
		// Get the effective metadata for each part
		const nodeMeta = node.metadata;
		const unitMeta = node.unitMetadata ?? nodeMeta;

		// For the expression part, we need to visit it with the node's metadata
		// if the expression itself has no metadata
		this.visitWithSpansInherited(node.expression, nodeMeta);

		// Emit the tilde with the node's metadata (so it coalesces with the expression)
		this.emit('~', nodeMeta);

		// Emit the unit with unitMetadata (or fallback to node metadata)
		this.emit(
			`\\unit{${agreeUnitWriting(format(node.unit, 'original'), node.expression)}}`,
			unitMeta
		);
	}

	/**
	 * Emits spans for a composition node (f composed with g).
	 * Renders as: outer \circ inner
	 */
	private visitCompositionSpans(node: CompositionNode): void {
		const opMeta = node.operatorMetadata ?? node.metadata;
		this.visitWithSpans(node.outer);
		this.emit(' \\circ ', opMeta);
		this.visitWithSpans(node.inner);
	}

	/**
	 * Map MatrixType to LaTeX environment name.
	 * 'plain' maps to 'matrix', others map to themselves.
	 */
	private getLatexMatrixEnv(matrixType: string): string {
		return matrixType === 'plain' ? 'matrix' : matrixType;
	}

	/**
	 * Emits spans for a matrix node.
	 * Renders as \begin{matrixType}...\end{matrixType}
	 */
	private visitMatrixSpans(node: MatrixNode): void {
		const envName = this.getLatexMatrixEnv(node.matrixType);
		this.emit(`\\begin{${envName}}`, node.metadata);

		for (let i = 0; i < node.rows.length; i++) {
			const row = node.rows[i];
			for (let j = 0; j < row.length; j++) {
				this.visitWithSpans(row[j]);
				if (j < row.length - 1) {
					this.emit(' & ', node.metadata);
				}
			}
			if (i < node.rows.length - 1) {
				this.emit(' \\\\ ', node.metadata);
			}
		}

		this.emit(`\\end{${envName}}`, node.metadata);
	}

	/**
	 * Emits spans for a complex number node.
	 * Renders as: a + b\imaginaryI (with special cases for 0, 1, negative)
	 */
	private visitComplexSpans(node: ComplexNode): void {
		const isZero = (n: MathNode) => n.type === 'number' && n.value === '0';
		const isOne = (n: MathNode) => n.type === 'number' && n.value === '1';
		const isNegOne = (n: MathNode) =>
			n.type === 'opposite' && n.operand.type === 'number' && n.operand.value === '1';
		const isNegative = (n: MathNode) =>
			n.type === 'opposite' && n.operand.type === 'number' && n.operand.value !== '0';
		const absValue = (n: MathNode): MathNode => {
			if (n.type === 'opposite') {
				return n.operand;
			}
			return n;
		};

		const realIsZero = isZero(node.real);
		const imagIsZero = isZero(node.imaginary);
		const imagIsOne = isOne(node.imaginary);
		const imagIsNegOne = isNegOne(node.imaginary);
		const imagIsNegative = isNegative(node.imaginary);

		if (realIsZero && imagIsZero) {
			// 0 + 0i = 0
			this.emit('0', node.metadata);
		} else if (realIsZero && imagIsOne) {
			// 0 + 1i = i
			this.emit('\\imaginaryI', node.metadata);
		} else if (realIsZero && imagIsNegOne) {
			// 0 + (-1)i = -i
			this.emit('-\\imaginaryI', node.metadata);
		} else if (realIsZero) {
			// 0 + bi = bi (handles negative: 0 + (-4)i = -4i)
			this.visitWithSpans(node.imaginary);
			this.emit('\\imaginaryI', node.metadata);
		} else if (imagIsZero) {
			// a + 0i = a
			this.visitWithSpans(node.real);
		} else if (imagIsOne) {
			// a + 1i = a + i
			this.visitWithSpans(node.real);
			this.emit(' + ', node.metadata);
			this.emit('\\imaginaryI', node.metadata);
		} else if (imagIsNegOne) {
			// a + (-1)i = a - i
			this.visitWithSpans(node.real);
			this.emit(' - ', node.metadata);
			this.emit('\\imaginaryI', node.metadata);
		} else if (imagIsNegative) {
			// a + (-b)i = a - bi
			this.visitWithSpans(node.real);
			this.emit(' - ', node.metadata);
			this.visitWithSpans(absValue(node.imaginary));
			this.emit('\\imaginaryI', node.metadata);
		} else {
			// a + bi
			this.visitWithSpans(node.real);
			this.emit(' + ', node.metadata);
			this.visitWithSpans(node.imaginary);
			this.emit('\\imaginaryI', node.metadata);
		}
	}

	/**
	 * Emits spans for an infinity node.
	 * Renders as: +\infty or -\infty
	 */
	private visitInfinitySpans(node: InfinityNode): void {
		const sign = node.sign === 'positive' ? '+' : '-';
		this.emit(`${sign}\\infty`, node.metadata);
	}

	private visitSignedZeroSpans(node: SignedZeroNode): void {
		const sign = node.sign === 'positive' ? '+' : '-';
		this.emit(`0^{${sign}}`, node.metadata);
	}

	/**
	 * Emits spans for a limit node.
	 * Renders as: \lim_{x \to a} f(x)
	 * With direction: \lim_{x \to a^+} or \lim_{x \to a^-}
	 */
	private visitLimitSpans(node: LimitNode): void {
		this.emit('\\lim_{', node.metadata);
		this.emit(node.variable, node.metadata);
		this.emit(' \\to ', node.metadata);
		this.visitWithSpans(node.approach);
		if (node.direction === 'right') {
			this.emit('^{+}', node.metadata);
		} else if (node.direction === 'left') {
			this.emit('^{-}', node.metadata);
		}
		this.emit('} ', node.metadata);
		const wrapBody = hasLimitBreak(node.expression);
		if (wrapBody) this.emit('\\left( ', node.metadata);
		this.visitWithSpans(node.expression);
		if (wrapBody) this.emit(' \\right)', node.metadata);
	}

	/**
	 * Visits a node with inherited metadata.
	 * If the node has its own metadata, uses that; otherwise uses the inherited metadata.
	 */
	private visitWithSpansInherited(node: MathNode, inheritedMeta?: NodeMetadata): void {
		// Use the node's own metadata if present, otherwise inherit
		const effectiveMeta = node.metadata ?? inheritedMeta;

		// For leaf nodes, emit directly with effective metadata
		switch (node.type) {
			case 'number':
				this.emit(node.value, effectiveMeta);
				break;
			case 'variable':
				if ([...node.name].length === 1) {
					this.emit(node.name, effectiveMeta);
				} else {
					// `x_1` : un nom indicé, rendu comme un indice (`indexedVariableLatex`)
					this.emit(indexedVariableLatex(node.name) ?? `\\mathit{${node.name}}`, effectiveMeta);
				}
				break;
			case 'greek':
				if (GREEK_ROMAN_UPPERCASE.has(node.letter)) {
					this.emit(GREEK_ROMAN_MAP[node.letter], effectiveMeta);
				} else {
					this.emit(`\\${node.letter}`, effectiveMeta);
				}
				break;
			case 'symbol':
				this.emit(SYMBOL_MAP[node.symbol], effectiveMeta);
				break;
			case 'hole':
				this.emit(
					this.options.preserveHoles ? '?' : `\\placeholder[${node.index}]{}`,
					effectiveMeta
				);
				break;
			case 'constant':
				this.emit(node.constant === 'euler' ? '\\exponentialE' : '\\pi', effectiveMeta);
				break;
			case 'segmentLength':
			case 'figureName':
				this.emit(formatPointNames(node.points), effectiveMeta);
				break;
			default:
				// For complex nodes, use normal visitWithSpans
				// (they will handle their own metadata)
				this.visitWithSpans(node);
		}
	}

	// =========================================================================
	// Simple Mode: String-based Rendering (existing behavior)
	// =========================================================================

	private generateNode(node: MathNode): string {
		let content: string;

		switch (node.type) {
			case 'number':
				content = this.generateNumber(node);
				break;
			case 'variable':
				content = this.generateVariable(node);
				break;
			case 'greek':
				content = this.generateGreek(node);
				break;
			case 'symbol':
				content = this.generateSymbol(node);
				break;
			case 'addition':
				content = this.generateAddition(node);
				break;
			case 'subtraction':
				content = this.generateSubtraction(node);
				break;
			case 'multiplication':
				content = this.generateMultiplication(node);
				break;
			case 'division':
				content = this.generateDivision(node);
				break;
			case 'opposite':
				content = this.generateOpposite(node);
				break;
			case 'positive':
				content = this.generatePositive(node);
				break;
			case 'percentage':
				content = this.generatePercentage(node);
				break;
			case 'function':
				content = this.generateFunction(node);
				break;
			case 'delimiter':
				content = this.generateDelimiter(node);
				break;
			case 'subscript':
				content = this.generateSubscript(node);
				break;
			case 'superscript':
				content = this.generateSuperscript(node);
				break;
			case 'relation':
				content = this.generateRelation(node);
				break;
			case 'unit':
				content = this.generateUnit(node);
				break;
			case 'hole':
				content = this.generateHole(node);
				break;
			case 'constant':
				content = node.constant === 'euler' ? '\\exponentialE' : '\\pi';
				break;
			case 'segmentLength':
			case 'figureName':
				content = formatPointNames(node.points);
				break;
			case 'composition':
				content = this.generateComposition(node);
				break;
			case 'matrix':
				content = this.generateMatrix(node);
				break;
			case 'complex':
				content = this.generateComplex(node);
				break;
			case 'infinity':
				content = this.generateInfinity(node);
				break;
			case 'signed-zero':
				content = this.generateSignedZero(node);
				break;
			case 'limit':
				content = this.generateLimit(node);
				break;
			case 'boolean':
				content = node.value ? '\\text{vrai}' : '\\text{faux}';
				break;
			case 'logical':
				content =
					this.generateNode(node.left) +
					(node.operator === 'and' ? ' \\land ' : ' \\lor ') +
					this.generateNode(node.right);
				break;
			case 'logical-not':
				content = '\\lnot ' + this.generateNode(node.operand);
				break;
			case 'piecewise': {
				// Standard French/math notation: \begin{cases} value & condition \\ ... \end{cases}
				const rows = node.pieces.map(
					(p) => `${this.generateNode(p.value)} & ${this.generateNode(p.condition)}`
				);
				if (node.otherwise !== undefined) {
					rows.push(`${this.generateNode(node.otherwise)} & \\text{sinon}`);
				}
				content = `\\begin{cases} ${rows.join(' \\\\ ')} \\end{cases}`;
				break;
			}
			default: {
				const exhaustive: never = node;
				throw new Error(`Unknown node type: ${(exhaustive as MathNode).type}`);
			}
		}

		return this.wrapWithMetadata(content, node);
	}

	private generateNumber(node: NumberNode): string {
		return node.value;
	}

	private generateVariable(node: VariableNode): string {
		// Single character: render as-is
		if ([...node.name].length === 1) {
			return node.name;
		}
		// `x_1` : un nom indicé (le pipeline en fait une variable), rendu comme un indice
		const indexed = indexedVariableLatex(node.name);
		if (indexed !== null) return indexed;
		// Multi-character: use \mathit{}
		return `\\mathit{${node.name}}`;
	}

	private generateGreek(node: GreekLetterNode): string {
		// Check if this is an uppercase letter that's just a roman letter
		if (GREEK_ROMAN_UPPERCASE.has(node.letter)) {
			return GREEK_ROMAN_MAP[node.letter];
		}
		// Otherwise use \letter syntax
		return `\\${node.letter}`;
	}

	private generateSymbol(node: SymbolNode): string {
		return SYMBOL_MAP[node.symbol];
	}

	private generateAddition(node: AdditionNode): string {
		// Durée composée : `2~\unit{h}~30~\unit{min}` (une espace ordinaire serait ignorée)
		const juxtaposed = juxtaposedTerms(node);
		if (juxtaposed) return juxtaposed.map((term) => this.generateNode(term)).join('~');
		const left = this.groupLeftOperand(node);
		// `a + -b` : deux signes ne se suivent pas (voir needsParenthesesAsRightTerm).
		const renderedRight = this.generateNode(node.right);
		const right = needsParenthesesAsRightTerm(node.right, 'addition')
			? `\\left( ${renderedRight} \\right)`
			: renderedRight;
		return `${left} + ${right}`;
	}

	private generateSubtraction(node: SubtractionNode): string {
		const left = this.groupLeftOperand(node);
		// ⚠️ L'opérande DROIT seulement : `y − (x+1)` vaut `y − x − 1`, alors que
		// `y - x + 1` se relit `y − x + 1`. À gauche, `(x+1) − y` se rend
		// `x + 1 - y` sans ambiguïté, et parenthéser alourdirait pour rien.
		// Un terme qui commence par un signe aussi : `a - -b` (voir
		// needsParenthesesAsRightTerm).
		const renderedRight = this.generateNode(node.right);
		const right = needsParenthesesAsRightTerm(node.right, 'subtraction')
			? `\\left( ${renderedRight} \\right)`
			: renderedRight;
		return `${left} - ${right}`;
	}

	/**
	 * Parenthèse un rendu quand son nœud est une SOMME et que l'omettre
	 * changerait le sens.
	 *
	 * Le générateur ne parenthèse pas par priorité : il s'appuie sur la présence
	 * d'un nœud délimiteur, que le parseur pose mais qu'une construction interne
	 * — `differentiate`, `normalize`, `tidy` — ne pose pas. Mesuré, `(x+1)·y` se
	 * rendait `x + 1 y`, qui se relit `x + y`, et la dérivée de `(x²+1)/(x−1)`
	 * montrait son numérateur sous la forme `2 x x - 1 - x^2 + 1`.
	 */
	private groupIfSum(node: MathNode): string {
		const rendered = this.generateNode(node);
		return needsParenthesesUnderSign(node) ? `\\left( ${rendered} \\right)` : rendered;
	}

	/** Opérande gauche d'un opérateur en ligne, limites comprises : voir binaryOperandWraps. */
	private groupLeftOperand(node: AdditionNode | SubtractionNode | MultiplicationNode): string {
		const rendered = this.generateNode(node.left);
		return binaryOperandWraps(node)?.left ? `\\left( ${rendered} \\right)` : rendered;
	}

	private generateMultiplication(node: MultiplicationNode): string {
		// Les deux opérandes : `(x+1)y` comme `y(x+1)` perdent leur sens sans
		// parenthèses. À droite, un facteur qui commence par un signe aussi :
		// `2 -e^{-x}` se lirait « 2 moins e^{-x} » (voir needsParenthesesAsRightFactor).
		const left = this.groupLeftOperand(node);
		const renderedRight = this.generateNode(node.right);
		const right = needsParenthesesAsRightFactor(node.right)
			? `\\left( ${renderedRight} \\right)`
			: renderedRight;

		switch (node.displayStyle) {
			case 'implicit':
				if (juxtaposesDigits(node) || juxtaposesQuantities(node)) {
					return `${left} \\times ${right}`;
				}
				return `${left} ${right}`;
			case 'dot':
				return `${left} \\cdot ${right}`;
			case 'cross':
				return `${left} \\times ${right}`;
			case 'star':
				return `${left} * ${right}`;
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown multiplication style: ${exhaustive}`);
			}
		}
	}

	private generateDivision(node: DivisionNode): string {
		// `\dfrac` groupe déjà ; les écritures EN LIGNE, non.
		const grouped = node.displayStyle !== 'fraction';
		const renderedNum = this.generateNode(grouped ? node.numerator : fractionPart(node.numerator));
		const num = binaryOperandWraps(node)?.left ? `\\left( ${renderedNum} \\right)` : renderedNum;
		const denom = grouped
			? this.groupIfSum(node.denominator)
			: this.generateNode(fractionPart(node.denominator));

		switch (node.displayStyle) {
			case 'fraction':
				return `\\dfrac{${num}}{${denom}}`;
			case 'inline':
				return `${num} / ${denom}`;
			case 'ratio':
				return `${num} : ${denom}`;
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown division style: ${exhaustive}`);
			}
		}
	}

	/**
	 * ⚠️ **L'opposé d'une somme garde ses parenthèses.** Sans elles,
	 * `opposite(add(x, 2))` — c'est-à-dire −(x + 2) — s'écrivait `-x + 2`,
	 * chaine qui se relit `(−x) + 2` : une AUTRE expression. Le calcul était
	 * juste, son écriture était fausse.
	 *
	 * Le défaut restait invisible parce qu'un `-(x+2)` écrit à la main porte un
	 * nœud `delimiter` explicite, et que la normalisation distribue le signe.
	 * Seule une RÈGLE construisant `opposite(somme)` directement l'expose —
	 * `abs-negative` le fait sur `|x + 2|` quand `x < −3`.
	 */
	private generateOpposite(node: OppositeNode): string {
		const operand = this.generateNode(node.operand);
		return needsParenthesesUnderOpposite(node.operand)
			? `-\\left( ${operand} \\right)`
			: `-${operand}`;
	}

	private generatePositive(node: PositiveNode): string {
		const operand = this.generateNode(node.operand);
		return `+${operand}`;
	}

	/** Pourcentage : `20\,\%` ; une expression composée est parenthésée */
	private generatePercentage(node: PercentageNode): string {
		const operand = this.generateNode(node.operand);
		return needsParenthesesUnderPercent(node.operand)
			? `\\left( ${operand} \\right)\\,\\%`
			: `${operand}\\,\\%`;
	}

	/**
	 * Generates LaTeX for a function node.
	 * Special cases:
	 * - abs(x) is rendered as |x| using \left| \right|
	 * - floor(x) is rendered as \lfloor x \rfloor
	 * - ceil(x) is rendered as \lceil x \rceil
	 * - sqrt(x) is rendered as \sqrt{x} (not sqrt\left( x \right))
	 * - cbrt(x) is rendered as \sqrt[3]{x}
	 * - root(x, n) is rendered as \sqrt[n]{x}
	 * Handles derivativeOrder (f', f'', f^{(n)}) and isInverse (f^{-1})
	 */
	private generateFunction(node: FunctionNode): string {
		// Special case: abs function renders as |x|
		if (node.name === 'abs' && node.args.length === 1 && !node.power && !node.base) {
			const content = this.generateNode(node.args[0]);
			return `\\left| ${content} \\right|`;
		}

		// Special case: floor function renders as \lfloor x \rfloor
		if (node.name === 'floor' && node.args.length === 1 && !node.power && !node.base) {
			const content = this.generateNode(node.args[0]);
			return `\\lfloor ${content} \\rfloor`;
		}

		// Special case: ceil function renders as \lceil x \rceil
		if (node.name === 'ceil' && node.args.length === 1 && !node.power && !node.base) {
			const content = this.generateNode(node.args[0]);
			return `\\lceil ${content} \\rceil`;
		}

		// Factorielle `n!` et coefficient binomial `\binom{n}{k}` (cf. visitFunctionSpans)
		if (isPlainFactorial(node)) {
			const operand = this.generateNode(node.args[0]);
			return needsParenthesesUnderFactorial(node.args[0])
				? `\\left( ${operand} \\right)!`
				: `${operand}!`;
		}
		if (isPlainBinom(node)) {
			return `\\binom{${this.generateNode(node.args[0])}}{${this.generateNode(node.args[1])}}`;
		}

		// Special case: sqrt, cbrt, root functions use \sqrt{} syntax instead of function call syntax.
		// This is necessary for LaTeX round-trip compatibility:
		// - LaTeX parser expects \sqrt{x} or \sqrt[n]{x}
		// - Without this, we would generate "sqrt\left( x \right)" which fails to parse back
		// - sqrt uses: \sqrt{radicand}
		// - sqrt with base (nth root) uses: \sqrt[index]{radicand}
		// - cbrt (cube root) uses: \sqrt[3]{radicand}
		// - root(radicand, index) uses: \sqrt[index]{radicand}
		if (node.name === 'sqrt' && node.args.length === 1 && !node.power) {
			const radicand = this.generateNode(node.args[0]);
			if (node.base) {
				// Nth root: \sqrt[n]{x} - the index is stored in node.base
				const index = this.generateNode(node.base);
				return `\\sqrt[${index}]{${radicand}}`;
			} else {
				// Square root: \sqrt{x}
				return `\\sqrt{${radicand}}`;
			}
		}

		if (node.name === 'cbrt' && node.args.length === 1 && !node.power && !node.base) {
			// Cube root: \sqrt[3]{x}
			const radicand = this.generateNode(node.args[0]);
			return `\\sqrt[3]{${radicand}}`;
		}

		if (node.name === 'root' && node.args.length === 2 && !node.power && !node.base) {
			// General nth root: root(radicand, index) → \sqrt[index]{radicand}
			const radicand = this.generateNode(node.args[0]);
			const index = this.generateNode(node.args[1]);
			return `\\sqrt[${index}]{${radicand}}`;
		}

		const isKnown = KNOWN_FUNCTIONS.has(node.name);
		const funcName = isKnown ? `\\${node.name}` : indexedNameLatex(node.name);

		// Build derivative notation (takes priority over power)
		// f' -> f', f'' -> f'', f''' -> f''', f^(4) -> f^{(4)}
		let nameWithDerivative = funcName;
		if (node.derivativeOrder !== undefined && node.derivativeOrder > 0) {
			if (node.derivativeOrder <= 3) {
				// Use prime notation: f', f'', f'''
				nameWithDerivative = `${funcName}${"'".repeat(node.derivativeOrder)}`;
			} else {
				// Use parenthetical notation: f^{(n)}
				nameWithDerivative = `${funcName}^{(${node.derivativeOrder})}`;
			}
		}

		// Build inverse notation (f^{-1}) - only if no derivative
		let nameWithInverse = nameWithDerivative;
		if (node.isInverse && !node.derivativeOrder) {
			nameWithInverse = `${funcName}^{-1}`;
		}

		// Build the function name with optional power (only if no derivative and no inverse)
		let nameWithPower = nameWithInverse;
		if (node.power && !node.derivativeOrder && !node.isInverse) {
			const powerStr = this.generateNode(node.power);
			const wrappedPower = this.needsBraces(powerStr) ? `{${powerStr}}` : powerStr;
			nameWithPower = `${nameWithInverse}^${wrappedPower}`;
		}

		// Build the base subscript if present
		let nameWithBase = nameWithPower;
		if (node.base) {
			const baseStr = this.generateNode(node.base);
			const wrappedBase = this.needsBraces(baseStr) ? `{${baseStr}}` : baseStr;
			nameWithBase = `${nameWithPower}_${wrappedBase}`;
		}

		// Skip parentheses for functions with no arguments (generic functions like f', f^{-1})
		if (node.args.length === 0) {
			return nameWithBase;
		}

		// Generate arguments
		const args = node.args.map((arg) => this.generateNode(arg)).join(', ');

		return `${nameWithBase}\\left( ${args} \\right)`;
	}

	private generateDelimiter(node: DelimiterNode): string {
		const content = this.generateNode(node.content);

		switch (node.delimiters) {
			case 'parentheses':
				// Crochet de calcul (`shape: 'square'`) : \left[ … \right]
				return node.shape === 'square'
					? `\\left[ ${content} \\right]`
					: `\\left( ${content} \\right)`;
			default: {
				const exhaustive: never = node.delimiters;
				throw new Error(`Unknown delimiter type: ${exhaustive}`);
			}
		}
	}

	private generateSubscript(node: SubscriptNode): string {
		const base = this.generateNode(node.base);
		const subscript = this.generateNode(node.subscript);
		const wrappedSubscript = this.needsBraces(subscript) ? `{${subscript}}` : subscript;
		return `${base}_${wrappedSubscript}`;
	}

	private generateSuperscript(node: SuperscriptNode): string {
		const base = this.generateNode(node.base);
		const superscript = this.generateNode(node.superscript);
		const wrappedSuperscript = this.needsBraces(superscript) ? `{${superscript}}` : superscript;

		// ⚠️ Une base qui est une SOMME doit être parenthésée. Le générateur ne
		// parenthèse pas par priorité : il s'appuie sur la présence d'un nœud
		// délimiteur, que le parseur pose mais qu'une construction interne peut
		// ne pas poser. Mesuré, `superscript(addition(x, 1), 2/3)` se rendait
		// `x + 1^{2/3}`, qui se relit `x + (1^{2/3})`, soit `x + 1`. Une
		// expression montrée à l'élève sous une forme qui ne se relit pas comme
		// elle-même.
		// Une grandeur aussi : `3~\unit{m^2}^2` empilerait deux exposants.
		// Un opposé ou un quotient aussi : `-2^x` se relit −(2^x), pas (−2)^x
		// (voir common/sign-parentheses.ts)
		// Un logarithme aussi : `\\ln\\left( 5 \\right)^2` se lit ln(5²) (V39)
		const wrappedBase = wrapsAsLatexPowerBase(node.base) ? `\\left( ${base} \\right)` : base;

		return `${wrappedBase}^${wrappedSuperscript}`;
	}

	private generateRelation(node: RelationNode): string {
		// Flatten the chain (works for both binary and nested relations)
		const flat = flattenRelationChain(node);

		// Build the output: operand0 relation0 operand1 relation1 operand2 ...
		const parts: string[] = [];
		for (let i = 0; i < flat.operands.length; i++) {
			parts.push(this.generateNode(flat.operands[i]));
			if (i < flat.relations.length) {
				parts.push(` ${RELATION_MAP[flat.relations[i]]} `);
			}
		}
		return parts.join('');
	}

	private generateUnit(node: UnitNode): string {
		const expr = this.generateNode(node.expression);
		// Nom écrit en entier accordé au nombre : « 6 semaines », « 1 an » (outil 110)
		const unitStr = agreeUnitWriting(format(node.unit, 'original'), node.expression);
		return `${expr}~\\unit{${unitStr}}`;
	}

	/**
	 * Generates a hole/placeholder as \placeholder[N]{} (or ? when preserveHoles is true)
	 */
	private generateHole(node: HoleNode): string {
		if (this.options.preserveHoles) return '?';
		return `\\placeholder[${node.index}]{}`;
	}

	/**
	 * Generates LaTeX for a composition node (f composed with g).
	 * Renders as: outer \circ inner
	 */
	private generateComposition(node: CompositionNode): string {
		const outer = this.generateNode(node.outer);
		const inner = this.generateNode(node.inner);
		return `${outer} \\circ ${inner}`;
	}

	/**
	 * Generates LaTeX for a matrix node.
	 * Renders as \begin{matrixType}...\end{matrixType}
	 */
	private generateMatrix(node: MatrixNode): string {
		const envName = this.getLatexMatrixEnv(node.matrixType);
		const rows = node.rows.map((row) => row.map((elem) => this.generateNode(elem)).join(' & '));
		return `\\begin{${envName}}${rows.join(' \\\\ ')}\\end{${envName}}`;
	}

	/**
	 * Generates LaTeX for an infinity node.
	 * Renders as: +\infty or -\infty
	 */
	private generateInfinity(node: InfinityNode): string {
		return node.sign === 'positive' ? '+\\infty' : '-\\infty';
	}

	private generateSignedZero(node: SignedZeroNode): string {
		return node.sign === 'positive' ? '0^{+}' : '0^{-}';
	}

	/**
	 * Generates LaTeX for a limit node.
	 * Renders as: \lim_{x \to a} f(x)
	 * With direction: \lim_{x \to a^+} or \lim_{x \to a^-}
	 */
	private generateLimit(node: LimitNode): string {
		const approach = this.generateNode(node.approach);
		let directionSuperscript = '';
		if (node.direction === 'right') {
			directionSuperscript = '^{+}';
		} else if (node.direction === 'left') {
			directionSuperscript = '^{-}';
		}

		const subscript = `${node.variable} \\to ${approach}${directionSuperscript}`;
		// Corps contenant « opérateur + \\lim » : parenthésé (voir hasLimitBreak)
		const rendered = this.generateNode(node.expression);
		const expression = hasLimitBreak(node.expression) ? `\\left( ${rendered} \\right)` : rendered;

		return `\\lim_{${subscript}} ${expression}`;
	}

	/**
	 * Generates LaTeX for a complex number node.
	 * Renders as: a + b\imaginaryI (with special cases for 0, 1)
	 */
	private generateComplex(node: ComplexNode): string {
		const isZero = (n: MathNode) => n.type === 'number' && n.value === '0';
		const isOne = (n: MathNode) => n.type === 'number' && n.value === '1';
		const isNegOne = (n: MathNode) =>
			n.type === 'opposite' && n.operand.type === 'number' && n.operand.value === '1';
		const isNegative = (n: MathNode) =>
			n.type === 'opposite' && n.operand.type === 'number' && n.operand.value !== '0';
		const absValue = (n: MathNode): string => {
			if (n.type === 'opposite') {
				return this.generateNode(n.operand);
			}
			return this.generateNode(n);
		};

		const realIsZero = isZero(node.real);
		const imagIsZero = isZero(node.imaginary);
		const imagIsOne = isOne(node.imaginary);
		const imagIsNegOne = isNegOne(node.imaginary);
		const imagIsNegative = isNegative(node.imaginary);

		if (realIsZero && imagIsZero) {
			// 0 + 0i = 0
			return '0';
		} else if (realIsZero && imagIsOne) {
			// 0 + 1i = i
			return '\\imaginaryI';
		} else if (realIsZero && imagIsNegOne) {
			// 0 + (-1)i = -i
			return '-\\imaginaryI';
		} else if (realIsZero) {
			// 0 + bi = bi (handles negative: 0 + (-4)i = -4i)
			return `${this.generateNode(node.imaginary)}\\imaginaryI`;
		} else if (imagIsZero) {
			// a + 0i = a
			return this.generateNode(node.real);
		} else if (imagIsOne) {
			// a + 1i = a + i
			return `${this.generateNode(node.real)} + \\imaginaryI`;
		} else if (imagIsNegOne) {
			// a + (-1)i = a - i
			return `${this.generateNode(node.real)} - \\imaginaryI`;
		} else if (imagIsNegative) {
			// a + (-b)i = a - bi
			return `${this.generateNode(node.real)} - ${absValue(node.imaginary)}\\imaginaryI`;
		} else {
			// a + bi
			return `${this.generateNode(node.real)} + ${this.generateNode(node.imaginary)}\\imaginaryI`;
		}
	}

	private wrapWithMetadata(content: string, node: MathNode): string {
		if (!this.options.renderMetadata || !node.metadata) {
			return content;
		}

		let result = content;

		// Apply style
		if (node.metadata.style === 'bold') {
			result = `\\mathbf{${result}}`;
		} else if (node.metadata.style === 'italic') {
			result = `\\mathit{${result}}`;
		}

		// Apply color
		if (node.metadata.color) {
			result = `\\textcolor{${node.metadata.color}}{${result}}`;
		}

		// Note: annotation is ignored in LaTeX output

		return result;
	}

	/**
	 * Determines if a string needs braces when used in subscript/superscript
	 * Braces are needed if the string is more than one character (excluding LaTeX commands)
	 */
	private needsBraces(str: string): boolean {
		// If it's a single character (not a backslash), no braces needed
		if (str.length === 1 && str !== '\\') {
			return false;
		}

		// If it's a LaTeX command followed by nothing, no braces needed
		// e.g., "\alpha", "\infty"
		if (str.startsWith('\\')) {
			const commandMatch = str.match(/^\\[a-zA-Z]+$/);
			if (commandMatch) {
				return false;
			}
		}

		// Otherwise, braces are needed
		return true;
	}
}

// =============================================================================
// Convenience Function
// =============================================================================

/**
 * Un produit implicite de deux grandeurs (`{2[m]}{3[m]}`) : il s'écrit avec `\times`.
 * Juxtaposées, deux grandeurs se liraient comme une durée composée (`2~\unit{h}~30~\unit{min}`,
 * une SOMME depuis le chantier lecture-grandeurs, PR 5) ou seraient refusées.
 */
export function juxtaposesQuantities(node: MultiplicationNode): boolean {
	let left: MathNode = node.left;
	// Au travers d'un signe aussi : `-2~\unit{h} 30~\unit{min}` se relirait −(2 h 30 min)
	while (
		(isMultiplication(left) && left.displayStyle === 'implicit') ||
		left.type === 'opposite' ||
		left.type === 'positive'
	) {
		left = left.type === 'multiplication' ? left.right : left.operand;
	}
	return isUnit(left) && isUnit(node.right);
}

/**
 * Un produit implicite qui collerait deux CHIFFRES : `3 3 x^2` se lit « 33x² ».
 *
 * ⚠️ **Vu par David** : la dérivée de `3x^3` montrait l'étape `3 3 x^2`. Une
 * règle de dérivation construit `coefficient × (x³)′` en style implicite, sans
 * délimiteur ; le rendu par une espace colle les deux nombres. `3 × 3x²` est
 * une étape de classe, `3 3x²` ne l'est jamais : entre deux chiffres, la croix.
 *
 * Seul le cas visé change : le facteur de gauche s'écrit en finissant par un
 * nombre, celui de droite en commençant par un nombre (ni l'un ni l'autre
 * parenthésé). `2x × 3` (`2 x 3`) et `3x` restent tels quels.
 *
 * Même règle après un APPEL de fonction : `\ln\left( 2 \right) 2^x` (dérivée
 * de `2^x` sur la carte f′ et le bouton « Dériver ») ne se relit pas — l'oracle
 * des dérivées l'a relevé. `\ln(2) × 2^x` se lit sans ambiguïté.
 *
 * Et devant une PUISSANCE DE BASE NUMÉRIQUE, quel que soit le facteur de gauche
 * (Q15 du chantier simplify-carte, 2026-10-23) : `x 3^x` est refusé à la
 * relecture (« nombre écrit après un facteur ») → `x × 3^x`, `(x + 1) × 2^x`.
 */
export function juxtaposesDigits(node: MultiplicationNode): boolean {
	if (needsParenthesesUnderSign(node.left) || needsParenthesesAsRightFactor(node.right)) {
		return false;
	}
	// Limite parenthésée devant un nombre : `\left(\lim x\right) 3` ne se relit pas
	const limitWrapped = binaryOperandWraps(node)?.left ?? false;
	return (
		((endsWithNumber(node.left) || endsWithFunctionCall(node.left) || limitWrapped) &&
			startsWithNumber(node.right)) ||
		startsWithNumericPower(node.right)
	);
}

/**
 * La base d'une puissance à parenthéser en LaTeX : celles de `needsParenthesesAsPowerBase`, plus
 * un logarithme (écart V39). `\\ln\\left( 5 \\right)^2` vaut (ln 5)² mais se lit ln(5²) ; on écrit
 * `\\left( \\ln\\left( 5 \\right) \\right)^2`. Propre au LaTeX : l'écriture de la console
 * (`custom-generator`) ne change pas. Les autres fonctions (`\\sin\\left( x \\right)^2`) restent
 * telles quelles : `\\sin^2 x` ou `\\left( \\sin x \\right)^2`, choix non tranché.
 */
function wrapsAsLatexPowerBase(base: MathNode): boolean {
	if (needsParenthesesAsPowerBase(base)) return true;
	return (
		base.type === 'function' &&
		(base.name === 'ln' || base.name === 'log') &&
		!base.power &&
		!base.derivativeOrder &&
		!base.isInverse
	);
}

/** L'écriture de ce nœud commence-t-elle par une puissance de base numérique (`3^x`) ? */
function startsWithNumericPower(node: MathNode): boolean {
	if (node.type === 'superscript') {
		return !needsParenthesesAsPowerBase(node.base) && isNumber(node.base);
	}
	if (isMultiplication(node)) {
		return !needsParenthesesUnderSign(node.left) && startsWithNumericPower(node.left);
	}
	return false;
}

/** L'écriture de ce nœud finit-elle par un appel de fonction (`\ln\left( 2 \right)`) ? */
function endsWithFunctionCall(node: MathNode): boolean {
	if (node.type === 'function') return true;
	if (isMultiplication(node)) {
		return !needsParenthesesAsRightFactor(node.right) && endsWithFunctionCall(node.right);
	}
	return false;
}

/** L'écriture de ce nœud finit-elle par un nombre (hors exposant, hors parenthèses) ? */
function endsWithNumber(node: MathNode): boolean {
	if (isNumber(node)) return true;
	if (isMultiplication(node)) {
		return !needsParenthesesAsRightFactor(node.right) && endsWithNumber(node.right);
	}
	if (node.type === 'opposite') {
		return !needsParenthesesUnderOpposite(node.operand) && endsWithNumber(node.operand);
	}
	return false;
}

/** L'écriture de ce nœud commence-t-elle par un nombre (hors parenthèses) ? */
function startsWithNumber(node: MathNode): boolean {
	if (isNumber(node)) return true;
	if (isMultiplication(node)) {
		return !needsParenthesesUnderSign(node.left) && startsWithNumber(node.left);
	}
	if (node.type === 'superscript') {
		return !needsParenthesesAsPowerBase(node.base) && startsWithNumber(node.base);
	}
	return false;
}

/**
 * Le nom d'une fonction générique à indice en LaTeX : `f_{12}`, pas `f_12`, que
 * KaTeX et MathLive affichent f₁2 (en LaTeX, l'indice sans accolades est UN
 * caractère). `f_1` reste tel quel ; les autres noms aussi.
 */
function indexedNameLatex(name: string): string {
	const indexed = /^([A-Za-z])_(\d{2,})$/.exec(name);
	return indexed ? `${indexed[1]}_{${indexed[2]}}` : name;
}

export function toLatex(node: MathNode, options?: LatexGeneratorOptions): string {
	return new LatexGenerator(options).generate(node);
}
