/**
 * L'argument d'une commande, lu avec le contexte de calcul (ADR 0048 ;
 * registre-reference, étape C, PR C4) : ce que l'Atelier faisait à la main avant
 * d'appeler le registre (`substituteNames`, `replaceCalls`, `substituteArguments`,
 * la lettre `f(t)`, les refus « en erreur » et « en attente »), et que
 * `pnpm math` et la calculatrice n'avaient pas.
 *
 * Chaque PARTIE de l'argument — l'expression, les bornes, la valeur après `en`,
 * l'intervalle, la seconde expression — est lue en arbre, et ses noms, ses appels
 * et ses dérivées remplacés par leur formule ; jamais la variable, ni la lettre
 * nommée après `en`. Les lettres attendues par un objet en attente restent des
 * lettres (`f(x) = a x` : `.dériver f` → a).
 *
 * @module mathAST/cli/core/context-arguments
 */

import { listCitedRefusal } from './context-lists';
import type { MathNode } from '../../types';
import type { FunctionDefinition } from '../../eval/function-bindings';
import type { CalculationContext } from './calculation-context';
import type { ErrorCode } from '../types';
import type { DerivativeName } from './derivative-name';
import type { CommandArguments } from './variable-argument';
import { substitute } from '../../eval/substitute';
import { reduced } from '../../pedagogical-simplify/reduced';
import { mapNode } from '../../transforms';
import { transformAST } from '../../visitor';
import { isFunction, isVariable } from '../../guards';
import { toCustom } from '../../custom-generator';
import { parse } from './pipeline';
import { createEvalState } from './eval-state';
import { VALUE_AWAITED, derivativeOf, hasPieces, indexedTermsAsCalls } from './context-calls';
import { recurrenceInCommandMessage } from './session-sequences';
import { dependsOnMessage } from './parameter-refusal';
import { namesTheFunction, typedFunctionName } from './derivative-name';
import { readLimitPoint, splitLimitLine } from './limit-answer';
import {
	guessedVariable,
	isKeywordCommand,
	keywordCommandLabel,
	readCommandArguments,
	writeCommandArguments
} from './variable-argument';
import type { Domain } from '../../domain/types';
import { intersect, isEmpty } from '../../domain/algebra';
import { formatInterval } from '../../domain/format';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import { UNREADABLE_STUDY_DOMAIN } from '../../domain/study';
import {
	pendingPiecewiseRefusal,
	piecewiseCommandMessage,
	piecewiseCommandRefusal,
	piecewiseFunctionsCitedIn
} from './context-pieces';
import { piecewiseEquationOf } from './piecewise-solve';
import {
	chosenSetAnswer,
	citedSet,
	composedMessage,
	intervalText,
	segmentOutsideRefusal,
	setLookupOf,
	sideWithinSet,
	valueOutsideRefusal,
	type CitedSet,
	type ComposedCondition,
	type SetLookup
} from './context-sets';
import {
	citedReciprocalRefusal,
	citedReciprocalSet,
	citesReciprocal,
	reciprocalLookupOf,
	reciprocalsReplaced
} from './context-reciprocals';

// =============================================================================
// Types
// =============================================================================

/** L'argument d'une commande, lu avec le contexte. */
export type ContextArgument =
	| {
			readonly reads: 'argument';
			/** L'argument à donner à la commande : les noms remplacés, la variable dite. */
			readonly text: string;
			/** Les parties TAPÉES d'une commande à mots-clés ; `null` pour les autres. */
			readonly typed: CommandArguments | null;
			/** Les mêmes parties, les noms remplacés et la lettre de la fonction appliquée. */
			readonly args: CommandArguments | null;
			/** « Fonctions écrites avec des lettres différentes : calcul en x. », ou `null`. */
			readonly note: string | null;
			/** `.diff f` : la dérivée à nommer (`f'(t) = …`), ou `null` pour une expression. */
			readonly derivative: DerivativeName | null;
			/** La lettre des fonctions citées seules, quand le calcul se fait dans cette lettre. */
			readonly letter: string | null;
			/**
			 * L'ensemble des fonctions citées sur lequel la commande étudie (PR C6a) :
			 * `.solve`, `.variations` et `.domain` le reçoivent (`dans`, déjà dans `args`),
			 * avec les conditions des composées (`f(2x)`). `null` : aucune n'a d'ensemble.
			 */
			readonly study: StudiedSet | null;
			/**
			 * `.solve f(x) = 4`, f par morceaux : la commande résout morceau par morceau
			 * (`piecewise-solve.ts`) — la fonction et sa lettre, pour les étapes de
			 * l'appelant. `null` : aucune fonction par morceaux.
			 */
			readonly pieces: { readonly name: string; readonly letter: string } | null;
	  }
	| {
			readonly reads: 'refusal';
			readonly message: string;
			readonly code: ErrorCode;
			/** « Fonctions écrites avec des lettres différentes : calcul en x. », à dire avec le refus. */
			readonly note?: string;
	  }
	/** La réponse est dite d'après le contexte seul (`.domain f` : la phrase de son ensemble). */
	| { readonly reads: 'answer'; readonly text: string }
	/** Une partie cite un objet mais ne se lit pas : à l'appelant de dire son refus. */
	| { readonly reads: 'unreadable' };

/** L'ensemble sur lequel une commande étudie les fonctions qu'elle cite. */
export interface StudiedSet {
	readonly domain: Domain;
	readonly conditions: readonly ComposedCondition[];
}

