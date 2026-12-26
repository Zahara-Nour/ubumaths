/**
 * `.limite` — le calcul commun au registre et à l'Atelier (chantier
 * `registre-reference`, Q1 ; descendu de `atelier/limit.ts` sans changer une
 * phrase).
 *
 * Syntaxe tranchée par David le 2026-10-14 (L1-L6) :
 * - `.limite (x^2-1)/(x-1) en 1`, `en x=1` toléré ;
 * - un côté : `en 0+`, `en 0^+`, `en 0 à droite` (et `-`, `à gauche`) ;
 * - l'infini : `+∞`, `+inf`, `-∞`, `-inf` ; `∞` ou `inf` seul = +∞ ;
 * - sans côté, deux limites latérales différentes : « Pas de limite en 0 :
 *   à gauche −∞, à droite +∞ » ;
 * - la valeur est exacte (`e`, pas `exp(1)`) — jamais une valeur approchée
 *   présentée comme une limite : « Je ne sais pas » honnête.
 *
 * Trois issues (`concludeLimit`) : une VALEUR (la réponse brute du registre,
 * Q-L1 : `2`, `+\infty`, `\dfrac{1}{k}` « pour k ≠ 0 » — la formule
 * `\lim … = 2` est écrite à côté, pour l'Atelier et le texte de la ligne), une
 * PHRASE sans réponse (« Pas de limite … », « Je ne sais pas … » : la commande
 * a tourné, ce n'est pas un refus), ou un REFUS (saisie illisible, équation).
 *
 * Ce qui reste à l'Atelier (`atelier/limit.ts`) : les fonctions et les suites
 * citées par leur nom, l'ensemble choisi, les valeurs, les étapes.
 *
 * @module cli/core/limit-answer
 */

import type { MathNode } from '../../types';
import type { LimitDirection, LimitResult } from '../../limits/types';
import { evaluateLimit } from '../../limits/index';
import { LimitError } from '../../limits/types';
import {
	limitForEveryParameter,
	limitParameterCondition,
	limitParameters
} from '../../limits/parametric';
import { parse } from './pipeline';
import { getVariables } from '../../eval/substitute';
import { infinity, mathConstant, number, opposite, power } from '../../factory';
import {
	isAddition,
	isInfinity,
	isMathConstant,
	isNumber,
	isOpposite,
	isRelation,
	isSubtraction
} from '../../guards';
import { toLatex } from '../../latex-generator';
import { toCustom } from '../../custom-generator';
import { transformAST, visitAST } from '../../visitor';
import { findUnknownFunctionCall, unknownFunctionMessage } from '../../parser/custom/tokenizer';
import { bareFunctionMessage, bareFunctionName } from './variable-argument';
import { lettersText } from './parameter-refusal';
import { readHypotheses, splitHypotheses } from '../../hypotheses';
import { containsValue } from '../../domain/algebra';
import { evaluateNodeToApproximatedNumber } from '../../eval/evaluate';

// =============================================================================
// Types
// =============================================================================

/** Le point lu après `en` : un nombre (arbre), ou un infini signé. */
export type LimitPoint =
	| { readonly kind: 'finite'; readonly node: MathNode }
	| { readonly kind: 'infinite'; readonly sign: 'positive' | 'negative' };

/** Un côté du point : `0⁻`, `0⁺`. */
export type LimitSide = 'left' | 'right';

/** Ce qui suit `en`, lu. */
export interface PointReading {
	readonly point: LimitPoint;
	readonly side: LimitSide | null;
	/** La lettre tapée devant le point (`en x=1`), sinon `null`. */
	readonly variable: string | null;
}

/** Ce qui suit `\lim` dans la formule : l'expression, ou `f(x)`, `u_n` (Atelier). */
export interface LimitBody {
	readonly latex: string;
	readonly text: string;
}

