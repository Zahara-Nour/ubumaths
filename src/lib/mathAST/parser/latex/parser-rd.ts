/**
 * Recursive Descent Parser for LaTeX to MathAST
 *
 * A Recursive Descent parser for converting LaTeX mathematical expressions
 * into MathAST nodes. This is an alternative implementation to the Pratt parser.
 *
 * Features:
 * - Proper operator precedence handling via grammar rules
 * - Support for all MathAST node types
 * - Implicit multiplication detection
 * - Color stack for \textcolor nesting
 * - Tolerant and strict parsing modes
 * - Chained exponents refused: x^2^3 (write x^{2^3} or {x^2}^3)
 * - Left-to-right for mixed: x_1^2 -> (x_1)^2
 *
 * Grammar:
 *   expression      := logicalOr
 *   logicalOr       := logicalAnd (\lor logicalAnd)*
 *   logicalAnd      := relation (\land relation)*
 *   relation        := additive (RELATION_OP additive)*
 *   additive        := multiplicative (('+' | '-') multiplicative)*
 *   multiplicative  := unary ((MUL_OP | IMPLICIT) unary)*
 *   unary           := (\lnot | '+' | '-')? power
 *   power           := postfix ('^' powerOperand | '_' subscriptOperand)*
 *   postfix         := primary ('~' '\unit' group)?
 *   primary         := NUMBER | LETTER | GREEK | SYMBOL | BOOLEAN | fraction | sqrt | function | delimiter | color | braceGroup
 *
 * @module mathAST/parser/parser-rd
 */

import type { MathNode, GreekLetter, MathSymbol, RelationType, NodeMetadata } from '../../types';
import type { Token, ParserOptions, ParseResult, ParseError, ParseErrorCode } from '../types';
import { Tokenizer, isLatexSpacing } from './tokenizer';
import { ColorStack, isValidColor, normalizeColor } from './color-stack';
import { MathAST, complex, euler } from '../../factory';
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
	getEffectiveSecurityOptions,
	checkInputLength,
	guardStackDepth,
	type ParserSecurityOptions
} from '../security';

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
// Recursive Descent Parser Class
// =============================================================================

/**
 * Recursive Descent parser for LaTeX to MathAST conversion.
 *
 * Uses a grammar-based approach with explicit precedence levels encoded
 * in the grammar structure itself.
 */
class RDParser {
	private readonly tokenizer: Tokenizer;
	private readonly colorStack: ColorStack;
	private readonly options: ParserOptions;
	private readonly errors: ParseError[] = [];
	private currentToken: Token;
	/** Stack of color brace positions - each entry marks that we're in a \textcolor{} scope */
	private readonly colorScopeStack: number[] = [];
	/**
	 * Vrai pendant la lecture de l'argument d'un `\lim` sans parenthèses (et
	 * remis à faux dans tout groupe lu par `parseExpression`). Cf. `parseLimit`.
	 */
	private inLimitArgument = false;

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
			const result = this.parseExpression();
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

	// =========================================================================
	// Grammar Rules
	// =========================================================================

	/**
	 * expression := logicalOr
	 */
	private parseExpression(): MathNode {
		// Un groupe ouvre une portée neuve : la règle « \lim A + \lim B » ne
		// vaut qu'au niveau de l'argument de la limite.
		const savedInLimitArgument = this.inLimitArgument;
		this.inLimitArgument = false;
		try {
			return this.parseLogicalOr();
		} finally {
			this.inLimitArgument = savedInLimitArgument;
		}
	}

	/**
	 * logicalOr := logicalAnd (\lor logicalAnd)*
	 */
	private parseLogicalOr(): MathNode {
		let left = this.parseLogicalAnd();

		while (this.checkCommand('lor')) {
			const operatorColor = this.colorStack.current();
			this.advance(); // consume \lor
			const right = this.parseLogicalAnd();
			const node = MathAST.logicalOr(left, right);
			left = operatorColor
				? ({ ...node, operatorMetadata: { color: operatorColor } } as MathNode)
				: node;
		}

		return left;
	}

