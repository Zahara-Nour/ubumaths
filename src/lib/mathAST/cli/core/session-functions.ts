/**
 * Les fonctions définies dans la session (`f(x) = x^2`), lues par les
 * commandes du registre : `.integrate f`, `.solve f(x) = 4`, `.domain f`
 * calculent sur la formule de f, comme l'Atelier, qui remplace f par sa
 * formule avant d'appeler le registre. La calculatrice et `pnpm math` n'ont
 * pas d'Atelier devant eux : le remplacement se fait ici, une seule fois, à
 * la lecture de la ligne (`parse`, option `expandFunctions`) — chantier
 * `registre-reference`, David, 2026-11-30.
 */

import type { MathNode } from '../../types';
import type { EvalState } from './eval-state';
import type { FunctionBindings } from '../../eval/function-bindings';
import { substituteFunction } from '../../eval/function-bindings';
import { substitute } from '../../eval/substitute';
import { differentiateN } from '../../differentiation';
import { func, variable } from '../../factory';
import { isDerivativeFunction, isFunction, isInverseFunction, isVariable } from '../../guards';
import { mapNode } from '../../transforms';
import { sequenceTermsAsCalls } from './session-sequences';

// =============================================================================
// Constantes
// =============================================================================

/**
 * Les noms qu'une fonction ne peut pas porter : x, y et n sont des variables,
 * e et i des constantes. La même liste que l'Atelier (`RESERVED_NAMES` de
 * `atelier/names.ts`, où `pi` ne peut de toute façon pas s'écrire en un nom).
 */
const RESERVED_FUNCTION_NAMES: ReadonlySet<string> = new Set(['x', 'y', 'n', 'e', 'i']);

/**
 * « sur [0;+∞[ », « pour x > 2 », « si x > 0 » derrière une formule :
 * l'ensemble et les morceaux d'une fonction de l'Atelier.
 */
const INTERVAL_WORD = /(?:^|[\s)\]}\d])(sur|pour|si)(?=\s|$)/;

// =============================================================================
// Fonctions
// =============================================================================

/** Le refus d'un nom réservé (`e(x) = 2x`), ou `null` — le message de l'Atelier. */
export function reservedFunctionName(name: string): string | null {
	return RESERVED_FUNCTION_NAMES.has(name)
		? `« ${name} » est réservé : c'est le nom d'une variable ou d'une constante. Choisis une autre lettre.`
		: null;
}

/**
 * Le refus d'une formule suivie de « sur … », « pour … » ou « si … », ou
 * `null` : l'ensemble de définition écrit à la main et les fonctions par
 * morceaux vivent dans l'Atelier, le registre ne les lit pas encore. Sans ce refus, `x pour x > 2` se lisait `o·p·r·u·x² > 2`.
 */
export function intervalWordRefusal(name: string, body: string): string | null {
	const word = INTERVAL_WORD.exec(body)?.[1];
	return word === undefined
		? null
		: `« ${word} » n'est pas encore lu ici : écris la formule seule, par exemple ${name}(x) = x^2.`;
}

/** Les fonctions de la session que cette formule cite, par un appel (`f(2x)`, `f'(x)`) ou par leur nom. */
function citedFunctions(node: MathNode, functions: FunctionBindings): Set<string> {
	const cited = new Set<string>();
	mapNode(node, (n) => {
		if ((isFunction(n) || isVariable(n)) && n.name in functions) cited.add(n.name);
		return n;
	});
	return cited;
}

/**
 * Cette formule finit-elle par citer la fonction qu'elle définit
 * (`f(x) = f(x)+1`, ou `f(x) = g(x)+1` puis `g(x) = f(x)+1`) ? Une telle
 * fonction ne se déplierait jamais.
 */
export function definesItself(name: string, body: MathNode, functions: FunctionBindings): boolean {
	const all: FunctionBindings = { ...functions, [name]: { expression: body, parameters: ['x'] } };
	const seen = new Set<string>();
	const pending = [...citedFunctions(body, all)];
	while (pending.length > 0) {
		const cited = pending.pop();
		if (cited === undefined || seen.has(cited)) continue;
		if (cited === name) return true;
		seen.add(cited);
		pending.push(...citedFunctions(all[cited].expression, all));
	}
	return false;
}

/**
 * L'expression, les fonctions de la session remplacées par leur formule :
 * l'appel `f(x+1)`, la dérivée `f'(x)`, et le nom seul `f`, lu `f(x)` dans la
 * lettre de f. Une fonction définie à partir d'une autre se déplie jusqu'au
 * bout (`g(x) = f(2x)+f(x)`).
 *
 * Le nom seul ne vaut que pour une fonction à une variable, et pas si la
 * session lui donne aussi une valeur (`f := 3`) : la lettre posée l'emporte.
 * Un appel qui ne se compose pas (`f(1, 2)` pour f à une variable) laisse
 * l'expression telle quelle : la commande dira son refus.
 */
export function withSessionFunctions(node: MathNode, state: EvalState | undefined): MathNode {
	if (state === undefined) return node;
	const functions = state.functions;
	if (Object.keys(functions).length === 0) return node;
	// `u_{n+1}` d'une suite d'abord écrit `u(n+1)` : sinon la lettre u seule devenait
	// sa formule et l'indice restait derrière (`2n+1_{n+1}`)
	const called = mapNode(sequenceTermsAsCalls(node, state), (n) => {
		if (!isVariable(n) || state.bindings.has(n.name)) return n;
		const definition = functions[n.name];
		return definition?.parameters.length === 1
			? func(n.name, [variable(definition.parameters[0])])
			: n;
	});
	let expanded: MathNode;
	try {
		expanded = substituteFunction(withHigherDerivatives(called, functions), functions);
	} catch {
		return node;
	}
	// Une définition qui se cite (rangée avant le refus de `.def`) : rien n'est déplié
	let left = false;
	mapNode(expanded, (n) => {
		if (isFunction(n) && n.name in functions && !isDerivativeFunction(n) && !isInverseFunction(n)) {
			left = true;
		}
		return n;
	});
	return left ? node : expanded;
}

/**
 * `f''(x)`, `f'''(2x)` : la dérivée rangée par `.def`, dérivée encore, dans la
 * lettre de f, puis appliquée à l'argument. `substituteFunction` ne connaît
 * que la dérivée première ; une fonction à plusieurs variables reste écrite.
 */
function withHigherDerivatives(node: MathNode, functions: FunctionBindings): MathNode {
	return mapNode(node, (n) => {
		if (!isFunction(n) || !isDerivativeFunction(n)) return n;
		const order = n.derivativeOrder ?? 1;
		const definition = functions[n.name];
		if (order < 2 || definition?.derivative === undefined) return n;
		if (definition.parameters.length !== 1 || n.args.length !== 1) return n;
		const [parameter] = definition.parameters;
		try {
			const derived = differentiateN(definition.derivative, order - 1, {
				variable: parameter,
				simplify: true,
				functions
			});
			// En une passe : l'argument vit dans la portée de l'appelant (`f''(2x)`)
			return substitute(derived, { [parameter]: n.args[0] }, { maxIterations: 1 });
		} catch {
			return n;
		}
	});
}

/** L'expression cite-t-elle la dérivée d'une fonction de la session (`f'(x)`) ? */
export function citesSessionDerivative(node: MathNode, state: EvalState | undefined): boolean {
	if (state === undefined) return false;
	let found = false;
	mapNode(node, (n) => {
		if (isFunction(n) && isDerivativeFunction(n) && state.functions[n.name]?.derivative) {
			found = true;
		}
		return n;
	});
	return found;
}