/** La limite à conclure, une fois la ligne lue. */
export interface LimitRequest {
	/** L'expression calculée (noms de l'Atelier déjà remplacés). */
	readonly ast: MathNode;
	/** La lettre du calcul. */
	readonly variable: string;
	/** La lettre écrite dans la formule (`t` pour f(t) = 1/t, rangée en x). */
	readonly letter: string;
	readonly point: LimitPoint;
	/** Le côté du calcul : tapé, ou imposé par un ensemble choisi (Atelier). */
	readonly side: LimitSide | null;
	/** Le côté TAPÉ, pour la phrase « n'est pas définie à droite de 0 ». */
	readonly typedSide: LimitSide | null;
	readonly body: LimitBody;
	/** Le nom d'une fonction citée seule (Atelier), sinon `null` : « l'expression ». */
	readonly subject: string | null;
}

/** Ce que `.limite` conclut. */
export type LimitConclusion =
	| {
			readonly kind: 'valeur';
			/** Un nombre exact ou un infini. */
			readonly value: MathNode;
			/** La réponse brute, en LaTeX : la valeur, et sa condition s'il y en a une. */
			readonly answer: string;
			/** La formule en texte : `lim x→1 (x^2-1)/(x-1) = 2`. */
			readonly output: string;
			/** La formule en LaTeX : `\lim\limits_{x\to 1} … = 2`. */
			readonly latex: string;
			/** Le côté que la ligne écrit sans qu'il ait été tapé (`ln x` en 0 : x → 0⁺). */
			readonly impliedSide: LimitSide | null;
	  }
	| {
			readonly kind: 'phrase';
			readonly output: string;
			/** La phrase en LaTeX ; absente pour « Je ne sais pas ». */
			readonly latex?: string;
			/** Les deux limites latérales que la phrase écrit (« à gauche −∞, à droite +∞ »). */
			readonly sides?: { readonly left: MathNode; readonly right: MathNode };
	  };

type Read<T> = ({ readonly ok: true } & T) | { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/** La lettre d'une expression sans lettre, et celle qu'on préfère (`.évaluer` fait de même). */
const DEFAULT_LETTER = 'x';

/** Un nom cité seul (`f`, `u_1`) : une fonction de la session, rangée en x. */
const NAME_ALONE = /^[A-Za-z](?:_\d+)?$/;

/** Le message d'une expression illisible, celui des autres commandes de l'Atelier. */
export const LIMIT_UNREADABLE =
	'Je n’ai pas su lire cette expression : vérifie les parenthèses et les signes.';

/**
 * Un opérande de fraction qui se lit seul, sans parenthèses : un nombre, une
 * lettre, une parenthèse, un appel (`sqrt(x+1)`), éventuellement à une
 * puissance (`(x-1)^2`, `e^x`, `x^(n+1)`).
 */
const POWER_ATOM =
	/^(?:\d+(?:\.\d+)?|[A-Za-zπ]|\([^()]*\)|[A-Za-z]+\([^()]*\))(?:\^(?:\d+|[A-Za-z]|\([^()]*\)))?$/;

const UNKNOWN_LIMIT = 'Je ne sais pas calculer cette limite.';

/** `∞`, `inf`, `\infty`, `infini`, signés ou non (sans signe : +∞, L3). */
const INFINITY_WRITING = /^([+-]?)(?:∞|inf|infini|\\infty)$/i;

/** `à droite` / `à gauche` (accents facultatifs), en fin de point. */
const SIDE_WORDS = /\s+(?:à|a)\s+(droite|gauche)$/i;

/** `0^+`, `0^{-}` : le côté en exposant. */
const SIDE_EXPONENT = /^(.+?)\s*\^\s*\{?\s*([+-])\s*\}?$/;

/** `0+`, `0-` : le côté collé APRÈS un point (jamais `-1`, signe en tête). */
const SIDE_SUFFIX = /^(.*[\w.)}])\s*([+-])$/;

/** `x=1`, `t = 2` : la lettre devant le point. */
const ASSIGNMENT = /^([A-Za-z])\s*=\s*(.+)$/;

// =============================================================================
// Fonctions
// =============================================================================

