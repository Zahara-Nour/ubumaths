/**
 * Pratt Parser for LaTeX to MathAST
 *
 * A Top-Down Operator Precedence (Pratt) parser for converting LaTeX
 * mathematical expressions into MathAST nodes.
 *
 * Features:
 * - Proper operator precedence handling
 * - Support for all MathAST node types
 * - Implicit multiplication detection
 * - Color stack for \textcolor nesting
 * - Tolerant and strict parsing modes
 *
 * @module mathAST/parser/parser-pratt
 */

import type {
	MathNode,
	GreekLetter,
	MathSymbol,
	RelationType,
	LogicalOperator,
	NodeMetadata,
	PiecewisePiece
} from '../../types';
import type { MatrixType } from '../../matrix/types';
import type { Token, ParserOptions, ParseResult, ParseError, ParseErrorCode } from '../types';
import { Tokenizer, isLatexSpacing } from './tokenizer';
import { ColorStack, isValidColor, normalizeColor } from './color-stack';
import { MathAST, compose, matrix, complex, euler, piecewise } from '../../factory';
import { parse as parseUnit, unitErrorMessage } from '../../units/parser';
import { UNIT_EXPONENT_MESSAGE_LATEX, UNIT_SPACE_MESSAGE } from '../custom/unit-writing';
import {
	DEFAULT_CAPITAL_PAIRS,
	FUNCTION_COMMANDS,
	GREEK_COMMANDS,
	RELATION_COMMANDS
} from '../types';
import { scanPointNames } from './point-names';
import {
	BINOM_COMMANDS,
	DOUBLE_FACTORIAL_ERROR,
	binomOf,
	factorialOf
} from '../factorial-notation';
import { numberAfterFactorMessage } from '../number-after-factor';
import {
	JUXTAPOSITION_MESSAGES,
	endsWithQuantity,
	isCompoundDurationOperand,
	juxtaposeAfterNumber,
	juxtaposeImplicit,
	type JuxtapositionRefusal
} from '../juxtaposed-quantities';
import { expectCode, unitErrorCode } from '../refusal-codes';
import { STACKED_EXPONENTS_MESSAGE } from '../exponent-rules';
import {
	SecurityError,
	checkInputLength,
	guardStackDepth,
	getEffectiveSecurityOptions
} from '../security';
import type { ParserSecurityOptions } from '../security';

// =============================================================================
// Matrix Environment Names
// =============================================================================

/**
 * Valid matrix environment names mapped to their MatrixType
 */
const MATRIX_ENVIRONMENTS: Record<string, MatrixType> = {
	matrix: 'plain',
	pmatrix: 'pmatrix',
	bmatrix: 'bmatrix',
	Bmatrix: 'Bmatrix',
	vmatrix: 'vmatrix',
	Vmatrix: 'Vmatrix',
	smallmatrix: 'smallmatrix'
};

/** Un nom de fonction générique à indice lu en avance (`f_1`, `f_{12}`). */
interface IndexedFunctionName {
	/** Le nom déclaré : `f_1`. */
	name: string;
	/** La lettre : `f`. */
	letter: string;
	/** L'indice, entier : `1`. */
	index: string;
	/** Les jetons qu'il occupe : 3 pour `f_1`, 5 pour `f_{1}`. */
	tokenCount: number;
}

// =============================================================================
// Binding Power (Precedence)
// =============================================================================

/**
 * Binding power constants for operator precedence.
 * Higher values bind tighter.
 * Note: POWER and SUBSCRIPT intentionally share the same binding power (50)
 * for correct mathematical semantics (x_1^2 parses as (x_1)^2).
 */
/* eslint-disable @typescript-eslint/no-duplicate-enum-values */
const enum BP {
	NONE = 0,
	LOGICAL_OR = 6, // \lor (logical OR)
	LOGICAL_AND = 7, // \land (logical AND)
	RELATION = 10, // =, <, >, <=, >=, !=, etc.
	ADDITION = 20, // +, -
	COMPOSITION = 25, // \circ (composition operator, between + and *)
	JUXTAPOSE = 27, // durée composée : `2~\unit{h}~30~\unit{min}`, un bloc face à + et - (au-dessus de la composition)
	MULTIPLY = 30, // *, implicit, \cdot, \times
	UNARY = 40, // prefix -, +
	POWER = 50, // ^ (right-associative)
	SUBSCRIPT = 50, // _ (same as POWER for mixed sub/superscript handling)
	FACTORIAL = 51 // ! postfixe : `-3!` = −(3!), `x^2!` = (x²)! (exposant TeX = un atome)
}
/* eslint-enable @typescript-eslint/no-duplicate-enum-values */

// =============================================================================
// Command Classification
// =============================================================================

/**
 * Symbol commands mapped to their MathSymbol type
 */
const SYMBOL_COMMAND_MAP: Record<string, MathSymbol> = {
	infty: 'infinity',
	emptyset: 'emptyset',
	partial: 'partial',
	nabla: 'nabla',
	forall: 'forall',
	exists: 'exists',
	nexists: 'nexists',
	cup: 'union',
	cap: 'intersection',
	setminus: 'setminus',
	therefore: 'therefore',
	because: 'because',
	blacksquare: 'qed',
	aleph: 'aleph',
	beth: 'beth',
	ell: 'ell',
	wp: 'wp',
	// Re / Im are NOT symbols: they are complex-part functions (\Re(z), \Im(z)),
	// recognized via FUNCTION_COMMANDS and evaluated in normalize.ts. Mapping them
	// here as symbols (ℜ/ℑ) made `\Re(3+4i)` parse as `ℜ·(3+4i)` instead of Re(3+4i).
	hbar: 'hbar',
	perp: 'perp',
	parallel: 'parallel',
	angle: 'angle',
	measuredangle: 'measuredangle',
	triangle: 'triangle',
	square: 'square',
	diamond: 'diamond',
	star: 'star',
	circ: 'circ',
	bullet: 'bullet'
};

/**
 * Relation commands mapped to their RelationType
 */
const RELATION_COMMAND_MAP: Record<string, RelationType> = {
	leq: '<=',
	leqslant: '<=',
	// Abréviations LaTeX (MathLive les produit) : mêmes relations
	le: '<=',
	geq: '>=',
	geqslant: '>=',
	ge: '>=',
	neq: '!=',
	ne: '!=',
	equiv: '≡',
	approx: '≈',
	simeq: '≃',
	sim: '∼',
	prec: '≺',
	succ: '≻',
	subset: '⊂',
	supset: '⊃',
	subseteq: '⊆',
	supseteq: '⊇',
	in: '∈',
	notin: '∉',
	implies: '⟹',
	iff: '⟺',
	impliedby: '⟸',
	Rightarrow: '⟹',
	Leftrightarrow: '⟺',
	Leftarrow: '⟸'
};

// =============================================================================
// Parser Error Class
// =============================================================================

/**
 * Custom error class for parse errors with location information
 */
export class ParseException extends Error {
	readonly position: number;
	readonly length: number;
	readonly code: ParseErrorCode;

	constructor(message: string, position: number, length: number, code: ParseErrorCode) {
		super(message);
		this.name = 'ParseException';
		this.position = position;
		this.length = length;
		this.code = code;
	}

	toParseError(): ParseError {
		return {
			message: this.message,
			position: this.position,
			length: this.length,
			code: this.code
		};
	}
}

// =============================================================================
// Pratt Parser Class
// =============================================================================

/**
 * Pratt parser for LaTeX to MathAST conversion.
 *
 * Uses top-down operator precedence parsing with:
 * - NUD (Null Denotation) for prefix/primary expressions
 * - LED (Left Denotation) for infix/postfix expressions
 */
class PrattParser {
	private readonly tokenizer: Tokenizer;
	private readonly colorStack: ColorStack;
	private readonly options: ParserOptions;
	private readonly errors: ParseError[] = [];
	private currentToken: Token;
	/** Stack of color brace positions - each entry marks that we're in a \textcolor{} scope */
	private readonly colorScopeStack: number[] = [];
	/**
	 * Vrai pendant la lecture de l'argument d'un `\lim` sans parenthèses (et
	 * remis à faux dans tout groupe : accolades, parenthèses, \left…\right,
	 * cellules de matrice). Cf. `parseLimit` pour la règle de portée.
	 */
	private inLimitArgument = false;
	/**
	 * Barres `|` nues (valeur absolue sans `\left`) : dans le groupe courant, une
	 * valeur absolue est-elle ouverte ? Si oui, une barre qui suit un facteur la
	 * ferme ; sinon elle en ouvre une nouvelle (produit implicite : `2|x|`).
	 * Chaque groupe lu au niveau NONE (parenthèses, accolades, `\left…\right`,
	 * contenu d'une valeur absolue) repart d'un état neuf.
	 */
	private inBareAbs = false;
	/**
	 * Une valeur absolue nue s'est fermée devant un facteur (`|2|x…`) : une barre
	 * ouvrante par produit implicite plus loin rendrait la lecture ambiguë
	 * (`|2|x|-1|` = |2|·x·|−1| ou |2|x|−1| ?). Remis à faux par une relation.
	 */
	private factorAfterBareAbs = false;

	constructor(input: string, options: ParserOptions) {
		this.tokenizer = new Tokenizer(input);
		this.colorStack = new ColorStack();
		this.options = options;
		this.currentToken = this.skipWhitespace();
	}

	// =========================================================================
	// Public API
	// =========================================================================

	/**
	 * Parse the input and return the AST
	 */
	parse(): MathNode | null {
		if (this.currentToken.type === 'EOF') {
			return null;
		}

		try {
			const result = this.parseExpression(BP.NONE);
			// Ensure we consumed all input
			// Re-read currentToken to get fresh type - parseExpression may have advanced it
			const finalToken = this.currentToken;
			if (finalToken.type !== 'EOF') {
				this.error(
					`Unexpected token: ${finalToken.value}`,
					finalToken.position,
					finalToken.length,
					'UNEXPECTED_TOKEN'
				);
			}
			return result;
		} catch (e) {
			if (e instanceof ParseException) {
				this.errors.push(e.toParseError());
				if (this.options.mode === 'strict') {
					return null;
				}
			}
			throw e;
		}
	}

	/**
	 * Get collected errors
	 */
	getErrors(): readonly ParseError[] {
		return this.errors;
	}

	// =========================================================================
	// Token Management
	// =========================================================================

	/** Dernier token consommé : `3!27!` (un nombre juste après une factorielle) */
	private previousToken: Token | undefined;

	/**
	 * Profondeur d'indice : dans un indice, `i` est une variable (`u_i`,
	 * `x_{i+1}`), jamais l'unité imaginaire — même règle que le parseur custom.
	 */
	private subscriptDepth: number = 0;

	/**
	 * Advance to the next token, skipping whitespace
	 */
	private advance(): Token {
		const prev = this.currentToken;
		this.previousToken = prev;
		this.currentToken = this.skipWhitespace();
		return prev;
	}

	/**
	 * Get the next non-whitespace token without advancing
	 */
	private skipWhitespace(): Token {
		let token = this.tokenizer.nextToken();
		while (isLatexSpacing(token)) {
			token = this.tokenizer.nextToken();
		}
		return token;
	}

	/**
	 * Peek at the next non-whitespace token without consuming
	 */
	private peekNextNonWhitespace(): Token {
		let offset = 0;
		let token = this.tokenizer.peekAt(offset);
		while (isLatexSpacing(token)) {
			offset++;
			token = this.tokenizer.peekAt(offset);
		}
		return token;
	}

	/**
	 * `\text{\%}` ou `\text{ \%}` à la position courante : le symbole pourcentage
	 * écrit en texte (attendus saisis à la main), lu comme `\%`.
	 */
	private isTextPercentHere(): boolean {
		if (!this.checkCommand('text')) return false;
		const expected: Array<(token: Token) => boolean> = [
			(token) => token.type === 'LBRACE',
			(token) => token.type === 'COMMAND' && token.value === '%',
			(token) => token.type === 'RBRACE'
		];
		let offset = 0;
		for (const matches of expected) {
			let token = this.tokenizer.peekAt(offset);
			while (isLatexSpacing(token)) token = this.tokenizer.peekAt(++offset);
			if (!matches(token)) return false;
			offset++;
		}
		return true;
	}

	/**
	 * Check if the current token matches the given type
	 */
	private check(type: Token['type']): boolean {
		return this.currentToken.type === type;
	}

	/**
	 * Check if the current token is a command with the given value
	 */
	private checkCommand(value: string): boolean {
		return this.currentToken.type === 'COMMAND' && this.currentToken.value === value;
	}