	/**
	 * logicalAnd := relation (\land relation)*
	 */
	private parseLogicalAnd(): MathNode {
		let left = this.parseRelation();

		while (this.checkCommand('land')) {
			const operatorColor = this.colorStack.current();
			this.advance(); // consume \land
			const right = this.parseRelation();
			const node = MathAST.logicalAnd(left, right);
			left = operatorColor
				? ({ ...node, operatorMetadata: { color: operatorColor } } as MathNode)
				: node;
		}

		return left;
	}

	/**
	 * relation := additive (RELATION_OP additive)*
	 *
	 * Relations are left-associative for chains: a < b < c => (a < b) < c
	 */
	private parseRelation(): MathNode {
		let left = this.parseAdditive();

		while (this.isRelationOperator()) {
			// Capture color before consuming operator (color scope may close during parsing)
			const operatorColor = this.colorStack.current();
			const relType = this.consumeRelationOperator();
			const right = this.parseAdditive();
			left = this.applyColorWithOperator(MathAST.relation(relType, left, right), operatorColor);

			// Check if we need to close a color scope AFTER parsing the operator
			while (this.check('RBRACE') && this.colorScopeStack.length > 0) {
				this.advance(); // consume }
				this.colorScopeStack.pop();
				this.colorStack.pop();
			}
		}

		return left;
	}

	/**
	 * Check if current token is a relation operator
	 */
	private isRelationOperator(): boolean {
		if (this.check('EQUALS') || this.check('LESS') || this.check('GREATER')) {
			return true;
		}
		if (this.currentToken.type === 'COMMAND' && RELATION_COMMANDS.has(this.currentToken.value)) {
			return true;
		}
		return false;
	}

	/**
	 * Consume a relation operator and return its type
	 */
	private consumeRelationOperator(): RelationType {
		const token = this.currentToken;

		if (token.type === 'EQUALS') {
			this.advance();
			return '=';
		}
		if (token.type === 'LESS') {
			this.advance();
			return '<';
		}
		if (token.type === 'GREATER') {
			this.advance();
			return '>';
		}
		if (token.type === 'COMMAND' && RELATION_COMMANDS.has(token.value)) {
			const relType = RELATION_COMMAND_MAP[token.value];
			this.advance();
			return relType;
		}

		// Should not reach here
		this.error(`Expected relation operator`, token.position, token.length, 'UNEXPECTED_TOKEN');
	}

	/**
	 * additive := multiplicative (('+' | '-') multiplicative)*
	 *
	 * Addition and subtraction are left-associative
	 */
	private parseAdditive(): MathNode {
		let left = this.parseJuxtaposed();

		while (this.check('PLUS') || this.check('MINUS')) {
			// Argument de \lim : `\lim A + \lim B` = lim(A) + lim(B)
			if (this.inLimitArgument && this.isOperatorBeforeLimit()) break;
			// Capture color BEFORE consuming operator (color scope may close during parsing)
			const operatorColor = this.colorStack.current();
			const isPlus = this.check('PLUS');
			const opToken = this.currentToken;
			this.advance();

			// Check for consecutive signs: ++, +-, --, -+
			this.checkConsecutiveSigns(opToken);

			const right = this.parseJuxtaposed();

			if (isPlus) {
				left = this.applyColorWithOperator(MathAST.add(left, right), operatorColor);
			} else {
				left = this.applyColorWithOperator(MathAST.subtract(left, right), operatorColor);
			}

			// Check if we need to close a color scope AFTER parsing the operator
			while (this.check('RBRACE') && this.colorScopeStack.length > 0) {
				this.advance(); // consume }
				this.colorScopeStack.pop();
				this.colorStack.pop();
			}
		}

		return left;
	}