/** Couper `EXPR en POINT` ; l'expression ou le point absents : refus. */
export function splitLimitLine(
	typed: string
): Read<{ readonly expression: string; readonly point: string }> {
	const text = typed.trim();
	const split = /^(.*?)\s*(?:^|\s)en(?:\s+(.*))?$/s.exec(text);
	const expression = (split === null ? text : split[1]).trim();
	const point = split === null ? '' : (split[2] ?? '').trim();
	if (expression === '') {
		return { ok: false, message: 'Il manque l’expression : .limite 1/x en 0, par exemple.' };
	}
	if (point === '') {
		return {
			ok: false,
			message: `Il manque le point : .limite ${expression} en 0, par exemple.`
		};
	}
	// `en 0 avec x > 0`, `en 0 dans ]0;+∞[` : la condition devient le côté (V153)
	const assumed = pointUnderHypothesis(expression, point);
	if (!assumed.ok) return assumed;
	return { ok: true, expression, point: assumed.point };
}

/**
 * Le point d'une ligne qui précise le domaine : `0 avec x > 0`, `0 dans
 * ]0;+∞[` (V153, David, 2026-12-07). La condition, lue comme celle de
 * `.simplifier … avec` (`mathAST/hypotheses`), ne laisse à x qu'un côté du
 * point : le point s'écrit avec ce côté (`0 à droite`, comme `en 0+`). Des
 * deux côtés, la limite ordinaire ; d'aucun côté, un refus. Sans condition, le
 * point tel quel.
 */
function pointUnderHypothesis(expression: string, point: string): Read<{ readonly point: string }> {
	const split = splitHypotheses(point);
	if (split === null) return { ok: true, point };
	const reading = readLimitPoint(split.expression);
	if (!reading.ok) return reading;
	const letters = lettersOf(expression);
	const letter =
		reading.value.variable ??
		(letters.includes(DEFAULT_LETTER) || letters.length === 0
			? DEFAULT_LETTER
			: letters.length === 1
				? letters[0]
				: DEFAULT_LETTER);
	const read = readHypotheses(split, new Set([letter]));
	if (!read.ok) return read;
	const written = `« ${split.keyword} ${split.written} »`;
	// La condition ne vaut que sur la variable (revue : `avec y > 0` devenait x > 0) ;
	// une fonction de la session citée seule (`f`) est rangée en x (#905)
	const named = [...read.hypotheses.keys()];
	const own =
		named.length === 1 &&
		(named[0] === letter || (NAME_ALONE.test(expression.trim()) && named[0] === DEFAULT_LETTER));
	const domain = own ? read.hypotheses.get(named[0]) : undefined;
	if (domain === undefined) {
		return {
			ok: false,
			message: `${written} doit porter sur ${letter}, la variable de la limite.`
		};
	}
	const { point: at, side } = reading.value;
	const shown = pointTextOf(at, null);
	const nowhere = {
		ok: false as const,
		message: `${written} ne laisse aucune valeur de ${letter} près de ${shown} : la limite ne se cherche pas là.`
	};
	if (at.kind === 'infinite') {
		// Un grand nombre du bon signe : un ensemble borné de ce côté ne le contient pas
		return containsValue(domain, at.sign === 'positive' ? 1e12 : -1e12)
			? { ok: true, point: split.expression }
			: nowhere;
	}
	let value: number;
	try {
		value = evaluateNodeToApproximatedNumber(at.node);
	} catch {
		return { ok: true, point: split.expression };
	}
	const step = 1e-9 * Math.max(1, Math.abs(value));
	const leftIn = containsValue(domain, value - step);
	const rightIn = containsValue(domain, value + step);
	if (!leftIn && !rightIn) return nowhere;
	if ((side === 'left' && !leftIn) || (side === 'right' && !rightIn)) {
		return {
			ok: false,
			message: `${written} ne laisse aucune valeur de ${letter} ${side === 'left' ? 'à gauche' : 'à droite'} de ${shown}.`
		};
	}
	if (side !== null || (leftIn && rightIn)) return { ok: true, point: split.expression };
	return { ok: true, point: `${split.expression} ${leftIn ? 'à gauche' : 'à droite'}` };
}