// =============================================================================
// Constantes
// =============================================================================

/**
 * Les commandes qui lisent l'ensemble des fonctions citées (PR C6a) : `.solve`
 * et `.variations` étudient dessus (lot 2), `.domain` le croise avec le domaine
 * (Q-C6-2), `.integrate` et `.eval` refusent ce qui en sort (décision b).
 */
const SET_COMMANDS: ReadonlySet<string> = new Set([
	'solve',
	'variations',
	'domain',
	'integrate',
	'eval'
]);

/** Les commandes qui savent lire une fonction par morceaux (`context-pieces.ts`). */
const PIECEWISE_COMMANDS: ReadonlySet<string> = new Set(['domain', 'eval', 'solve', 'tabulate']);

/** Le refus de `.domaine` d'une fonction qui cite une fonction par morceaux (V180). */
const PIECEWISE_CITED_DOMAIN =
	'.domaine ne sait pas encore lire une fonction qui cite une fonction par morceaux.';

/** Un objet qu'aucune ligne ne peut citer (en erreur, en attente d'une fonction), ou une lettre déjà posée. */
export const OBJECT_REFUSED = 'INPUT_REFUSED' satisfies ErrorCode;

/** La lettre dans laquelle le contexte porte la formule d'une fonction. */
const INTERNAL_LETTER = 'x';

/**
 * Les commandes dont la réponse dépend du SIGNE ou de la valeur d'un paramètre :
 * `.résoudre a x = 0` (a = 0 ?), `.limite e^{a x}`, `.variations` (signe de
 * f' = a)… Avec un objet en attente d'une valeur, elles refusent plutôt que de
 * répondre faux (V56 ; Q-C4-5 pour les valeurs et les suites).
 */
const PARAMETER_BLOCKED: ReadonlySet<string> = new Set([
	'solve',
	'variations',
	'limit',
	'domain',
	'reciprocal'
]);

/**
 * Les commandes qui lisent une EXPRESSION, où les noms du contexte sont
 * remplacés. Les autres lisent un nom (`.reciprocal f`), des données
 * (`.stats`).
 */
const EXPRESSION_COMMANDS: ReadonlySet<string> = new Set([
	'custom',
	'decompose',
	'diff',
	'divide',
	'domain',
	'equiv',
	'eval',
	'expand',
	'factor',
	'hash',
	'integrate',
	'latex',
	'limit',
	'normal',
	'parse',
	'simplify',
	'solve',
	'taylor',
	'tree',
	'variations'
]);

/** Les commandes d'écriture, qui montrent un terme indicé (`u_3`) tel que tapé. */
const WRITING_COMMANDS: ReadonlySet<string> = new Set([
	'custom',
	'hash',
	'latex',
	'normal',
	'parse',
	'tree'
]);

export const MIXED_LETTERS_NOTE = 'Fonctions écrites avec des lettres différentes : calcul en x.';

// =============================================================================
// Fonctions
// =============================================================================

function escaped(name: string): string {
	return name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** Un objet de l'appelant, cité (`f`, `f(2)`, `f'`) dans un texte. */
export function citesName(typed: string, name: string): boolean {
	return new RegExp(`(?<![A-Za-z_\\\\])${escaped(name)}(?![A-Za-z_0-9])`).test(typed);
}

/**
 * Le refus d'un texte qui cite un objet que personne ne peut citer (en erreur,
 * en attente d'une fonction), ou `null`. Lu dans le TEXTE : l'argument d'une
 * commande porte des mots-clés qu'aucun parseur ne lit en entier.
 */
export function refusedObjectIn(typed: string, context: CalculationContext): string | null {
	for (const [name, message] of context.refused ?? []) {
		if (citesName(typed, name) || citesTerm(typed, name, context)) return message;
	}
	return null;
}

/**
 * Une fonction ou une suite citée par un terme indicé (`u_n`, `u_3`, `u_{n+1}`),
 * quand ce terme n'est pas lui-même un objet (`u_3 = 5` posé à part).
 */
function citesTerm(
	typed: string,
	name: string,
	context: CalculationContext,
	/** Seulement un rang écrit en chiffres (`u_3`), que le registre lit lui-même `u(3)`. */
	numbered = false
): boolean {
	const term = new RegExp(`(?<![A-Za-z_\\\\])${escaped(name)}_(\\{[^}]*\\}|[A-Za-z0-9])`, 'g');
	for (const match of typed.matchAll(term)) {
		const index = match[1].replace(/[{}]/g, '');
		if (numbered && !/^\d+$/.test(index)) continue;
		if (!context.names.has(`${name}_${index}`)) return true;
	}
	return false;
}

/**
 * `.résoudre`, `.variations` et `.limite` lisent elles-mêmes une suite explicite
 * prête : sur les rangs entiers, à partir du premier rang (`u(n+1) − u(n)`,
 * `integer-ranks.ts`). L'argument qui en cite une leur arrive tel que tapé.
 */
const RANK_COMMANDS: ReadonlySet<string> = new Set(['solve', 'variations', 'limit']);

/**
 * `.seuil` et `.somme` (K10b du chantier calculatrice) parcourent les termes
 * d'une suite, récurrente comprise, rang après rang (`threshold-sum.ts`).
 */
const SEQUENCE_COMMANDS: ReadonlySet<string> = new Set(['threshold', 'sum']);

/**
 * Le refus d'une commande de calcul qui cite une suite RÉCURRENTE (PR C5), ou
 * `null` : ses termes s'itèrent un par un, aucune commande ne l'étudie. `.dériver`
 * et `.limite` gardent leur phrase ; une commande d'écriture écrit ce qui est tapé.
 */
export function recurrenceRefusalIn(
	command: string,
	typed: string,
	context: CalculationContext
): string | null {
	if (
		context.recurrences === undefined ||
		WRITING_COMMANDS.has(command) ||
		SEQUENCE_COMMANDS.has(command)
	) {
		return null;
	}
	for (const name of context.recurrences.keys()) {
		if (!citesName(typed, name) && !citesTerm(typed, name, context)) continue;
		// `.dériver u` : la suite elle-même ; `.dériver u(2)`, un terme : le refus des récurrences
		const term = new RegExp(`(?<![A-Za-z_\\\\])${escaped(name)}\\s*(?:\\(|_|\\\\left)`).test(typed);
		if (command === 'diff' && !term) {
			return `« ${name} » est une suite : elle n'a pas de dérivée.`;
		}
		if (command === 'limit') {
			return `${name} est une suite récurrente : .limite ne sait pas encore en calculer la limite.`;
		}
		return recurrenceInCommandMessage(name);
	}
	return null;
}

