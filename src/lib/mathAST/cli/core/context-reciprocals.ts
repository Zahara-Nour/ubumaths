/**
 * La réciproque des fonctions de l'appelant, lue dans une ligne (ADR 0048 ;
 * registre-reference, étape C, PR C6b) : ce que l'Atelier faisait à la main avant
 * d'appeler le registre (`atelier/reciprocal.ts`, `expandReciprocals`), et que
 * `pnpm math` et la calculatrice n'avaient pas.
 *
 * - `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'appelant : écrits `f^{-1}`, la
 *   forme que les parseurs lisent comme la réciproque (`isInverse`) ;
 * - `f⁻¹(5)`, `f⁻¹` : remplacés par la formule de la réciproque, calculée par
 *   l'appelant quand la ligne la cite (`context.reciprocals`) ;
 * - les refus : f sans réciproque (le refus de `.reciprocal f`), une image hors
 *   de l'ensemble de départ de f⁻¹, `f⁻¹(x) = …` (elle ne se définit pas), un
 *   nom à indice ;
 * - l'ensemble sur lequel une commande étudie une ligne qui cite `f⁻¹` ;
 * - `.reciprocal f [sur I]` d'une fonction de l'appelant, avec son ensemble.
 *
 * @module mathAST/cli/core/context-reciprocals
 */

import type { MathNode } from '../../types';
import type { Domain } from '../../domain/types';
import type { RenderedStep } from '../../common/step-renderer-base';
import type { CalculationContext, ContextReciprocal } from './calculation-context';
import type { ErrorCode } from '../types';
import type { CitedSet, ComposedCondition } from './context-sets';
import { affinePreimage, outsideIntervalMessage } from './context-sets';
import { containsValue, intersect } from '../../domain/algebra';
import { getVariables, substitute } from '../../eval/substitute';
import { substituteFunction } from '../../eval/function-bindings';
import { computeNumericValueOrInfinity } from '../../eval/numeric-value';
import { toCustom } from '../../custom-generator';
import { mapNode } from '../../transforms';
import { visitAST } from '../../visitor';
import { isFunction } from '../../guards';
import { parse } from './pipeline';
import { createEvalState } from './eval-state';
import { intervalWord } from './interval-words';
import { reciprocalLineParts, reciprocalLineRefusal } from './reciprocal-answer';

// =============================================================================
// Types
// =============================================================================

/** Un refus, et son code : `NOT_BIJECTIVE` quand le message cite des formules en `$…$`. */
export interface ReciprocalRefusal {
	readonly message: string;
	readonly code: ErrorCode;
}

/** Ce que l'étude d'une commande a besoin de savoir des réciproques de l'appelant. */
export interface ReciprocalLookup {
	/** `name` est-il une fonction de l'appelant (qui a donc une réciproque à calculer) ? */
	readonly isFunction: (name: string) => boolean;
	/** L'ensemble de départ de la réciproque de `base`, ou `null` (ℝ, ou pas de réciproque). */
	readonly departureOf: (base: string) => Domain | null;
	/** L'arbre d'une expression écrite, ou `null`. */
	readonly parse: (written: string) => MathNode | null;
}

/** Ce que répond `.reciprocal f [sur I]` pour une fonction de l'appelant. */
export type CallerReciprocal =
	| { readonly ok: false; readonly refusal: ReciprocalRefusal }
	| {
			readonly ok: true;
			readonly output: string;
			readonly answer: string;
			readonly steps: readonly RenderedStep[];
			readonly note?: string;
			/** La fonction dont l'outil peut poser la carte `f⁻¹`, et l'intervalle tapé. */
			readonly reciprocal: { readonly base: string; readonly on?: string };
	  };

// =============================================================================
// Constantes
// =============================================================================

/** Le refus de réciproque qui cite des formules (`$f^{-1}(x) = \sqrt{x}$`) : l'outil les compose. */
export const NOT_BIJECTIVE = 'NOT_BIJECTIVE' satisfies ErrorCode;

/** La lettre dans laquelle le contexte porte la formule d'une fonction. */
const INTERNAL_LETTER = 'x';

/**
 * `f^-1`, `f^{-1}`, `f^(-1)`, `f⁻¹` écrits après un nom. Pas `f^-12` ; pas
 * `f(x)^-1`, qui est bien 1/f(x).
 */