/** Les lettres d'une expression tapée ; aucune si elle ne se lit pas. */
function lettersOf(expression: string): string[] {
	const ast = parse(expression).ast;
	return ast === undefined ? [] : [...getVariables(ast)];
}

/**
 * Le refus d'une expression tapée avant toute lecture : une fonction inconnue
 * (`foo(x)`), ou `ln x` sans parenthèses, qui se lisait l·n·x (« lim l n x =
 * 0 ») — refus, comme `.dériver` et les autres commandes (David, 2026-10-06).
 */
export function typedExpressionRefusal(typedExpression: string): string | null {
	const unknownCall = findUnknownFunctionCall(typedExpression);
	if (unknownCall !== null) return unknownFunctionMessage(unknownCall);
	const bare = bareFunctionName(typedExpression);
	return bare === null ? null : bareFunctionMessage(bare);
}

/**
 * Une équation ou une inéquation n'a pas de limite (Q-L2, David, 2026-11-30 :
 * `.limite x=2 en 0` répondait `lim x→0 x=2 = 0=2`).
 */
export function relationRefusal(ast: MathNode): string | null {
	let node = ast;
	while (node.type === 'delimiter') node = node.content;
	if (!isRelation(node)) return null;
	const kind = node.relation === '=' ? 'équation' : 'inéquation';
	return `On cherche la limite d’une expression, pas d’une ${kind}.`;
}

/** Le point où l'on calcule : le nombre, ou l'infini signé. */
export function limitApproach(point: LimitPoint): MathNode {
	return point.kind === 'infinite' ? infinity(point.sign) : point.node;
}

/** Ce qui suit `\lim` pour une expression tapée : elle-même, une somme entre parenthèses. */
export function expressionBody(expression: MathNode): LimitBody {
	return {
		latex: wrapLatex(expression, toLatex(withoutFractionParentheses(expression))),
		text: wrapText(expression, readableText(expression))
	};
}

/**
 * Conclure la limite : la valeur (avec la formule autour), ou la phrase
 * « Pas de limite … » / « Je ne sais pas … ».
 */
export function concludeLimit(request: LimitRequest): LimitConclusion {
	const { ast, variable, letter, point, body } = request;
	let side = request.side;
	const direction: LimitDirection = side ?? 'both';
	const approach = limitApproach(point);
	const engineResult = safeLimit(ast, variable, approach, direction);
	// V103 : une limite à paramètre que le moteur refuse alors qu'elle vaut la
	// même chose pour tout k (`x² + kx` en 0⁺ → 0)
	const parameters = limitParameters(ast, variable);
	const engineRefused =
		engineResult === null ||
		(engineResult.status !== 'does-not-exist' && knownValue(engineResult) === null);
	const everyParameter =
		parameters.length > 0 && engineRefused
			? limitForEveryParameter(ast, variable, approach, direction)
			: null;
	const result =
		everyParameter === null
			? engineResult
			: concludedResult(everyParameter, variable, approach, direction, engineResult?.definedSide);
	const unknown: LimitConclusion = { kind: 'phrase', output: unknownLimit(ast, variable) };
	if (result === null) return unknown;

	if (result.status === 'does-not-exist') return noLimit(request, result);
	const value = knownValue(result);
	if (value === null) return unknown;
	// V103 : la condition sur les lettres qui rend la limite vraie (« 1/k, pour
	// k ≠ 0 ») ; une condition qu'on ne sait pas écrire fait refuser
	const condition =
		parameters.length > 0
			? limitParameterCondition(ast, variable, approach, direction, value)
			: ({ kind: 'always' } as const);
	if (condition === null) return unknown;
	// R1 : sans côté tapé, une fonction définie d'un seul côté (ln x en 0) l'écrit : x → 0⁺
	const impliedSide = side === null ? (result.definedSide ?? null) : null;
	if (impliedSide !== null) side = impliedSide;

	// La virgule en texte : la virgule décimale lirait `0,5,` comme une liste
	const conditionLatex =
		condition.kind === 'when' ? `\\text{,}\\quad\\text{pour }${condition.latex}` : '';
	const conditionText = condition.kind === 'when' ? `, pour ${condition.text}` : '';
	const answer = `${toLatex(value)}${conditionLatex}`;
	return {
		kind: 'valeur',
		value,
		answer,
		output: `lim ${letter}→${pointTextOf(point, side)} ${body.text} = ${valueText(value)}${conditionText}`,
		latex: `\\lim\\limits_{${letter}\\to ${pointLatexOf(point, side)}} ${body.latex} = ${answer}`,
		impliedSide
	};
}