	/**
	 * Expect a specific token type, advancing if matched
	 */
	private expect(type: Token['type'], message?: string): Token {
		if (!this.check(type)) {
			this.error(
				message ?? `Expected ${type} but got ${this.currentToken.type}`,
				this.currentToken.position,
				this.currentToken.length,
				expectCode(type, this.currentToken)
			);
		}
		return this.advance();
	}

	/**
	 * Report an error
	 */
	private error(message: string, position: number, length: number, code: ParseErrorCode): never {
		throw new ParseException(message, position, length, code);
	}

	// =========================================================================
	// Main Parsing Methods
	// =========================================================================

	/**
	 * Parse an expression with the given minimum binding power
	 */
	private parseExpression(minBp: number, inBareAbs = false): MathNode {
		// Un groupe (lu au niveau NONE) ouvre une portée neuve : la règle
		// « \lim A + \lim B » ne vaut qu'au niveau de l'argument de la limite,
		// et une barre `|` ne ferme que la valeur absolue ouverte dans ce groupe.
		const savedInLimitArgument = this.inLimitArgument;
		const savedInBareAbs = this.inBareAbs;
		const savedFactorAfterBareAbs = this.factorAfterBareAbs;
		if (minBp === BP.NONE) {
			this.inLimitArgument = false;
			this.inBareAbs = inBareAbs;
			this.factorAfterBareAbs = false;
		}
		try {
			return this.parseExpressionBody(minBp);
		} finally {
			this.inLimitArgument = savedInLimitArgument;
			if (minBp === BP.NONE) {
				this.inBareAbs = savedInBareAbs;
				this.factorAfterBareAbs = savedFactorAfterBareAbs;
			}
		}
	}

	private parseExpressionBody(minBp: number): MathNode {
		// Parse prefix/primary (NUD)
		let left = this.nud();

		// Parse infix/postfix operators (LED)
		while (true) {
			// Special handling for \textcolor in LED position
			// If we see \textcolor{color}{...} and ... starts with an operator,
			// we want to treat it transparently (not as implicit multiplication)
			if (this.checkCommand('textcolor')) {
				this.handleTextColorInLED();
				// After this, currentToken is the first token inside the { }
				// Continue the loop - it will be handled appropriately
				continue;
			}

			// Un nombre après une grandeur : durée composée (`2~\unit{h}~30~\unit{min}`)
			const juxtaposes = this.check('NUMBER') && endsWithQuantity(left);
			const bp = juxtaposes ? BP.JUXTAPOSE : this.getLeftBindingPower();
			if (bp <= minBp) {
				break;
			}
			if (juxtaposes) {
				left = this.parseJuxtaposition(left);
				continue;
			}
			// Une relation sépare deux membres : `|x|y=2|x|` n'est pas ambigu
			if (bp === BP.RELATION && !this.inBareAbs) {
				this.factorAfterBareAbs = false;
			}
			// Argument de \lim : `\lim A + \lim B` = lim(A) + lim(B)
			if (this.inLimitArgument && this.isOperatorBeforeLimit()) {
				break;
			}

			// Check for implicit multiplication
			if (this.shouldInsertImplicitMultiply()) {
				left = this.parseImplicitMultiply(left);
			} else {
				left = this.led(left);
			}

			// Check if we need to close a color scope AFTER parsing the operator
			// This ensures the operator node gets the color applied before we pop it
			while (this.check('RBRACE') && this.colorScopeStack.length > 0) {
				this.advance(); // consume }
				this.colorScopeStack.pop();
				this.colorStack.pop();
			}
		}

		return left;
	}

	/**
	 * NUD (Null Denotation) - Parse prefix/primary expressions
	 */
	private nud(): MathNode {
		const token = this.currentToken;

		switch (token.type) {
			case 'NUMBER':
				return this.parseNumber();

			case 'LETTER':
				return this.parseVariable();

			case 'COMMAND':
				return this.parseCommand();

			case 'LPAREN':
				return this.parseParentheses();

			case 'MINUS':
				return this.parsePrefixMinus();

			case 'PLUS':
				return this.parsePrefixPlus();

			case 'LBRACE':
				return this.parseBraceGroup();

			case 'PIPE':
				return this.parseAbsoluteValue();

			default:
				this.error(
					`Unexpected token: ${token.value || token.type}`,
					token.position,
					token.length,
					'UNEXPECTED_TOKEN'
				);
		}
	}

	/**
	 * LED (Left Denotation) - Parse infix/postfix expressions
	 */
	private led(left: MathNode): MathNode {
		const token = this.currentToken;

		switch (token.type) {
			case 'PLUS':
				return this.parseAddition(left);

			case 'MINUS':
				return this.parseSubtraction(left);

			case 'STAR':
				return this.parseMultiplication(left, 'star');

			case 'SLASH':
				return this.parseDivision(left, 'inline');

			case 'COLON':
				return this.parseDivision(left, 'ratio');

			case 'CARET':
				return this.parseSuperscript(left);

			case 'UNDERSCORE':
				return this.parseSubscript(left);

			case 'EQUALS':
				return this.parseRelation(left, '=');

			case 'LESS':
				return this.parseRelation(left, '<');

			case 'GREATER':
				return this.parseRelation(left, '>');

			case 'EXCLAMATION':
				return this.parseFactorial(left);

			case 'COMMAND':
				if (token.value === 'unit') {
					return this.parseUnit(left);
				}
				// Pourcentage, postfixe : `20\%`, `20\,\%` (l'espace fine est filtrée)
				if (this.isTextPercentHere()) {
					if (left.type === 'percentage') {
						this.error('Unexpected token: \\%', token.position, token.length, 'UNEXPECTED_TOKEN');
					}
					this.advance(); // \text
					this.advance(); // {
					this.advance(); // \%
					this.advance(); // }
					return MathAST.percentage(left);
				}
				if (token.value === '%') {
					// `20\%\%` : erreur de lecture, jamais lu en silence
					if (left.type === 'percentage') {
						this.error('Unexpected token: \\%', token.position, token.length, 'UNEXPECTED_TOKEN');
					}
					this.advance();
					return MathAST.percentage(left);
				}
				if (RELATION_COMMANDS.has(token.value)) {
					const relType = RELATION_COMMAND_MAP[token.value];
					if (relType) {
						return this.parseRelationCommand(left, relType);
					}
				}
				if (token.value === 'land') {
					return this.parseLogicalBinary(left, 'and', BP.LOGICAL_AND);
				}
				if (token.value === 'lor') {
					return this.parseLogicalBinary(left, 'or', BP.LOGICAL_OR);
				}
				if (token.value === 'cdot') {
					return this.parseMultiplicationCommand(left, 'dot');
				}
				if (token.value === 'times') {
					return this.parseMultiplicationCommand(left, 'cross');
				}
				// `\div` (touche ÷ du clavier virtuel) : division en ligne, comme `:`
				if (token.value === 'div') {
					return this.parseDivision(left, 'ratio');
				}
				if (token.value === 'circ') {
					return this.parseComposition(left);
				}
				// \textcolor is now handled in parseExpression() before we get here
				// Fall through for implicit multiplication
				break;

			default:
				break;
		}

		// If we get here, try implicit multiplication
		if (this.shouldInsertImplicitMultiply()) {
			return this.parseImplicitMultiply(left);
		}

		// `x2`, `(a)2`, `\sqrt{2}3` : nombre après un facteur, refusé avec un message clair
		if (token.type === 'NUMBER') {
			this.error(
				numberAfterFactorMessage(token.value),
				token.position,
				token.length,
				'MISSING_OPERATOR'
			);
		}

		this.error(
			`Unexpected token in expression: ${token.value || token.type}`,
			token.position,
			token.length,
			'UNEXPECTED_TOKEN'
		);
	}

	// =========================================================================
	// Binding Power
	// =========================================================================

	/**
	 * Get the left binding power of the current token
	 */
	private getLeftBindingPower(): number {
		const token = this.currentToken;

		switch (token.type) {
			case 'PLUS':
			case 'MINUS':
				return BP.ADDITION;

			case 'STAR':
			case 'SLASH':
			case 'COLON':
				return BP.MULTIPLY;

			case 'CARET':
			case 'UNDERSCORE':
				return BP.POWER;

			case 'EQUALS':
			case 'LESS':
			case 'GREATER':
				return BP.RELATION;

			case 'EXCLAMATION':
				return BP.FACTORIAL;

			case 'COMMAND':
				if (token.value === 'unit') {
					return BP.MULTIPLY + 1; // Slightly higher than multiply to bind units
				}
				// `%` lie plus fort que le signe (`-20\%` = -(20 %)), moins que la puissance
				if (token.value === '%' || this.isTextPercentHere()) {
					return BP.UNARY + 1;
				}
				if (RELATION_COMMANDS.has(token.value)) {
					return BP.RELATION;
				}
				if (token.value === 'cdot' || token.value === 'times' || token.value === 'div') {
					return BP.MULTIPLY;
				}
				if (token.value === 'circ') {
					return BP.COMPOSITION;
				}
				if (token.value === 'land') {
					return BP.LOGICAL_AND;
				}
				if (token.value === 'lor') {
					return BP.LOGICAL_OR;
				}
				// \textcolor is handled specially - it's transparent
				if (token.value === 'textcolor') {
					// Return NONE so it doesn't interfere with expression parsing
					// It will be handled in LED by checking for it explicitly
					return BP.MULTIPLY; // Actually, we need this for the LED handler
				}
				// For implicit multiplication with functions/greek/special commands
				if (
					FUNCTION_COMMANDS.has(token.value) ||
					GREEK_COMMANDS.has(token.value) ||
					token.value in SYMBOL_COMMAND_MAP ||
					token.value === 'frac' ||
					token.value === 'dfrac' ||
					BINOM_COMMANDS.has(token.value) ||
					token.value === 'sqrt' ||
					token.value === 'left' ||
					token.value === 'lfloor' ||
					token.value === 'lceil' ||
					token.value === 'begin' ||
					token.value === 'imaginaryI' ||
					token.value === 'exponentialE'
				) {
					return BP.MULTIPLY;
				}
				break;

			case 'NUMBER':
			case 'LETTER':
			case 'LPAREN':
				// Implicit multiplication
				return BP.MULTIPLY;

			case 'PIPE':
				// Barre fermante si une valeur absolue est ouverte dans ce groupe
				// (elle termine l'expression), ouvrante sinon (`2|x|` : produit implicite)
				return this.inBareAbs ? BP.NONE : BP.MULTIPLY;

			default:
				break;
		}

		return BP.NONE;
	}

	// =========================================================================
	// Primary Parsers
	// =========================================================================

	/**
	 * La lettre déjà consommée : `e` est la constante d'Euler et `i` l'unité
	 * imaginaire `complex(0, 1)`, sauf suivies d'un indice (`e_1`, `i_n` :
	 * variables indicées) ; `i` DANS un indice reste une variable (`u_i`).
	 * Mêmes règles dans les quatre parseurs (LaTeX et custom, pratt et rd).
	 */
	private eulerOrVariable(letter: string): MathNode {
		if (this.check('UNDERSCORE')) return MathAST.variable(letter);
		if (letter === 'e') return euler();
		if (letter === 'i' && this.subscriptDepth === 0) {
			return complex(MathAST.number('0'), MathAST.number('1'));
		}
		return MathAST.variable(letter);
	}

	/**
	 * Parse a number literal
	 */
	private parseNumber(): MathNode {
		const token = this.advance();
		return this.applyColor(MathAST.number(token.value));
	}

	/**
	 * Parse a variable (single letter) or generic function if configured.
	 *
	 * When genericFunctions option is set and the letter matches a configured name,
	 * we parse it as a function call with optional derivatives, inverse, and composition.
	 */
	private parseVariable(): MathNode {
		const token = this.currentToken;
		const letter = token.value;

		// Deux majuscules collées ou plus : longueur `AB`, nom de figure `ABC`
		// (mode longueur, hors indice). Avant les fonctions génériques : `FG` est
		// une longueur, `F(x)` reste une fonction.
		const pointNames = this.parsePointNames();
		if (pointNames) return pointNames;

		// Une fonction générique à indice déclarée (`f_{1}\left(3\right)`, `f_1(3)`) :
		// un appel, pas `f_1 × (3)`. Un nom indicé non déclaré reste une variable indicée.
		const indexed = this.indexedGenericFunctionName();
		if (indexed) return this.parseGenericFunction(indexed);

		// Check if this is a generic function name
		if (this.isGenericFunctionName(letter)) {
			return this.parseGenericFunction();
		}

		// Regular variable
		this.advance();
		return this.applyColor(this.eulerOrVariable(letter));
	}

