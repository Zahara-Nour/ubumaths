/**
 * Les appels d'une ligne de calcul, remplacés à partir du contexte de calcul
 * (ADR 0048 ; registre-reference, étape C, PR C3) : ce que l'Atelier faisait à
 * la main avant d'appeler le registre (`parameterizedLine`, `expandedCalls`,
 * `expandInput`), et que `pnpm math` et la calculatrice n'avaient pas.
 *
 * - `f'(2)`, `f''(x)`, `f'` : la dérivée de la formule du contexte, toujours ;
 * - `f(2)` d'une fonction EN ATTENTE d'une valeur (`f(x) = a x`) : `2a`, la
 *   lettre reste (V56) ; de même une suite explicite (`u(3)` → `3a`) et une
 *   valeur (`a = b + 1` : `a + 1` → `b + 2`) — Q-C3-2, David, 2026-12-02 ;
 * - `f(x+1)` d'une fonction prête, quand la ligne garde une lettre libre :
 *   `(x+1)^2` — Q-C3-1, David, 2026-12-02. Sans lettre libre (`f(2)`), rien
 *   n'est remplacé ici : le calcul évalue l'appel lui-même, comme avant ;
 * - `f⁻¹(5)`, `f⁻¹` : la formule de la réciproque (`context-reciprocals.ts`, PR C6b).
 *
 * @module mathAST/cli/core/context-calls
 */

import { listCitedSentence } from './context-lists';
import type { MathNode } from '../../types';
import type { FunctionDefinition } from '../../eval/function-bindings';
import type { CalculationContext } from './calculation-context';
import type { ErrorCode } from '../types';
import { getVariables, substitute } from '../../eval/substitute';
import { differentiate } from '../../differentiation';
import { derivativeAt, NotDifferentiableAt } from '../../differentiation/local-formula';
import { finalDerivative } from '../../pedagogical-differentiation/final-form';
import { canonicalForm } from '../../normal/canonical-form';
import { reduced } from '../../pedagogical-simplify/reduced';
import { mapNode } from '../../transforms';
import { isFunction, isNumber, isPiecewise, isRelation, isVariable } from '../../guards';
import { func, number } from '../../factory';
import { isTooLongToCompute } from '../exact-size';
import { dependsOnMessage } from './parameter-refusal';
import { piecewiseCommandMessage } from './context-pieces';
import { reciprocalsReplaced } from './context-reciprocals';

// =============================================================================
// Types
// =============================================================================

/** Ce que devient l'arbre d'une ligne de calcul, lu avec le contexte. */
export type ContextCalls =
	| {
			readonly reads: 'tree';
			readonly ast: MathNode;
			/** Les lettres attendues par les objets en attente que la ligne cite. */
			readonly awaited: readonly string[];
			/** Un appel, une dérivée ou un nom a été remplacé : l'arbre n'est plus la ligne tapée. */
			readonly replaced: boolean;
	  }
	| { readonly reads: 'refusal'; readonly message: string; readonly code: ErrorCode }
	| { readonly reads: 'division-by-zero' };

// =============================================================================
// Constantes
// =============================================================================

/**
 * Une égalité ou une comparaison qui cite un objet en attente d'une valeur :
 * refus destiné à l'élève (« Le résultat dépend de a… »).
 */
export const VALUE_AWAITED = 'VALUE_AWAITED' satisfies ErrorCode;

/** Le nom d'un objet de l'appelant : une lettre, un indice éventuel (`f`, `f_1`). */
const OBJECT_NAME = /^[A-Za-z](?:_\d+)?$/;

/** Le terme d'une suite écrit avec un indice : `u_3`. */
const INDEXED_TERM = /^([A-Za-z])_(\d+)$/;

// =============================================================================
// Fonctions
// =============================================================================

/** Vaut 0 une fois en forme canonique ; `false` si `normalize` lève. */
function isZero(node: MathNode): boolean {
	try {
		const canonical = canonicalForm(node);
		return isNumber(canonical) && Number(canonical.value) === 0;
	} catch {
		return false;
	}
}

/**
 * Un dénominateur qui vaut 0, une fois réduit (`a/(1-1)`). Un dénominateur hors
 * du plafond de calcul n'est pas réduit (`1/2^{30000000}` figeait 18 s) : le
 * calcul qui suit a son propre plafond.
 */
function hasZeroDenominator(ast: MathNode): boolean {
	let found = false;
	mapNode(ast, (node) => {
		if (!found && node.type === 'division' && !isTooLongToCompute(node.denominator)) {
			found = isZero(node.denominator);
		}
		return node;
	});
	return found;
}

/**
 * Les termes indicés d'une fonction ou d'une suite du contexte, lus comme des
 * appels : `u_3` est `u(3)`, le sens qu'il a dans une définition de l'Atelier. Laissé tel quel quand un objet `u_3` existe, ou que `u`
 * n'est ni une fonction ni une suite explicite du contexte (une récurrence : ses
 * termes sont lus après, `withSequenceTerms`).
 */