/** Lire le point tapé après `en` : côté, lettre, infini ou nombre. */
export function readLimitPoint(
	typed: string,
	/** Les noms de l'Atelier remplacés par leurs valeurs (`en a`) ; `null` si illisible. */
	substitute: (text: string) => string | null = (text) => text
): Read<{ readonly value: PointReading; readonly pointText: string }> {
	// Le point tel que tapé, côté compris, sans la lettre (`x=0+` → `0+`)
	const shownPoint = typed.replace(/^[A-Za-z]\s*=\s*/, '');
	let rest = typed;
	let side: 'left' | 'right' | null = null;
	const words = SIDE_WORDS.exec(rest);
	if (words !== null) {
		side = words[1].toLowerCase() === 'droite' ? 'right' : 'left';
		rest = rest.slice(0, words.index).trim();
	}
	let variable: string | null = null;
	const assignment = ASSIGNMENT.exec(rest);
	if (assignment !== null) {
		variable = assignment[1];
		rest = assignment[2].trim();
	}
	const infinite = INFINITY_WRITING.exec(rest.replace(/\s/g, ''));
	if (infinite !== null) {
		if (side !== null) {
			return {
				ok: false,
				message: `À l'infini, pas de côté à préciser : .limite 1/x en ${infinite[1] === '-' ? '-' : '+'}∞.`
			};
		}
		const sign = infinite[1] === '-' ? 'negative' : 'positive';
		return {
			ok: true,
			value: { point: { kind: 'infinite', sign }, side: null, variable },
			pointText: shownPoint
		};
	}
	if (side === null) {
		const signed = SIDE_EXPONENT.exec(rest) ?? SIDE_SUFFIX.exec(rest);
		if (signed !== null) {
			side = signed[2] === '+' ? 'right' : 'left';
			rest = signed[1].trim();
		}
	}
	const invalid = {
		ok: false as const,
		message: `Je n'ai pas su lire le point « ${typed} » : écris un nombre, +∞ ou -∞ (.limite 1/x en 0+, par exemple).`
	};
	if (INFINITY_WRITING.test(rest.replace(/\s/g, ''))) {
		return {
			ok: false,
			message: `À l'infini, pas de côté à préciser : .limite 1/x en +∞.`
		};
	}
	const substituted = substitute(rest);
	// Une valeur de l'atelier (`en a`) arrive remplacée entre parenthèses, `(2)`
	let node = substituted === null ? undefined : parse(substituted).ast;
	while (node?.type === 'delimiter') node = node.content;
	if (node === undefined || getVariables(node).size > 0) return invalid;
	// `1/2` tapé en ligne s'écrit en fraction (`\frac{1}{2}`, pas `1 / 2`)
	node = transformAST(node, {
		leaveDivision: (n) => {
			const fraction = { ...n, displayStyle: 'fraction' as const };
			// `-1/2` se lit (−1)/2 : écrit −½, le signe devant la fraction
			if (isOpposite(n.numerator)) return opposite({ ...fraction, numerator: n.numerator.operand });
			if (isNumber(n.numerator) && n.numerator.value.startsWith('-')) {
				return opposite({ ...fraction, numerator: number(n.numerator.value.slice(1)) });
			}
			return fraction;
		}
	});
	return {
		ok: true,
		value: { point: { kind: 'finite', node }, side, variable },
		pointText: shownPoint
	};
}