const INVERSE_NOTATION =
	/(?<![A-Za-z_\\])([A-Za-z](?:_\d+)?)\s*(?:\^\s*(?:\{\s*-\s*1\s*\}|\(\s*-\s*1\s*\)|-\s*1(?![\d.,]))|⁻¹)/g;

/** `f^{-1}`, la forme rangée (`reciprocalsWritten`), suivie de son argument s'il y en a un. */
const INVERSE_CALL = /(?<![A-Za-z_\\])([A-Za-z](?:_\d+)?)\^\{-1\}(?:\(([^()]*)\))?/g;

/** `f^{-1}(x) = …` : une réciproque en membre de gauche. */
const INVERSE_DEFINED = /^\s*([A-Za-z](?:_\d+)?)\^\{-1\}\s*\(\s*[A-Za-z]\s*\)\s*=/;

/** `f^{-1}'` : la dérivée d'une réciproque, écrite avec une apostrophe. */
const INVERSE_DERIVED = /(?<![A-Za-z_\\])([A-Za-z])\^\{-1\}\s*['′’]/;

/** `f`, `f(x)`, `f'` : la cible de `.reciprocal` quand c'est un nom. */
const TARGET = /^([A-Za-z](?:_\d+)?'*)\s*(?:\(\s*[A-Za-z]\s*\))?$/;

/** Une lettre latine, un indice éventuel : la forme d'un nom d'objet. */
const NAME_SHAPE = /^[A-Za-z](?:_\d+)?$/;

/** Les lettres qu'aucun objet ne porte (variables et constantes). */
const RESERVED_NAMES: ReadonlySet<string> = new Set(['x', 'y', 'n', 'e', 'pi', 'i']);

// =============================================================================
// Fonctions
// =============================================================================

/** `name` est-il une fonction de l'appelant ? */
function isCallerFunction(context: CalculationContext, name: string): boolean {
	return context.names.get(name) === 'function';
}

function parsed(text: string, context: CalculationContext): MathNode | null {
	if (text.trim() === '') return null;
	const state = createEvalState();
	for (const [name, kind] of context.names) {
		if (kind === 'function' || kind === 'sequence') state.functionNames.add(name);
	}
	return parse(text, { evalState: state }).ast ?? null;
}

function refusalOf(entry: ContextReciprocal & { readonly ok: false }): ReciprocalRefusal {
	return {
		message: entry.message,
		code: entry.formulas === true ? NOT_BIJECTIVE : 'INPUT_REFUSED'
	};
}

/**
 * La saisie où `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'appelant sont écrits
 * `f^{-1}` : la forme que les parseurs lisent comme la RÉCIPROQUE de f
 * (`isInverse`), remplacée à la volée comme `f'` (décision (1) de David,
 * 2026-10-13). Ailleurs (`x^-1`, `a^-1` avec a une valeur), rien ne change : une
 * puissance.
 *
 * @param isCallerFunction - `name` est-il une fonction de l'appelant ?
 */
export function reciprocalsWritten(
	text: string,
	isCallerFunction: (name: string) => boolean
): string {
	// Pas un nom à indice : les parseurs lisent `f_1^{-1}` comme une puissance
	// (refusé par `citedReciprocalRefusal`)
	return text.replace(INVERSE_NOTATION, (whole, name: string) =>
		isCallerFunction(name) && !name.includes('_') ? `${name}^{-1}` : whole
	);
}

/** `reciprocalsWritten`, d'après le contexte de calcul. */
export function reciprocalsWrittenIn(text: string, context: CalculationContext): string {
	return reciprocalsWritten(text, (name) => isCallerFunction(context, name));
}

/** La fonction dont le texte ENTIER désigne la réciproque (`f^{-1}`, `f⁻¹(x)`), ou `null`. */
export function typedReciprocalBase(text: string): string | null {
	const match = new RegExp(`^${INVERSE_NOTATION.source}\\s*(?:\\(\\s*[A-Za-z]\\s*\\))?$`).exec(
		text.trim()
	);
	return match === null ? null : match[1];
}

/** La saisie (déjà passée par `reciprocalsWritten`) cite-t-elle une réciproque ? */
export function citesReciprocal(
	text: string,
	isCallerFunction: (name: string) => boolean
): boolean {
	return [...text.matchAll(INVERSE_CALL)].some(([, name]) => isCallerFunction(name));
}

/** Les réciproques citées, avec leur argument (`null` : `f⁻¹` seule), lues dans le TEXTE. */
function inverseCalls(
	text: string,
	isCallerFunction: (name: string) => boolean
): { readonly base: string; readonly argument: string | null; readonly written: string }[] {
	return [...text.matchAll(INVERSE_CALL)]
		.filter(([, name]) => isCallerFunction(name))
		.map(([written, base, argument]) => ({ base, argument: argument ?? null, written }));
}

/**
 * Les réciproques citées et leur argument, lus sur l'ARBRE (`isInverse`) :
 * `f⁻¹((-1))`, `f^-1 (-1)`, `f⁻¹(g(2))`, `f^{-1}\\left(-1\\right)` échappaient
 * à une regex. Saisie illisible (l'argument d'une commande, avec ses mots-clés) :
 * la regex, en repli.
 */
function inverseArguments(
	text: string,
	context: CalculationContext
): {
	readonly base: string;
	readonly argument: MathNode | null;
	readonly written: string | null;
}[] {
	const ast = parsed(text, context);
	if (ast === null) {
		return inverseCalls(text, (name) => isCallerFunction(context, name)).map(
			({ base, argument }) => ({
				base,
				argument: argument === null ? null : parsed(argument, context),
				written: argument
			})
		);
	}
	const found: { base: string; argument: MathNode | null; written: string | null }[] = [];
	visitAST(ast, {
		enterFunction: (node) => {
			if (node.isInverse !== true || !isCallerFunction(context, node.name)) return;
			// Un seul argument se juge : `s⁻¹(0,25)` tapé avec la virgule se lit ici à deux
			// arguments (0 et 25) — la porte du registre le rejuge sur la ligne au point
			const argument = node.args.length === 1 ? node.args[0] : undefined;
			found.push({
				base: node.name,
				argument: argument ?? null,
				written: argument === undefined ? null : toCustom(argument)
			});
		}
	});
	return found;
}

/** La valeur d'un argument sans lettre libre (`5`, `a + 1`, `p(4)`, `p⁻¹(1)`), ou `null`. */
function constantOf(node: MathNode, context: CalculationContext): number | null {
	const expanded = reciprocalsReplaced(node, context);
	if (!expanded.ok) return null;
	let tree = expanded.ast;
	try {
		tree = substituteFunction(tree, context.functions);
	} catch {
		return null;
	}
	tree = substitute(tree, Object.fromEntries(context.values));
	if (getVariables(tree).size > 0) return null;
	const value = computeNumericValueOrInfinity(tree);
	return value !== null && Number.isFinite(value) ? value : null;
}

/**
 * Le refus d'une saisie qui cite `f⁻¹`, ou `null` : un nom à indice ; `f⁻¹'` ; f sans
 * réciproque → le refus de `.reciprocal f` (formules comprises) ; `f⁻¹(5)` hors
 * de l'ensemble de départ → le refus de `f(5)` hors de l'ensemble de f.
 *
 * @param text - La saisie, déjà passée par `reciprocalsWritten`
 * @param definition - Une ligne de calcul : `f⁻¹(x) = 5x` ne définit rien, comme
 *   `f'(x) = 3x` — sans ce refus, la ligne partait en égalité à tester
 */
export function citedReciprocalRefusal(
	text: string,
	context: CalculationContext,
	definition = false
): ReciprocalRefusal | null {
	if (context.reciprocals === undefined || !/\^|⁻¹/.test(text)) return null;
	for (const [, name] of text.matchAll(INVERSE_NOTATION)) {
		if (!name.includes('_') || !isCallerFunction(context, name)) continue;
		return {
			message: `${name}⁻¹ ne se cite pas encore dans Calcul (nom à indice) : utilise .réciproque ${name} et sa carte.`,
			code: 'INPUT_REFUSED'
		};
	}
	// `f⁻¹'(2)` : aucun parseur ne lit la dérivée d'une réciproque écrite ainsi
	const derived = INVERSE_DERIVED.exec(text);
	if (derived !== null && isCallerFunction(context, derived[1])) {
		const base = derived[1];
		return {
			message: `La dérivée de ${base}⁻¹ ne s'écrit pas ainsi : tape .dériver ${base}^{-1}.`,
			code: 'INPUT_REFUSED'
		};
	}
	if (definition) {
		const defined = INVERSE_DEFINED.exec(text);
		if (defined !== null && isCallerFunction(context, defined[1])) {
			const base = defined[1];
			return {
				message: `${base}⁻¹ est la réciproque de ${base} : elle se calcule, elle ne se définit pas. Pour l'obtenir : .réciproque ${base}`,
				code: 'INPUT_REFUSED'
			};
		}
	}
	if (!text.includes('^{-1}')) return null;
	for (const { base, argument, written } of inverseArguments(text, context)) {
		const entry = context.reciprocals(base);
		if (!entry.ok) return refusalOf(entry);
		if (entry.departure === null || argument === null || written === null) continue;
		const value = constantOf(argument, context);
		if (value === null || containsValue(entry.departure, value)) continue;
		return {
			message: outsideIntervalMessage(`${base}⁻¹`, written.trim(), entry.departure),
			code: 'INPUT_REFUSED'
		};
	}
	return null;
}

/**
 * Un arbre, ses réciproques remplacées par leur formule : `f⁻¹` seule désigne la
 * fonction, `f⁻¹(5)` sa valeur en 5. Recalculée à chaque lecture, comme `f'`.
 *
 * ⚠️ De l'INTÉRIEUR vers l'extérieur (`mapNode` est ascendant) : l'argument est
 * déjà remplacé quand la réciproque qui le contient l'est (`p⁻¹(c⁻¹(4))`).
 */
export function reciprocalsReplaced(
	ast: MathNode,
	context: CalculationContext
):
	| { readonly ok: true; readonly ast: MathNode; readonly replaced: boolean }
	| { readonly ok: false; readonly refusal: ReciprocalRefusal } {
	const reciprocals = context.reciprocals;
	if (reciprocals === undefined) return { ok: true, ast, replaced: false };
	let refusal: ReciprocalRefusal | null = null;
	let replaced = false;
	const read = mapNode(ast, (node) => {
		if (!isFunction(node) || node.isInverse !== true || !isCallerFunction(context, node.name)) {
			return node;
		}
		const entry = reciprocals(node.name);
		if (!entry.ok) {
			refusal ??= refusalOf(entry);
			return node;
		}
		replaced = true;
		if (node.args.length === 0) return entry.formula;
		const at = substitute(entry.formula, { [INTERNAL_LETTER]: node.args[0] }, { maxIterations: 1 });
		// Entre parenthèses : `2f⁻¹(5)` s'écrivait `2{5-3}/2`, illisible au moteur
		const grouped: MathNode = {
			type: 'delimiter',
			delimiters: 'parentheses',
			content: at,
			semantic: 'grouping'
		};
		return grouped;
	});
	return refusal === null ? { ok: true, ast: read, replaced } : { ok: false, refusal };
}

/**
 * L'ensemble sur lequel `.variations` et `.solve` étudient une saisie qui cite
 * `f⁻¹` : l'ensemble de départ de f⁻¹ (√(x + 2) → [0 ; +∞[), croisé avec celui
 * des autres fonctions citées (`others`, lu sur la saisie SANS `f⁻¹`, où le `f`
 * de `f⁻¹` n'a rien à faire). `f⁻¹(x²)` : refus `composed`, comme `f(x²)`.
 */
export function citedReciprocalSet(
	lookup: ReciprocalLookup,
	typed: string,
	variable: string,
	others: (typed: string) => CitedSet | null
): CitedSet | null {
	const calls = inverseCalls(typed, lookup.isFunction);
	if (calls.length === 0) return others(typed);
	let cited = others(
		typed.replace(INVERSE_CALL, (written, name: string) =>
			lookup.isFunction(name) ? '(0)' : written
		)
	);
	if (cited?.kind === 'composed') return cited;
	const unknown = new RegExp(`(?<![A-Za-z_\\\\])${variable}(?![A-Za-z_0-9])`);
	for (const { base, argument, written } of calls) {
		const name = `${base}⁻¹`;
		const composed = argument !== null && argument.trim() !== variable;
		if (composed && !unknown.test(argument)) continue;
		const departure = lookup.departureOf(base);
		if (departure === null) continue;
		// `f⁻¹(2x)` : comme `f(2x)` (chantier composees), x tel que 2x soit au départ
		let within = departure;
		const conditions: ComposedCondition[] = [];
		if (composed) {
			const node = lookup.parse(argument);
			const preimage = node === null ? null : affinePreimage(node, variable, departure);
			const call = written.replace(`${base}^{-1}`, name);
			if (preimage === null) {
				return { kind: 'composed', call, name, argument: argument.trim(), set: departure };
			}
			within = preimage;
			conditions.push({ argument: argument.trim(), set: departure, within });
		}
		cited =
			cited === null
				? { kind: 'restricted', domain: within, name, conditions }
				: {
						...cited,
						domain: intersect(cited.domain, within),
						conditions: [...cited.conditions, ...conditions]
					};
	}
	return cited;
}

/** La lecture des réciproques d'après le contexte de calcul. */
export function reciprocalLookupOf(context: CalculationContext): ReciprocalLookup {
	return {
		isFunction: (name) => isCallerFunction(context, name),
		departureOf: (base) => {
			const entry = context.reciprocals?.(base);
			return entry?.ok === true ? entry.departure : null;
		},
		parse: (written) => parsed(written, context)
	};
}

/**
 * `.reciprocal EXPR [sur I]` d'une expression qui cite `f⁻¹` (`p⁻¹(x) + 1`) : la
 * ligne où chaque réciproque est remplacée par sa formule, ou le refus (f sans
 * réciproque). L'intervalle n'est pas touché. Sans `f⁻¹`, la ligne telle quelle.
 */
export function reciprocalExpressionRead(
	typed: string,
	context: CalculationContext
):
	| { readonly ok: true; readonly text: string }
	| { readonly ok: false; readonly refusal: ReciprocalRefusal } {
	const unchanged = { ok: true as const, text: typed };
	if (context.reciprocals === undefined || !typed.includes('^{-1}')) return unchanged;
	const word = intervalWord(typed.trim(), 'detect');
	const body = (word === null ? typed : word.before).trim();
	const refusal = citedReciprocalRefusal(body, context);
	if (refusal !== null) return { ok: false, refusal };
	const ast = parsed(body, context);
	if (ast === null) return unchanged;
	const replaced = reciprocalsReplaced(ast, context);
	if (!replaced.ok) return { ok: false, refusal: replaced.refusal };
	if (!replaced.replaced) return unchanged;
	if (word === null) return { ok: true, text: toCustom(replaced.ast) };
	// Le mot tapé (« sur » ou « pour ») : ils ne lisent pas la même chose après eux
	const head = typed.trim().endsWith(word.after)
		? typed.trim().slice(0, typed.trim().length - word.after.length)
		: '';
	const keyword = /pour\W*$/.test(head) ? 'pour' : 'sur';
	return { ok: true, text: `${toCustom(replaced.ast)} ${keyword} ${word.after}` };
}

/**
 * `.reciprocal f [sur I]` quand la cible est un NOM : une fonction de l'appelant
 * (sa réciproque, sur l'intervalle tapé croisé avec son ensemble), un autre
 * objet ou un nom que personne ne porte (le refus). `null` : une expression, la
 * commande suit son cours.
 */
export function reciprocalOfCallerFunction(
	typed: string,
	context: CalculationContext
): CallerReciprocal | null {
	const reciprocals = context.reciprocals;
	if (reciprocals === undefined) return null;
	const refused = (message: string): CallerReciprocal => ({
		ok: false,
		refusal: { message, code: 'INPUT_REFUSED' }
	});
	// `sur I`, ou `avec` / `dans`, lus comme `sur` (V154)
	const parts = reciprocalLineParts(typed);
	if (!parts.ok) return refused(parts.message);
	const { body, on } = parts;
	const missing = reciprocalLineRefusal(body);
	if (missing !== null) return refused(missing);
	// `f^-1`, `f^{-1}`, `f^(-1)`, `f⁻¹` : la réciproque de f⁻¹ est f
	const follows = typedReciprocalBase(body);
	if (follows !== null) return refused(`La réciproque de ${follows}⁻¹, c'est ${follows}.`);
	const target = TARGET.exec(body)?.[1];
	if (target === undefined) return null;
	if (!context.names.has(target)) {
		// Un nom d'objet qui n'existe pas (`g`) : jamais lu comme l'expression `g`
		const plain = target.replace(/'+$/, '');
		return NAME_SHAPE.test(plain) && !RESERVED_NAMES.has(plain)
			? refused(`« ${target} » n'existe pas.`)
			: null;
	}
	const entry = reciprocals(target, on);
	if (!entry.ok) return { ok: false, refusal: refusalOf(entry) };
	return {
		ok: true,
		output: entry.output,
		answer: entry.answer,
		steps: entry.steps,
		...(entry.note !== undefined && { note: entry.note }),
		reciprocal: { base: target, ...(on !== undefined && { on }) }
	};
}