	/**
	 * Points nommés collés à partir du jeton courant (`AB`, `A'B'`, `ABC`) : la
	 * longueur d'un segment pour deux points, un nom de figure au-delà. `null` en
	 * mode produit, dans un indice (`x_{AB}`), ou s'il n'y a pas deux points collés.
	 */
	private parsePointNames(): MathNode | null {
		const mode = this.options.capitalPairs ?? DEFAULT_CAPITAL_PAIRS;
		if (mode !== 'length' || this.subscriptDepth > 0) return null;

		const scan = scanPointNames((offset) =>
			offset === 0 ? this.currentToken : this.tokenizer.peekAt(offset - 1)
		);
		if (!scan) return null;

		// Les jetons lus sont collés : aucune espace à sauter entre eux
		for (let i = 0; i < scan.tokenCount; i++) this.advance();

		const [from, to] = scan.points;
		if (scan.points.length === 2 && from && to) {
			return this.applyColor(MathAST.segmentLength(from, to));
		}
		return this.applyColor(MathAST.figureName(scan.points));
	}

	/**
	 * Check if a name is configured as a generic function
	 */
	private isGenericFunctionName(name: string): boolean {
		const config = this.options.genericFunctions;
		return config !== undefined && config.names.includes(name);
	}

	/**
	 * Le nom d'une fonction générique À INDICE à partir du jeton courant :
	 * `f_1`, `f_12` ou `f_{1}` (ce qu'écrit MathLive), seulement si `f_1` est
	 * déclaré dans `genericFunctions.names`. Rend aussi l'indice et le nombre de
	 * jetons qu'il occupe (rien n'est consommé) ; `null` sinon. Jetons collés,
	 * indice entier seulement : la forme des noms de l'atelier (`nextName`).
	 */
	private indexedGenericFunctionName(): IndexedFunctionName | null {
		const config = this.options.genericFunctions;
		if (!config || this.currentToken.type !== 'LETTER') return null;
		if (this.tokenizer.peekAt(0).type !== 'UNDERSCORE') return null;

		const afterUnderscore = this.tokenizer.peekAt(1);
		let index: Token;
		let tokenCount: number;
		if (afterUnderscore.type === 'NUMBER') {
			index = afterUnderscore;
			tokenCount = 3; // f _ 1
		} else if (
			afterUnderscore.type === 'LBRACE' &&
			this.tokenizer.peekAt(2).type === 'NUMBER' &&
			this.tokenizer.peekAt(3).type === 'RBRACE'
		) {
			index = this.tokenizer.peekAt(2);
			tokenCount = 5; // f _ { 1 }
		} else {
			return null;
		}
		if (!/^\d+$/.test(index.value)) return null;

		const letter = this.currentToken.value;
		const name = `${letter}_${index.value}`;
		return this.isGenericFunctionName(name)
			? { name, letter, index: index.value, tokenCount }
			: null;
	}

	/**
	 * Parse a generic function: f(x), f'(x), f''(x), f^{-1}(x), f^{(n)}(x)
	 *
	 * Pattern:
	 * - Function name (single letter, or an indexed name `f_1` when `indexed` is given)
	 * - Optional primes: ' '' '''
	 * - Optional ^{-1} or ^{(n)} for inverse or higher derivative
	 * - MANDATORY arguments in parentheses: (x) or (x, y)
	 *
	 * Special case: If no parentheses follow, return as a "naked" function
	 * suitable for composition like f \circ g.
	 */
	private parseGenericFunction(indexed?: IndexedFunctionName): MathNode {
		let name: string;
		if (indexed) {
			for (let i = 0; i < indexed.tokenCount; i++) this.advance(); // f _ 1 ou f _ { 1 }
			name = indexed.name;
		} else {
			name = this.advance().value; // consume function name letter
		}

		// Count prime marks for derivatives: f', f'', f'''
		let derivativeOrder = 0;
		const config = this.options.genericFunctions;
		const allowDerivatives = config?.allowDerivatives !== false; // default true
		const allowInverse = config?.allowInverse !== false; // default true

		if (allowDerivatives) {
			while (this.check('PRIME')) {
				this.advance();
				derivativeOrder++;
			}
		}

		// `f^\prime` sans accolades : une seule marque, comme `f'`
		if (allowDerivatives && this.check('CARET')) {
			const afterCaret = this.peekNextNonWhitespace();
			if (afterCaret.type === 'COMMAND' && afterCaret.value === 'prime') {
				this.advance(); // consume ^
				this.advance(); // consume \prime
				derivativeOrder++;
			}
		}

		// Check for ^{-1} (inverse) or ^{(n)} (higher derivative notation)
		let isInverse = false;
		if (this.check('CARET')) {
			// Peek ahead to see what follows the ^
			const afterCaret = this.peekNextNonWhitespace();
			if (afterCaret.type === 'LBRACE') {
				// Could be ^{-1} or ^{(n)}
				// We need to look inside the brace group
				const result = this.tryParseInverseOrHigherDerivative(allowInverse, allowDerivatives);
				if (result.type === 'inverse') {
					isInverse = true;
				} else if (result.type === 'higherDerivative') {
					derivativeOrder = result.order;
				} else if (result.type === 'primes') {
					derivativeOrder += result.count;
				}
				// If result.type === 'none', don't consume the ^ - it might be a power
			}
		}

		// Check for arguments in parentheses
		// Parentheses are MANDATORY for generic functions to be parsed as functions
		// f alone without parentheses should be a variable (unless it has derivative marks or inverse)
		const args = this.tryParseGenericFunctionArguments();
		if (args) {
			return this.applyColor(
				MathAST.func(name, args, {
					...(derivativeOrder > 0 && { derivativeOrder }),
					...(isInverse && { isInverse })
				})
			);
		}

		// No parentheses - if there are derivative marks or inverse, return as function
		// Otherwise return as variable
		if (derivativeOrder > 0 || isInverse) {
			return this.applyColor(
				MathAST.func(name, [], {
					...(derivativeOrder > 0 && { derivativeOrder }),
					...(isInverse && { isInverse })
				})
			);
		}

		// Un nom indicé sans appel (`f_1`, `f_1^2`) : la variable indicée, comme si
		// le nom n'était pas déclaré
		if (indexed) {
			return this.applyColor(
				MathAST.subscript(MathAST.variable(indexed.letter), MathAST.number(indexed.index))
			);
		}

		// Plain letter without parentheses, derivatives, or inverse - it's a variable
		return this.applyColor(this.eulerOrVariable(name));
	}

	/**
	 * Arguments d'une fonction générique : `(a, b)` ou `\left( a, b \right)`.
	 *
	 * `\left( … \right)` est la même parenthèse que `( … )` (MathLive la produit,
	 * les énoncés relus sont réécrits avec) : elle donne exactement le même nœud.
	 * Seule la parenthèse ronde compte — `\left[`, `\left|` ne sont pas des appels,
	 * pas plus que `f[` ou `f|`. Rend `null` (sans rien consommer) sinon.
	 */
	private tryParseGenericFunctionArguments(): MathNode[] | null {
		if (this.check('LPAREN')) {
			this.advance(); // consume (
			const args = this.parseCommaList();
			this.expect('RPAREN', "Expected ')' after function arguments");
			return args;
		}

		if (this.checkCommand('left') && this.isRoundParen(this.peekNextNonWhitespace(), 'open')) {
			this.advance(); // consume \left
			this.advance(); // consume (
			const args = this.parseCommaList();
			if (!this.checkCommand('right')) {
				this.error(
					'Expected \\right to close delimiter',
					this.currentToken.position,
					this.currentToken.length,
					'MISSING_DELIMITER'
				);
			}
			this.advance(); // consume \right
			if (!this.isRoundParen(this.currentToken, 'close')) {
				this.error(
					`Expected ')' after \\right, got ${this.currentToken.value || this.currentToken.type}`,
					this.currentToken.position,
					this.currentToken.length,
					'MISSING_DELIMITER'
				);
			}
			this.advance(); // consume )
			return args;
		}

		return null;
	}

	/**
	 * Parenthèse ronde après `\left` / `\right` : `(` ou `\(`, `)` ou `\)` (les
	 * mêmes formes que celles acceptées par parseLeftDelimiter).
	 */
	private isRoundParen(token: Token, side: 'open' | 'close'): boolean {
		if (side === 'open') {
			return token.type === 'LPAREN' || (token.type === 'COMMAND' && token.value === '(');
		}
		return token.type === 'RPAREN' || (token.type === 'COMMAND' && token.value === ')');
	}

	/**
	 * Try to parse ^{-1} (inverse) or ^{(n)} (higher derivative notation)
	 * Returns what was found and consumes the tokens if successful.
	 */
	private tryParseInverseOrHigherDerivative(
		allowInverse: boolean,
		allowDerivatives: boolean
	):
		| { type: 'inverse' }
		| { type: 'higherDerivative'; order: number }
		| { type: 'primes'; count: number }
		| { type: 'none' } {
		// Save state in case we need to backtrack
		// We'll peek ahead to check the pattern without committing

		// Current token should be CARET
		if (!this.check('CARET')) {
			return { type: 'none' };
		}

		// Look at next token (should be LBRACE)
		const braceToken = this.peekNextNonWhitespace();
		if (braceToken.type !== 'LBRACE') {
			return { type: 'none' };
		}

		// Consume ^ and {
		this.advance(); // consume ^
		this.advance(); // consume {

		// Check for -1 (inverse)
		if (allowInverse && this.check('MINUS')) {
			this.advance(); // consume -
			if (this.check('NUMBER') && this.currentToken.value === '1') {
				this.advance(); // consume 1
				this.expect('RBRACE', "Expected '}' after ^{-1}");
				return { type: 'inverse' };
			}
			// Not ^{-1}, this is an error or something else
			// For now, error out
			this.error(
				'Expected 1 after - in superscript',
				this.currentToken.position,
				this.currentToken.length,
				'INVALID_SUPERSCRIPT'
			);
		}

		// ^{\prime}, ^{\prime\prime} : c'est ce que MathLive écrit quand on tape
		// f' (mesuré dans Chromium le 2026-10-04, `atelier/__tests__/saisie-mathlive`)
		if (allowDerivatives && this.check('COMMAND') && this.currentToken.value === 'prime') {
			let count = 0;
			while (this.check('COMMAND') && this.currentToken.value === 'prime') {
				this.advance(); // consume \prime
				count++;
			}
			this.expect('RBRACE', "Expected '}' after ^{\\prime}");
			return { type: 'primes', count };
		}

		// Check for (n) (higher derivative notation)
		if (allowDerivatives && this.check('LPAREN')) {
			this.advance(); // consume (
			if (this.check('NUMBER')) {
				const orderToken = this.advance();
				const order = parseInt(orderToken.value, 10);
				this.expect('RPAREN', "Expected ')' after derivative order");
				this.expect('RBRACE', "Expected '}' after ^{(n)}");
				return { type: 'higherDerivative', order };
			}
			// Not a number, error
			this.error(
				'Expected number for derivative order in ^{(n)}',
				this.currentToken.position,
				this.currentToken.length,
				'INVALID_SUPERSCRIPT'
			);
		}

		// Neither ^{-1} nor ^{(n)}, this is probably a regular superscript
		// We've already consumed ^ and {, so we need to parse the content as superscript
		// This is a bit tricky - for now, error out since we already consumed tokens
		this.error(
			"Expected '-1' or '(n)' in superscript for generic function",
			this.currentToken.position,
			this.currentToken.length,
			'INVALID_SUPERSCRIPT'
		);
	}