	/**
	 * juxtaposed := multiplicative (NUMBER multiplicative)* — une durée composée
	 * (`2~\unit{h}~30~\unit{min}`), un bloc face à `+` et `-`. Le terme qui suit est
	 * lu avec ses opérateurs (`30\unit{min}\cdot 2`, refusé).
	 */
	private parseJuxtaposed(): MathNode {
		let left = this.parseMultiplicative();
		while (this.check('NUMBER') && endsWithQuantity(left)) {
			const number = this.currentToken;
			const right = this.parseMultiplicative();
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
			left = this.juxtaposed(juxtaposed, number);
			// Une couleur ouverte dans le terme se ferme ici, comme après un opérateur
			while (this.check('RBRACE') && this.colorScopeStack.length > 0) {
				this.advance(); // consume }
				this.colorScopeStack.pop();
				this.colorStack.pop();
			}
		}
		return left;
	}

	/** La durée composée lue, ou son refus posé sur le jeton `at` */
	private juxtaposed(result: MathNode | JuxtapositionRefusal, at: Token): MathNode {
		if (typeof result !== 'string') return result;
		this.error(JUXTAPOSITION_MESSAGES[result], at.position, at.length, 'JUXTAPOSED_QUANTITIES');
	}

	/** `{1\unit{h}}{30\unit{min}}\cdot 2` : une durée composée collée à un produit ou un quotient */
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