/**
 * La lettre de l'expression (comme `.évaluer`) : tapée (`en t=1`), sinon x
 * s'il apparaît, sinon la seule lettre, sinon x. Plusieurs lettres sans x :
 * la variable s'écrit après « en ».
 */
export function limitLetter(
	ast: MathNode,
	typed: string | null,
	pointText: string,
	typedExpression: string
): Read<{ readonly letter: string }> {
	const letters = [...getVariables(ast)].sort();
	// La lettre tapée (`en x=0`) absente d'une expression qui en a d'autres :
	// la limite rendrait l'expression elle-même (`f(t)` → 1/t), refus
	if (typed !== null && letters.length > 0 && !letters.includes(typed)) {
		const own = letters.includes(DEFAULT_LETTER) ? DEFAULT_LETTER : letters[letters.length - 1];
		return {
			ok: false,
			message: `L'expression s'écrit avec ${own} : .limite ${typedExpression} en ${own}=${pointText}.`
		};
	}
	if (typed !== null) return { ok: true, letter: typed };
	if (letters.includes(DEFAULT_LETTER) || letters.length === 0) {
		return { ok: true, letter: DEFAULT_LETTER };
	}
	if (letters.length === 1) return { ok: true, letter: letters[0] };
	const listed = letters.map((l) => `« ${l} »`).join(', ');
	const last = letters[letters.length - 1];
	return {
		ok: false,
		message: `Plusieurs lettres (${listed}) : écris la variable après « en », par exemple « .limite … en ${last}=${pointText} ».`
	};
}

/**
 * « Je ne sais pas » : une lettre autre que la variable (k, λ) peut en être
 * la cause — le moteur ne devine plus son signe (e^{−kx} en +∞ rendait +∞,
 * chantier limites-parametres) ; on la nomme.
 */
function unknownLimit(ast: MathNode, variable: string): string {
	const parameters = [...getVariables(ast)].filter((name) => name !== variable).sort();
	if (parameters.length === 0) return UNKNOWN_LIMIT;
	return `Je ne sais pas calculer cette limite : elle peut dépendre du signe de ${lettersText(parameters)}.`;
}

/** Une limite trouvée hors du moteur (`limitForEveryParameter`), écrite comme les siennes. */
function concludedResult(
	value: MathNode,
	variable: string,
	approach: MathNode,
	direction: LimitDirection,
	definedSide: 'left' | 'right' | undefined
): LimitResult {
	const result: LimitResult = {
		variable,
		approach,
		direction,
		status: isInfinity(value) ? 'infinite' : 'exact',
		value,
		indeterminateForm: 'none',
		technique: 'linearity',
		steps: []
	};
	// L118 : le côté de définition vu par le moteur, qui a renoncé au calcul
	// (x ln x + kx en 0, défini à droite seulement) — la ligne écrit x → 0⁺
	return definedSide === undefined ? result : { ...result, definedSide };
}

/** `evaluateLimit` sans exception : `null` quand le moteur renonce. */
export function safeLimit(
	ast: MathNode,
	variable: string,
	approach: MathNode,
	direction: LimitDirection
): LimitResult | null {
	try {
		return evaluateLimit(ast, variable, approach, direction);
	} catch (error) {
		if (error instanceof LimitError) return null;
		throw error;
	}
}

/**
 * La valeur d'une limite que le moteur a CONCLUE, en écriture exacte, sinon
 * `null` : indéterminée, non supportée, approchée — ou un nombre à virgule
 * flottante qu'aucune écriture exacte ne reconnaît (L5).
 */
export function knownValue(result: LimitResult): MathNode | null {
	if (result.status !== 'exact' && result.status !== 'infinite') return null;
	if (result.value === null || looksApproximate(result.value)) return null;
	return withEuler(result.value);
}

/** Un nombre décimal à plus de 6 chiffres après la virgule : un flottant, pas une valeur exacte. */
function looksApproximate(value: MathNode): boolean {
	let approximate = false;
	visitAST(value, {
		enterNumber: (node) => {
			if (/\.\d{7,}/.test(node.value)) approximate = true;
		}
	});
	return approximate;
}