	/**
	 * Parse a LaTeX command
	 */
	private parseCommand(): MathNode {
		const token = this.currentToken;
		const cmd = token.value;

		// Mathematical constant π (must check before Greek letters)
		if (cmd === 'pi') {
			this.advance();
			return this.applyColor(MathAST.piConstant());
		}

		// Greek letters (alpha, beta, gamma, theta - NOT pi)
		if (GREEK_COMMANDS.has(cmd)) {
			this.advance();
			return this.applyColor(MathAST.greek(cmd as GreekLetter));
		}

		// Symbol commands
		if (cmd in SYMBOL_COMMAND_MAP) {
			this.advance();
			return this.applyColor(MathAST.symbol(SYMBOL_COMMAND_MAP[cmd]));
		}

		// Function commands
		if (FUNCTION_COMMANDS.has(cmd)) {
			// Special handling for \lim to create LimitNode
			if (cmd === 'lim') {
				return this.parseLimit();
			}
			return this.parseFunction();
		}

		// Boolean/logical commands
		if (cmd === 'text') {
			return this.parseTextBoolean();
		}
		if (cmd === 'top') {
			this.advance();
			return this.applyColor(MathAST.boolean(true));
		}
		if (cmd === 'bot') {
			this.advance();
			return this.applyColor(MathAST.boolean(false));
		}
		if (cmd === 'lnot') {
			return this.parseLogicalNot();
		}

		// Special commands
		switch (cmd) {
			case 'frac':
			case 'dfrac':
				return this.parseFraction();

			case 'binom':
			case 'dbinom':
			case 'tbinom':
				return this.parseBinom();

			case 'sqrt':
				return this.parseSqrt();

			case 'left':
				return this.parseLeftDelimiter();

			case 'textcolor':
				return this.parseTextColor();

			case 'unit':
				// \unit{...} as a standalone command - parse the unit
				return this.parseUnitCommand();

			case 'placeholder':
				return this.parsePlaceholder();

			case 'begin':
				return this.parseEnvironment();

			case 'imaginaryI':
				// \imaginaryI represents the imaginary unit i = complex(0, 1)
				this.advance();
				return this.applyColor(complex(MathAST.number('0'), MathAST.number('1')));

			case 'exponentialE':
				// \exponentialE represents Euler's number e
				this.advance();
				return this.applyColor(euler());

			case 'lfloor':
				return this.parseFloorCeil('floor', 'rfloor');

			case 'lceil':
				return this.parseFloorCeil('ceil', 'rceil');

			default:
				this.error(`Unknown command: \\${cmd}`, token.position, token.length, 'UNKNOWN_COMMAND');
		}
	}

	// =========================================================================
	// Delimiter Parsers
	// =========================================================================

	/**
	 * Parse simple parentheses: (...)
	 */
	private parseParentheses(): MathNode {
		this.advance(); // consume (
		const content = this.parseExpression(BP.NONE);
		this.expect('RPAREN', "Expected ')' after expression");
		return this.applyColor(MathAST.delimiter('parentheses', content, 'grouping'));
	}

	/**
	 * Parse brace group: {...}
	 *
	 * Special handling: if this is part of a \textcolor scope,
	 * the opening brace is already consumed by parseTextColor()
	 */
	private parseBraceGroup(): MathNode {
		this.advance(); // consume {
		// If this opens a color scope, it was already handled
		// This is for regular brace groups like {x+y}
		const content = this.parseExpression(BP.NONE);
		this.expect('RBRACE', "Expected '}' after expression");
		// Check if this closes a color scope
		if (this.colorScopeStack.length > 0) {
			this.colorScopeStack.pop();
			this.colorStack.pop();
		}
		return content;
	}

	/**
	 * Parse absolute value: |...| → abs(...)
	 */
	private parseAbsoluteValue(): MathNode {
		this.advance(); // consume |
		const content = this.parseExpression(BP.NONE, true);
		this.expect('PIPE', "Expected '|' to close absolute value");
		// `|2|x…` : un facteur suit la barre fermante ; une barre ouvrante plus loin
		// dans ce groupe serait ambiguë (cf. factorAfterBareAbs)
		if (!this.check('PIPE') && this.shouldInsertImplicitMultiply()) {
			this.factorAfterBareAbs = true;
		}
		return this.applyColor(MathAST.abs(content));
	}

	/**
	 * Parse \left...\right delimiters
	 * Note: \left| x \right| is parsed as abs(x)
	 */
	private parseLeftDelimiter(): MathNode {
		this.advance(); // consume \left

		// Get the opening delimiter
		const openToken = this.currentToken;
		let delimiterType: 'paren' | 'square' | 'abs' | 'floor' | 'ceil' = 'paren';

		if (openToken.type === 'LPAREN' || (openToken.type === 'COMMAND' && openToken.value === '(')) {
			this.advance();
		} else if (openToken.type === 'LBRACKET') {
			// Crochet de calcul `\left[ … \right]` — les `[` nus restent réservés
			// (intervalles à la française `]0;1[`)
			delimiterType = 'square';
			this.advance();
		} else if (openToken.type === 'PIPE') {
			delimiterType = 'abs';
			this.advance();
		} else if (openToken.type === 'COMMAND' && openToken.value === 'lfloor') {
			delimiterType = 'floor';
			this.advance();
		} else if (openToken.type === 'COMMAND' && openToken.value === 'lceil') {
			delimiterType = 'ceil';
			this.advance();
		} else {
			this.error(
				`Expected delimiter after \\left, got ${openToken.value || openToken.type}`,
				openToken.position,
				openToken.length,
				'MISSING_DELIMITER'
			);
		}

		// Parse content
		const content = this.parseExpression(BP.NONE);

		// Expect \right
		if (!this.checkCommand('right')) {
			this.error(
				'Expected \\right to close delimiter',
				this.currentToken.position,
				this.currentToken.length,
				'MISSING_DELIMITER'
			);
		}
		this.advance(); // consume \right

		// Get and validate the closing delimiter
		const closeToken = this.currentToken;
		switch (delimiterType) {
			case 'paren':
				if (
					closeToken.type !== 'RPAREN' &&
					!(closeToken.type === 'COMMAND' && closeToken.value === ')')
				) {
					this.error(
						`Expected ')' after \\right, got ${closeToken.value || closeToken.type}`,
						closeToken.position,
						closeToken.length,
						'MISSING_DELIMITER'
					);
				}
				break;
			case 'square':
				if (closeToken.type !== 'RBRACKET') {
					this.error(
						`Expected ']' after \\right, got ${closeToken.value || closeToken.type}`,
						closeToken.position,
						closeToken.length,
						'MISSING_DELIMITER'
					);
				}
				break;
			case 'abs':
				if (closeToken.type !== 'PIPE') {
					this.error(
						`Expected '|' after \\right, got ${closeToken.value || closeToken.type}`,
						closeToken.position,
						closeToken.length,
						'MISSING_DELIMITER'
					);
				}
				break;
			case 'floor':
				if (!(closeToken.type === 'COMMAND' && closeToken.value === 'rfloor')) {
					this.error(
						`Expected '\\rfloor' after \\right, got ${closeToken.value || closeToken.type}`,
						closeToken.position,
						closeToken.length,
						'MISSING_DELIMITER'
					);
				}
				break;
			case 'ceil':
				if (!(closeToken.type === 'COMMAND' && closeToken.value === 'rceil')) {
					this.error(
						`Expected '\\rceil' after \\right, got ${closeToken.value || closeToken.type}`,
						closeToken.position,
						closeToken.length,
						'MISSING_DELIMITER'
					);
				}
				break;
		}
		this.advance();

		// Return appropriate node based on delimiter type
		switch (delimiterType) {
			case 'abs':
				return this.applyColor(MathAST.abs(content));
			case 'floor':
				return this.applyColor(MathAST.func('floor', [content]));
			case 'ceil':
				return this.applyColor(MathAST.func('ceil', [content]));
			case 'square':
				return this.applyColor(
					MathAST.delimiter('parentheses', content, 'grouping', { shape: 'square' })
				);
			default:
				return this.applyColor(MathAST.delimiter('parentheses', content, 'grouping'));
		}
	}

	/**
	 * Parse floor/ceil delimiters: \lfloor x \rfloor or \lceil x \rceil
	 *
	 * These are paired delimiters that map to floor() and ceil() functions.
	 * Also handles \left\lfloor x \right\rfloor syntax.
	 */
	private parseFloorCeil(funcName: 'floor' | 'ceil', closeCmd: string): MathNode {
		this.advance(); // consume \lfloor or \lceil

		// Parse content until we see the closing delimiter
		const content = this.parseExpression(BP.NONE);

		// Expect closing delimiter (\rfloor or \rceil)
		if (!this.checkCommand(closeCmd)) {
			this.error(
				`Expected \\${closeCmd} to close \\${funcName === 'floor' ? 'lfloor' : 'lceil'}`,
				this.currentToken.position,
				this.currentToken.length,
				'MISSING_DELIMITER'
			);
		}
		this.advance(); // consume closing delimiter

		return this.applyColor(MathAST.func(funcName, [content]));
	}

	// =========================================================================
	// Unary Operators
	// =========================================================================

	/**
	 * Parse prefix minus: -x
	 */
	private parsePrefixMinus(): MathNode {
		this.advance(); // consume -
		const operand = this.parseExpression(BP.UNARY);
		return this.applyColor(MathAST.opposite(operand));
	}

	/**
	 * Parse prefix plus: +x
	 */
	private parsePrefixPlus(): MathNode {
		this.advance(); // consume +
		const operand = this.parseExpression(BP.UNARY);
		return this.applyColor(MathAST.positive(operand));
	}

	// =========================================================================
	// Binary Operators
	// =========================================================================

	/**
	 * Parse addition: left + right
	 */
	private parseAddition(left: MathNode): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		const opToken = this.currentToken;
		this.advance(); // consume +

		// Check for consecutive signs: ++, +-
		this.checkConsecutiveSigns(opToken);

