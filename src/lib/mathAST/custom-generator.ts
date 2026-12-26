/**
 * Custom Syntax Generator for MathAST
 *
 * Converts MathAST nodes to custom syntax (ASCII Math-style) output.
 * Mirrors the LaTeX generator architecture with dual-mode rendering:
 * - Simple mode: Direct string generation (no metadata)
 * - Coalescence mode: Span-based rendering with color/style metadata
 *
 * Key differences from LaTeX:
 * - Functions have NO backslash: sin(x) not \sin(x)
 * - Fractions use /: a/b not \frac{a}{b}
 * - Inline division uses :/: a:/b
 * - Ratio uses :: a:b
 * - Colors use @: @red{x} or @#FF0000{x}
 * - Units use brackets: 5[m/s]
 * - Absolute value uses |: |x| (rendered from abs function)
 * - Only 5 Greek letters supported: \pi, \alpha, \beta, \gamma, \theta
 * - Only \infty for infinity symbol
 *
 * @module mathAST/custom-generator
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
	RelationType,
	NodeMetadata
} from './types';
import { formatPointNames } from './common/point-names';
import { flattenRelationChain } from './flatten';
import { isImaginaryUnit } from './guards';
import { GREEK_LETTERS } from './types';
import { format } from './units/formatter';
import {
	needsParenthesesAsPowerBase,
	needsParenthesesAsRightTerm,
	needsParenthesesUnderOpposite,
	needsParenthesesUnderPercent,
	needsParenthesesUnderSign
} from './common/sign-parentheses';
import { isGroupingBracketContent } from './parser/custom/unit-writing';
import { needsClosedRightOperand } from './parser/custom/unit-term';
import { juxtaposedTerms } from './parser/juxtaposed-quantities';
import { isAffine } from './units/conversion';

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

export interface CustomGeneratorOptions {
	readonly renderMetadata?: boolean; // default: false
}

// =============================================================================
// Symbol Mappings
// =============================================================================

/**
 * Supported Greek letters in custom syntax.
 *
 * Standard lowercase LaTeX Greek-letter commands. `pi` is special-cased by
 * parsers as a MathConstant; the rest produce GreekLetter nodes.
 * Omicron is omitted (rendered as the latin letter `o` in LaTeX).
 */
export const SUPPORTED_GREEK: ReadonlySet<string> = new Set<string>([...GREEK_LETTERS, 'pi']);

/**
 * Supported symbols in custom syntax.
 * Currently only infinity is supported.
 */
export const SUPPORTED_SYMBOLS: ReadonlySet<string> = new Set(['infinity']);

/**
 * Map custom syntax relation types to output strings.
 */
const RELATION_MAP: Record<RelationType, string> = {
	'=': '=',
	'<': '<',
	'>': '>',
	'<=': '<=',
	'>=': '>=',
	'!=': '!=',
	'≡': '=', // Fallback: custom syntax doesn't have equiv
	'≢': '!=', // Fallback
	'≈': '=', // Fallback
	'≃': '=', // Fallback
	'∼': '=', // Fallback
	'≺': '<', // Fallback
	'≻': '>', // Fallback
	'⊂': '<', // Fallback
	'⊃': '>', // Fallback
	'⊆': '<=', // Fallback
	'⊇': '>=', // Fallback
	'∈': '=', // Fallback
	'∉': '!=', // Fallback
	'⟹': '=>',
	'⟺': '<=>',
	'⟸': '=>' // Fallback: reverse as forward
};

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
// Helper Functions for Round-Trip Safety
// =============================================================================

/**
 * Determines if an exponent node needs braces for round-trip safety.
 *
 * Rules:
 * - Single digit: NO braces (x^2)
 * - Single letter: NO braces (x^n)
 * - Greek letter (supported): NO braces (x^\pi)
 * - Multi-digit number: NO braces (x^12)
 * - Negative exponent: NEEDS braces (x^{-2})
 * - Multi-letter expression: NEEDS braces (x^{ab}, x^{n+1})
 * - Any complex expression: NEEDS braces
 */
function needsBracesForPower(node: MathNode): boolean {
	switch (node.type) {
		case 'number':
			// Numbers don't need braces (x^2, x^12)
			return false;

		case 'variable':
			// Single letter: OK, multi-letter: needs braces
			return node.name.length > 1;

		case 'greek':
			// Supported Greek letters don't need braces
			return !SUPPORTED_GREEK.has(node.letter);

		case 'symbol':
			// Only \infty is supported
			return node.symbol !== 'infinity';

		case 'hole':
		case 'constant':
			// Holes and constants are atoms, don't need braces
			return false;

		case 'complex':
			// L'unité imaginaire s'écrit `i` : un atome (x^i)
			return !isImaginaryUnit(node);

		case 'opposite':
		case 'positive':
			// Unary signs always need braces: x^{-2}, x^{+2}
			return true;

		default:
			// All complex expressions need braces
			return true;
	}
}

/**
 * Determines if a subscript node needs braces for round-trip safety.
 *
 * Rules:
 * - Single digit: NO braces (x_1)
 * - Single letter: NO braces (x_n)
 * - Multi-digit number: NO braces (x_12)
 * - Multi-letter: NEEDS braces (x_{ab})
 * - Complex expression: NEEDS braces
 */
function needsBracesForSubscript(node: MathNode): boolean {
	switch (node.type) {
		case 'number':
			// Numbers don't need braces
			return false;

		case 'variable':
			// Single letter: OK, multi-letter: needs braces
			return node.name.length > 1;

		case 'greek':
			// Greek letters need braces in subscript
			return true;

		case 'symbol':
			// Symbols need braces in subscript
			return true;

		case 'hole':
		case 'constant':
			// Holes and constants are atoms, don't need braces
			return false;

		case 'complex':
			// L'unité imaginaire s'écrit `i` : un atome
			return !isImaginaryUnit(node);

		default:
			// All complex expressions need braces
			return true;
	}
}

/**
 * Determines if a node should be wrapped with braces when used as
 * a fraction numerator or denominator.
 *
 * In custom syntax, `/` is tightly binding at the atom level.
 * Atoms that parse as a single unit don't need wrapping:
 * - Numbers, variables, Greek letters, symbols
 * - Functions (with parens)
 * - Delimiters (parentheses create grouping)
 * - Absolute value (|x|)
 *
 * Complex expressions need `{}` wrapping:
 * - Addition, subtraction
 * - Multiplication (explicit or implicit)
 * - Division (nested fractions)
 * - Unary minus/plus
 * - Subscripts, superscripts
 */