/** `exp(1)` → `e`, `exp(u)` → `e^u` : l'écriture du lycée. */
function withEuler(value: MathNode): MathNode {
	return transformAST(value, {
		leaveFunction: (node) => {
			if (node.name !== 'exp' || node.args.length !== 1) return undefined;
			const [argument] = node.args;
			return isNumber(argument) && Number(argument.value) === 1
				? mathConstant('euler')
				: power(mathConstant('euler'), argument);
		}
	});
}

/**
 * Le moteur conclut « pas de limite ». La raison qu'il donne : hors du
 * domaine (R2, « l'expression n'est pas définie au voisinage de -1 » ; avec
 * un côté tapé, Q1, « … à droite de 0 »), oscillation (R3) ; sinon L4, les deux
 * limites latérales quand il les connaît (« à gauche −∞, à droite +∞ »), sinon
 * la conclusion seule.
 */
function noLimit(request: LimitRequest, result: LimitResult): LimitConclusion {
	const { ast, variable, point, side, typedSide, subject } = request;
	const approach = limitApproach(point);
	const atLatex = pointLatexOf(point, side);
	const atText = pointTextOf(point, side);
	const who = subject ?? "l'expression";
	// Le nom d'une fonction s'écrit en mathématiques (`f_1`), hors de `\text`
	const clause = (words: string): string =>
		subject === null
			? `\\text{ : l'expression ${words}}`
			: `\\text{ : } ${subject.replace(/_(\d{2,})/, '_{$1}')} \\text{ ${words}}`;
	// Q1 (David, 2026-10-14) : la raison s'écrit aussi avec un côté tapé ;
	// hors du domaine, elle dit alors de quel côté (« à droite de 0 »)
	const reason = result.noLimitReason;
	if (reason === 'outside-domain' && typedSide !== null) {
		const where = typedSide === 'right' ? 'à droite de' : 'à gauche de';
		return {
			kind: 'phrase',
			output: `Pas de limite en ${atText} : ${who} n'est pas définie ${where} ${pointTextOf(point, null)}.`,
			latex: `\\text{Pas de limite en } ${atLatex} ${clause(`n'est pas définie ${where} `)} ${pointLatexOf(point, null)}`
		};
	}
	if (reason === 'outside-domain') {
		return {
			kind: 'phrase',
			output: `Pas de limite en ${atText} : ${who} n'est pas définie au voisinage de ${atText}.`,
			latex: `\\text{Pas de limite en } ${atLatex} ${clause("n'est pas définie au voisinage de ")} ${atLatex}`
		};
	}
	if (reason === 'oscillation') {
		return {
			kind: 'phrase',
			output: `Pas de limite en ${atText} : ${who} oscille sans se rapprocher d'aucune valeur.`,
			latex: `\\text{Pas de limite en } ${atLatex} ${clause("oscille sans se rapprocher d'aucune valeur")}`
		};
	}
	// Un côté tapé : sa conclusion seule ; sinon les deux côtés (L4)
	const sides = point.kind === 'finite' && side === null;
	const left = sides ? safeLimit(ast, variable, approach, 'left') : null;
	const right = sides ? safeLimit(ast, variable, approach, 'right') : null;
	const leftValue = left === null ? null : knownValue(left);
	const rightValue = right === null ? null : knownValue(right);
	if (leftValue === null || rightValue === null) {
		return {
			kind: 'phrase',
			output: `Pas de limite en ${atText}.`,
			latex: `\\text{Pas de limite en } ${atLatex}`
		};
	}
	return {
		kind: 'phrase',
		output: `Pas de limite en ${atText} : à gauche ${valueText(leftValue)}, à droite ${valueText(rightValue)}.`,
		latex: `\\text{Pas de limite en } ${atLatex} \\text{ : à gauche } ${toLatex(leftValue)} \\text{, à droite } ${toLatex(rightValue)}`,
		sides: { left: leftValue, right: rightValue }
	};
}