/** Les lettres qu'attendent les objets en attente cités par le texte. */
function awaitedIn(typed: string, context: CalculationContext, functionsOnly = false): string[] {
	const letters: string[] = [];
	for (const [name, awaited] of context.pending?.awaited ?? []) {
		if (functionsOnly && context.pending?.values.has(name) === true) continue;
		if (!citesName(typed, name) && !citesTerm(typed, name, context)) continue;
		for (const letter of awaited) if (!letters.includes(letter)) letters.push(letter);
	}
	return letters;
}

/**
 * Le refus d'une commande dont la réponse dépend d'une lettre attendue par un
 * objet cité (« Le résultat dépend de a… »), ou `null`. `.eval`, lui, reçoit la
 * valeur de la lettre après `en` (E6).
 */
export function awaitedRefusalIn(
	command: string,
	typed: string,
	context: CalculationContext
): string | null {
	if (!PARAMETER_BLOCKED.has(command)) return null;
	// `.reciprocal c` d'une VALEUR : le refus de nature (« Seule une fonction… ») est celui de la commande
	const awaited = awaitedIn(typed, context, command === 'reciprocal');
	return awaited.length === 0 ? null : dependsOnMessage(awaited);
}

/** Les fonctions (pas les suites) de l'appelant, prêtes ou en attente. */
function functionNames(context: CalculationContext): string[] {
	return [...context.names].filter(([, kind]) => kind === 'function').map(([name]) => name);
}

function parsed(text: string, context: CalculationContext): MathNode | undefined {
	const state = createEvalState();
	for (const name of Object.keys(context.functions)) state.functionNames.add(name);
	for (const name of Object.keys(context.pending?.functions ?? {})) state.functionNames.add(name);
	return parse(text, { evalState: state }).ast;
}

/** L'arbre où la variable `from` devient `to` ; un nom indicé (`x_1`) est un autre nom. */
function renamed(ast: MathNode, from: string, to: string): MathNode {
	return transformAST(ast, {
		enterSubscript: () => 'skip',
		enterVariable: (node) => (node.name === from ? { ...node, name: to } : undefined)
	});
}

/**
 * Un arbre, les noms du contexte remplacés : valeurs (prêtes ou en attente),
 * fonctions et suites explicites citées seules (`f` → sa formule), appels
 * (`f(2x)`), dérivées (`f'(x)`, `f''`).
 *
 * ⚠️ De l'INTÉRIEUR vers l'extérieur (`mapNode` est ascendant), et UNE seule
 * passe de `substitute` : `f(f(x))` donne `a(ax)`, et x remplacé par `2x` ne
 * l'est qu'une fois (`context-calls.ts`). Une formule remplacée n'est pas relue :
 * le x de `f` n'est jamais pris pour une valeur posée x.
 *
 * `null` : une dérivée qui ne se calcule pas.
 */
function namesReplaced(
	typed: MathNode,
	context: CalculationContext,
	terms: boolean
): MathNode | null {
	// `f⁻¹(x)`, `f⁻¹` : la formule de la réciproque (PR C6b)
	const inverses = reciprocalsReplaced(typed, context);
	if (!inverses.ok) return null;
	// Une commande d'écriture montre `u_3` tel que tapé
	const ast = terms ? indexedTermsAsCalls(inverses.ast, context) : inverses.ast;
	// `u_n`, `u_{n+1}` : le nom sous un indice n'est pas un nom à remplacer (les rangs
	// d'une suite sont lus par l'appelant ou par la commande, PR C5)
	const indexed = new Set<MathNode>();
	transformAST(ast, {
		enterSubscript: (subscript) => {
			mapNode(subscript, (node) => {
				if (isVariable(node)) indexed.add(node);
				return node;
			});
			return 'skip';
		}
	});
	const pendingFunctions = context.pending?.functions ?? {};
	let underivable = false;
	const definitionOf = (name: string): FunctionDefinition | undefined => {
		const definition = pendingFunctions[name] ?? context.functions[name];
		return definition?.parameters.length === 1 ? definition : undefined;
	};
	const replaced = mapNode(ast, (node) => {
		if (isVariable(node)) {
			if (indexed.has(node)) return node;
			const value = context.values.get(node.name) ?? context.pending?.values.get(node.name);
			if (value !== undefined) return value;
			return definitionOf(node.name)?.expression ?? node;
		}
		if (!isFunction(node) || node.isInverse === true || node.power !== undefined) return node;
		const definition = definitionOf(node.name);
		if (definition === undefined) return node;
		const [parameter] = definition.parameters;
		const order = node.derivativeOrder ?? 0;
		let body = definition.expression;
		if (order >= 1) {
			if (parameter !== INTERNAL_LETTER || node.args.length > 1) return node;
			try {
				body = derivativeOf(body, order);
			} catch {
				underivable = true;
				return node;
			}
		} else if (node.args.length !== 1 || hasPieces(body)) {
			// Une fonction par morceaux garde ses appels écrits (PR C6)
			return node;
		}
		return node.args.length === 0
			? body
			: substitute(body, { [parameter]: node.args[0] }, { maxIterations: 1 });
	});
	return underivable ? null : replaced;
}