		const right = this.parseExpression(BP.ADDITION);
		return this.applyColorWithOperator(MathAST.add(left, right), operatorColor);
	}

	/**
	 * Parse subtraction: left - right
	 */
	private parseSubtraction(left: MathNode): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		const opToken = this.currentToken;
		this.advance(); // consume -

		// Check for consecutive signs: --, -+
		this.checkConsecutiveSigns(opToken);

		const right = this.parseExpression(BP.ADDITION);
		return this.applyColorWithOperator(MathAST.subtract(left, right), operatorColor);
	}

	/**
	 * Check for consecutive +/- signs and throw error if found
	 */
	private checkConsecutiveSigns(firstOpToken: Token): void {
		if (this.check('PLUS') || this.check('MINUS')) {
			const secondOp = this.currentToken;
			this.error(
				`Consecutive signs not allowed: ${firstOpToken.value}${secondOp.value}`,
				firstOpToken.position,
				secondOp.position + secondOp.length - firstOpToken.position,
				'CONSECUTIVE_SIGNS'
			);
		}
	}

	/**
	 * Parse multiplication with explicit operator
	 */
	private parseMultiplication(left: MathNode, style: 'star' | 'dot' | 'cross'): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		this.refuseCompoundDurationOperand(left);
		this.advance(); // consume operator
		const right = this.parseExpression(BP.MULTIPLY);
		return this.applyColorWithOperator(MathAST.multiply(left, right, style), operatorColor);
	}

	/**
	 * Parse multiplication command (\cdot, \times)
	 */
	private parseMultiplicationCommand(left: MathNode, style: 'dot' | 'cross'): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		this.refuseCompoundDurationOperand(left);
		this.advance(); // consume command
		const right = this.parseExpression(BP.MULTIPLY);
		return this.applyColorWithOperator(MathAST.multiply(left, right, style), operatorColor);
	}

	/**
	 * Parse composition: f \circ g
	 * Composition is left-associative: f \circ g \circ h = (f \circ g) \circ h
	 *
	 * If left or right is a variable that matches a generic function name,
	 * convert it to a function node for proper composition semantics.
	 */
	private parseComposition(left: MathNode): MathNode {
		const operatorColor = this.colorStack.current();
		this.refuseCompoundDurationOperand(left);
		this.advance(); // consume \circ
		const start = this.currentToken;
		const right = this.parseExpression(BP.COMPOSITION);
		// `f\circ 2~\unit{h}~30~\unit{min}` : une durée composée ne se compose pas
		if (isCompoundDurationOperand(right)) {
			this.error(
				JUXTAPOSITION_MESSAGES.operator,
				start.position,
				start.length,
				'JUXTAPOSED_QUANTITIES'
			);
		}

		// Convert variables to functions if they are generic function names
		const leftFunc = this.variableToFunctionIfGeneric(left);
		const rightFunc = this.variableToFunctionIfGeneric(right);

		const node = compose(leftFunc, rightFunc);
		if (operatorColor) {
			return { ...node, operatorMetadata: { color: operatorColor } } as MathNode;
		}
		return node;
	}

	/**
	 * Convert a variable node to a function node if the variable name
	 * matches a generic function name. Used for composition.
	 */
	private variableToFunctionIfGeneric(node: MathNode): MathNode {
		if (node.type === 'variable' && this.isGenericFunctionName(node.name)) {
			return MathAST.func(node.name, [], node.metadata ? { metadata: node.metadata } : undefined);
		}
		return node;
	}

	/**
	 * Parse division: left / right or left : right
	 */
	private parseDivision(left: MathNode, style: 'inline' | 'ratio'): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		this.refuseCompoundDurationOperand(left);
		this.advance(); // consume operator
		const right = this.parseExpression(BP.MULTIPLY);
		return this.applyColorWithOperator(MathAST.divide(left, right, style), operatorColor);
	}

	// =========================================================================
	// Implicit Multiplication
	// =========================================================================

	/**
	 * Check if we should insert implicit multiplication
	 */
	private shouldInsertImplicitMultiply(): boolean {
		const token = this.currentToken;

		// Can't have implicit mult at start or after operators
		if (
			token.type === 'EOF' ||
			token.type === 'PLUS' ||
			token.type === 'MINUS' ||
			token.type === 'STAR' ||
			token.type === 'SLASH' ||
			token.type === 'CARET' ||
			token.type === 'UNDERSCORE' ||
			token.type === 'EQUALS' ||
			token.type === 'LESS' ||
			token.type === 'GREATER' ||
			token.type === 'COLON' ||
			token.type === 'TILDE' ||
			token.type === 'RPAREN' ||
			token.type === 'RBRACE' ||
			token.type === 'RBRACKET' ||
			token.type === 'COMMA'
		) {
			return false;
		}

		// Barre `|` : fermante si une valeur absolue est ouverte dans ce groupe,
		// ouvrante sinon (`2|x|`, `x|x|`, `|x||y|` : produit implicite)
		if (token.type === 'PIPE') {
			if (this.inBareAbs) return false;
			if (this.factorAfterBareAbs) {
				this.error(
					'Barres « | » ambiguës : écris la valeur absolue extérieure avec \\left| … \\right| (par exemple \\left|2|x|-1\\right|)',
					token.position,
					token.length,
					'SYNTAX_ERROR'
				);
			}
			return true;
		}

		// Check for relation commands
		if (token.type === 'COMMAND' && RELATION_COMMANDS.has(token.value)) {
			return false;
		}

		// Check for multiplication commands
		if (
			token.type === 'COMMAND' &&
			(token.value === 'cdot' || token.value === 'times' || token.value === 'div')
		) {
			return false;
		}

		// Check for composition command
		if (token.type === 'COMMAND' && token.value === 'circ') {
			return false;
		}

		// Check for logical operator commands
		if (
			token.type === 'COMMAND' &&
			(token.value === 'land' || token.value === 'lor' || token.value === 'lnot')
		) {
			return false;
		}

		// Check for \right
		if (token.type === 'COMMAND' && token.value === 'right') {
			return false;
		}

		// Check for closing floor/ceil delimiters
		if (token.type === 'COMMAND' && (token.value === 'rfloor' || token.value === 'rceil')) {
			return false;
		}

		// \textcolor is special - it should be transparent, not trigger implicit mult
		// When we see "5 \textcolor{red}{+3}", we want + to be infix, not "5 * \textcolor{red}{+3}"
		if (token.type === 'COMMAND' && token.value === 'textcolor') {
			return false;
		}

		// NUMBER cannot start implicit multiplication (prevents x2, (a)2, \sqrt{2}3)
		// Sauf juste après une factorielle : `3!27!` = 3! × 27! (écriture de `\frac{30!}{3!27!}`)
		if (token.type === 'NUMBER') {
			if (this.previousToken?.type === 'EXCLAMATION') return true;
			return false;
		}

		// Tokens that CAN trigger implicit multiplication:
		// LETTER, LPAREN, COMMAND (greek, function, symbol, \left, \frac, \sqrt, \begin, \imaginaryI, \exponentialE)
		return (
			token.type === 'LETTER' ||
			token.type === 'LPAREN' ||
			(token.type === 'COMMAND' &&
				(GREEK_COMMANDS.has(token.value) ||
					FUNCTION_COMMANDS.has(token.value) ||
					token.value in SYMBOL_COMMAND_MAP ||
					token.value === 'frac' ||
					token.value === 'dfrac' ||
					BINOM_COMMANDS.has(token.value) ||
					token.value === 'sqrt' ||
					token.value === 'left' ||
					token.value === 'lfloor' ||
					token.value === 'lceil' ||
					token.value === 'begin' ||
					token.value === 'imaginaryI' ||
					token.value === 'exponentialE'))
		);
	}

	/**
	 * Parse implicit multiplication
	 */
	private parseImplicitMultiply(left: MathNode): MathNode {
		// Don't advance - nud will consume the next token
		const start = this.currentToken;
		const right = this.parseExpression(BP.MULTIPLY);
		// `{2\unit{h}}{30\unit{min}}` : une durée composée, pas un produit
		const juxtaposed = juxtaposeImplicit(left, right);
		if (juxtaposed === null) return this.applyColor(MathAST.multiply(left, right, 'implicit'));
		return this.juxtaposed(juxtaposed, start);
	}

	/**
	 * Un nombre après une grandeur : `2~\unit{h}~30~\unit{min}`. Le terme qui suit
	 * est lu avec ses opérateurs (`30\unit{min}\cdot 2`, refusé) ; le bloc
	 * s'arrête à `+` et `-`.
	 */
	private parseJuxtaposition(left: MathNode): MathNode {
		const number = this.currentToken;
		const right = this.parseExpression(BP.JUXTAPOSE);
		const juxtaposed = juxtaposeAfterNumber(left, right);
		if (juxtaposed === null) {
			// `2\unit{m}~30` : le refus habituel d'un nombre après un facteur
			this.error(
				numberAfterFactorMessage(number.value),
				number.position,
				number.length,
				'MISSING_OPERATOR'
			);
		}
		return this.juxtaposed(juxtaposed, number);
	}

	/** La durée composée lue, ou son refus posé sur le jeton `at` */
	private juxtaposed(result: MathNode | JuxtapositionRefusal, at: Token): MathNode {
		if (typeof result !== 'string') return result;
		this.error(JUXTAPOSITION_MESSAGES[result], at.position, at.length, 'JUXTAPOSED_QUANTITIES');
	}

	/** `1~\unit{h}~30~\unit{min}\cdot 2` : une durée composée collée à un produit ou un quotient */
	private refuseCompoundDurationOperand(left: MathNode): void {
		if (!isCompoundDurationOperand(left)) return;
		const token = this.currentToken;
		this.error(
			JUXTAPOSITION_MESSAGES.operator,
			token.position,
			token.length,
			'JUXTAPOSED_QUANTITIES'
		);
	}

	// =========================================================================
	// Superscript and Subscript
	// =========================================================================

	/**
	 * Parse superscript: base^exponent (a second `^` right after it is refused)
	 */
	private parseSuperscript(left: MathNode): MathNode {
		this.advance(); // consume ^
		const exponent = this.parseSuperscriptOperand();
		return this.applyColor(MathAST.superscript(left, exponent));
	}

	/**
	 * Parse subscript: base_subscript (right-associative)
	 */
	private parseSubscript(left: MathNode): MathNode {
		this.advance(); // consume _
		const subscript = this.parseSubscriptOperand();
		return this.applyColor(MathAST.subscript(left, subscript));
	}

	/**
	 * Parse the operand of a superscript (handles braces and single tokens).
	 * A second `^` right after it is refused: `x^2^3` was read x^(2^3) here and
	 * (x^2)^3 by the custom parser (2026-10-20). TeX refuses it too.
	 * Left-to-right for mixed: x_1^2 → (x_1)^2
	 */
	private parseSuperscriptOperand(): MathNode {
		const operand = this.check('LBRACE') ? this.parseBraceGroup() : this.nud();
		if (this.check('CARET')) {
			this.error(
				STACKED_EXPONENTS_MESSAGE,
				this.currentToken.position,
				this.currentToken.length,
				'STACKED_EXPONENTS'
			);
		}
		return operand;
	}

	/**
	 * Parse the operand of a subscript (handles braces and single tokens)
	 * Right-associative only for chained subscripts: x_a_b → x_(a_b)
	 * But left-to-right for mixed: x^2_1 → (x^2)_1
	 */
	private parseSubscriptOperand(): MathNode {
		this.subscriptDepth++;
		try {
			return this.parseSubscriptOperandContent();
		} finally {
			this.subscriptDepth--;
		}
	}

	private parseSubscriptOperandContent(): MathNode {
		if (this.check('LBRACE')) {
			return this.parseBraceGroup();
		}
		// Parse single token first
		const operand = this.nud();
		// Check for chained subscript (same operator → right-associative)
		if (this.check('UNDERSCORE')) {
			// x_a_b → x_(a_b)
			return this.parseSubscript(operand);
		}
		return operand;
	}

	// =========================================================================
	// Relations
	// =========================================================================

	/**
	 * Parse a relation: left op right
	 */
	private parseRelation(left: MathNode, relType: RelationType): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		this.advance(); // consume operator
		const right = this.parseExpression(BP.RELATION);
		return this.applyColorWithOperator(MathAST.relation(relType, left, right), operatorColor);
	}

	/**
	 * Parse a relation command: left \leq right
	 */
	private parseRelationCommand(left: MathNode, relType: RelationType): MathNode {
		// Capture color before parsing right side (which may close color scope)
		const operatorColor = this.colorStack.current();
		this.advance(); // consume command
		const right = this.parseExpression(BP.RELATION);
		return this.applyColorWithOperator(MathAST.relation(relType, left, right), operatorColor);
	}

	// =========================================================================
	// Boolean / Logical Parsers
	// =========================================================================

	/**
	 * Parse \text{vrai} or \text{faux} as boolean literals.
	 * Falls back to error for unrecognized \text content.
	 */
	private parseTextBoolean(): MathNode {
		const cmdToken = this.advance(); // consume \text
		this.expect('LBRACE', "Expected '{' after \\text");

		// Read letters to form the text content
		let text = '';
		while (this.check('LETTER')) {
			text += this.currentToken.value;
			this.advance();
		}
		this.expect('RBRACE', "Expected '}' after \\text content");

		if (text === 'vrai') {
			return this.applyColor(MathAST.boolean(true));
		}
		if (text === 'faux') {
			return this.applyColor(MathAST.boolean(false));
		}

		this.error(
			`Unknown \\text content: "${text}". Expected "vrai" or "faux"`,
			cmdToken.position,
			cmdToken.length,
			'UNEXPECTED_TOKEN'
		);
	}

	/**
	 * Parse \lnot as a prefix logical NOT operator.
	 */
	private parseLogicalNot(): MathNode {
		const operatorColor = this.colorStack.current();
		this.advance(); // consume \lnot
		const operand = this.parseExpression(BP.UNARY);
		const node = MathAST.logicalNot(operand);
		if (operatorColor) {
			return { ...node, operatorMetadata: { color: operatorColor } } as MathNode;
		}
		return node;
	}

	/**
	 * Parse \land or \lor as infix logical binary operators.
	 */
	private parseLogicalBinary(left: MathNode, operator: LogicalOperator, bp: number): MathNode {
		const operatorColor = this.colorStack.current();
		this.advance(); // consume \land or \lor
		const right = this.parseExpression(bp);
		const node = MathAST.logical(operator, left, right);
		if (operatorColor) {
			return { ...node, operatorMetadata: { color: operatorColor } } as MathNode;
		}
		return node;
	}

	// =========================================================================
	// Placeholder (Hole) Parser
	// =========================================================================

	/**
	 * Parse a placeholder/hole: \placeholder[N]{}
	 * The index N is preserved from the LaTeX source.
	 * If N is not provided, defaults to 1.
	 */
	private parsePlaceholder(): MathNode {
		this.advance(); // consume \placeholder

		// Parse optional index: [N]
		let index = 1;
		if (this.check('LBRACKET')) {
			this.advance(); // consume [
			if (this.check('NUMBER')) {
				const indexToken = this.advance();
				index = parseInt(indexToken.value, 10);
			}
			this.expect('RBRACKET', "Expected ']' after placeholder index");
		}

		// Parse required empty braces: {}
		this.expect('LBRACE', "Expected '{' after \\placeholder");
		this.expect('RBRACE', "Expected '}' to close \\placeholder");

		return this.applyColor(MathAST.hole(index));
	}

	// =========================================================================
	// Matrix Environments
	// =========================================================================

	/**
	 * Parse a LaTeX environment: \begin{envname}...\end{envname}
	 * Matrix environments, and `cases` (piecewise function).
	 */
	private parseEnvironment(): MathNode {
		const beginToken = this.currentToken;
		this.advance(); // consume \begin

		// Parse environment name: {envname}
		this.expect('LBRACE', "Expected '{' after \\begin");

		// Collect environment name from consecutive LETTER tokens
		let envName = '';
		while (this.check('LETTER')) {
			envName += this.advance().value;
		}

		if (envName === '') {
			this.error(
				'Expected environment name after \\begin{',
				this.currentToken.position,
				this.currentToken.length,
				'SYNTAX_ERROR'
			);
		}
		this.expect('RBRACE', "Expected '}' after environment name");

		// Une fonction par morceaux : `valeur & condition` par ligne
		if (envName === 'cases') {
			const node = this.parseCasesContent();
			this.parseEnvironmentEnd(envName);
			return this.applyColor(node);
		}

		// Check if it's a matrix environment
		if (!(envName in MATRIX_ENVIRONMENTS)) {
			this.error(
				`Unknown environment: ${envName}`,
				beginToken.position,
				beginToken.length,
				'UNKNOWN_ENVIRONMENT' as ParseErrorCode
			);
		}

		const matrixType = MATRIX_ENVIRONMENTS[envName];
		const rows = this.parseMatrixContent();
		this.parseEnvironmentEnd(envName);

		return this.applyColor(matrix(rows, { matrixType }));
	}

	/** `\end{envName}`, qui doit fermer l'environnement ouvert. */
	private parseEnvironmentEnd(envName: string): void {
		// Parse \end{envname}
		if (!this.checkCommand('end')) {
			this.error(
				`Expected \\end{${envName}} to close environment`,
				this.currentToken.position,
				this.currentToken.length,
				'UNCLOSED_ENVIRONMENT' as ParseErrorCode
			);
		}
		this.advance(); // consume \end

		this.expect('LBRACE', "Expected '{' after \\end");

		// Collect environment name from consecutive LETTER tokens
		let endEnvName = '';
		while (this.check('LETTER')) {
			endEnvName += this.advance().value;
		}

		if (endEnvName === '') {
			this.error(
				'Expected environment name after \\end{',
				this.currentToken.position,
				this.currentToken.length,
				'SYNTAX_ERROR'
			);
		}
		this.expect('RBRACE', "Expected '}' after environment name");

		// Check environment names match
		if (endEnvName !== envName) {
			this.error(
				`Mismatched environments: \\begin{${envName}} closed by \\end{${endEnvName}}`,
				this.currentToken.position,
				this.currentToken.length,
				'MISMATCHED_ENVIRONMENT' as ParseErrorCode
			);
		}
	}

	/**
	 * Le contenu de `\begin{cases}` : une ligne `valeur & condition` par
	 * morceau, `\\` entre les lignes (un `\\` final est toléré). Devant la
	 * condition, `\text{si}` / `\text{pour}` / `\text{if}` sont sautés ; une
	 * DERNIÈRE ligne `valeur & \text{sinon}` (ou `\text{otherwise}`) est le
	 * `otherwise`. Une ligne sans condition est une erreur, où qu'elle soit.
	 */
	private parseCasesContent(): MathNode {
		const pieces: PiecewisePiece[] = [];
		let otherwise: MathNode | undefined;

		while (!this.check('EOF') && !this.checkCommand('end')) {
			if (otherwise !== undefined) {
				this.error(
					'« sinon » must be the last row of cases',
					this.currentToken.position,
					this.currentToken.length,
					'SYNTAX_ERROR'
				);
			}
			const value = this.parseCasesCell('value');
			if (!this.check('AMPERSAND')) {
				this.error(
					"Expected '&' then a condition in each row of cases",
					this.currentToken.position,
					this.currentToken.length,
					'SYNTAX_ERROR'
				);
			}
			this.advance(); // consume &

			const word = this.checkCommand('text') ? this.parseCasesTextWord() : null;
			if (word === 'sinon' || word === 'otherwise') {
				otherwise = value;
			} else {
				pieces.push({ condition: this.parseCasesCell('condition'), value });
			}

			if (this.isRowSeparator()) {
				this.advance();
			} else if (!this.checkCommand('end')) {
				this.error(
					"Expected '\\\\' or \\end{cases} after a row of cases",
					this.currentToken.position,
					this.currentToken.length,
					'SYNTAX_ERROR'
				);
			}
		}

		if (pieces.length === 0) {
			this.error(
				'cases needs at least one row with a condition',
				this.currentToken.position,
				this.currentToken.length,
				'SYNTAX_ERROR'
			);
		}
		return piecewise(pieces, otherwise);
	}

	/** Une cellule de `cases`, jamais vide (une matrice y mettrait 0). */
	private parseCasesCell(kind: 'value' | 'condition'): MathNode {
		if (this.isMatrixDelimiter() || this.check('EOF')) {
			this.error(
				`Expected a ${kind} in this row of cases`,
				this.currentToken.position,
				this.currentToken.length,
				'SYNTAX_ERROR'
			);
		}
		return this.parseExpressionUntilMatrixDelimiter();
	}

	/**
	 * `\text{…}` au début d'une condition de `cases` : `si` / `pour` / `if`
	 * (consommés, la condition suit) ou `sinon` / `otherwise` (rendus).
	 */
	private parseCasesTextWord(): 'sinon' | 'otherwise' | null {
		const cmdToken = this.advance(); // consume \text
		this.expect('LBRACE', "Expected '{' after \\text");
		let text = '';
		while (this.check('LETTER')) text += this.advance().value;
		this.expect('RBRACE', "Expected '}' after \\text content");
		if (text === 'sinon' || text === 'otherwise') return text;
		if (text === 'si' || text === 'pour' || text === 'if') return null;
		this.error(
			`Unknown \\text content in cases: "${text}". Expected "si", "pour", "if", "sinon" or "otherwise"`,
			cmdToken.position,
			cmdToken.length,
			'UNEXPECTED_TOKEN'
		);
	}

	/**
	 * Check if current token is a row separator (\\)
	 */
	private isRowSeparator(): boolean {
		return this.currentToken.type === 'COMMAND' && this.currentToken.value === '\\';
	}

	/**
	 * Parse matrix content: rows separated by \, columns by &
	 */
	private parseMatrixContent(): MathNode[][] {
		const rows: MathNode[][] = [];
		let currentRow: MathNode[] = [];

		// Parse elements until we hit \end
		while (!this.check('EOF') && !this.checkCommand('end')) {
			// Check for row separator: \\
			if (this.isRowSeparator()) {
				this.advance();
				if (currentRow.length > 0) {
					rows.push(currentRow);
					currentRow = [];
				}
				continue;
			}

			// Check for column separator: &
			if (this.check('AMPERSAND')) {
				this.advance();
				// Add empty element if we have nothing yet in this position
				if (
					currentRow.length === 0 ||
					this.check('AMPERSAND') ||
					this.isRowSeparator() ||
					this.checkCommand('end')
				) {
					// Empty cell - add placeholder zero
					currentRow.push(MathAST.number('0'));
				}
				continue;
			}

			// Parse a matrix element (expression until & or \\ or \end)
			const element = this.parseMatrixElement();
			currentRow.push(element);
		}

		// Add final row if non-empty
		if (currentRow.length > 0) {
			rows.push(currentRow);
		}

		// Handle empty matrix
		if (rows.length === 0) {
			this.error(
				'Matrix cannot be empty',
				this.currentToken.position,
				this.currentToken.length,
				'SYNTAX_ERROR'
			);
		}

		return rows;
	}

	/**
	 * Parse a single matrix element (expression until & or \\ or \end)
	 */
	private parseMatrixElement(): MathNode {
		// Parse expression with lowest precedence, stopping at matrix delimiters
		return this.parseExpressionUntilMatrixDelimiter();
	}

	/**
	 * Check if current position is a matrix delimiter (& \\ \end)
	 */
	private isMatrixDelimiter(): boolean {
		return this.check('AMPERSAND') || this.isRowSeparator() || this.checkCommand('end');
	}

	/**
	 * Parse expression stopping at matrix delimiters (& \\ \end)
	 */
	private parseExpressionUntilMatrixDelimiter(): MathNode {
		// Une cellule de matrice est un groupe : portée de \lim neuve
		const savedInLimitArgument = this.inLimitArgument;
		this.inLimitArgument = false;
		try {
			return this.parseMatrixCellExpression();
		} finally {
			this.inLimitArgument = savedInLimitArgument;
		}
	}

	private parseMatrixCellExpression(): MathNode {
		// Check for empty element
		if (this.isMatrixDelimiter()) {
			return MathAST.number('0');
		}

		// Parse using standard expression parsing but with special termination
		const left = this.nud();
		return this.parseInfixUntilMatrixDelimiter(left, BP.NONE);
	}

	/**
	 * Parse infix operators, stopping at matrix delimiters
	 */
	private parseInfixUntilMatrixDelimiter(left: MathNode, minBP: number): MathNode {
		let result = left;

		while (!this.check('EOF')) {
			// Stop at matrix delimiters
			if (this.isMatrixDelimiter()) {
				break;
			}

			const bp = this.getLeftBindingPower();
			if (bp <= minBP) {
				break;
			}

			result = this.led(result);
		}

		return result;
	}

	// =========================================================================
	// Functions
	// =========================================================================

	/**
	 * Parse a function: \sin(x), \log_2(x), \sin^2(x)
	 */
	private parseFunction(): MathNode {
		const token = this.advance();
		const name = token.value;

		// Check for power: \sin^2
		let power: MathNode | undefined;
		if (this.check('CARET')) {
			this.advance();
			power = this.parseSuperscriptOperand();
		}

		// Check for base (log only): \log_2
		let base: MathNode | undefined;
		if (this.check('UNDERSCORE')) {
			this.advance();
			base = this.parseSubscriptOperand();
		}

		// Parse arguments
		const args = this.parseFunctionArguments();

		return this.applyColor(MathAST.func(name, args, { power, base }));
	}

	/**
	 * Parse function arguments
	 */
	private parseFunctionArguments(): MathNode[] {
		// Function arguments can be:
		// 1. Parentheses: \sin(x)
		// 2. \left...\right: \sin\left( x \right)
		// 3. Braces: \sin{x}
		// 4. Single token: \sin x

		if (this.check('LPAREN')) {
			this.advance();
			const args = this.parseCommaList();
			this.expect('RPAREN', "Expected ')' after function arguments");
			return args;
		}

		// `\max\left(2,x\right)` (MathLive, toLatex) : des arguments, comme `(2,x)` —
		// lu en délimiteur, la virgule arrêtait la lecture (« Expected \right »)
		const roundArgs = this.tryParseGenericFunctionArguments();
		if (roundArgs) return roundArgs;

		if (this.checkCommand('left')) {
			const delim = this.parseLeftDelimiter();
			// Extract content from delimiter
			if (delim.type === 'delimiter') {
				return [delim.content];
			}
			return [delim];
		}

		// Accolades : invisibles à l'affichage, `\ln{5}^2` s'affiche comme `\ln 5^2` et se
		// lit donc pareil (c'est aussi l'écriture d'une variable remplacée, `\ln {{a}}^2`).
		if (this.check('LBRACE')) {
			const content = this.parseBraceGroup();
			return [this.withFollowingPower(content)];
		}

		// Single token argument
		const arg = this.nud();

		return [this.withFollowingPower(arg)];
	}

	/**
	 * L'argument d'une fonction écrite sans parenthèses, avec la puissance qui le suit :
	 * `\ln 5^2` est ln(5²), `\sin x^2` est sin(x²), comme dans les manuels (V39, décision
	 * de David du 2026-11-03). `\ln(5)^2` garde sa lecture, (ln 5)².
	 * L'indice et la factorielle suivent la même règle : `\ln u_n` est ln(uₙ), `\ln x!`
	 * est ln(x!) (L138, L139) ; l'argument se lit comme il se lirait seul (`x^2_1`, `x!^2`).
	 */
	private withFollowingPower(arg: MathNode): MathNode {
		let node = arg;
		while (true) {
			if (this.check('CARET')) node = this.parseSuperscript(node);
			else if (this.check('UNDERSCORE')) node = this.parseSubscript(node);
			else if (this.check('EXCLAMATION')) node = this.parseFactorial(node);
			else return node;
		}
	}

	/**
	 * Parse a comma-separated list of expressions
	 */
	private parseCommaList(): MathNode[] {
		const items: MathNode[] = [];

		items.push(this.parseExpression(BP.NONE));

		while (this.check('COMMA')) {
			this.advance();
			items.push(this.parseExpression(BP.NONE));
		}

		return items;
	}

	/**
	 * Parse \lim_{x \to a} f(x) or \lim_{x \to a^+} f(x) or \lim_{x \to a^-} f(x)
	 * Creates a LimitNode with variable, approach value, and direction.
	 */
	private parseLimit(): MathNode {
		this.advance(); // consume \lim

		let variableName = 'x'; // default variable
		let approach: MathNode = MathAST.number('0'); // default approach
		let direction: 'left' | 'right' | 'both' = 'both';

		// Check for subscript: _{x \to a}
		if (this.check('UNDERSCORE')) {
			this.advance(); // consume _

			// Parse the subscript content
			if (this.check('LBRACE')) {
				this.advance(); // consume {

				// Variable : une lettre latine ou grecque (\alpha, \theta…)
				variableName = this.parseLimitVariable() ?? variableName;

				// Expect \to
				if (this.checkCommand('to') || this.checkCommand('rightarrow')) {
					this.advance(); // consume \to or \rightarrow
				} else {
					this.error(
						'Expected \\to in limit subscript',
						this.currentToken.position,
						this.currentToken.length,
						'UNEXPECTED_TOKEN'
					);
				}

				// Parse approach value - stops before ^ (direction indicator)
				approach = this.parseLimitApproach();

				// Check for direction superscript within the subscript: a^+ or a^-
				if (this.check('CARET')) {
					this.advance(); // consume ^
					if (this.check('LBRACE')) {
						this.advance(); // consume {
						if (this.check('PLUS')) {
							this.advance();
							direction = 'right';
						} else if (this.check('MINUS')) {
							this.advance();
							direction = 'left';
						}
						this.expect('RBRACE', "Expected '}' after direction");
					} else if (this.check('PLUS')) {
						this.advance();
						direction = 'right';
					} else if (this.check('MINUS')) {
						this.advance();
						direction = 'left';
					}
				}

				this.expect('RBRACE', "Expected '}' after limit subscript");
			} else {
				// Simple subscript without braces (e.g., _x, _\theta)
				variableName = this.parseLimitVariable() ?? variableName;
			}
		}

		// Portée (décision du 2026-10-07) : sans parenthèses, la limite porte
		// sur TOUTE l'expression qui suit, comme un élève la lit. Elle s'arrête
		// à la fin du groupe, devant une relation (`=`, `<`, `\le`, `\approx`…),
		// une virgule, un `;`, ou devant un opérateur binaire suivi d'un autre
		// `\lim` (`\lim A + \lim B`, `\lim A \times \lim B`).
		const savedInLimitArgument = this.inLimitArgument;
		this.inLimitArgument = true;
		let expression: MathNode;
		try {
			expression = this.parseExpressionBody(BP.RELATION);
		} finally {
			this.inLimitArgument = savedInLimitArgument;
		}

		return this.applyColor(MathAST.limit(expression, variableName, approach, direction));
	}

	/**
	 * Opérateur binaire (`+ - * / : \cdot \times \div`) dont l'opérande droit
	 * commence par `\lim` : il sépare deux limites, il ne prolonge pas
	 * l'argument de la première. Une juxtaposition aussi (`\lim A \lim B`,
	 * produit implicite), alignée sur `\cdot`.
	 */
	private isOperatorBeforeLimit(): boolean {
		const token = this.currentToken;
		if (token.type === 'COMMAND' && token.value === 'lim') return true;
		const isBinaryOperator =
			token.type === 'PLUS' ||
			token.type === 'MINUS' ||
			token.type === 'STAR' ||
			token.type === 'SLASH' ||
			token.type === 'COLON' ||
			(token.type === 'COMMAND' &&
				(token.value === 'cdot' || token.value === 'times' || token.value === 'div'));
		if (!isBinaryOperator) return false;
		const next = this.peekNextNonWhitespace();
		return next.type === 'COMMAND' && next.value === 'lim';
	}

	/**
	 * Borne d'une limite : signes en tête puis une puissance arrêtée avant `^`
	 * (le côté). Le `-` préfixe lisait son opérande au niveau unaire, donc
	 * `-2^+` prenait `^` comme puissance et le `+` du côté comme une addition
	 * inachevée (« Unexpected token: } »).
	 */
	/**
	 * Variable d'une limite : une lettre latine (`x`, `t`, `n`) ou une lettre
	 * grecque connue du parseur (`\alpha`, `\theta`…). Pour une lettre
	 * grecque, la variable est le NOM de la lettre (`'alpha'`), celui que porte
	 * le nœud `greek` du corps : le moteur des limites la retrouve ainsi.
	 * π est une constante, pas une variable : refusé avec un message clair.
	 * Rend `undefined` si le jeton courant n'est pas une variable.
	 */
	private parseLimitVariable(): string | undefined {
		if (this.check('LETTER')) {
			return this.advance().value;
		}
		if (this.checkCommand('pi')) {
			this.error(
				"π est une constante : elle ne peut pas être la variable d'une limite (\\pi)",
				this.currentToken.position,
				this.currentToken.length,
				'UNEXPECTED_TOKEN'
			);
		}
		if (this.currentToken.type === 'COMMAND' && GREEK_COMMANDS.has(this.currentToken.value)) {
			return this.advance().value;
		}
		return undefined;
	}

	private parseLimitApproach(): MathNode {
		if (this.check('MINUS')) {
			this.advance();
			return this.applyColor(MathAST.opposite(this.parseLimitApproach()));
		}
		if (this.check('PLUS')) {
			this.advance();
			return this.applyColor(MathAST.positive(this.parseLimitApproach()));
		}
		return this.parseExpression(BP.POWER);
	}

	// =========================================================================
	// Special Commands
	// =========================================================================

	/**
	 * Parse the argument of a command such as \frac or \sqrt.
	 *
	 * TeX accepts two forms: a braced group, or a single character. MathLive
	 * serialises the second one as soon as an argument fits in one character
	 * (`\frac12`, `\sqrt2`), so this is what the app receives whenever a
	 * student types a fraction.
	 *
	 * @param missingMessage - Error reported when nothing can serve as an argument
	 * @param closeMessage - Error reported when a braced group is left open
	 */
	private parseCommandArgument(missingMessage: string, closeMessage: string): MathNode {
		if (this.check('LBRACE')) {
			this.advance();
			const argument = this.parseExpression(BP.NONE);
			this.expect('RBRACE', closeMessage);
			return argument;
		}

		const token = this.currentToken;

		switch (token.type) {
			case 'NUMBER':
				// `\frac12` is one half: an unbraced number gives up its first digit
				// and the rest goes back into the stream. A number the tokenizer
				// rewrote (`1{,}5`, `1\,000`) has no character-to-source mapping any
				// more, so it is taken whole rather than split at a wrong offset.
				return /^\d\d/.test(token.value) && token.value.length === token.length
					? this.takeLeadingDigit()
					: this.parseNumber();

			case 'LETTER':
				// A lone letter is just that letter: `\sqrt f(x)` means
				// `\sqrt{f}(x)`, so the parentheses stay outside the argument.
				this.advance();
				return this.applyColor(this.eulerOrVariable(token.value));

			case 'COMMAND':
				return this.parseCommand();

			default:
				this.error(missingMessage, token.position, token.length, 'UNEXPECTED_TOKEN');
		}
	}

	/**
	 * Consume the first digit of a multi-digit number and push the rest back as
	 * the current token — TeX reads an unbraced argument one character at a
	 * time, so `\frac12` is 1/2 and never 12 over something.
	 */
	private takeLeadingDigit(): MathNode {
		const token = this.currentToken;

		this.currentToken = {
			type: 'NUMBER',
			value: token.value.slice(1),
			position: token.position + 1,
			length: token.length - 1
		};

		return this.applyColor(MathAST.number(token.value[0]));
	}

	/**
	 * Parse \frac{num}{denom}, or its unbraced TeX form \frac12
	 */
	private parseFraction(): MathNode {
		this.advance(); // consume \\frac

		const numerator = this.parseCommandArgument(
			'Missing \\frac numerator',
			"Expected '}' after \\frac numerator"
		);

		const denominator = this.parseCommandArgument(
			'Missing \\frac denominator',
			"Expected '}' after \\frac denominator"
		);

		return this.applyColor(MathAST.divide(numerator, denominator, 'fraction'));
	}

	/** `\binom{n}{k}` (`\dbinom`, `\tbinom`) → `binom(n, k)`, le nœud de `binom(n, k)` */
	private parseBinom(): MathNode {
		this.advance(); // consume \binom
		const top = this.parseCommandArgument('Missing \\binom top', "Expected '}' after \\binom top");
		const bottom = this.parseCommandArgument(
			'Missing \\binom bottom',
			"Expected '}' after \\binom bottom"
		);
		return this.applyColor(binomOf(top, bottom));
	}

	/**
	 * Factorielle postfixe `n!` → `factorial(n)`. `3!!` est refusé (double
	 * factorielle) ; `\!` est un espace, filtré par le tokenizer, jamais ce token.
	 */
	private parseFactorial(left: MathNode): MathNode {
		this.advance(); // consume !
		if (this.check('EXCLAMATION')) {
			this.error(
				DOUBLE_FACTORIAL_ERROR,
				this.currentToken.position,
				this.currentToken.length,
				'UNEXPECTED_TOKEN'
			);
		}
		return this.applyColor(factorialOf(left));
	}

	/**
	 * Parse \sqrt{x} or \sqrt[n]{x}
	 */
	private parseSqrt(): MathNode {
		this.advance(); // consume \sqrt

		// Check for optional index: \sqrt[n]
		let nthRoot: MathNode | undefined;
		if (this.check('LBRACKET')) {
			this.advance();
			nthRoot = this.parseExpression(BP.NONE);
			this.expect('RBRACKET', "Expected ']' after sqrt index");
		}

		// Parse radicand
		const radicand = this.parseCommandArgument(
			'Missing \\sqrt argument',
			"Expected '}' after \\sqrt argument"
		);

		// If nth root specified, use a different representation
		// For now, we'll just use sqrt function
		if (nthRoot) {
			return this.applyColor(MathAST.func('sqrt', [radicand], { base: nthRoot }));
		}

		return this.applyColor(MathAST.func('sqrt', [radicand]));
	}

	/**
	 * Handle \textcolor in LED position (after an operand)
	 *
	 * For example: 5 \textcolor{red}{+3}
	 * We want + to be seen as an infix operator between 5 and 3, not prefix.
	 *
	 * This method:
	 * 1. Consumes \textcolor
	 * 2. Parses and pushes the color
	 * 3. Consumes the opening { for content
	 * 4. Tracks this as a "transparent" color scope
	 */
	private handleTextColorInLED(): void {
		this.advance(); // consume \textcolor

		// Parse color
		this.expect('LBRACE', "Expected '{' for \\textcolor color");
		const colorStr = this.parseColorString();
		this.expect('RBRACE', "Expected '}' after \\textcolor color");

		// Validate and normalize color
		if (!isValidColor(colorStr)) {
			this.error(
				`Invalid color: ${colorStr}`,
				this.currentToken.position,
				colorStr.length,
				'INVALID_COLOR'
			);
		}
		const color = normalizeColor(colorStr);

		// Push color onto stack
		this.colorStack.push(color);

		// Expect and consume opening brace for content
		this.expect('LBRACE', "Expected '{' for \\textcolor content");

		// Mark that we're in a transparent color scope
		// When we see the closing }, we'll pop both this marker and the color
		this.colorScopeStack.push(1);
	}

	/**
	 * Parse \textcolor{color}{content}
	 *
	 * This is called from NUD (prefix position) like: \textcolor{red}{x+y}
	 * It parses the content as a complete expression.
	 */
	private parseTextColor(): MathNode {
		this.advance(); // consume \textcolor

		// Parse color
		this.expect('LBRACE', "Expected '{' for \\textcolor color");
		const colorStr = this.parseColorString();
		this.expect('RBRACE', "Expected '}' after \\textcolor color");

		// Validate and normalize color
		if (!isValidColor(colorStr)) {
			this.error(
				`Invalid color: ${colorStr}`,
				this.currentToken.position,
				colorStr.length,
				'INVALID_COLOR'
			);
		}
		const color = normalizeColor(colorStr);

		// Push color onto stack
		this.colorStack.push(color);

		// Parse content - expect opening brace
		this.expect('LBRACE', "Expected '{' for \\textcolor content");

		// Parse the content as a complete expression
		const content = this.parseExpression(BP.NONE);

		// Expect closing brace
		this.expect('RBRACE', "Expected '}' after \\textcolor content");

		// Pop color from stack
		this.colorStack.pop();

		return content;
	}

	/**
	 * Parse a color string (sequence of letters)
	 */
	private parseColorString(): string {
		let color = '';

		// Handle hex color starting with #
		if (this.currentToken.type === 'LETTER' && this.currentToken.value === '#') {
			// This shouldn't happen with the tokenizer, but handle it
			color += '#';
			this.advance();
		}

		// Collect letters and numbers for the color
		while (this.currentToken.type === 'LETTER' || this.currentToken.type === 'NUMBER') {
			color += this.currentToken.value;
			this.advance();
		}

		return color;
	}

	/**
	 * Parse \unit{...} command as standalone
	 */
	private parseUnitCommand(): MathNode {
		this.advance(); // consume \unit
		this.expect('LBRACE', "Expected '{' for \\unit");
		const unitStr = this.parseUnitString();
		this.expect('RBRACE', "Expected '}' after \\unit");
		if (this.check('CARET')) {
			this.error(
				UNIT_EXPONENT_MESSAGE_LATEX,
				this.currentToken.position,
				1,
				'UNIT_EXPONENT_OUTSIDE'
			);
		}

		const unit = parseUnit(unitStr);
		if (!unit) {
			this.error(
				unitErrorMessage(unitStr),
				this.currentToken.position,
				unitStr.length,
				unitErrorCode(unitStr)
			);
		}

		// Create a unit node with empty expression (just the unit)
		// This is unusual - normally units are attached to expressions
		// Return a number 1 with the unit for standalone \unit
		return this.applyColor(MathAST.withUnit(MathAST.number('1'), unit));
	}

	// =========================================================================
	// Unit Parsing
	// =========================================================================

	/**
	 * Parse unit postfix: expr \unit{...}
	 *
	 * Le `~` ou toute autre commande d'espacement qui précède (`3~\unit{cm}`,
	 * `3\,\unit{cm}`) a déjà été sautée comme un blanc (`isLatexSpacing`).
	 */
	private parseUnit(left: MathNode): MathNode {
		this.advance(); // consume \unit

		this.expect('LBRACE', "Expected '{' for \\unit");
		const unitStr = this.parseUnitString();
		this.expect('RBRACE', "Expected '}' after \\unit");
		if (this.check('CARET')) {
			this.error(
				UNIT_EXPONENT_MESSAGE_LATEX,
				this.currentToken.position,
				1,
				'UNIT_EXPONENT_OUTSIDE'
			);
		}

		const unit = parseUnit(unitStr);
		if (!unit) {
			this.error(
				unitErrorMessage(unitStr),
				this.currentToken.position,
				unitStr.length,
				unitErrorCode(unitStr)
			);
		}

		return this.applyColor(MathAST.withUnit(left, unit));
	}

	/**
	 * Parse the content of a \unit{...} command
	 */
	private parseUnitString(): string {
		let unitStr = '';
		// Accolades d'exposant ouvertes : `\unit{m.s^{-1}}` — seule l'accolade
		// fermante de profondeur 0 termine l'unité.
		let depth = 0;
		// Fin du jeton précédent, pour retrouver une espace que le tokenizer a
		// sautée : `\unit{m s^-1}` se recollerait en `ms`, la milliseconde.
		// L'espace qui suit une commande (`\cdot s`) la termine : elle ne compte pas.
		let previousEnd: number | null = null;

		while (!this.check('EOF') && !(this.check('RBRACE') && depth === 0)) {
			const token = this.currentToken;
			let piece: string;
			if (token.type === 'LETTER' || token.type === 'NUMBER') {
				piece = token.value;
			} else if (token.type === 'CARET') {
				piece = '^';
			} else if (token.type === 'MINUS') {
				piece = '-';
			} else if (token.type === 'SLASH') {
				piece = '/';
			} else if (token.type === 'STAR') {
				piece = '*';
			} else if (token.type === 'LPAREN' || token.type === 'RPAREN') {
				piece = token.value;
			} else if (token.type === 'LBRACE') {
				piece = '{';
				depth++;
			} else if (token.type === 'RBRACE') {
				piece = '}';
				depth--;
			} else if (token.type === 'COMMAND') {
				// Some commands like \cdot might appear in units
				piece = token.value === 'cdot' ? '.' : token.value;
			} else {
				break;
			}

			if (previousEnd !== null && token.position > previousEnd) {
				this.error(UNIT_SPACE_MESSAGE, previousEnd, 1, 'SPACE_IN_UNIT');
			}
			unitStr += piece;
			previousEnd = token.type === 'COMMAND' ? null : token.position + token.length;
			this.advance();
		}

		return unitStr;
	}

	// =========================================================================
	// Color Management
	// =========================================================================

	/**
	 * Apply the current color from the stack to a node's metadata
	 * Also applies operatorMetadata for binary/unary ops, relationMetadata for relations
	 */
	private applyColor(node: MathNode): MathNode {
		const color = this.colorStack.current();
		if (!color) {
			return node;
		}

		// If the node already has metadata, merge the color
		const existingMeta = node.metadata;
		const newMeta: NodeMetadata = existingMeta ? { ...existingMeta, color } : { color };

		// Create a new node with the metadata
		let result = { ...node, metadata: newMeta } as MathNode;

		// Also apply extended metadata based on node type
		const colorMeta: NodeMetadata = { color };

		switch (node.type) {
			case 'addition':
			case 'subtraction':
			case 'multiplication':
			case 'division':
			case 'opposite':
			case 'positive':
				result = { ...result, operatorMetadata: colorMeta } as MathNode;
				break;
			case 'relation':
				result = { ...result, relationMetadata: colorMeta } as MathNode;
				break;
			case 'delimiter':
				result = { ...result, delimiterMetadata: colorMeta } as MathNode;
				break;
			case 'function':
				result = { ...result, nameMetadata: colorMeta, delimiterMetadata: colorMeta } as MathNode;
				break;
		}

		return result;
	}

	/**
	 * Apply operator color that was captured before parsing the right side.
	 * This is needed because the color scope may close while parsing the right side.
	 */
	private applyColorWithOperator(node: MathNode, operatorColor: string | undefined): MathNode {
		if (!operatorColor) {
			return node;
		}

		const colorMeta: NodeMetadata = { color: operatorColor };

		switch (node.type) {
			case 'addition':
			case 'subtraction':
			case 'multiplication':
			case 'division':
				return { ...node, metadata: colorMeta, operatorMetadata: colorMeta } as MathNode;
			case 'relation':
				return { ...node, metadata: colorMeta, relationMetadata: colorMeta } as MathNode;
			default:
				return { ...node, metadata: colorMeta } as MathNode;
		}
	}
}