export function indexedTermsAsCalls(ast: MathNode, context: CalculationContext): MathNode {
	return mapNode(ast, (node) => {
		if (!isVariable(node) || context.names.has(node.name)) return node;
		const indexed = INDEXED_TERM.exec(node.name);
		if (indexed === null) return node;
		const [, name, rank] = indexed;
		const definition = context.functions[name] ?? context.pending?.functions[name];
		return definition?.parameters.length === 1 ? func(name, [number(rank)]) : node;
	});
}

/** L'arbre porte-t-il une fonction par morceaux ? Ses appels attendent la PR C6. */
export function hasPieces(ast: MathNode): boolean {
	let found = false;
	mapNode(ast, (node) => {
		if (isPiecewise(node)) found = true;
		return node;
	});
	return found;
}

/** L'arbre porte-t-il une égalité ou une comparaison, à n'importe quelle profondeur ? */
function holdsRelation(ast: MathNode): boolean {
	let found = false;
	mapNode(ast, (node) => {
		if (isRelation(node)) found = true;
		return node;
	});
	return found;
}

/** La dérivée d'ordre `order` d'une formule en x, dans la forme finale des cartes `f′`. */
export function derivativeOf(expression: MathNode, order: number): MathNode {
	let derived = expression;
	for (let done = 0; done < order; done++) {
		derived = finalDerivative(differentiate(derived), expression);
	}
	return derived;
}

/**
 * L'arbre d'une ligne de calcul, ses appels remplacés d'après le contexte.
 *
 * ⚠️ De l'INTÉRIEUR vers l'extérieur (`mapNode` est ascendant) : l'argument est
 * déjà remplacé quand l'appel qui le contient l'est — `f(f(x))` donne `a(ax)`.
 * Puis UNE seule passe de `substitute` : itéré, x remplacé par `2x` l'était dix
 * fois (`f(2x)` → 1024a).
 *
 * Quand la ligne cite un objet en attente, chaque appel remplacé est RÉDUIT
 * (`reduced`) : le calcul rend telle quelle une ligne qui garde des lettres, et
 * `f(2)+1` affichait `(a*2)+1`. Seuls les appels le sont : `x+x` tapé reste tel
 * quel.
 *
 * Refus : une égalité ou une comparaison qui cite un objet en attente
 * (`f(2) = 4` répondait `false`, vrai pour a = 2) ; la dérivée d'un nom que
 * l'appelant ne connaît pas. Un dénominateur nul après le remplacement (`a/x`
 * en 0) : « Division par zéro », comme sans paramètre.
 */