/**
 * Une partie de l'argument d'une commande (une expression), les noms du
 * contexte remplacés, en texte. Telle quelle quand elle ne cite rien du
 * contexte ; `null` quand elle cite un objet mais ne se lit pas.
 */
export function contextExpression(
	text: string,
	context: CalculationContext,
	/** `u_3` lu comme le terme `u(3)` ; `false` pour une commande d'écriture. */
	terms = true
): string | null {
	if (text.trim() === '') return text;
	const names = [
		...context.values.keys(),
		...Object.keys(context.functions),
		...(context.pending?.values.keys() ?? []),
		...Object.keys(context.pending?.functions ?? {})
	];
	const functions = [
		...Object.keys(context.functions),
		...Object.keys(context.pending?.functions ?? {})
	];
	if (
		!names.some((name) => citesName(text, name)) &&
		!(terms && functions.some((name) => citesTerm(text, name, context, true)))
	) {
		return text;
	}
	const ast = parsed(text, context);
	if (ast === undefined) return null;
	const replaced = namesReplaced(ast, context, terms);
	return replaced === null ? null : toCustom(replaced);
}

/**
 * La lettre des fonctions citées SEULES (`f`, `f'`, pas `f(2t)`, dont l'appel
 * porte déjà son argument) dans une saisie : `single` si toutes ont la même
 * lettre autre que x et que x n'est pas tapé à côté ; `mixed` si les lettres se
 * mêlent ; `null` sinon (rien à récrire).
 */