	/**
	 * multiplicative := unary ((MUL_OP | IMPLICIT) unary)*
	 *
	 * Multiplication and division are left-associative
	 * Includes implicit multiplication detection
	 */
	private parseMultiplicative(): MathNode {
		let left = this.parseUnary();

		while (true) {
			// Special handling for \textcolor in LED position
			// If we see \textcolor{color}{...} and ... starts with an operator,
			// we want to treat it transparently (not as implicit multiplication)
			if (this.checkCommand('textcolor')) {
				this.handleTextColorTransparent();
				// After this, currentToken is the first token inside the { }
				// Continue the loop - it will be handled appropriately
				continue;
			}

			// Argument de \lim : `\lim A \times \lim B` = lim(A) × lim(B)
			if (this.inLimitArgument && this.isOperatorBeforeLimit()) break;

			// Capture color BEFORE consuming operator (color scope may close during parsing)
			const operatorColor = this.colorStack.current();

			// Explicit multiplication operators
			if (this.check('STAR')) {
				this.refuseCompoundDurationOperand(left);
				this.advance();
				const right = this.parseUnary();
				left = this.applyColorWithOperator(MathAST.multiply(left, right, 'star'), operatorColor);
			} else if (this.check('SLASH')) {
				this.refuseCompoundDurationOperand(left);
				this.advance();
				const right = this.parseUnary();
				left = this.applyColorWithOperator(MathAST.divide(left, right, 'inline'), operatorColor);
			} else if (this.check('COLON')) {
				this.refuseCompoundDurationOperand(left);
				this.advance();
				const right = this.parseUnary();
				left = this.applyColorWithOperator(MathAST.divide(left, right, 'ratio'), operatorColor);
			}
			// \cdot and \times commands
			else if (this.checkCommand('cdot')) {
				this.refuseCompoundDurationOperand(left);
				this.advance();
				const right = this.parseUnary();
				left = this.applyColorWithOperator(MathAST.multiply(left, right, 'dot'), operatorColor);
			} else if (this.checkCommand('times')) {
				this.refuseCompoundDurationOperand(left);
				this.advance();
				const right = this.parseUnary();
				left = this.applyColorWithOperator(MathAST.multiply(left, right, 'cross'), operatorColor);
			}
			// Implicit multiplication
			else if (this.shouldInsertImplicitMultiply()) {
				const start = this.currentToken;
				const right = this.parseUnary();
				// `{2\unit{h}}{30\unit{min}}` : une durée composée, pas un produit
				const juxtaposed = juxtaposeImplicit(left, right);
				left =
					juxtaposed === null
						? this.applyColorWithOperator(MathAST.multiply(left, right, 'implicit'), operatorColor)
						: this.juxtaposed(juxtaposed, start);
			} else if (this.check('NUMBER')) {
				// Un nombre après une grandeur : durée composée, lue par `parseJuxtaposed`
				if (endsWithQuantity(left)) break;
				// `x2`, `(a)2`, `\sqrt{2}3` : nombre après un facteur, refusé avec un message clair
				const token = this.currentToken;
				this.error(
					numberAfterFactorMessage(token.value),
					token.position,
					token.length,
					'MISSING_OPERATOR'
				);
			} else {
				// No more multiplication operators
				break;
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
	 * unary := (\lnot | '+' | '-')? power
	 */
	private parseUnary(): MathNode {
		if (this.checkCommand('lnot')) {
			const operatorColor = this.colorStack.current();
			this.advance(); // consume \lnot
			const operand = this.parseUnary();
			const node = MathAST.logicalNot(operand);
			if (operatorColor) {
				return { ...node, operatorMetadata: { color: operatorColor } } as MathNode;
			}
			return node;
		}

		if (this.check('MINUS')) {
			this.advance();
			const operand = this.parseUnary();
			return this.applyColor(MathAST.opposite(operand));
		}

		if (this.check('PLUS')) {
			this.advance();
			const operand = this.parseUnary();
			return this.applyColor(MathAST.positive(operand));
		}

		return this.parsePower();
	}

	/**
	 * power := postfix ('^' powerOperand | '_' subscriptOperand)*
	 *
	 * Handles both superscript and subscript:
	 * - x^2^3 is refused (STACKED_EXPONENTS, see parsePowerOperand)
	 * - x_1^2 => (x_1)^2 (left-to-right for mixed operators)
	 */
	private parsePower(): MathNode {
		let left = this.parsePostfix();

		while (true) {
			// Special handling for \textcolor in this position
			if (this.checkCommand('textcolor')) {
				this.handleTextColorTransparent();
				continue;
			}

			if (this.check('CARET')) {
				this.advance();
				const exponent = this.parsePowerOperand();
				left = this.applyColor(MathAST.superscript(left, exponent));
			} else if (this.check('UNDERSCORE')) {
				this.advance();
				const sub = this.parseSubscriptOperand();
				left = this.applyColor(MathAST.subscript(left, sub));
			} else if (this.check('EXCLAMATION')) {
				left = this.parseFactorial(left);
			} else {
				break;
			}

			// Check if we need to close a color scope AFTER parsing the operator
			while (this.check('RBRACE') && this.colorScopeStack.length > 0) {
				this.advance(); // consume }
				this.colorScopeStack.pop();
				this.colorStack.pop();
			}
		}

		return left;
	}

	/**
	 * Parse the operand of a superscript (a brace group or a single primary).
	 * A second `^` right after it is refused: `x^2^3` was read x^(2^3) here and
	 * (x^2)^3 by the custom parser (2026-10-20). TeX refuses it too.
	 */
	private parsePowerOperand(): MathNode {
		const operand = this.check('LBRACE') ? this.parseBraceGroup() : this.parsePrimary();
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
	 * Parse the operand of a subscript (handles braces and right-associativity)
	 * For x_a_b to parse as x_(a_b):
	 * - If braced, just parse the brace group
	 * - If not braced, parse a single primary, then check for chained _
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

		// Parse single primary token
		const operand = this.parsePrimary();

		// Check for chained subscript (right-associativity)
		if (this.check('UNDERSCORE')) {
			this.advance();
			const nextOperand = this.parseSubscriptOperand();
			return this.applyColor(MathAST.subscript(operand, nextOperand));
		}

		return operand;
	}

	/**
	 * postfix := primary ('\unit' group)?
	 *
	 * Le `~` ou toute autre commande d'espacement qui précède (`3~\unit{cm}`,
	 * `3\,\unit{cm}`) a déjà été sautée comme un blanc (`isLatexSpacing`).
	 */
	private parsePostfix(): MathNode {
		let node = this.parsePrimary();

		if (this.checkCommand('unit')) {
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

			node = this.applyColor(MathAST.withUnit(node, unit));
		}

		return node;
	}

	/**
	 * primary := NUMBER | LETTER | GREEK | SYMBOL | fraction | sqrt | function | delimiter | color | braceGroup
	 */
	private parsePrimary(): MathNode {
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
			token.type === 'PIPE' ||
			token.type === 'COMMA'
		) {
			return false;
		}

		// Check for relation commands
		if (token.type === 'COMMAND' && RELATION_COMMANDS.has(token.value)) {
			return false;
		}

		// Check for multiplication commands
		if (token.type === 'COMMAND' && (token.value === 'cdot' || token.value === 'times')) {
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
		// LETTER, LPAREN, COMMAND (greek, function, symbol, \left, \frac, \sqrt, \imaginaryI, \exponentialE)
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
					token.value === 'imaginaryI' ||
					token.value === 'exponentialE'))
		);
	}