// =============================================================================
// Security Helpers
// =============================================================================

/**
 * Get children of a MathNode.
 */
function getNodeChildren(node: MathNode): MathNode[] {
	const children: MathNode[] = [];

	switch (node.type) {
		case 'addition':
		case 'subtraction':
		case 'multiplication':
			if (node.left) children.push(node.left);
			if (node.right) children.push(node.right);
			break;
		case 'division':
			if (node.numerator) children.push(node.numerator);
			if (node.denominator) children.push(node.denominator);
			break;
		case 'superscript':
			if (node.base) children.push(node.base);
			if (node.superscript) children.push(node.superscript);
			break;
		case 'subscript':
			if (node.base) children.push(node.base);
			if (node.subscript) children.push(node.subscript);
			break;
		case 'opposite':
		case 'positive':
			if (node.operand) children.push(node.operand);
			break;
		case 'delimiter':
			if (node.content) children.push(node.content);
			break;
		case 'function':
			for (const arg of node.args) {
				if (arg) children.push(arg);
			}
			break;
		case 'relation':
			if (node.left) children.push(node.left);
			if (node.right) children.push(node.right);
			break;
		case 'composition':
			if (node.outer) children.push(node.outer);
			if (node.inner) children.push(node.inner);
			break;
		case 'unit':
			if (node.expression) children.push(node.expression);
			break;
		case 'matrix':
			for (const row of node.rows) {
				for (const elem of row) {
					children.push(elem);
				}
			}
			break;
		// Leaf nodes: number, variable, greek, symbol, hole
	}

	return children;
}