export function withContextCalls(typed: MathNode, context: CalculationContext): ContextCalls {
	// Un objet en erreur, ou en attente d'une fonction, cité : le refus de l'appelant (PR C4)
	if (context.refused !== undefined) {
		let refused: string | null = null;
		mapNode(typed, (node) => {
			if (isVariable(node) || isFunction(node)) {
				refused ??= context.refused?.get(node.name) ?? null;
				// `f_3` : le terme d'une suite refusée, `f'` : sa dérivée
				const indexed = INDEXED_TERM.exec(node.name);
				if (indexed !== null && !context.names.has(node.name)) {
					refused ??= context.refused?.get(indexed[1]) ?? null;
				}
			}
			return node;
		});
		if (refused !== null) return { reads: 'refusal', message: refused, code: 'INPUT_REFUSED' };
	}
	// `L + 1`, `f(L)`, `L(2)` : une liste citée comme un nombre (PR C7a)
	const lists = context.lists?.();
	if (lists !== undefined && lists.size > 0) {
		let list: string | null = null;
		mapNode(typed, (node) => {
			if ((isVariable(node) || isFunction(node)) && lists.has(node.name)) list ??= node.name;
			return node;
		});
		if (list !== null) {
			return { reads: 'refusal', message: listCitedSentence(list), code: 'INPUT_REFUSED' };
		}
	}
	// `f⁻¹(5)`, `f⁻¹` : la formule de la réciproque, calculée par l'appelant (PR C6b)
	const inverses = reciprocalsReplaced(typed, context);
	if (!inverses.ok) return { reads: 'refusal', ...inverses.refusal };
	const ast = indexedTermsAsCalls(inverses.ast, context);
	const ready = context.functions;
	const pendingFunctions = context.pending?.functions ?? {};
	const pendingValues = context.pending?.values;
	const awaitedBy = context.pending?.awaited;

	// `f` seule : sa formule (`x^2`, `a x`) ; une valeur posée du même nom l'emporte
	if (isVariable(ast) && !context.values.has(ast.name)) {
		const alone = ready[ast.name] ?? pendingFunctions[ast.name];
		if (alone !== undefined && alone.parameters.length === 1) {
			return {
				reads: 'tree',
				ast: alone.expression,
				awaited: awaitedBy?.get(ast.name) ?? [],
				replaced: true
			};
		}
	}

	// Ce que la ligne cite d'en attente, et les lettres que ces objets attendent
	const awaited: string[] = [];
	let derivativeRefusal: string | null = null;
	mapNode(ast, (node) => {
		const cited =
			(isFunction(node) && node.name in pendingFunctions) ||
			(isVariable(node) && pendingValues?.has(node.name) === true);
		if (cited) {
			for (const letter of awaitedBy?.get(node.name) ?? []) {
				if (!awaited.includes(letter)) awaited.push(letter);
			}
		}
		if (isFunction(node) && (node.derivativeOrder ?? 0) >= 1 && OBJECT_NAME.test(node.name)) {
			const kind = context.names.get(node.name);
			if (kind === undefined) {
				derivativeRefusal ??= `« ${node.name} » n'existe pas : sa dérivée non plus.`;
			} else if (kind === 'sequence') {
				// `u'(2)` répondait 0 : la suite était dérivée par rapport à x, qu'elle n'a pas
				derivativeRefusal ??= `« ${node.name} » est une suite : elle n'a pas de dérivée.`;
			} else {
				// Q3 (fonctions-par-morceaux) : la dérivée d'une fonction par morceaux, pas encore
				const piecewise = context.piecewise?.get(node.name);
				if (piecewise !== undefined) {
					derivativeRefusal ??= piecewiseCommandMessage(
						{ name: node.name, itself: piecewise.itself },
						'la dérivée'
					);
				}
			}
		}
		return node;
	});
	if (derivativeRefusal !== null) {
		return { reads: 'refusal', message: derivativeRefusal, code: 'NOT_DIFFERENTIABLE' };
	}
	const pendingCited = awaited.length > 0;
	// Une relation n'importe où dans la ligne : `f(2) > 1 && 2 > 1` répondait `2a > 1 ∧ 2 > 1`
	if (pendingCited && holdsRelation(ast)) {
		return { reads: 'refusal', message: dependsOnMessage(awaited), code: VALUE_AWAITED };
	}

	// Une lettre libre (`f(x+1)`, `f(2) + x`) : les fonctions prêtes sont remplacées aussi
	const free = [...getVariables(ast)].some((name) => !context.values.has(name));
	let divisionByZero = false;
	let underivable: string | null = null;
	/** Le point où la dérivée n'existe pas, et pourquoi (`g'(2)`, g(x) = |x − 2|) */
	const notDifferentiableAt: string[] = [];
	let replaced = inverses.replaced;
	const read = mapNode(ast, (node) => {
		if (isVariable(node)) {
			const value = pendingValues?.get(node.name);
			if (value === undefined) return node;
			replaced = true;
			return value;
		}
		if (!isFunction(node) || node.isInverse === true || node.power !== undefined) return node;
		const pending = node.name in pendingFunctions;
		const definition: FunctionDefinition | undefined = pending
			? pendingFunctions[node.name]
			: ready[node.name];
		if (definition === undefined || definition.parameters.length !== 1) return node;
		const [parameter] = definition.parameters;
		const order = node.derivativeOrder ?? 0;
		let body = definition.expression;
		if (order >= 1) {
			if (parameter !== 'x' || node.args.length > 1) return node;
			try {
				// En un point (`g'(3)`) : la formule de g près de ce point, |u| = u ou
				// −u, ⌊u⌋ constant (V204) ; au point anguleux, la vraie raison
				const [at] = node.args;
				body =
					at !== undefined && getVariables(at).size === 0
						? derivativeAt(body, parameter, at, derivativeOf, order)
						: derivativeOf(body, order);
			} catch (error) {
				if (error instanceof NotDifferentiableAt && error.studentMessage !== undefined) {
					notDifferentiableAt.push(error.studentMessage);
				}
				underivable ??= node.name;
				return node;
			}
		} else {
			if (node.args.length !== 1) return node;
			// Sans lettre libre ni objet en attente, le calcul évalue l'appel lui-même
			if (!pending && !pendingCited && !free) return node;
			// Une fonction par morceaux, prête : ses appels restent écrits (PR C6)
			if (!pending && hasPieces(body)) return node;
		}
		const value =
			node.args.length === 0
				? body
				: substitute(body, { [parameter]: node.args[0] }, { maxIterations: 1 });
		if (hasZeroDenominator(value)) divisionByZero = true;
		replaced = true;
		// Hors du plafond de calcul, l'appel reste écrit (`a/2^{30000000}` figeait 51 s)
		return pendingCited && !isTooLongToCompute(value) ? reduced(value) : value;
	});
	const [reason] = notDifferentiableAt;
	if (reason !== undefined) {
		return {
			reads: 'refusal',
			message: reason.charAt(0).toUpperCase() + reason.slice(1),
			code: 'NOT_DIFFERENTIABLE'
		};
	}
	if (underivable !== null) {
		return {
			reads: 'refusal',
			message: `La dérivée de « ${underivable} » ne se calcule pas.`,
			code: 'NOT_DIFFERENTIABLE'
		};
	}
	if (divisionByZero) return { reads: 'division-by-zero' };
	return { reads: 'tree', ast: read, awaited, replaced };
}