	// =========================================================================
	// Primary Parsers
	// =========================================================================

	/**
	 * Parse a number literal
	 */
	private parseNumber(): MathNode {
		const token = this.advance();
		return this.applyColor(MathAST.number(token.value));
	}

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
	 * Parse a variable (single letter).
	 */
	private parseVariable(): MathNode {
		// Deux majuscules collées ou plus : longueur `AB`, nom de figure `ABC`
		const pointNames = this.parsePointNames();
		if (pointNames) return pointNames;

		const token = this.advance();
		return this.applyColor(this.eulerOrVariable(token.value));
	}

	/**
	 * Points nommés collés à partir du jeton courant (`AB`, `A'B'`, `ABC`), comme
	 * le parseur Pratt : la longueur d'un segment pour deux points, un nom de
	 * figure au-delà. `null` en mode produit, dans un indice, ou sans deux points collés.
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

		// Special commands
		switch (cmd) {
			case 'frac':
			case 'dfrac':
				return this.parseFraction();

			case 'binom':
			case 'dbinom':
			case 'tbinom': {
				// `\binom{n}{k}` → binom(n, k), le nœud de `binom(n, k)`
				this.advance();
				const top = this.parseCommandArgument(
					'Missing \\binom top',
					"Expected '}' after \\binom top"
				);
				const bottom = this.parseCommandArgument(
					'Missing \\binom bottom',
					"Expected '}' after \\binom bottom"
				);
				return this.applyColor(binomOf(top, bottom));
			}

			case 'sqrt':
				return this.parseSqrt();

			case 'left':
				return this.parseLeftDelimiter();

			case 'textcolor':
				return this.parseTextColor();

			case 'unit':
				// \unit{...} as a standalone command - parse the unit
				return this.parseUnitCommand();

			case 'lfloor':
				return this.parseFloorCeil('floor', 'rfloor');

			case 'lceil':
				return this.parseFloorCeil('ceil', 'rceil');

			case 'imaginaryI':
				// \imaginaryI (MathLive) : l'unité imaginaire, comme le parseur pratt
				this.advance();
				return this.applyColor(complex(MathAST.number('0'), MathAST.number('1')));

			case 'exponentialE':
				// \exponentialE (MathLive) : le nombre d'Euler, comme le parseur pratt
				this.advance();
				return this.applyColor(euler());

			default:
				this.error(`Unknown command: \\${cmd}`, token.position, token.length, 'UNKNOWN_COMMAND');
		}
	}

	/**
	 * Parse \text{vrai} or \text{faux} as boolean literals.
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

	// =========================================================================
	// Delimiter Parsers
	// =========================================================================

	/**
	 * Parse simple parentheses: (...)
	 */
	private parseParentheses(): MathNode {
		this.advance(); // consume (
		const content = this.parseExpression();
		this.expect('RPAREN', "Expected ')' after expression");
		return this.applyColor(MathAST.delimiter('parentheses', content, 'grouping'));
	}