/**
 * Measure the depth and node count of an AST using iterative BFS.
 * Avoids stack overflow for large ASTs.
 */
function measureAST(node: MathNode | null): { depth: number; nodeCount: number } {
	if (!node) {
		return { depth: 0, nodeCount: 0 };
	}

	let nodeCount = 0;
	let maxDepth = 0;

	// BFS with depth tracking
	const queue: Array<{ node: MathNode; depth: number }> = [{ node, depth: 1 }];

	while (queue.length > 0) {
		const current = queue.shift()!;
		nodeCount++;
		maxDepth = Math.max(maxDepth, current.depth);

		const children = getNodeChildren(current.node);
		for (const child of children) {
			queue.push({ node: child, depth: current.depth + 1 });
		}
	}

	return { depth: maxDepth, nodeCount };
}

/**
 * Check AST against security limits.
 */
function checkASTSecurity(ast: MathNode | null, security: Required<ParserSecurityOptions>): void {
	if (!ast) return;

	const metrics = measureAST(ast);

	if (metrics.depth > security.maxASTDepth) {
		throw new SecurityError(
			`AST depth ${metrics.depth} exceeds maximum allowed ${security.maxASTDepth}`,
			'AST_TOO_DEEP'
		);
	}

	if (metrics.nodeCount > security.maxNodeCount) {
		throw new SecurityError(
			`AST node count ${metrics.nodeCount} exceeds maximum allowed ${security.maxNodeCount}`,
			'AST_TOO_MANY_NODES'
		);
	}
}