function shouldWrapForFraction(node: MathNode): boolean {
	switch (node.type) {
		// Atoms: don't need wrapping
		case 'number':
		case 'variable':
		case 'greek':
		case 'symbol':
		case 'hole':
		case 'constant':
		case 'infinity':
			return false;

		// Functions: have their own parentheses
		case 'function':
			return false;

		// Delimiters: parentheses provide grouping
		case 'delimiter':
			return false;

		// Complex expressions: need wrapping
		case 'addition':
		case 'subtraction':
		case 'multiplication':
		case 'division':
		case 'opposite':
		case 'positive':
		case 'percentage':
		case 'subscript':
		case 'superscript':
		case 'relation':
		case 'unit':
		case 'composition':
		case 'matrix':
		case 'limit':
		case 'logical':
		case 'logical-not':
		case 'piecewise':
			return true;

		// Longueur `AB`, nom de figure `ABC` : la syntaxe maison les lit encore comme
		// des produits (lot 5) — accolades pour garder le groupe
		case 'segmentLength':
		case 'figureName':
			return true;

		case 'boolean':
		case 'signed-zero':
			return false;

		// L'unité imaginaire s'écrit `i` (un atome) ; un autre complexe, `a + bi`
		case 'complex':
			return !isImaginaryUnit(node);

		default: {
			const exhaustive: never = node;
			throw new Error(`Unknown node type: ${(exhaustive as MathNode).type}`);
		}
	}
}

/**
 * Determines if a node needs `{}` wrapping when used as the LEFT operand
 * of an implicit multiplication (juxtaposition).
 *
 * Without wrapping, `1/2π` is ambiguous: it parses as `1/(2π)` because `/`
 * binds tighter than juxtaposition. The correct output is `{1/2}π`.
 *
 * Only fractions (division with displayStyle 'fraction') cause this ambiguity
 * on the left side. Other complex expressions (addition, subtraction, etc.)
 * would not normally appear as a left operand in implicit multiplication.
 */
function shouldWrapForImplicitMul(node: MathNode): boolean {
	if (node.type === 'division' && node.displayStyle === 'fraction') return true;
	// opposite of a fraction: -{1/2}π  (the minus is emitted separately, but the
	// fraction inside still needs wrapping — however opposite is handled by its own
	// visitor which emits `-` then the operand, so the operand itself goes through
	// this check if it's used in implicit mul)
	return false;
}

/**
 * Whether an emitted fragment would start with a NUMBER token. The Pratt parser
 * forbids NUMBER from starting an implicit multiplication (parser-pratt.ts:1214):
 * `x2`, `(a)2`, `sin(x)2`, `x1/x` all throw on reparse.
 *
 * NUMBER tokens may begin with:
 * - a digit (`0`–`9`): `2`, `42`
 * - `.`: decimal without integer part (`.5`)
 * - `,`: French decimal-comma form (`,5`)
 *
 * For these cases, `toCustom` emits an explicit `*` (e.g. `x*1/x`).
 */
function startsWithNumberToken(s: string): boolean {
	return /^[0-9.,]/.test(s);
}

/**
 * Whether juxtaposing `left` and `right` would glue a command to a letter:
 * `\pi` then `x` gives `\pix`, an unknown command on reparse. A space keeps
 * them apart (`\pi x`), as in LaTeX.
 *
 * ⚠️ Dans l'atelier, `f(x) = 3\pi x^2` s'écrivait `3\pix^2` à la
 * substitution : « Dériver » et « Variations » échouaient (oracle des
 * dérivées, #910).
 */
function gluesCommandToLetter(left: string, right: string): boolean {
	return /\\[a-zA-Z]+$/.test(left) && /^[a-zA-Z]/.test(right);
}

/**
 * Un exposant d'UNE lettre suivi d'une lettre : `2^x` puis `e^x` donnait `2^xe^x`,
 * que `parseCustom` refuse (rien ne dit où l'exposant s'arrête). Une espace les
 * sépare (`2^x e^x`, V97), lue comme un produit (V161). Un nom de fonction de
 * plusieurs lettres (`2^xsin(x)`) se relit déjà : inchangé.
 */
function gluesExponentToLetter(left: string, right: string, rightNode: MathNode): boolean {
	return /\^[a-zA-Z]$/.test(left) && /^[a-zA-Z]/.test(right) && !startsWithNamedFunction(rightNode);
}

/** Le premier facteur écrit est-il une fonction au nom de plusieurs lettres (`sin`, `ln`) ? */
function startsWithNamedFunction(node: MathNode): boolean {
	switch (node.type) {
		case 'function':
			return node.name.length > 1;
		case 'multiplication':
			return startsWithNamedFunction(node.left);
		case 'division':
			return startsWithNamedFunction(node.numerator);
		case 'superscript':
			return startsWithNamedFunction(node.base);
		default:
			return false;
	}
}

/**
 * Whether `left`, a term ending in a number juxtaposed with Euler's `e` (or the
 * variable `E`), would read as scientific notation once followed by `+`/`-` and
 * `right`: `2e-3` (2·e − 3) and `2E-3` (2·E − 3) are read back `0.002`. A space
 * before the sign keeps them apart (`2e -3`) : the tokenizer only reads `e`/`E`
 * as an exponent when the sign or the digit follows it immediately.
 */
function gluesEulerToExponent(left: string, right: string): boolean {
	return /[0-9.,][eE]$/.test(left) && /^[0-9.,]/.test(right);
}

/**
 * Whether an emitted fragment begins with a unary sign (`+` or `-`) — i.e. the
 * output of an `opposite` or `positive` node. Juxtaposing such a RHS to a left
 * operand produces text like `x-sin(x)` which the parser silently reads as a
 * *subtraction*, not a multiplication. Round-trip "succeeds" but the AST is
 * semantically different.
 *
 * This case arises in practice from `differentiate(x*cos(x))` whose product
 * rule yields `cos(x) + x*(-sin(x))` — the second factor is `opposite(sin(x))`.
 *
 * For these cases, `toCustom` wraps the RHS in parentheses (`x*(-sin(x))`)
 * rather than emitting a bare `*` (`x*-sin(x)`). The wrapped form is the
 * conventional mathematical notation and avoids ambiguity if the RHS is itself
 * a sum or subtraction (`x*(-a+b)` correctly groups, whereas `x*-a+b` would
 * leave the `+b` outside the multiplication).
 */