	/**
	 * Parse brace group: {...}
	 */
	private parseBraceGroup(): MathNode {
		this.advance(); // consume {
		const content = this.parseExpression();
		this.expect('RBRACE', "Expected '}' after expression");
		return content;
	}

	/**
	 * Parse absolute value: |...| → abs(...)
	 */
	private parseAbsoluteValue(): MathNode {
		this.advance(); // consume |
		const content = this.parseExpression();
		this.expect('PIPE', "Expected '|' to close absolute value");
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
		const content = this.parseExpression();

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
	 */
	private parseFloorCeil(funcName: 'floor' | 'ceil', closeCmd: string): MathNode {
		this.advance(); // consume \lfloor or \lceil

		// Parse content until we see the closing delimiter
		const content = this.parseExpression();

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
			power = this.parsePowerOperand();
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
		const arg = this.parsePrimary();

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
			if (this.check('CARET')) {
				this.advance();
				const exponent = this.parsePowerOperand();
				node = this.applyColor(MathAST.superscript(node, exponent));
			} else if (this.check('UNDERSCORE')) {
				this.advance();
				const sub = this.parseSubscriptOperand();
				node = this.applyColor(MathAST.subscript(node, sub));
			} else if (this.check('EXCLAMATION')) {
				node = this.parseFactorial(node);
			} else {
				return node;
			}
		}
	}