// =============================================================================
// Public API
// =============================================================================

/**
 * Parse a LaTeX string into a MathAST node.
 * Throws ParseException on error in strict mode.
 *
 * @param input - The LaTeX string to parse
 * @param options - Parser options (default: strict mode)
 * @returns The parsed MathNode
 * @throws ParseException if parsing fails in strict mode
 * @throws SecurityError if security limits are exceeded
 */
export function parsePratt(input: string, options?: Partial<ParserOptions>): MathNode {
	// Débordement de pile → SecurityError (voir `guardStackDepth`)
	return guardStackDepth(() => parsePrattUnguarded(input, options));
}

function parsePrattUnguarded(input: string, options?: Partial<ParserOptions>): MathNode {
	const fullOptions: ParserOptions = {
		mode: 'strict',
		...options
	};

	// Security checks
	const security = getEffectiveSecurityOptions(fullOptions.security);
	checkInputLength(input, security.maxInputLength);

	const parser = new PrattParser(input, fullOptions);
	const result = parser.parse();

	if (result === null) {
		const errors = parser.getErrors();
		if (errors.length > 0) {
			throw new ParseException(
				errors[0].message,
				errors[0].position,
				errors[0].length,
				errors[0].code
			);
		}
		throw new ParseException('Empty input', 0, 0, 'UNEXPECTED_EOF');
	}

	// Check AST security limits
	checkASTSecurity(result, security);

	return result;
}

/**
 * Parse a LaTeX string into a MathAST node with error collection.
 * Returns a ParseResult with the AST and any errors.
 *
 * @param input - The LaTeX string to parse
 * @param options - Parser options (default: tolerant mode)
 * @returns ParseResult containing the AST and errors
 * @throws SecurityError if security limits are exceeded (not caught)
 */
export function parsePrattSafe(input: string, options?: Partial<ParserOptions>): ParseResult {
	// Débordement de pile → SecurityError (voir `guardStackDepth`)
	return guardStackDepth(() => parsePrattSafeUnguarded(input, options));
}

function parsePrattSafeUnguarded(input: string, options?: Partial<ParserOptions>): ParseResult {
	const fullOptions: ParserOptions = {
		mode: 'tolerant',
		...options
	};

	// Security checks - rethrow SecurityError (not a parse error)
	const security = getEffectiveSecurityOptions(fullOptions.security);
	checkInputLength(input, security.maxInputLength);

	const parser = new PrattParser(input, fullOptions);

	try {
		const ast = parser.parse();

		// Check AST security limits
		checkASTSecurity(ast, security);

		return {
			ast,
			errors: parser.getErrors()
		};
	} catch (e) {
		if (e instanceof ParseException) {
			return {
				ast: null,
				errors: [...parser.getErrors(), e.toParseError()]
			};
		}
		throw e; // Rethrow SecurityError and other errors
	}
}