function startsWithUnarySign(s: string): boolean {
	return /^[+-]/.test(s);
}

// =============================================================================
// Generator Class
// =============================================================================

/**
 * L'opposé d'une température s'écrit `-(20[°C])` : `-20[°C]` se relit la température
 * −20 °C (lecture-grandeurs PR 4, Q-T2), une autre valeur pour une unité affine.
 */
function isTemperature(node: MathNode): boolean {
	return node.type === 'unit' && isAffine(node.unit);
}

/**
 * Parenthèse l'expression d'une grandeur quand l'unité ne la couvrirait pas toute
 * à la relecture : une somme ou une différence (`(2+3)[m]`). L'unité multiplie
 * tout le terme qui la précède (lecture-grandeurs, PR 4) : un produit ou un signe
 * se relisent à l'identique (`2*3[m]`, `-5[m]`). Les quotients gardent leurs
 * parenthèses (`(1/2)[m]`), l'écriture d'avant la règle, qui se relit de même.
 */
function wrapQuantityExpression(expression: MathNode, written: string): string {
	switch (expression.type) {
		case 'addition':
		case 'subtraction':
		case 'division':
			return `(${written})`;
		default:
			return written;
	}
}

export class CustomGenerator {
	private readonly options: Required<CustomGeneratorOptions>;
	private spans: ColoredSpan[] = [];

	constructor(options?: CustomGeneratorOptions) {
		this.options = {
			renderMetadata: options?.renderMetadata ?? false
		};
	}

	generate(node: MathNode): string {
		if (!this.options.renderMetadata) {
			// Simple mode: generate without coalescence
			return this.generateNode(node);
		}
		// Coalescence mode: use spans and merge adjacent colors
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
	 * Coalesces adjacent spans with the same color and style, then renders to custom syntax.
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

		// Render to custom syntax
		return coalesced
			.map((s) => {
				let result = s.text;

				// Apply color (style is not supported in custom syntax text output)
				// Custom syntax uses @color{...} format
				if (s.color) {
					result = `@${s.color}{${result}}`;
				}

				return result;
			})
			.join('');
	}