/**
 * `(x^2-1)/(x-1)` : les parenthèses tapées pour la barre de fraction ne
 * s'écrivent pas dans `\dfrac{x^2-1}{x-1}`.
 */
function withoutFractionParentheses(node: MathNode): MathNode {
	const bare = (n: MathNode): MathNode =>
		n.type === 'delimiter' && n.semantic === 'grouping' ? n.content : n;
	return transformAST(node, {
		leaveDivision: (n) => ({ ...n, numerator: bare(n.numerator), denominator: bare(n.denominator) })
	});
}

/** Une somme après `\lim` se met entre parenthèses : `\lim (t^2 + 1)`. */
function wrapLatex(node: MathNode, latex: string): string {
	return isAddition(node) || isSubtraction(node) ? `\\left(${latex}\\right)` : latex;
}

function wrapText(node: MathNode, text: string): string {
	return isAddition(node) || isSubtraction(node) ? `(${text})` : text;
}

/**
 * Le point en indice de `\lim` : `0^+`, `+\infty`, `\frac{1}{2}`. Avec un
 * côté, un point qui n'est pas un nombre seul se met entre accolades, en
 * petite fraction : `{\tfrac{3}{4}}^-` (`\frac34^-` se lirait 3/4⁻).
 */
export function pointLatexOf(point: LimitPoint, side: LimitSide | null): string {
	if (point.kind === 'infinite') return point.sign === 'positive' ? '+\\infty' : '-\\infty';
	const latex = toLatex(point.node);
	if (side === null) return latex.replace(/\\dfrac/g, '\\frac');
	const mark = side === 'right' ? '+' : '-';
	return isPlainPoint(point.node)
		? `${latex}^${mark}`
		: `{${latex.replace(/\\dfrac/g, '\\tfrac')}}^${mark}`;
}

/** Le point dans le texte de la ligne : `0+`, `+∞`. */
export function pointTextOf(point: LimitPoint, side: LimitSide | null): string {
	if (point.kind === 'infinite') return point.sign === 'positive' ? '+∞' : '-∞';
	const text = withPiSymbol(toCustom(point.node));
	return side === null ? text : `${text}${side === 'right' ? '+' : '-'}`;
}

/** Un nombre ou une constante, signés : `0^+`, `-1^+`, `\pi^+` sans accolades. */
function isPlainPoint(node: MathNode): boolean {
	const bare = isOpposite(node) ? node.operand : node;
	return isNumber(bare) || isMathConstant(bare);
}

/** Le texte de la ligne écrit π, pas `\pi`. */
export function withPiSymbol(text: string): string {
	return text.replace(/\\pi(?![A-Za-z])/g, 'π');
}

/** Une valeur dans le texte de la ligne : `+∞`, `-∞`, sinon son écriture. */
function valueText(value: MathNode): string {
	if (isInfinity(value)) return value.sign === 'positive' ? '+∞' : '-∞';
	return withPiSymbol(readableText(value));
}

/**
 * Le texte d'une expression, lisible à l'export : une division en `/`
 * (`toCustom` écrit `:/` une division en ligne, `e^{1:/x}`), un exposant de
 * plus d'un caractère entre parenthèses (`e^(1/x)`, `e^(-x)`).
 */
export function readableText(node: MathNode): string {
	const fractions = transformAST(node, {
		leaveDivision: (n) => ({ ...n, displayStyle: 'fraction' as const })
	});
	let text = toCustom(fractions);
	// Des accolades les plus intérieures vers l'extérieur : `e^{2x}` → `e^(2x)`,
	// `{e^x}/{x^2}` → `e^x/x^2`, `1/{2x}` → `1/(2x)`
	for (let previous = ''; previous !== text;) {
		previous = text;
		text = text.replace(/\^\{([^{}]*)\}/g, (_whole, exponent: string) =>
			exponent.length === 1 ? `^${exponent}` : `^(${exponent})`
		);
		text = text.replace(/\{([^{}]*)\}/g, (_whole, operand: string) =>
			POWER_ATOM.test(operand) ? operand : `(${operand})`
		);
	}
	return text;
}