function functionLetterOf(
	typed: string,
	context: CalculationContext
): { readonly kind: 'single'; readonly letter: string } | { readonly kind: 'mixed' } | null {
	const letters = new Set<string>();
	let rest = typed;
	for (const name of functionNames(context)) {
		const bare = new RegExp(`(?<![A-Za-z_])${escaped(name)}'*(?![A-Za-z_0-9'(])`, 'g');
		if (!bare.test(typed)) continue;
		letters.add(context.letters?.get(name) ?? INTERNAL_LETTER);
		rest = rest.replace(bare, ' ');
	}
	if (letters.size === 0) return null;
	// x tapé à côté (hors appels `f(x)`) : il se mêle à la lettre de la fonction
	const typedX = /(?<![A-Za-z\\_])x(?![A-Za-z_])/.test(
		rest.replace(/[A-Za-z_]\w*'*\([^()]*\)/g, ' ')
	);
	if (typedX) letters.add(INTERNAL_LETTER);
	if (letters.size > 1) return { kind: 'mixed' };
	const [letter] = letters;
	return letter === INTERNAL_LETTER ? null : { kind: 'single', letter };
}

/**
 * La dérivée à nommer quand la cible de `.diff` est une fonction de l'appelant
 * citée par son nom seul (`f`, `f(x)`, `f'`), dans sa lettre ; `null` pour une
 * expression (`f(x)+1`, `f(t)` pour f en x — Q-D1).
 */
function derivativeNameOf(
	typedTarget: string,
	typedVariable: string | null,
	context: CalculationContext
): DerivativeName | null {
	const typed = typedFunctionName(typedTarget);
	if (typed === null || context.names.get(typed.name) !== 'function') return null;
	const letter = context.letters?.get(typed.name) ?? INTERNAL_LETTER;
	if (!namesTheFunction(typed, letter, typedVariable)) return null;
	return { name: typed.name, order: typed.order + 1, letter };
}

/** Une suite citée par `.diff` : seule (`u`) ou à un rang qui n'est pas un nombre (`u(n)`). */
function derivedSequenceIn(expression: string, context: CalculationContext): string | null {
	for (const [name, kind] of context.names) {
		if (kind !== 'sequence' || !citesName(expression, name)) continue;
		const term = new RegExp(
			`(?<![A-Za-z_\\\\])${escaped(name)}(?:_\\{?\\d+\\}?|\\s*\\(\\s*\\d+\\s*\\))`,
			'g'
		);
		if (citesName(expression.replace(term, ' '), name)) return name;
	}
	return null;
}

/** La valeur d'une lettre déjà posée, comme la dit le refus : réduite (`a + 1` avec a = 2 → 3). */
function posedValueText(value: MathNode): string {
	return toCustom(reduced(value));
}

function refusal(message: string, code: ErrorCode = OBJECT_REFUSED): ContextArgument {
	return { reads: 'refusal', message, code };
}

/**
 * Un texte qui n'est pas une expression — le point d'une limite (`0 à droite`,
 * `x=0+`), un intervalle (`[a ; +∞[`) — où les valeurs posées sont remplacées mot
 * à mot. La valeur n'est réduite que si son nom est cité.
 */
function posedValuesIn(text: string, context: CalculationContext): string {
	let result = text;
	for (const [name, value] of context.values) {
		const alone = new RegExp(`(?<![A-Za-zÀ-ÿ_\\\\])${escaped(name)}(?![A-Za-zÀ-ÿ_0-9]|\\s*=)`, 'g');
		if (alone.test(result)) result = result.replace(alone, () => `(${posedValueText(value)})`);
	}
	return result;
}

/**
 * `.limite` et l'ensemble des fonctions citées : le refus, ou le côté intérieur à
 * ajouter au point (` à droite`) quand il est au bord et qu'aucun côté n'est tapé.
 * `null` : aucune fonction citée n'a d'ensemble, ou le point ne se lit pas (la
 * commande le dira).
 */
function limitWithinSets(
	line: { readonly expression: string; readonly point: string },
	bare: ReturnType<typeof typedFunctionName>,
	context: CalculationContext
):
	| { readonly ok: true; readonly side: string | null }
	| { readonly ok: false; readonly message: string }
	| null {
	const lookup = setLookupOf(context);
	const reading = readLimitPoint(line.point, (text) => posedValuesIn(text, context));
	if (!reading.ok) return null;
	// Une fonction citée seule (`f`, `f'`, `f(t)` dans sa lettre) : son ensemble ; sinon
	// celui des fonctions de l'expression, une composée non affine refusée
	const letter =
		reading.value.variable ??
		(bare === null ? null : (context.letters?.get(bare.name) ?? INTERNAL_LETTER)) ??
		guessedLetter(line.expression, context);
	const alone =
		bare !== null &&
		context.names.get(bare.name) === 'function' &&
		(bare.argument === undefined || bare.argument.trim() === letter);
	let cited: CitedSet | null;
	if (alone && bare !== null) {
		const domain = lookup.domainOf(bare.name);
		const primes = bare.order === 0 ? '' : '′'.repeat(bare.order);
		cited =
			domain === null
				? null
				: { kind: 'restricted', domain, name: `${bare.name}${primes}`, conditions: [] };
	} else {
		cited = citedSet(lookup, line.expression, letter);
	}
	if (cited === null) return null;
	if (cited.kind === 'composed') return { ok: false, message: composedMessage(cited) };
	const { point, side } = reading.value;
	const guarded = sideWithinSet(cited, point, side, reading.pointText);
	if (!guarded.ok) return guarded;
	if (side !== null || guarded.side === null) return { ok: true, side: null };
	return { ok: true, side: guarded.side === 'left' ? ' à gauche' : ' à droite' };
}

/** `.limite EXPR en POINT` : l'expression et le point, chacun remplacé. */
function limitArgument(typed: string, context: CalculationContext): ContextArgument {
	const unchanged: ContextArgument = {
		reads: 'argument',
		text: typed,
		typed: null,
		args: null,
		note: null,
		derivative: null,
		letter: null,
		study: null,
		pieces: null
	};
	const line = splitLimitLine(typed);
	// Sans point lisible, la commande dit elle-même ce qui manque
	if (!line.ok) return unchanged;
	const expression = contextExpression(line.expression, context);
	if (expression === null) return { reads: 'unreadable' };
	// Le point : une expression (`f(a)`, `x=a`), sinon un texte à mots (`a à droite`, `a+`)
	const side = /\s+[àaÀA]\s+(?:droite|gauche)\s*$/i.exec(line.point);
	const place = side === null ? line.point : line.point.slice(0, side.index);
	const calls = [
		...Object.keys(context.functions),
		...Object.keys(context.pending?.functions ?? {})
	].some((name) => citesName(place, name));
	const read = calls ? contextExpression(place, context) : null;
	const point = (read ?? posedValuesIn(place, context)) + (side === null ? '' : side[0]);
	// Une fonction ou une suite citée seule garde son nom : la commande la lit elle-même (L6)
	const bare = typedFunctionName(line.expression);
	const kept = bare !== null && bare.order === 0 && context.names.has(bare.name);
	// I4 : l'ensemble choisi des fonctions citées — un point hors de l'ensemble, un côté
	// qui en sort se refusent ; un bord se prend du côté intérieur (PR C6a)
	const guarded = context.sets === undefined ? null : limitWithinSets(line, bare, context);
	if (guarded !== null && !guarded.ok) return refusal(guarded.message);
	const inner = guarded === null || guarded.side === null ? '' : guarded.side;
	return { ...unchanged, text: `${kept ? line.expression : expression} en ${point}${inner}` };
}

/**
 * Une fonction par morceaux citée SEULE (`g`) écrite comme un appel (`g(x)`, dans
 * sa lettre) : sa formule ne se récrit pas en texte, l'appel se calcule
 * (`.eval g en x=3` → 9, Q-C6-1).
 */
function piecewiseAsCalls(text: string, context: CalculationContext): string {
	let written = text;
	for (const [name, piecewise] of context.piecewise ?? []) {
		if (!piecewise.itself) continue;
		const alone = new RegExp(
			`(?<![A-Za-z_\\\\])${escaped(name)}(?![A-Za-z0-9_'′]|\\s*(?:\\(|\\\\left))`,
			'g'
		);
		written = written.replace(alone, `${name}(${piecewise.letter})`);
	}
	return written;
}

/** Le mot d'une commande dans un refus : `.résoudre` pour les commandes à mots-clés, son nom sinon. */
function labelOf(command: string): string {
	return isKeywordCommand(command) ? keywordCommandLabel(command) : `.${command}`;
}

/**
 * Le refus d'une commande dont l'argument cite une fonction par morceaux, ou
 * `null` (Q3 du chantier `fonctions-par-morceaux`). Se calculent : son ensemble
 * (`.domain f`), ses images (`.eval f en x=3`, Q-C6-1) et une équation en `f(x)`
 * (`.solve f(x) = 4`, morceau par morceau) ; `.tabulate` est servie par l'appelant.
 *
 * @param label - Le mot de l'appelant pour la commande (`.résoudre`, « ce bouton »)
 */
export function piecewiseRefusalIn(
	command: string,
	typed: string,
	context: CalculationContext,
	label: string
): string | null {
	if (command === 'solve') {
		const equation = piecewiseEquationOf(context.piecewise, typed, label);
		return equation.kind === 'refusal' ? equation.message : null;
	}
	if (command === 'eval') {
		// L'image d'une fonction en attente ne se calcule pas ; une fonction qui CITE des
		// morceaux ne s'écrit pas en appel (revue de la PR C6a)
		const waiting = pendingPiecewiseRefusal(context, typed);
		if (waiting !== null) return waiting;
		const citing = piecewiseFunctionsCitedIn(context, typed).find((cited) => !cited.itself);
		return citing === undefined ? null : piecewiseCommandMessage(citing, label);
	}
	// `.domaine k` avec k(x) = g(x) + 1 : l'ensemble de k ne se lit pas encore (V180,
	// David, 2026-12-04) ; celui de g, oui
	if (command === 'domain') {
		const citing = piecewiseFunctionsCitedIn(context, typed).some((cited) => !cited.itself);
		return citing ? PIECEWISE_CITED_DOMAIN : null;
	}
	if (PIECEWISE_COMMANDS.has(command)) return null;
	return piecewiseCommandRefusal(context, label, typed);
}

/** La variable d'une commande qui n'en dit pas : devinée (x s'il apparaît, sinon la seule lettre). */
function guessedLetter(expression: string, context: CalculationContext): string {
	const ast = parsed(expression, context);
	const guessed = ast === undefined ? null : guessedVariable(ast, context.values.keys());
	return guessed?.ok === true ? guessed.variable : INTERNAL_LETTER;
}

/**
 * Ce que l'ensemble des fonctions citées fait à une commande : un refus (une
 * composée non affine, une valeur ou une borne hors de l'ensemble, un `dans`
 * sans nombre commun), sinon l'ensemble étudié et le `dans` à donner à la
 * commande.
 */
function studiedSet(
	command: string,
	cited: CitedSet | null,
	lookup: SetLookup,
	typed: CommandArguments,
	evaluatedAt: string | null,
	read: { readonly interval: string | null; readonly variable: string }
): {
	readonly refusal: string | null;
	readonly study: StudiedSet | null;
	readonly interval: string | null;
} {
	const none = { refusal: null, study: null, interval: null };
	if (cited === null) return none;
	if (cited.kind === 'composed') return { ...none, refusal: composedMessage(cited) };
	if (command === 'eval') {
		const outside = evaluatedAt === null ? null : valueOutsideRefusal(lookup, cited, evaluatedAt);
		return { ...none, refusal: outside };
	}
	if (command === 'integrate') {
		const outside =
			typed.bounds === null
				? null
				: segmentOutsideRefusal(lookup, cited, typed.bounds.lower, typed.bounds.upper);
		return { ...none, refusal: outside };
	}
	const within = read.interval === null ? null : parseStudentDomain(read.interval, read.variable);
	if (within !== null && !within.success) return { ...none, refusal: UNREADABLE_STUDY_DOMAIN };
	const domain = within === null ? cited.domain : intersect(within.domain, cited.domain);
	if (isEmpty(domain)) {
		return {
			...none,
			refusal: `Aucun nombre de ${read.interval ?? ''} n'est dans l'ensemble de définition de ${cited.name}, ${intervalText(cited.domain)}.`
		};
	}
	return {
		refusal: null,
		study: { domain, conditions: cited.conditions },
		// `.domain` ne lit pas `dans` : la commande reçoit l'ensemble par le registre
		interval: command === 'domain' ? null : formatInterval(domain)
	};
}

/**
 * L'argument d'une commande lu avec le contexte : les noms remplacés partie par
 * partie, la lettre de la fonction appliquée, ou le refus.
 *
 * Refus, dans l'ordre : un objet en erreur ou en attente d'une fonction cité ;
 * une commande dont la réponse dépend d'une lettre attendue (`.solve`,
 * `.variations`, `.limit`, `.domain`) ; la lettre nommée (`pour a`, `en a=1`)
 * qui vaut déjà quelque chose (Q-C4-2) ; `.diff` d'une suite (Q-C4-3).
 *
 * @param command le nom de la commande au registre (`diff`, `solve`…)
 */
export function withContextArgument(
	command: string,
	typed: string,
	context: CalculationContext,
	options?: {
		/** Le mot de l'appelant pour la commande, dans un refus (`.résoudre`) ; à défaut, le sien. */
		readonly label?: string;
		/**
		 * La lecture sur ℝ d'une ligne qui cite une suite explicite (`RANK_COMMANDS`) :
		 * la suite est remplacée par sa formule, comme une fonction. L'Atelier la
		 * demande pour les ÉTAPES de `.résoudre`, à côté de la réponse sur les rangs.
		 */
		readonly onReals?: boolean;
	}
): ContextArgument {
	const unchanged: Extract<ContextArgument, { reads: 'argument' }> = {
		reads: 'argument',
		text: typed,
		typed: null,
		args: null,
		note: null,
		derivative: null,
		letter: null,
		study: null,
		pieces: null
	};
	// `.reciprocal` lit un NOM de fonction : rien n'y est remplacé, mais les refus valent
	const reads = EXPRESSION_COMMANDS.has(command);
	if ((!reads && command !== 'reciprocal') || typed.trim() === '') return unchanged;

	const refused = refusedObjectIn(typed, context);
	if (refused !== null) return refusal(refused);
	const awaited = awaitedRefusalIn(command, typed, context);
	if (awaited !== null) return refusal(awaited, VALUE_AWAITED);
	const recurrence = recurrenceRefusalIn(command, typed, context);
	if (recurrence !== null) return refusal(recurrence);
	// `.variations f⁻¹` : f sans réciproque, le refus de `.reciprocal f` (PR C6b) ;
	// `.reciprocal` lit un nom, et dit elle-même « la réciproque de f⁻¹, c'est f »
	if (command !== 'reciprocal') {
		const inverse = citedReciprocalRefusal(typed, context);
		if (inverse !== null) return refusal(inverse.message, inverse.code);
	}
	// Q3 (fonctions-par-morceaux) : une fonction par morceaux ne s'étudie pas encore ;
	// `.solve f(x) = 4` se résout morceau par morceau, ou dit pourquoi non
	const label = options?.label ?? labelOf(command);
	const piecewise = piecewiseRefusalIn(command, typed, context, label);
	if (piecewise !== null) return refusal(piecewise);
	const equation =
		command === 'solve' ? piecewiseEquationOf(context.piecewise, typed, label) : null;
	const pieces =
		equation?.kind === 'solvable' ? { name: equation.name, letter: equation.letter } : null;
	if (!reads) return unchanged;
	// `.simplify L`, `.solve x = L` : une liste n'est pas un nombre (Q-C7-2)
	const list = listCitedRefusal(typed, context);
	if (list !== null) return refusal(list);

	if (RANK_COMMANDS.has(command) && options?.onReals !== true) {
		const sequence = Object.entries(context.functions).some(
			([name, definition]) =>
				definition.parameters[0] === 'n' &&
				(citesName(typed, name) || citesTerm(typed, name, context))
		);
		if (sequence) return unchanged;
	}

	if (command === 'limit') return limitArgument(typed, context);
	// `.divide a par 3` (K6 du chantier calculatrice) : deux expressions, de part et d'autre de « par »
	if (command === 'divide') return dividedArgument(typed, context, unchanged);

	if (!isKeywordCommand(command)) {
		const text = contextExpression(typed, context, !WRITING_COMMANDS.has(command));
		return text === null ? { reads: 'unreadable' } : { ...unchanged, text };
	}

	const reading = readCommandArguments(command, typed);
	// Des mots-clés mal écrits : la commande dit elle-même la forme attendue
	if (!reading.ok) return unchanged;
	const typedArgs = reading.args;

	// La lettre nommée vaut déjà quelque chose chez l'appelant
	const posed = typedArgs.assignments.find((a) => context.values.has(a.name));
	if (posed !== undefined) {
		const value = context.values.get(posed.name);
		const shown = value === undefined ? '' : posedValueText(value);
		return refusal(
			`${posed.name} vaut déjà ${shown} : retire « ${posed.name}=${posed.value} », ou efface ${posed.name} avant.`
		);
	}
	const variableValue =
		typedArgs.variable === null ? undefined : context.values.get(typedArgs.variable);
	if (typedArgs.variable !== null && variableValue !== undefined) {
		return refusal(
			`${typedArgs.variable} vaut déjà ${posedValueText(variableValue)} : efface ${typedArgs.variable} avant.`
		);
	}
	if (command === 'diff') {
		const sequence = derivedSequenceIn(typedArgs.expression, context);
		if (sequence !== null) {
			return refusal(
				`« ${sequence} » est une suite : elle n'a pas de dérivée.`,
				'NOT_DIFFERENTIABLE'
			);
		}
	}

	// Chaque partie, les noms remplacés — jamais la variable ni la lettre après `en`
	const part = (text: string | null): string | null | undefined =>
		text === null
			? null
			: (contextExpression(piecewiseAsCalls(text, context), context) ?? undefined);
	// `.equiv X === Y` : les deux membres, chacun lu
	const sides =
		command === 'equiv' && typedArgs.other === null ? typedArgs.expression.split('===') : null;
	const expression =
		sides !== null && sides.length === 2
			? sides.map((side) => part(side.trim())).some((side) => typeof side !== 'string')
				? undefined
				: sides.map((side) => part(side.trim())).join(' === ')
			: part(typedArgs.expression);
	const lower = part(typedArgs.bounds?.lower ?? null);
	const upper = part(typedArgs.bounds?.upper ?? null);
	const values = typedArgs.assignments.map((assignment) => part(assignment.value));
	// Un intervalle (`[a ; +∞[`) n'est pas une expression : ses valeurs, mot à mot
	const interval = typedArgs.interval === null ? null : posedValuesIn(typedArgs.interval, context);
	const other = part(typedArgs.other);
	if (
		[expression, lower, upper, interval, other, ...values].some((read) => read === undefined) ||
		expression === null ||
		expression === undefined
	) {
		return { reads: 'unreadable' };
	}
	let args: CommandArguments = {
		...typedArgs,
		expression,
		bounds:
			typeof lower === 'string' && typeof upper === 'string' ? { lower, upper } : typedArgs.bounds,
		assignments: typedArgs.assignments.map((assignment, index) => ({
			...assignment,
			value: values[index] ?? assignment.value
		})),
		interval: interval ?? null,
		other: other ?? null
	};

	// Une fonction de l'appelant se traite dans SA lettre (#905, décision de David
	// 2026-10-08) : portée en x, sa formule est récrite en t, et le calcul se fait
	// en t. Plusieurs lettres mêlées : en x, et on le dit.
	// ⚠️ Seulement si la variable n'est pas tapée, ou si c'est SA lettre : avec
	// f(t) = t³, `.dériver f pour x` lit f en x au lieu de dériver t³ par rapport
	// à x (revue #962).
	const letter = command === 'equiv' ? null : functionLetterOf(typedArgs.expression, context);
	// `.eval` : la lettre des fonctions citées est celle de la valeur tapée
	// (`en t=2`) ; à plusieurs lettres (E6), celle qui porte leur nom
	const evalAssignment =
		typedArgs.assignments.length === 1
			? typedArgs.assignments[0]
			: (typedArgs.assignments.find(
					(a) => a.name === (letter?.kind === 'single' ? letter.letter : INTERNAL_LETTER)
				) ?? null);
	const typedVariable = typedArgs.variable ?? evalAssignment?.name ?? null;
	if (letter?.kind === 'single' && (typedVariable === null || typedVariable === letter.letter)) {
		const ast = parsed(args.expression, context);
		if (ast === undefined) return { reads: 'unreadable' };
		args = {
			...args,
			expression: toCustom(renamed(ast, INTERNAL_LETTER, letter.letter)),
			variable: command === 'eval' ? args.variable : (args.variable ?? letter.letter)
		};
	}
	const note = letter?.kind === 'mixed' && typedVariable === null ? MIXED_LETTERS_NOTE : null;

	// `.diff f` : une fonction de l'appelant est portée en x, même quand sa formule
	// n'en contient pas — `f(x) = k` se dériverait sinon en k, et répondrait 1
	const target = /^(.+?)\s*(?:\(\s*x\s*\))?$/.exec(typedArgs.expression)?.[1];
	if (
		command === 'diff' &&
		args.variable === null &&
		target !== undefined &&
		context.names.get(target) === 'function'
	) {
		args = { ...args, variable: INTERNAL_LETTER };
	}
	// `.diff f + g`, lettres mêlées : en x, que la commande ne devinerait pas (f et g sont remplacées)
	if (note !== null && args.variable === null && command !== 'eval') {
		args = { ...args, variable: INTERNAL_LETTER };
	}

	// Décision a : `.domain f` d'une fonction à ensemble, ou par morceaux — sa phrase
	if (command === 'domain') {
		const chosen = chosenSetAnswer(context, typedArgs.expression, args.expression);
		if (chosen !== null) return { reads: 'answer', text: chosen };
	}

	// L'ensemble des fonctions citées (`f(x) = x^2 sur [0;+∞[`) : la commande y étudie,
	// ou refuse ce qui en sort (PR C6a)
	let study: StudiedSet | null = null;
	// Une équation résolue morceau par morceau : chaque morceau porte son ensemble
	// `f⁻¹` : l'ensemble de départ de la réciproque (PR C6b)
	const inverses = reciprocalLookupOf(context);
	if (
		pieces === null &&
		SET_COMMANDS.has(command) &&
		(context.sets !== undefined || citesReciprocal(typedArgs.expression, inverses.isFunction))
	) {
		const lookup = setLookupOf(context);
		const variable =
			command === 'eval'
				? (evalAssignment?.name ?? INTERNAL_LETTER)
				: (args.variable ?? guessedLetter(args.expression, context));
		const others = (text: string) => citedSet(lookup, text, variable);
		const cited = citedReciprocalSet(inverses, typedArgs.expression, variable, others);
		const set = studiedSet(command, cited, lookup, typedArgs, evalAssignment?.value ?? null, {
			interval: args.interval,
			variable
		});
		if (set.refusal !== null) {
			return { ...refusal(set.refusal), ...(note !== null && { note }) };
		}
		study = set.study;
		if (set.interval !== null) args = { ...args, interval: set.interval };
	}

	return {
		reads: 'argument',
		text: writeCommandArguments(args),
		typed: typedArgs,
		args,
		study,
		pieces,
		note,
		derivative:
			command === 'diff'
				? derivativeNameOf(typedArgs.expression, typedArgs.variable, context)
				: null,
		letter: letter?.kind === 'single' ? letter.letter : null
	};
}

/** Les deux nombres de `.divide`, les noms remplacés de part et d'autre de « par ». */
function dividedArgument(
	typed: string,
	context: CalculationContext,
	unchanged: Extract<ContextArgument, { reads: 'argument' }>
): ContextArgument {
	const parts = typed.split(/(\s+par\s+)/);
	// Pas de « par », ou plusieurs : la commande dit elle-même la forme attendue
	if (parts.length !== 3) return unchanged;
	const dividend = contextExpression(parts[0], context);
	const divisor = contextExpression(parts[2], context);
	if (dividend === null || divisor === null) return { reads: 'unreadable' };
	return { ...unchanged, text: `${dividend}${parts[1]}${divisor}` };
}