	/**
	 * Traverses the AST and emits colored spans for each component.
	 */
	private visitWithSpans(node: MathNode): void {
		switch (node.type) {
			case 'number':
				this.emit(node.value, node.metadata);
				break;

			case 'variable':
				this.emit(node.name, node.metadata);
				break;

			case 'greek':
				this.emitGreekSpan(node);
				break;

			case 'symbol':
				this.emitSymbolSpan(node);
				break;

			case 'addition':
			case 'subtraction': {
				// Durée composée : `2[h] 30[min]`, sans `+`
				const juxtaposed = node.type === 'addition' ? juxtaposedTerms(node) : null;
				if (juxtaposed) {
					juxtaposed.forEach((term, i) => {
						if (i > 0) this.emit(' ', node.operatorMetadata ?? node.metadata);
						this.visitWithSpans(term);
					});
					break;
				}
				// Mêmes parenthèses que generateAddition / generateSubtraction
				const wrapRight = needsParenthesesAsRightTerm(node.right, node.type);
				this.visitWithSpans(node.left);
				// La fin du texte de gauche suffit (`2` puis `e`, deux spans) ; le texte
				// de droite n'est regénéré que si elle finit par `<chiffre>e`.
				const leftPlain = this.spans
					.slice(-2)
					.map((span) => span.text)
					.join('');
				if (
					!wrapRight &&
					gluesEulerToExponent(leftPlain, '0') &&
					gluesEulerToExponent(leftPlain, new CustomGenerator().generate(node.right))
				) {
					this.emit(' ', node.metadata);
				}
				this.emit(node.type === 'addition' ? '+' : '-', node.operatorMetadata ?? node.metadata);
				if (wrapRight) this.emit('(', node.metadata);
				this.visitWithSpans(node.right);
				if (wrapRight) this.emit(')', node.metadata);
				break;
			}

			case 'multiplication': {
				const wrapLeft = node.displayStyle === 'implicit' && shouldWrapForImplicitMul(node.left);
				const meta = node.operatorMetadata ?? node.metadata;
				// Sommes en facteur : mêmes parenthèses que groupIfSum dans
				// generateMultiplication (`2(x+2)` s'écrivait `2x+2`).
				const groupLeft = needsParenthesesUnderSign(node.left);
				const groupRight = needsParenthesesUnderSign(node.right);
				if (wrapLeft) this.emit('{', meta);
				if (groupLeft) this.emit('(', meta);
				// Le texte de gauche, relu dans ses spans (sans couleur) : regénérer
				// le sous-arbre à chaque produit implicite était quadratique
				const leftStart = this.spans.length;
				this.visitWithSpans(node.left);
				const leftPlain = this.spans
					.slice(leftStart)
					.map((span) => span.text)
					.join('');
				if (groupLeft) this.emit(')', meta);
				if (wrapLeft) this.emit('}', meta);
				// Implicit mul safety net (matches generateMultiplication). Two regimes:
				//   A. RHS starts with a NUMBER token → emit explicit `*` (`x*1/x`)
				//   B. RHS starts with a unary sign  → emit `*` and wrap RHS in `()`
				//      (`x*(-sin(x))` rather than `x*-sin(x)`)
				// Peek RHS via a throw-away generator with metadata disabled — otherwise a
				// colored RHS would be wrapped in `@color{...}` (e.g. `@red{2}`), defeating
				// the leading-character check.
				// Une grandeur à droite que la lecture changerait : fermée par des accolades, qui
				// ouvrent le texte (pas de filet à poser, comme generateMultiplication)
				const closeRight = !groupRight && needsClosedRightOperand(node.left, node.right, false);
				const rhsPlain =
					node.displayStyle === 'implicit' && !groupRight && !closeRight
						? new CustomGenerator().generate(node.right)
						: '';
				const safetyA = node.displayStyle === 'implicit' && startsWithNumberToken(rhsPlain);
				const safetyB = node.displayStyle === 'implicit' && startsWithUnarySign(rhsPlain);
				if (safetyA) {
					this.emit('*', meta);
					this.visitWithSpans(node.right);
				} else if (safetyB) {
					this.emit('*(', meta);
					this.visitWithSpans(node.right);
					this.emit(')', meta);
				} else {
					this.visitMultiplicationOperatorSpan(node);
					// `\pi x`, pas `\pix` ; `2^x e^x`, pas `2^xe^x` (comme generateMultiplication)
					if (
						node.displayStyle === 'implicit' &&
						!groupRight &&
						!groupLeft &&
						!wrapLeft &&
						(gluesCommandToLetter(leftPlain, rhsPlain) ||
							gluesExponentToLetter(leftPlain, rhsPlain, node.right))
					) {
						this.emit(' ', meta);
					}
					if (groupRight) this.emit('(', meta);
					if (closeRight) this.emit('{', meta);
					this.visitWithSpans(node.right);
					if (closeRight) this.emit('}', meta);
					if (groupRight) this.emit(')', meta);
				}
				break;
			}

			case 'division':
				this.visitDivisionSpans(node);
				break;

			case 'opposite': {
				// Même parenthésage que generateOpposite : `-(x+2)`, pas `-x+2`.
				const wrap = needsParenthesesUnderOpposite(node.operand) || isTemperature(node.operand);
				this.emit('-', node.operatorMetadata ?? node.metadata);
				if (wrap) this.emit('(', node.metadata);
				this.visitWithSpans(node.operand);
				if (wrap) this.emit(')', node.metadata);
				break;
			}

			case 'positive':
				this.emit('+', node.operatorMetadata ?? node.metadata);
				this.visitWithSpans(node.operand);
				break;

			case 'percentage': {
				const wrap = needsParenthesesUnderPercent(node.operand);
				if (wrap) this.emit('(', node.metadata);
				this.visitWithSpans(node.operand);
				if (wrap) this.emit(')', node.metadata);
				this.emit('%', node.metadata);
				break;
			}

			case 'function':
				this.visitFunctionSpans(node);
				break;

			case 'delimiter':
				this.visitDelimiterSpans(node);
				break;

			case 'subscript':
				this.visitSubscriptSpans(node);
				break;

			case 'superscript':
				this.visitSuperscriptSpans(node);
				break;

			case 'relation':
				this.visitRelationSpans(node);
				break;

			case 'unit':
				this.visitUnitSpans(node);
				break;

			case 'hole':
				this.emit('?', node.metadata);
				break;

			case 'constant':
				// In custom syntax, use e (read back as Euler by parseCustom) or \pi
				this.emit(node.constant === 'euler' ? 'e' : '\\pi', node.metadata);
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
				this.emit(node.value ? 'true' : 'false', node.metadata);
				break;

			case 'logical':
				this.visitWithSpans(node.left);
				this.emit(
					node.operator === 'and' ? ' && ' : ' || ',
					node.operatorMetadata ?? node.metadata
				);
				this.visitWithSpans(node.right);
				break;

			case 'logical-not':
				this.emit('!', node.operatorMetadata ?? node.metadata);
				this.visitWithSpans(node.operand);
				break;

			case 'piecewise': {
				// `{ value si condition, ..., otherwise }` (geometry-core DSL form)
				this.emit('{ ', node.metadata);
				const total = node.pieces.length + (node.otherwise !== undefined ? 1 : 0);
				let i = 0;
				for (const p of node.pieces) {
					this.visitWithSpans(p.value);
					this.emit(' si ', undefined);
					this.visitWithSpans(p.condition);
					if (++i < total) this.emit(', ', undefined);
				}
				if (node.otherwise !== undefined) {
					this.visitWithSpans(node.otherwise);
				}
				this.emit(' }', undefined);
				break;
			}

			default: {
				const exhaustive: never = node;
				throw new Error(`Unknown node type: ${(exhaustive as MathNode).type}`);
			}
		}
	}

	/**
	 * Emits an infinity span.
	 */
	private visitInfinitySpans(node: InfinityNode): void {
		const sign = node.sign === 'positive' ? '+' : '-';
		this.emit(`${sign}∞`, node.metadata);
	}

	private visitSignedZeroSpans(node: SignedZeroNode): void {
		const sign = node.sign === 'positive' ? '⁺' : '⁻';
		this.emit(`0${sign}`, node.metadata);
	}

	/**
	 * Emits a limit span.
	 */
	private visitLimitSpans(node: LimitNode): void {
		this.emit('lim', node.metadata);
		this.emit('[', undefined);
		this.emit(node.variable, undefined);
		this.emit('→', undefined);
		this.visitWithSpans(node.approach);
		if (node.direction === 'right') {
			this.emit('⁺', undefined);
		} else if (node.direction === 'left') {
			this.emit('⁻', undefined);
		}
		this.emit(']', undefined);
		this.emit(' ', undefined);
		this.visitWithSpans(node.expression);
	}

	/**
	 * Emits a complex number span.
	 */
	private visitComplexSpans(node: ComplexNode): void {
		// L'unité imaginaire s'écrit `i`, que parseCustom relit `complex(0, 1)`
		if (isImaginaryUnit(node)) {
			this.emit('i', node.metadata);
			return;
		}
		// Complex numbers are rendered as real + imaginary*i
		this.visitWithSpans(node.real);
		this.emit(' + ', undefined);
		this.visitWithSpans(node.imaginary);
		this.emit('i', undefined);
	}

	/**
	 * Emits a Greek letter span.
	 */
	private emitGreekSpan(node: GreekLetterNode): void {
		if (!SUPPORTED_GREEK.has(node.letter)) {
			throw new Error(
				`Unsupported Greek letter for custom syntax: ${node.letter}. ` +
					`See SUPPORTED_GREEK for the supported letters.`
			);
		}
		this.emit(`\\${node.letter}`, node.metadata);
	}

	/**
	 * Emits a symbol span.
	 */
	private emitSymbolSpan(node: SymbolNode): void {
		if (node.symbol === 'infinity') {
			this.emit('\\infty', node.metadata);
		} else {
			throw new Error(
				`Unsupported symbol for custom syntax: ${node.symbol}. ` + `Only infinity is supported.`
			);
		}
	}