	/** Factorielle postfixe : `2^3!` = (2³)!, `n!^2` = (n!)² ; `3!!` refusé */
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
	 * Parse a comma-separated list of expressions
	 */
	private parseCommaList(): MathNode[] {
		const items: MathNode[] = [];

		items.push(this.parseExpression());

		while (this.check('COMMA')) {
			this.advance();
			items.push(this.parseExpression());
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
			expression = this.parseAdditive();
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
		let offset = 0;
		let next = this.tokenizer.peekAt(offset);
		while (isLatexSpacing(next)) next = this.tokenizer.peekAt(++offset);
		return next.type === 'COMMAND' && next.value === 'lim';
	}

	/**
	 * Borne d'une limite : signes en tête puis un primaire, qui s'arrête avant
	 * `^` (le côté). Sans la prise des signes ici, `-2^+` passait par la
	 * puissance et le `+` du côté était lu comme une addition inachevée.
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
		return this.parsePostfix();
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
			const argument = this.parseExpression();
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

	/**
	 * Parse \sqrt{x} or \sqrt[n]{x}
	 */
	private parseSqrt(): MathNode {
		this.advance(); // consume \sqrt

		// Check for optional index: \sqrt[n]
		let nthRoot: MathNode | undefined;
		if (this.check('LBRACKET')) {
			this.advance();
			nthRoot = this.parseExpression();
			this.expect('RBRACKET', "Expected ']' after sqrt index");
		}

		// Parse radicand
		const radicand = this.parseCommandArgument(
			'Missing \\sqrt argument',
			"Expected '}' after \\sqrt argument"
		);

		// If nth root specified, use base for the index
		if (nthRoot) {
			return this.applyColor(MathAST.func('sqrt', [radicand], { base: nthRoot }));
		}

		return this.applyColor(MathAST.func('sqrt', [radicand]));
	}

	/**
	 * Handle \textcolor transparently (in LED/middle of expression position)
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
	private handleTextColorTransparent(): void {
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

		// Parse content
		this.expect('LBRACE', "Expected '{' for \\textcolor content");
		const content = this.parseExpression();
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
		// Return a number 1 with the unit for standalone \unit
		return this.applyColor(MathAST.withUnit(MathAST.number('1'), unit));
	}

	// =========================================================================
	// Unit Parsing
	// =========================================================================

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
	 * Apply a pre-captured color to a node's metadata and operator/relation metadata.
	 * Used when the color must be captured BEFORE parsing the right operand
	 * (because the color scope might close during parsing).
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
// AST Security Helpers
// =============================================================================

/**
 * Get all child nodes of a MathNode for traversal.
 */
function getNodeChildren(node: MathNode): MathNode[] {
	const children: MathNode[] = [];

	switch (node.type) {
		case 'addition':
		case 'subtraction':
		case 'multiplication':
			children.push(node.left, node.right);
			break;
		case 'division':
			children.push(node.numerator, node.denominator);
			break;
		case 'opposite':
		case 'positive':
			children.push(node.operand);
			break;
		case 'superscript':
			children.push(node.base, node.superscript);
			break;
		case 'subscript':
			children.push(node.base, node.subscript);
			break;
		case 'function':
			children.push(...node.args);
			if (node.power) children.push(node.power);
			if (node.base) children.push(node.base);
			break;
		case 'relation':
			children.push(node.left, node.right);
			break;
		case 'delimiter':
			children.push(node.content);
			break;
		case 'unit':
			children.push(node.expression);
			break;
		case 'composition':
			children.push(node.outer, node.inner);
			break;
		// Leaf nodes: number, variable, greek, symbol, hole - no children
	}

	return children;
}

/**
 * Measure AST depth and node count using iterative BFS (avoids stack overflow).
 */
function measureAST(node: MathNode | null): { depth: number; nodeCount: number } {
	if (!node) return { depth: 0, nodeCount: 0 };

	let nodeCount = 0;
	let maxDepth = 0;

	// Use BFS with depth tracking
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
 * Check AST security limits after parsing.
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
 * Parse a LaTeX string into a MathAST node using Recursive Descent.
 * Throws ParseException on error in strict mode.
 *
 * @param input - The LaTeX string to parse
 * @param options - Parser options (default: strict mode)
 * @returns The parsed MathNode
 * @throws ParseException if parsing fails in strict mode
 * @throws SecurityError if security limits are exceeded
 */
export function parseRD(input: string, options?: Partial<ParserOptions>): MathNode {
	// Débordement de pile → SecurityError (voir `guardStackDepth`)
	return guardStackDepth(() => parseRDUnguarded(input, options));
}

function parseRDUnguarded(input: string, options?: Partial<ParserOptions>): MathNode {
	const fullOptions: ParserOptions = {
		mode: 'strict',
		...options
	};

	// Get effective security options (merge with defaults)
	const security = getEffectiveSecurityOptions(fullOptions.security);

	// Check input length BEFORE parsing (fail fast)
	checkInputLength(input, security.maxInputLength);

	const parser = new RDParser(input, fullOptions);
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

	// Check AST limits AFTER parsing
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
export function parseRDSafe(input: string, options?: Partial<ParserOptions>): ParseResult {
	// Débordement de pile → SecurityError (voir `guardStackDepth`)
	return guardStackDepth(() => parseRDSafeUnguarded(input, options));
}

function parseRDSafeUnguarded(input: string, options?: Partial<ParserOptions>): ParseResult {
	const fullOptions: ParserOptions = {
		mode: 'tolerant',
		...options
	};

	// Get effective security options (merge with defaults)
	const security = getEffectiveSecurityOptions(fullOptions.security);

	// Check input length BEFORE parsing (fail fast)
	// SecurityError is NOT caught - it propagates up
	checkInputLength(input, security.maxInputLength);

	const parser = new RDParser(input, fullOptions);

	try {
		const ast = parser.parse();

		// Check AST limits AFTER parsing
		// SecurityError propagates up (not caught)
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
		throw e;
	}
}