	/**
	 * Emits the multiplication operator span based on display style.
	 */
	private visitMultiplicationOperatorSpan(node: MultiplicationNode): void {
		const opMeta = node.operatorMetadata ?? node.metadata;
		switch (node.displayStyle) {
			case 'implicit':
				// No operator emitted for implicit multiplication (juxtaposition)
				break;
			case 'dot':
			case 'cross':
			case 'star':
				// All explicit multiplications use * in custom syntax
				this.emit('*', opMeta);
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
			case 'fraction': {
				// Use / with wrapping if needed
				const needsLeftWrap = shouldWrapForFraction(node.numerator);
				const needsRightWrap = shouldWrapForFraction(node.denominator);

				if (needsLeftWrap) this.emit('{', opMeta);
				this.visitWithSpans(node.numerator);
				if (needsLeftWrap) this.emit('}', opMeta);

				this.emit('/', opMeta);

				if (needsRightWrap) this.emit('{', opMeta);
				this.visitWithSpans(node.denominator);
				if (needsRightWrap) this.emit('}', opMeta);
				break;
			}
			case 'inline':
			case 'ratio': {
				const closeRight = needsClosedRightOperand(node.numerator, node.denominator, true);
				this.visitWithSpans(node.numerator);
				this.emit(node.displayStyle === 'inline' ? ':/' : ':', opMeta);
				if (closeRight) this.emit('{', opMeta);
				this.visitWithSpans(node.denominator);
				if (closeRight) this.emit('}', opMeta);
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
				const square = this.isWrittenSquare(node);
				this.emit(square ? '[' : '(', leftMeta);
				this.visitWithSpans(node.content);
				this.emit(square ? ']' : ')', rightMeta);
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
	 * Special case: abs(x) is rendered as |x|
	 * Handles derivativeOrder (f', f'', f^{(n)}) and isInverse (f^{-1})
	 */
	private visitFunctionSpans(node: FunctionNode): void {
		// Special case: abs function renders as |x|
		if (node.name === 'abs' && node.args.length === 1 && !node.power && !node.base) {
			const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
			this.emit('|', leftMeta);
			this.visitWithSpans(node.args[0]);
			this.emit('|', rightMeta);
			return;
		}

		// Regular function: NO backslash in custom syntax
		this.emit(node.name, node.nameMetadata ?? node.metadata);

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
			this.emit('^', node.metadata);
			const needsBraces = needsBracesForPower(node.power);
			if (needsBraces) this.emit('{', node.metadata);
			this.visitWithSpans(node.power);
			if (needsBraces) this.emit('}', node.metadata);
		}

		// Emit base subscript if present (e.g., log_2)
		if (node.base) {
			// For sqrt, base is the nth root index: sqrt[n](x)
			if (node.name === 'sqrt') {
				this.emit('[', node.metadata);
				this.visitWithSpans(node.base);
				this.emit(']', node.metadata);
			} else {
				this.emit('_', node.metadata);
				const needsBraces = needsBracesForSubscript(node.base);
				if (needsBraces) this.emit('{', node.metadata);
				this.visitWithSpans(node.base);
				if (needsBraces) this.emit('}', node.metadata);
			}
		}

		// Emit parentheses and arguments
		// Skip parentheses for functions with no arguments (generic functions like f', f^{-1})
		if (node.args.length === 0) {
			return;
		}

		const leftMeta = getLeftDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;
		const rightMeta = getRightDelimiterMetadata(node) ?? node.delimiterMetadata ?? node.metadata;

		this.emit('(', leftMeta);
		for (let i = 0; i < node.args.length; i++) {
			if (i > 0) {
				this.emit(',', node.metadata);
			}
			this.visitWithSpans(node.args[i]);
		}
		this.emit(')', rightMeta);
	}

	/**
	 * Emits spans for a subscript node with proper bracing.
	 */
	private visitSubscriptSpans(node: SubscriptNode): void {
		this.visitWithSpans(node.base);
		this.emit('_', node.metadata);

		const needsBraces = needsBracesForSubscript(node.subscript);
		if (needsBraces) this.emit('{', node.metadata);
		this.visitWithSpans(node.subscript);
		if (needsBraces) this.emit('}', node.metadata);
	}

	/**
	 * Emits spans for a superscript node with proper bracing.
	 */
	private visitSuperscriptSpans(node: SuperscriptNode): void {
		// Base à parenthéser (somme, opposé, quotient, grandeur) : voir generateSuperscript
		const wrapBase = needsParenthesesAsPowerBase(node.base);
		if (wrapBase) this.emit('(', node.metadata);
		this.visitWithSpans(node.base);
		if (wrapBase) this.emit(')', node.metadata);
		this.emit('^', node.metadata);

		const needsBraces = needsBracesForPower(node.superscript);
		if (needsBraces) this.emit('{', node.metadata);
		this.visitWithSpans(node.superscript);
		if (needsBraces) this.emit('}', node.metadata);
	}

	/**
	 * Emits spans for a relation node (including chained relations).
	 */
	private visitRelationSpans(node: RelationNode): void {
		// Flatten the chain (works for both binary and nested relations)
		const flat = flattenRelationChain(node);

		// Build spans by walking the nested structure to preserve metadata
		this.visitRelationChainSpans(node, flat.operands.length);
	}

	/**
	 * Helper to recursively emit relation chain spans while preserving metadata.
	 */
	private visitRelationChainSpans(node: RelationNode, _totalOperands: number): void {
		// If left is a relation, recurse into it first (left-associative nesting)
		if (node.left.type === 'relation') {
			this.visitRelationChainSpans(node.left, _totalOperands - 1);
		} else {
			// Base case: emit the leftmost operand
			this.visitWithSpans(node.left);
		}

		// Emit the relation operator
		const relMeta = node.relationMetadata ?? node.metadata;
		this.emit(RELATION_MAP[node.relation], relMeta);

		// Emit the right operand
		this.visitWithSpans(node.right);
	}

	/**
	 * Emits spans for a unit node.
	 */
	private visitUnitSpans(node: UnitNode): void {
		// Get the effective metadata for each part
		const nodeMeta = node.metadata;
		const unitMeta = node.unitMetadata ?? nodeMeta;

		// Le crochet d'unité est un postfixe : il se rattache, à la relecture, au
		// seul opérande qui le précède. Sans parenthèses, `1/3[km]` se relirait
		// `1/(3 km)` — une autre grandeur. On parenthèse donc ce dont la valeur
		// changerait : sommes, différences, quotients et signes.
		const needsParentheses = wrapQuantityExpression(node.expression, '') !== '';

		if (needsParentheses) this.emit('(', nodeMeta);
		// Visit the expression with the node's metadata
		this.visitWithSpansInherited(node.expression, nodeMeta);
		if (needsParentheses) this.emit(')', nodeMeta);

		// Emit the unit in bracket notation
		this.emit('[', unitMeta);
		this.emit(format(node.unit, 'original'), unitMeta);
		this.emit(']', unitMeta);
	}

	/**
	 * Emits spans for a composition node (f composed with g).
	 * Renders as: outer@inner (@ is the composition operator in custom syntax)
	 */
	private visitCompositionSpans(node: CompositionNode): void {
		const opMeta = node.operatorMetadata ?? node.metadata;
		this.visitWithSpans(node.outer);
		this.emit('@', opMeta);
		this.visitWithSpans(node.inner);
	}

	/**
	 * Emits spans for a matrix node.
	 * Renders as [[row1],[row2],...]
	 */
	private visitMatrixSpans(node: MatrixNode): void {
		this.emit('[[', node.metadata);
		for (let i = 0; i < node.rows.length; i++) {
			if (i > 0) {
				this.emit('],[', node.metadata);
			}
			const row = node.rows[i];
			for (let j = 0; j < row.length; j++) {
				if (j > 0) {
					this.emit(',', node.metadata);
				}
				this.visitWithSpans(row[j]);
			}
		}
		this.emit(']]', node.metadata);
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
				this.emit(node.name, effectiveMeta);
				break;
			case 'greek':
				if (!SUPPORTED_GREEK.has(node.letter)) {
					throw new Error(`Unsupported Greek letter for custom syntax: ${node.letter}`);
				}
				this.emit(`\\${node.letter}`, effectiveMeta);
				break;
			case 'symbol':
				if (node.symbol === 'infinity') {
					this.emit('\\infty', effectiveMeta);
				} else {
					throw new Error(`Unsupported symbol for custom syntax: ${node.symbol}`);
				}
				break;
			case 'hole':
				this.emit('?', effectiveMeta);
				break;
			case 'constant':
				this.emit(node.constant === 'euler' ? 'e' : '\\pi', effectiveMeta);
				break;
			case 'segmentLength':
			case 'figureName':
				this.emit(formatPointNames(node.points), effectiveMeta);
				break;
			default:
				// For complex nodes, use normal visitWithSpans
				this.visitWithSpans(node);
		}
	}

	// =========================================================================
	// Simple Mode: String-based Rendering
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
				content = node.constant === 'euler' ? 'e' : '\\pi';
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
				content = node.value ? 'true' : 'false';
				break;
			case 'logical':
				content =
					this.generateNode(node.left) +
					(node.operator === 'and' ? ' && ' : ' || ') +
					this.generateNode(node.right);
				break;
			case 'logical-not':
				content = '!' + this.generateNode(node.operand);
				break;
			case 'piecewise': {
				const parts = node.pieces.map(
					(p) => `${this.generateNode(p.value)} si ${this.generateNode(p.condition)}`
				);
				if (node.otherwise !== undefined) parts.push(this.generateNode(node.otherwise));
				content = `{ ${parts.join(', ')} }`;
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

	private generateInfinity(node: InfinityNode): string {
		const sign = node.sign === 'positive' ? '+' : '-';
		return `${sign}∞`;
	}

	private generateSignedZero(node: SignedZeroNode): string {
		const sign = node.sign === 'positive' ? '⁺' : '⁻';
		return `0${sign}`;
	}

	private generateLimit(node: LimitNode): string {
		const approach = this.generateNode(node.approach);
		let direction = '';
		if (node.direction === 'right') {
			direction = '⁺';
		} else if (node.direction === 'left') {
			direction = '⁻';
		}
		const expression = this.generateNode(node.expression);
		return `lim[${node.variable}→${approach}${direction}] ${expression}`;
	}

	private generateComplex(node: ComplexNode): string {
		// L'unité imaginaire s'écrit `i`, que parseCustom relit `complex(0, 1)`
		if (isImaginaryUnit(node)) return 'i';
		const real = this.generateNode(node.real);
		const imag = this.generateNode(node.imaginary);
		return `${real} + ${imag}i`;
	}

	private generateVariable(node: VariableNode): string {
		return node.name;
	}

	private generateGreek(node: GreekLetterNode): string {
		if (!SUPPORTED_GREEK.has(node.letter)) {
			throw new Error(
				`Unsupported Greek letter for custom syntax: ${node.letter}. ` +
					`See SUPPORTED_GREEK for the supported letters.`
			);
		}
		return `\\${node.letter}`;
	}

	private generateSymbol(node: SymbolNode): string {
		if (node.symbol === 'infinity') {
			return '\\infty';
		}
		throw new Error(
			`Unsupported symbol for custom syntax: ${node.symbol}. ` + `Only infinity is supported.`
		);
	}

	private generateAddition(node: AdditionNode): string {
		// Durée composée : `2[h] 30[min]`, relue comme la même somme marquée
		const juxtaposed = juxtaposedTerms(node);
		if (juxtaposed) return juxtaposed.map((term) => this.generateNode(term)).join(' ');
		const left = this.generateNode(node.left);
		// `a+-b` : deux signes ne se suivent pas (voir needsParenthesesAsRightTerm).
		const renderedRight = this.generateNode(node.right);
		const right = needsParenthesesAsRightTerm(node.right, 'addition')
			? `(${renderedRight})`
			: renderedRight;
		return `${left}${gluesEulerToExponent(left, right) ? ' ' : ''}+${right}`;
	}

	/**
	 * Parenthèse un opérande quand c'est une SOMME et que l'omettre changerait
	 * le sens. Même prédicat que sous un signe unaire, dans
	 * `common/sign-parentheses.ts`, et mêmes endroits que `latex-generator`.
	 *
	 * Ce générateur s'appuie, comme son jumeau, sur la présence d'un nœud
	 * délimiteur explicite, que le parseur pose mais qu'une construction interne
	 * ne pose pas. Mesuré sur 61 nœuds construits : 31 aller-retours infidèles,
	 * `(x+1)y` s'écrivant `x+1y`, qui se relit `x + y`.
	 */
	private groupIfSum(node: MathNode): string {
		const rendered = this.generateNode(node);
		return needsParenthesesUnderSign(node) ? `(${rendered})` : rendered;
	}

	private generateSubtraction(node: SubtractionNode): string {
		const left = this.generateNode(node.left);
		// L'opérande DROIT seulement : `y-(x+1)` vaut `y−x−1`, alors que `y-x+1`
		// se relit `y−x+1`. À gauche il n'y a pas d'ambiguïté. Un terme qui
		// commence par un signe aussi : `a--b` (voir needsParenthesesAsRightTerm).
		const renderedRight = this.generateNode(node.right);
		const right = needsParenthesesAsRightTerm(node.right, 'subtraction')
			? `(${renderedRight})`
			: renderedRight;
		return `${left}${gluesEulerToExponent(left, right) ? ' ' : ''}-${right}`;
	}

	private generateMultiplication(node: MultiplicationNode): string {
		const left = this.groupIfSum(node.left);
		const grouped = this.groupIfSum(node.right);
		// Une grandeur à droite que la lecture changerait : fermée par des accolades
		const right = needsClosedRightOperand(node.left, node.right, false) ? `{${grouped}}` : grouped;

		switch (node.displayStyle) {
			case 'implicit': {
				// Juxtaposition: no operator, but wrap left if it contains `/`
				// to avoid ambiguity (e.g. `1/2π` → `{1/2}π`)
				const wrappedLeft = shouldWrapForImplicitMul(node.left) ? `{${left}}` : left;
				// Safety net A — RHS starts with a NUMBER token: parser would refuse
				// juxtaposition. Emit explicit `*` (e.g. `x*1/x` instead of `x1/x`).
				if (startsWithNumberToken(right)) {
					return `${wrappedLeft}*${right}`;
				}
				// Safety net B — RHS starts with a unary sign (`-`/`+`): juxtaposition
				// would silently reparse as subtraction/addition. Emit `*(...)` to make
				// the multiplication explicit AND preserve grouping (e.g. `x*(-sin(x))`
				// instead of `x-sin(x)`, `x*(+2)` instead of `x+2`).
				if (startsWithUnarySign(right)) {
					return `${wrappedLeft}*(${right})`;
				}
				if (
					gluesCommandToLetter(wrappedLeft, right) ||
					gluesExponentToLetter(wrappedLeft, right, node.right)
				) {
					return `${wrappedLeft} ${right}`;
				}
				return `${wrappedLeft}${right}`;
			}
			case 'dot':
			case 'cross':
			case 'star':
				// All explicit multiplications use * in custom syntax
				return `${left}*${right}`;
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown multiplication style: ${exhaustive}`);
			}
		}
	}

	private generateDivision(node: DivisionNode): string {
		// Les écritures EN LIGNE (`:/`, `:`) ne groupent pas d'elles-mêmes ; la
		// fraction, si.
		const grouped = node.displayStyle !== 'fraction';
		const num = grouped ? this.groupIfSum(node.numerator) : this.generateNode(node.numerator);
		const written = grouped
			? this.groupIfSum(node.denominator)
			: this.generateNode(node.denominator);
		// `x:/{2[m]}` : sans accolades, l'unité passerait sur tout le quotient
		const denom =
			grouped && needsClosedRightOperand(node.numerator, node.denominator, true)
				? `{${written}}`
				: written;

		switch (node.displayStyle) {
			case 'fraction': {
				// Use / with {} wrapping for complex expressions
				const needsLeftWrap = shouldWrapForFraction(node.numerator);
				const needsRightWrap = shouldWrapForFraction(node.denominator);

				const leftStr = needsLeftWrap ? `{${num}}` : num;
				const rightStr = needsRightWrap ? `{${denom}}` : denom;

				return `${leftStr}/${rightStr}`;
			}
			case 'inline':
				return `${num}:/${denom}`;
			case 'ratio':
				return `${num}:${denom}`;
			default: {
				const exhaustive: never = node.displayStyle;
				throw new Error(`Unknown division style: ${exhaustive}`);
			}
		}
	}

	/**
	 * ⚠️ **L'opposé d'une somme garde ses parenthèses** — sinon `-(x+2)`
	 * s'écrivait `-x+2`, chaîne qui se relit `(−x) + 2`. Voir
	 * `common/sign-parentheses.ts`.
	 */
	private generateOpposite(node: OppositeNode): string {
		const operand = this.generateNode(node.operand);
		const wrap = needsParenthesesUnderOpposite(node.operand) || isTemperature(node.operand);
		return wrap ? `-(${operand})` : `-${operand}`;
	}

	private generatePositive(node: PositiveNode): string {
		const operand = this.generateNode(node.operand);
		return `+${operand}`;
	}

	/** Pourcentage : `20%` ; une expression composée est parenthésée */
	private generatePercentage(node: PercentageNode): string {
		const operand = this.generateNode(node.operand);
		return needsParenthesesUnderPercent(node.operand) ? `(${operand})%` : `${operand}%`;
	}

	/**
	 * Generates custom syntax for a function node.
	 * Special case: abs(x) is rendered as |x|
	 * Handles derivativeOrder (f', f'', f^{(n)}) and isInverse (f^{-1})
	 */
	private generateFunction(node: FunctionNode): string {
		// Special case: abs function renders as |x|
		if (node.name === 'abs' && node.args.length === 1 && !node.power && !node.base) {
			const content = this.generateNode(node.args[0]);
			return `|${content}|`;
		}

		// Regular function: NO backslash in custom syntax
		let result = node.name;

		// Add derivative notation (takes priority over power)
		// f' -> f', f'' -> f'', f''' -> f''', f^{(n)} -> f^{(n)}
		if (node.derivativeOrder !== undefined && node.derivativeOrder > 0) {
			if (node.derivativeOrder <= 3) {
				// Use prime notation: f', f'', f'''
				result += "'".repeat(node.derivativeOrder);
			} else {
				// Use parenthetical notation: f^{(n)}
				result += `^{(${node.derivativeOrder})}`;
			}
		}

		// Add inverse notation (f^{-1}) - only if no derivative
		if (node.isInverse && !node.derivativeOrder) {
			result += '^{-1}';
		}

		// Add power if present (only if no derivative and no inverse)
		if (node.power && !node.derivativeOrder && !node.isInverse) {
			const powerStr = this.generateNode(node.power);
			const needsBraces = needsBracesForPower(node.power);
			result += needsBraces ? `^{${powerStr}}` : `^${powerStr}`;
		}

		// Add base if present
		if (node.base) {
			// For sqrt, base is the nth root index: sqrt[n](x)
			if (node.name === 'sqrt') {
				const baseStr = this.generateNode(node.base);
				result += `[${baseStr}]`;
			} else {
				// Regular base subscript: log_2
				const baseStr = this.generateNode(node.base);
				const needsBraces = needsBracesForSubscript(node.base);
				result += needsBraces ? `_{${baseStr}}` : `_${baseStr}`;
			}
		}

		// Generate arguments
		// Parentheses are mandatory for standard functions (sin, cos, etc.)
		// But for generic functions (f, g, h) without arguments, omit parentheses
		if (node.args.length === 0) {
			return result;
		}
		const args = node.args.map((arg) => this.generateNode(arg)).join(',');
		return `${result}(${args})`;
	}

	/**
	 * Un crochet de calcul s'écrit `[…]` seulement si son contenu serait relu
	 * comme tel derrière une expression : sinon `2[x]` se relirait comme une
	 * unité « x ». Dans ce cas, des parenthèses — même sens mathématique.
	 */
	private isWrittenSquare(node: DelimiterNode): boolean {
		return node.shape === 'square' && isGroupingBracketContent(this.generateNode(node.content));
	}

	private generateDelimiter(node: DelimiterNode): string {
		const content = this.generateNode(node.content);

		switch (node.delimiters) {
			case 'parentheses':
				return this.isWrittenSquare(node) ? `[${content}]` : `(${content})`;
			default: {
				const exhaustive: never = node.delimiters;
				throw new Error(`Unknown delimiter type: ${exhaustive}`);
			}
		}
	}

	private generateSubscript(node: SubscriptNode): string {
		const base = this.generateNode(node.base);
		const subscript = this.generateNode(node.subscript);
		const needsBraces = needsBracesForSubscript(node.subscript);
		const wrappedSubscript = needsBraces ? `{${subscript}}` : subscript;
		return `${base}_${wrappedSubscript}`;
	}

	private generateSuperscript(node: SuperscriptNode): string {
		// ⚠️ Ce garde-fou existait côté LaTeX et pas ici : les deux générateurs
		// avaient divergé, et `(x+1)^2` s'écrivait `x+1^2`.
		// Une grandeur élevée à une puissance aussi : `3[m]^2` est refusé par le
		// parseur (on y lisait 9 m² quand l'auteur voulait 3 m²)
		// Un opposé ou un quotient aussi : `-2^x` se relit −(2^x) et `1/4^n` 1/(4^n)
		// (voir common/sign-parentheses.ts)
		const rendered = this.generateNode(node.base);
		const base = needsParenthesesAsPowerBase(node.base) ? `(${rendered})` : rendered;
		const superscript = this.generateNode(node.superscript);
		const needsBraces = needsBracesForPower(node.superscript);
		const wrappedSuperscript = needsBraces ? `{${superscript}}` : superscript;
		return `${base}^${wrappedSuperscript}`;
	}

	private generateRelation(node: RelationNode): string {
		// Flatten the chain (works for both binary and nested relations)
		const flat = flattenRelationChain(node);

		// Build the output: operand0 relation0 operand1 relation1 operand2 ...
		const parts: string[] = [];
		for (let i = 0; i < flat.operands.length; i++) {
			parts.push(this.generateNode(flat.operands[i]));
			if (i < flat.relations.length) {
				parts.push(RELATION_MAP[flat.relations[i]]);
			}
		}
		return parts.join('');
	}

	private generateUnit(node: UnitNode): string {
		const expr = this.generateNode(node.expression);
		const unitStr = format(node.unit, 'original');
		return `${wrapQuantityExpression(node.expression, expr)}[${unitStr}]`;
	}

	/**
	 * Generates a hole/placeholder.
	 * In custom syntax, holes are always output as `?` (index is not included).
	 */
	private generateHole(_node: HoleNode): string {
		return '?';
	}

	/**
	 * Generates custom syntax for a composition node (f composed with g).
	 * Renders as: outer@inner (@ is the composition operator in custom syntax)
	 */
	private generateComposition(node: CompositionNode): string {
		const outer = this.generateNode(node.outer);
		const inner = this.generateNode(node.inner);
		return `${outer}@${inner}`;
	}

	/**
	 * Generates custom syntax for a matrix node.
	 * Renders as [[row1],[row2],...] (Python-like syntax)
	 */
	private generateMatrix(node: MatrixNode): string {
		const rows = node.rows.map((row) => row.map((elem) => this.generateNode(elem)).join(','));
		return `[[${rows.join('],[')}]]`;
	}

	private wrapWithMetadata(content: string, node: MathNode): string {
		if (!this.options.renderMetadata || !node.metadata) {
			return content;
		}

		let result = content;

		// Apply color using @color{...} syntax
		if (node.metadata.color) {
			result = `@${node.metadata.color}{${result}}`;
		}

		// Note: style (bold/italic) and annotation are not supported in custom syntax output

		return result;
	}
}

// =============================================================================
// Convenience Function
// =============================================================================

/**
 * Converts a MathAST node to custom syntax string.
 *
 * @param node - The MathAST node to convert
 * @param options - Optional generator options
 * @returns The custom syntax string representation
 *
 * @example
 * ```typescript
 * import { toCustom } from '#lib/mathAST/custom-generator.ts';
 * import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
 *
 * const ast = parseCustom('2x^2+3x+1');
 * const output = toCustom(ast);
 * // output: '2x^2+3x+1'
 *
 * // Round-trip safety: parseCustom(toCustom(ast)) produces equivalent AST
 * ```
 */
export function toCustom(node: MathNode, options?: CustomGeneratorOptions): string {
	return new CustomGenerator(options).generate(node);
}
