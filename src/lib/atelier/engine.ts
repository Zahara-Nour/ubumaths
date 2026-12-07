/**
 * Atelier — ce que le registre sait des objets
 *
 * **Q1, option B**, tranchée le 2026-09-16 : l'atelier détient les noms — c'est
 * désormais sa mémoire des objets (ADR 0048) —, le registre n'est qu'un
 * calculateur. Il ne retient rien : la mémoire lui donne son **contexte de
 * calcul** à chaque appel (`calculationContextOf`), là où l'Atelier recopiait
 * ses objets dans le sac du registre avant de s'en servir (`syncEngine`, retirée
 * à l'étape C du chantier `registre-reference`).
 *
 * Sans ce pont, `f` défini dans le panneau et `f` défini au clavier sont deux
 * `f` différents — le défaut n° 2 du cadrage, reproduit à l'intérieur de
 * l'atelier.
 *
 * @module atelier/engine
 */

import type { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import type { AtelierObject } from './types';
import { awaitsFunction } from './types';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { FunctionBindings, FunctionDefinition } from '#lib/mathAST/eval/function-bindings.ts';
import type {
	CalculationContext,
	ContextReciprocal,
	FunctionSet,
	PiecewiseFunction
} from '#lib/mathAST/cli/core/calculation-context.ts';
import type { RecurrenceSequence } from '#lib/mathAST/cli/core/eval-state.ts';
import type { ContextList } from '#lib/mathAST/cli/core/context-lists.ts';
import { getVariables, substitute, substituteAll } from '#lib/mathAST/eval/substitute.ts';
import { substituteFunction } from '#lib/mathAST/eval/function-bindings.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { number } from '#lib/mathAST/factory.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { differentiate } from '#lib/mathAST/differentiation/index.ts';
import { derivativeAt, NotDifferentiableAt } from '#lib/mathAST/differentiation/local-formula.ts';
import {
	finalDerivative,
	finalDerivativeOf
} from '#lib/mathAST/pedagogical-differentiation/final-form.ts';
import { radiansInTrigonometry } from './angle-radians';
import { derivativeOf, reciprocalOf } from './names';
import { INTERNAL_LETTER, typedLetterOf } from './letter';
import { astOf, readingMode, readNumber, referencesOf, type Provenance } from './parse';
import { evaluate } from '#lib/mathAST/eval/evaluate.ts';
import {
	intervalDomainOf,
	outsideIntervalRefusal,
	pieceDomainsOf,
	piecesNamesOf,
	readInterval
} from './interval';
import { piecesOf } from './piecewise';
import { perfStats, perfSwitches } from './perf-switches';
import { transformAST } from '#lib/mathAST/visitor.ts';
import { indexedNameOf } from '#lib/mathAST/common/indexed-names.ts';
import {
	computeSequenceTerms,
	INDEX_VARIABLE,
	PREV_TERM_VARIABLE,
	type SequenceTerm
} from '#lib/grapheur/sequence.ts';

// =============================================================================
// Types
// =============================================================================

/**
 * La formule de `f⁻¹` en x pour une fonction de l'atelier, `null` si `name`
 * n'en est pas une (le nœud reste tel quel). LÈVE `ReciprocalUnavailable`
 * quand f n'a pas de réciproque : un refus est une RÉPONSE, que l'appelant dit.
 */
type ReciprocalResolver = (name: string) => MathNode | null;

/** Ce que rend `expressionOf` : une expression prête pour le moteur, ou pourquoi non. */
export type Substituted =
	| { readonly ok: true; readonly expression: string }
	| { readonly ok: false; readonly message: string };

/**
 * Le contexte de calcul déjà fabriqué, par mémoire, valable tant que son
 * empreinte (`atelierMark`) ne change pas.
 */
const contexts = new WeakMap<
	ObjectMemory,
	{ readonly mark: string; readonly context: CalculationContext }
>();

/**
 * Les réciproques en cours de calcul, par atelier. Calculer `f⁻¹` relit f
 * (`substitutedAstOf`), donc les AUTRES objets — dont `g(x) = f⁻¹(x)`, qui
 * redemanderait `f⁻¹` sans fin. Redemandée en cours de calcul, elle est
 * indisponible : l'objet qui la cite est laissé de côté (f ne le cite pas,
 * sinon ce serait un cycle, déjà refusé).
 */
const resolving = new WeakMap<ObjectMemory, Set<string>>();

/**
 * Les formules de `f⁻¹` déjà calculées, par atelier, valables tant que
 * l'empreinte de l'atelier ne change pas. Sans elles, chaque `bindingsOf`
 * recalculait toutes les réciproques citées, qui relisent f, donc refont
 * `bindingsOf` : cinq réciproques citées prenaient 11 s (revue de la PR).
 */
const formulas = new WeakMap<
	ObjectMemory,
	{ readonly mark: string; readonly byName: Map<string, MathNode | string> }
>();

/** Tout ce dont dépend une réciproque (et le moteur) : définitions, statuts, ensembles. */
function atelierMark(memory: ObjectMemory): string {
	return JSON.stringify([
		// Une mesure d'angle change d'unité avec le réglage (2026-10-18)
		memory.angleUnit,
		...memory.objects.map((o) => [
			o.name,
			o.kind,
			o.definition,
			o.status,
			o.provenance,
			// Une suite n'entre dans le contexte de calcul qu'explicite (revue de C1)
			// La lettre d'une fonction est dans le contexte (`letters`, `piecewise`) : `g(t) = …`
			// réécrite `g(x) = …` range la même définition (revue de la PR C6a)
			'letter' in o ? o.letter : null,
			'mode' in o ? o.mode : null,
			// Le premier rang et le premier terme d'une suite sont dans le contexte (PR C5) :
			// sans eux ici, `u(0) = 3` posé après une lecture du contexte laissait u(0) à 0
			'firstIndex' in o ? o.firstIndex : null,
			'firstTerm' in o ? o.firstTerm : null,
			'interval' in o ? o.interval : null,
			'reciprocalOn' in o ? o.reciprocalOn : null,
			'inheritedInterval' in o ? o.inheritedInterval : null,
			'parameterInterval' in o ? o.parameterInterval : null
		])
	]);
}

/** `f⁻¹` citée sans réciproque possible (f non bijective…) ; le message est le refus. */
export class ReciprocalUnavailable extends Error {}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les objets qu'on peut confier au moteur.
 *
 * Un objet en erreur ou en attente n'entre PAS : le moteur lui ferait dire
 * n'importe quoi, loin de l'endroit où la faute est visible. Le panneau porte
 * déjà le message, c'est là que l'élève doit le lire.
 */
function usable(memory: ObjectMemory): AtelierObject[] {
	return memory.objects.filter((o) => o.status === 'ok' && o.definition.trim() !== '');
}

/**
 * Les objets qu'on peut DÉRIVER, même s'ils ne s'évaluent pas.
 *
 * Plus large que `usable` : un objet en attente d'un paramètre garde une
 * définition lisible, donc dérivable. Seule une définition illisible est
 * écartée.
 */
function derivable(memory: ObjectMemory): AtelierObject[] {
	return memory.objects.filter((o) => o.status !== 'error' && o.definition.trim() !== '');
}

/**
 * Le contexte de calcul d'une mémoire des objets (ADR 0048 ; registre-reference,
 * étape C, PR C1) : ce que le registre reçoit avec chaque ligne, à la place de
 * la recopie des objets dans son sac (`syncEngine`, retirée).
 *
 * Il porte les objets PRÊTS — valeurs, fonctions, suites explicites — par leur
 * expression DÉVELOPPÉE, jamais la définition brute : le registre ne sait pas
 * lier `f'` (`g = f'` puis `g(3)` rendait « Cannot evaluate derivative function
 * 'f'(x) without a definition »), et une fonction par morceaux s'écrit
 * `{ x si x<2, … }`, que le parseur maison ne relit pas — d'où l'ARBRE substitué.
 *
 * Depuis la PR C5 : les récurrences (le registre itère leurs termes) et le
 * premier rang des suites ; depuis la PR C6a : les ensembles « sur » ; depuis la PR C6b :
 * les réciproques, calculées quand une ligne les cite ; depuis la PR C7a : les listes,
 * relues quand une ligne les cite.
 *
 * ⚠️ Refabriqué seulement quand la mémoire a changé (`atelierMark`) : la vue
 * Calcul et les cartes le demandent à chaque ligne.
 */
export function calculationContextOf(memory: ObjectMemory): CalculationContext {
	// ⚠️ Pas seulement les définitions : `g(x) = f⁻¹(x)` change avec l'ensemble
	// de f (`interval`, `reciprocalOn`, `inheritedInterval`) — revue de #1338
	const mark = atelierMark(memory);
	const known = contexts.get(memory);
	if (known?.mark === mark) return known.context;

	const values = new Map<string, MathNode>();
	const functions: FunctionBindings = {};
	for (const object of usable(memory)) {
		const substituted = substitutedAstOf(memory, object.name);
		const ast = substituted.ok ? substituted.ast : astOf(object.definition);
		if (ast === null) continue;
		if (object.kind === 'function') {
			functions[object.name] = { expression: ast, parameters: ['x'] };
		} else if (object.kind === 'sequence') {
			// ⚠️ Une récurrence n'est PAS une fonction de n : la lier ainsi rendait
			// une erreur en anglais (« free variables: u »)
			if (object.mode === 'explicit')
				functions[object.name] = { expression: ast, parameters: ['n'] };
		} else if (object.kind === 'value') {
			values.set(object.name, ast);
		}
	}

	// Tous les noms pris, prêts ou non : la lecture d'une ligne qui définit (PR C2)
	const names = new Map(memory.objects.map((object) => [object.name, object.kind]));
	const pending = pendingOf(memory);
	const letters = lettersOf(memory);
	const refused = refusedOf(memory);
	const recurrences = recurrencesOf(memory);
	const firstRanks = firstRanksOf(memory);
	const sets = setsOf(memory);
	const piecewise = piecewiseOf(memory);
	const context: CalculationContext = {
		values,
		functions,
		names,
		reciprocals: reciprocalsOf(memory),
		lists: () => listsOf(memory),
		// Lue quand `P(X ⩽ 3)` est tapé : une loi retenue ne change pas la marque
		lawOf: (variable) => memory.lawOf(variable),
		...(pending !== null && { pending }),
		...(letters.size > 0 && { letters }),
		...(refused.size > 0 && { refused }),
		...(recurrences.size > 0 && { recurrences }),
		...(firstRanks.size > 0 && { firstRanks }),
		...(sets.size > 0 && { sets }),
		...(piecewise.size > 0 && { piecewise })
	};
	contexts.set(memory, { mark, context });
	return context;
}

/** Le contexte de la console, par contexte des objets : refait quand les objets changent. */
const consoleContexts = new WeakMap<CalculationContext, CalculationContext>();

/**
 * Le contexte de calcul d'une LIGNE DE LA CONSOLE (PR C9a) : celui des objets, plus
 * le mode exact / décimal et la dernière réponse, lus dans la mémoire à chaque
 * lecture — ils bougent à chaque ligne, les objets non. La grille et le tableau de
 * valeurs prennent `calculationContextOf`, sans eux : une case `=1/3` reste exacte
 * en mode décimal, et ne dépend pas de l'heure où elle a été tapée (revue de C9a).
 */
export function consoleContextOf(memory: ObjectMemory): CalculationContext {
	const context = calculationContextOf(memory);
	const known = consoleContexts.get(context);
	if (known !== undefined) return known;
	const live: CalculationContext = Object.defineProperties(
		{ ...context },
		{
			mode: { get: () => memory.calcMode, enumerable: true },
			previous: { get: () => memory.lastAnswer, enumerable: true }
		}
	);
	consoleContexts.set(context, live);
	return live;
}

/**
 * Les réciproques, pour le contexte (PR C6b) : calculées par la mémoire quand
 * une ligne les cite, pas avant (`computeReciprocal` étudie les variations et
 * résout). Celle qui se cite (sans `on`) est gardée : le contexte ne vit que
 * tant que la mémoire ne change pas (`atelierMark`).
 */
function reciprocalsOf(memory: ObjectMemory): NonNullable<CalculationContext['reciprocals']> {
	const cited = new Map<string, ContextReciprocal>();
	return (base, on) => {
		const known = on === undefined ? cited.get(base) : undefined;
		if (known !== undefined) return known;
		// Redemandée pendant son propre calcul (voir `resolving`) : indisponible
		const busy = resolving.get(memory) ?? new Set<string>();
		resolving.set(memory, busy);
		if (busy.has(base)) return { ok: false, message: `${base}⁻¹ se cite elle-même.` };
		busy.add(base);
		let entry: ContextReciprocal;
		try {
			entry = contextReciprocalOf(memory, base, on);
		} finally {
			busy.delete(base);
		}
		if (on === undefined) cited.set(base, entry);
		return entry;
	};
}

/** Ce que la mémoire a calculé pour `f⁻¹`, sous la forme que lit le registre. */
function contextReciprocalOf(memory: ObjectMemory, base: string, on?: string): ContextReciprocal {
	const outcome = memory.reciprocalOutcome(base, on);
	if (!outcome.ok) {
		return { ok: false, message: outcome.message, ...(outcome.formulas && { formulas: true }) };
	}
	const formula = astOf(outcome.definition, 'text', memory.functionNames);
	if (formula === null) return { ok: false, message: `${base}⁻¹ ne se lit pas.` };
	const read = outcome.interval === undefined ? null : readInterval(outcome.interval);
	return {
		ok: true,
		formula,
		departure: read !== null && read.ok ? read.domain : null,
		output: outcome.text,
		answer: outcome.line.answer,
		steps: outcome.line.steps,
		...(outcome.line.note !== undefined && { note: outcome.line.note })
	};
}

/** Le corps et le premier terme d'une récurrence qui attend : jamais lus (`waiting`). */
const ZERO: MathNode = number('0');

/**
 * Les suites récurrentes, pour le contexte (PR C5) : la relation (ses noms déjà
 * remplacés), le premier rang, le premier terme. Celle qui attend une valeur y
 * est avec la phrase de sa carte (`waiting`) : ses termes se refusent avec elle.
 * Une récurrence en erreur y est aussi (son nom dit « récurrence » à la lecture
 * d'une ligne : `u(0) = 3` pose son premier terme) ; `refusedOf` la refuse partout.
 */
function recurrencesOf(memory: ObjectMemory): Map<string, RecurrenceSequence> {
	const recurrences = new Map<string, RecurrenceSequence>();
	for (const object of memory.objects) {
		if (object.kind !== 'sequence' || object.mode !== 'recurrence') continue;
		const { firstIndex } = object;
		const waiting = (message: string): RecurrenceSequence => ({
			body: ZERO,
			firstIndex,
			firstTerm: ZERO,
			waiting: message
		});
		const body =
			object.status === 'ok' && object.definition.trim() !== ''
				? substitutedAstOf(memory, object.name)
				: { ok: false as const, message: null };
		if (!body.ok) {
			const message = object.message ?? body.message;
			recurrences.set(
				object.name,
				waiting(message ?? `« ${object.name} » n'est pas encore prête.`)
			);
			continue;
		}
		const firstTerm = firstTermAst(memory, object.firstTerm);
		if (firstTerm === null) {
			const refusal = firstTermValue(memory, object.firstTerm);
			recurrences.set(
				object.name,
				waiting(
					typeof refusal === 'string' ? refusal : `« ${object.name} » n'est pas encore prête.`
				)
			);
			continue;
		}
		recurrences.set(object.name, { body: body.ast, firstIndex, firstTerm });
	}
	return recurrences;
}

/**
 * L'ensemble de définition des fonctions qui en ont un, pour le contexte (PR C6a) :
 * écrit après « sur » ou « pour », hérité des fonctions citées, borne lue avec les
 * valeurs du moment (`intervalDomainOf`). Les cartes `f'` et `f^-1` y sont sous
 * leur nom.
 */
function setsOf(memory: ObjectMemory): Map<string, FunctionSet> {
	const sets = new Map<string, FunctionSet>();
	for (const object of memory.objects) {
		if (object.kind !== 'function') continue;
		const domain = intervalDomainOf(object);
		if (domain === null) continue;
		sets.set(object.name, {
			domain,
			origin: object.interval === undefined ? 'inherited' : 'chosen',
			conditions: object.inheritedConditions ?? [],
			ready: object.status === 'ok'
		});
	}
	return sets;
}

/**
 * Les listes qui ont un contenu, pour le contexte (PR C7a) : leurs nombres et la
 * ligne de la grille de chacun. Relues à chaque demande, jamais gardées avec le
 * contexte : une liste suit les cellules de la grille, que `atelierMark` ne voit
 * pas. Une liste vide n'y est pas — ceux qui la citent l'attendent, comme un
 * objet non défini (`list-cited.ts`).
 */
function listsOf(memory: ObjectMemory): Map<string, ContextList> {
	const lists = new Map<string, ContextList>();
	for (const object of memory.objects) {
		if (object.kind !== 'list' || object.definition.trim() === '') continue;
		const numeric = object.status === 'ok' && object.categories === undefined;
		lists.set(object.name, {
			values: object.status === 'ok' ? object.values : [],
			rows: object.status === 'ok' ? object.rows : [],
			numeric
		});
	}
	return lists;
}

/**
 * Les fonctions par morceaux, et celles qui en citent une (`g(x) = f(x) + 1`),
 * pour le contexte (PR C6a). `f'` compte pour f. Prête et écrite par morceaux :
 * ses morceaux, chacun avec sa formule en x et son ensemble (les valeurs des
 * conditions sont celles du moment) ; en attente : ce qu'elle attend.
 */
function piecewiseOf(memory: ObjectMemory): Map<string, PiecewiseFunction> {
	const found = new Map<string, PiecewiseFunction>();
	for (const object of memory.objects) {
		if (object.kind !== 'function' || object.status === 'error') continue;
		const name = object.name.replace(/['′]+$/, '');
		if (found.has(name)) continue;
		const provenance = object.provenance ?? 'url';
		const ready = object.status === 'ok';
		const letter = object.letter ?? INTERNAL_LETTER;
		if (piecesOf(object.definition, readingMode(provenance)) === null) {
			const substituted = substitutedAstOf(memory, object.name);
			if (substituted.ok && hasPiecewise(substituted.ast))
				found.set(name, { itself: false, ready, letter });
			continue;
		}
		if (object.status === 'pending') {
			const missing = (object.missing ?? []).map((reference) => reference.name);
			const waiting =
				missing.length === 0
					? `${name} est en attente : elle se calculera quand ce qu'elle cite existera.`
					: `${name} attend ${missing.join(', ')} : définis ${missing.length === 1 ? 'cette valeur' : 'ces valeurs'} d'abord (par exemple ${missing[0]} = 2).`;
			found.set(name, { itself: true, ready, letter, waiting });
			continue;
		}
		const pieces = ready ? piecesInX(memory, object.name, object.definition, provenance) : null;
		found.set(name, { itself: true, ready, letter, ...(pieces !== null && { pieces }) });
	}
	return found;
}

/** Chaque morceau d'une fonction par morceaux prête : sa formule en x, son ensemble ; `null` s'il ne se lit pas. */
function piecesInX(
	memory: ObjectMemory,
	name: string,
	definition: string,
	provenance: Provenance
): NonNullable<PiecewiseFunction['pieces']> | null {
	// Les valeurs citées par les conditions (`x < k`) : celles du moment
	const names = piecesNamesOf(definition, provenance);
	const values = new Map<string, MathNode>();
	for (const cited of names) {
		if (memory.get(cited)?.kind !== 'value') return null;
		const value = substitutedAstOf(memory, cited);
		if (!value.ok) return null;
		values.set(cited, value.ast);
	}
	const domains = pieceDomainsOf(definition, provenance, names.length === 0 ? undefined : values);
	const substituted = substitutedAstOf(memory, name);
	if (domains === null || !substituted.ok || substituted.ast.type !== 'piecewise') return null;
	const ast = substituted.ast;
	if (ast.pieces.length !== domains.pieces.length) return null;
	const pieces = ast.pieces.map((piece, i) => ({ value: piece.value, domain: domains.pieces[i] }));
	if (ast.otherwise !== undefined && domains.otherwise !== null) {
		pieces.push({ value: ast.otherwise, domain: domains.otherwise });
	}
	return pieces;
}

/** L'arbre contient-il un nœud par morceaux ? */
function hasPiecewise(node: unknown): boolean {
	if (node === null || typeof node !== 'object') return false;
	if (Array.isArray(node)) return node.some(hasPiecewise);
	if ((node as MathNode).type === 'piecewise') return true;
	return Object.values(node).some(hasPiecewise);
}

/** Le premier rang des suites explicites prêtes qui ne commencent pas à 0, pour le contexte (PR C5). */
function firstRanksOf(memory: ObjectMemory): Map<string, number> {
	const ranks = new Map<string, number>();
	for (const object of usable(memory)) {
		if (object.kind === 'sequence' && object.mode === 'explicit' && object.firstIndex > 0) {
			ranks.set(object.name, object.firstIndex);
		}
	}
	return ranks;
}

/** La lettre des fonctions écrites avec une autre lettre que x (`g(t) = t^3`), pour le contexte. */
function lettersOf(memory: ObjectMemory): Map<string, string> {
	const letters = new Map<string, string>();
	for (const object of memory.objects) {
		if (object.kind !== 'function' || object.status === 'error') continue;
		const letter = typedLetterOf(memory, object);
		if (letter !== INTERNAL_LETTER) letters.set(object.name, letter);
	}
	return letters;
}

/**
 * Les objets qu'aucune ligne ne peut citer, et la phrase du refus (PR C4 ; V58) :
 *
 * - un objet EN ERREUR : le calcul prenait son nom pour une lettre, et
 *   `.dériver f` répondait `d/dx(f) = 0` sur `f(x) = f(x)+1`. « mal définie…
 *   corrige sa définition » quand c'est SA ligne qui est fautive
 *   (`isMiswritten`) ; sinon « g : » + le message de la carte (`Dépend de
 *   « f »…`), qui dit quoi corriger ;
 * - une fonction ou une suite en attente d'une FONCTION (`awaitsFunction`) : le
 *   message de sa carte.
 *
 * N'y sont pas : les cartes `f′` et `f⁻¹`, qui suivent f — leurs refus disent
 * pourquoi la dérivée ou la réciproque manque ; les listes, des données que
 * les simulations lisent par nom.
 */
function refusedOf(memory: ObjectMemory): Map<string, string> {
	const refused = new Map<string, string>();
	for (const object of memory.objects) {
		if (awaitsFunction(object)) {
			if (object.message !== undefined) refused.set(object.name, object.message);
			continue;
		}
		if (object.status !== 'error' || object.kind === 'list') continue;
		if (derivativeOf(object.name) !== null || reciprocalOf(object.name) !== null) continue;
		if (object.message !== undefined && !memory.isMiswritten(object.name)) {
			refused.set(object.name, `${object.name} : ${object.message}`);
			continue;
		}
		const feminine = object.kind === 'function' || object.kind === 'sequence';
		refused.set(
			object.name,
			`« ${object.name} » est mal défini${feminine ? 'e' : ''} (sa ligne est en erreur) : corrige sa définition d'abord.`
		);
	}
	return refused;
}

/**
 * Les objets EN ATTENTE d'une valeur, pour le contexte de calcul (PR C3) :
 * `f(x) = a x` et `u(n) = a n` sans a, `a = b + 1` sans b. Leur formule, tout
 * ce qui est connu remplacé — valeurs posées, fonctions citées, et les valeurs
 * en attente entre elles (`c = a + 2` → `b + 3`) : seules les lettres attendues
 * restent. `null` : aucun.
 *
 * ⚠️ En attente de VALEURS seulement (`missing` en `as: 'value'`, comme
 * `parametersOf`) : sans la fonction qu'il attend, un objet ne vaut rien.
 */
function pendingOf(memory: ObjectMemory): CalculationContext['pending'] | null {
	const bodies = new Map<string, { readonly ast: MathNode; readonly parameter: string | null }>();
	const awaited = new Map<string, readonly string[]>();
	for (const object of memory.objects) {
		if (object.status !== 'pending') continue;
		const missing = object.missing ?? [];
		if (missing.length === 0 || missing.some((m) => m.as !== 'value')) continue;
		if (awaitsFunction(object)) continue;
		const parameter =
			object.kind === 'function'
				? 'x'
				: object.kind === 'sequence' && object.mode === 'explicit'
					? 'n'
					: object.kind === 'value'
						? null
						: undefined;
		if (parameter === undefined) continue;
		const body = substitutedAstOf(memory, object.name, { forDerivation: true });
		if (!body.ok) continue;
		bodies.set(object.name, { ast: body.ast, parameter });
		awaited.set(
			object.name,
			missing.map((m) => m.name)
		);
	}
	if (bodies.size === 0) return null;

	// Les valeurs en attente entre elles : `c = a + 2` avec `a = b + 1` vaut `b + 3`
	// (`substitute` itère ; une définition circulaire est en erreur, jamais en attente)
	const letters: Record<string, MathNode> = {};
	for (const [name, body] of bodies) if (body.parameter === null) letters[name] = body.ast;
	const values = new Map<string, MathNode>();
	const functions: FunctionBindings = {};
	for (const [name, body] of bodies) {
		const ast = substitute(body.ast, letters);
		if (body.parameter === null) values.set(name, ast);
		else functions[name] = { expression: ast, parameters: [body.parameter] };
	}
	return { functions, values, awaited };
}

/**
 * Remplacer `f'` par la dérivée de `f`, partout dans un arbre.
 *
 * ⚠️ **`substituteFunction` ne le fait pas** : il laisse `f'(x)` symbolique,
 * c'est écrit dans sa documentation. Sans ce passage, `g = f'` rendait « f' »
 * tel quel — un objet que l'atelier croyait sain et qui ne valait rien.
 *
 * La dérivée est recalculée **à chaque lecture**, jamais figée : c'est ce qui
 * fait de `f'` une référence **vivante**. Modifier `f` change `g` sans que
 * l'élève ait à y revenir.
 */
function expandDerivatives(
	node: MathNode,
	functions: Record<string, FunctionDefinition>,
	reciprocals?: ReciprocalResolver
): MathNode {
	// Rien à développer (ni `f'` ni `f⁻¹`) : l'arbre tel quel, sans copie
	// (chantier perf du 2026-10-19 — `bindingsOf` recopiait chaque définition
	// à chaque coordonnée relue). Les arbres ne se modifient jamais.
	if (!citesDerivedFunction(node)) return node;
	return expandedCopy(node, functions, reciprocals);
}

/** L'arbre contient-il une dérivée (`f'`) ou une réciproque (`f⁻¹`) à développer ? */
function citesDerivedFunction(node: unknown): boolean {
	if (node === null || typeof node !== 'object' || node instanceof Map) return false;
	if (Array.isArray(node)) return node.some(citesDerivedFunction);
	const current = node as { type?: unknown; isInverse?: unknown; derivativeOrder?: unknown };
	if (
		current.type === 'function' &&
		(current.isInverse === true ||
			(typeof current.derivativeOrder === 'number' && current.derivativeOrder >= 1))
	) {
		return true;
	}
	return Object.values(node).some(citesDerivedFunction);
}

/** Le développement lui-même : une copie de l'arbre, dérivées et réciproques remplacées. */
function expandedCopy(
	node: MathNode,
	functions: Record<string, FunctionDefinition>,
	reciprocals?: ReciprocalResolver
): MathNode {
	if (node === null || typeof node !== 'object') return node;

	const current = node as MathNode & {
		type?: string;
		name?: string;
		args?: MathNode[];
		derivativeOrder?: number;
		isInverse?: boolean;
	};

	// `f⁻¹`, comme `f'` : recalculée à chaque lecture (décision (1) de David,
	// 2026-10-13). `f⁻¹` seule désigne la fonction ; `f⁻¹(5)` sa valeur en 5.
	if (current.type === 'function' && current.isInverse === true && reciprocals !== undefined) {
		const formula = typeof current.name === 'string' ? reciprocals(current.name) : null;
		if (formula !== null) {
			const args = current.args ?? [];
			if (args.length === 0) return expandDerivatives(formula, functions, reciprocals);
			const at = substitute(formula, { [INTERNAL_LETTER]: args[0] }, { maxIterations: 1 });
			// Entre parenthèses : `2f⁻¹(5)` s'écrivait `2{5-3}/2`, illisible au moteur
			const grouped: MathNode = {
				type: 'delimiter',
				delimiters: 'parentheses',
				content: expandDerivatives(at, functions, reciprocals),
				semantic: 'grouping'
			};
			return grouped;
		}
	}

	if (
		current.type === 'function' &&
		typeof current.name === 'string' &&
		(current.derivativeOrder ?? 0) >= 1
	) {
		const target = functions[current.name];
		if (target !== undefined) {
			const args = current.args ?? [];
			// `g'(3)` avec g(x) = |x − 2| : en un point, la formule de g près de ce
			// point (|u| = u ou −u, ⌊u⌋ constant) se dérive (V204) ; au point
			// anguleux, `NotDifferentiableAt` dit pourquoi
			const at = args.length === 1 && getVariables(args[0]).size === 0 ? args[0] : null;
			// Dériver autant de fois que l'apostrophe le demande : `f''` existe.
			const orders = current.derivativeOrder ?? 1;
			const derive = (formula: MathNode, times: number): MathNode => {
				let derived = formula;
				for (let order = 0; order < times; order++) {
					// La forme finale de f′, celle des corrections et de `.dériver`
					// (D1, lot 5a de simplify-carte) : `differentiate` écrit a·n·xⁿ⁻¹ sans
					// calculer le produit (`3*3x^2` sur la carte f′, retour de David).
					derived = finalDerivative(differentiate(derived), target.expression);
				}
				return derived;
			};
			const derived =
				at === null
					? derive(target.expression, orders)
					: derivativeAt(target.expression, target.parameters[0] ?? 'x', at, derive, orders);
			// `f'` sans argument désigne la fonction ; `f'(2)` demande sa valeur en 2.
			if (args.length === 0) return expandDerivatives(derived, functions, reciprocals);
			// ⚠️ Une seule passe : `f'(2x)` remplace x par 2x, puis plus rien —
			// itérer donnait cos(1024x) (2026-10-06)
			return expandDerivatives(
				substitute(derived, { [target.parameters[0] ?? 'x']: args[0] }, { maxIterations: 1 }),
				functions,
				reciprocals
			);
		}
	}

	// Descente générique : les nœuds portent leurs enfants sous des noms variés
	// (`left`/`right`, `args`, `operand`, `base`/`exponent`…). Les parcourir tous
	// évite d'énumérer les 27 formes de `MathNode` — et d'en oublier une à la
	// prochaine qui s'ajoutera.
	//
	// ⚠️ Le double passage par `unknown` est délibéré : `MathNode` est une union
	// discriminée, et TypeScript refuse à juste titre qu'un objet reconstruit clé
	// par clé s'y convertisse directement. C'est la seule forme du module qui ne
	// se vérifie pas statiquement — les tests couvrent les cas, y compris les
	// dérivées imbriquées et composées.
	const copy = { ...(node as unknown as Record<string, unknown>) };
	for (const [key, value] of Object.entries(copy)) {
		if (Array.isArray(value)) {
			copy[key] = value.map((item) =>
				item !== null && typeof item === 'object'
					? expandDerivatives(item as MathNode, functions, reciprocals)
					: item
			);
		} else if (value instanceof Map) {
			// L'unité d'une grandeur (`components`, une Map) n'est pas un nœud : copiée
			// clé à clé, elle devenait {} et la grandeur ne se lisait plus (angles, lot 2)
			copy[key] = value;
		} else if (value !== null && typeof value === 'object') {
			copy[key] = expandDerivatives(value as MathNode, functions, reciprocals);
		}
	}
	return copy as unknown as MathNode;
}

/** Les réciproques de l'atelier, pour `expandDerivatives` (voir `ReciprocalResolver`). */
function reciprocalResolver(memory: ObjectMemory): ReciprocalResolver {
	return (name) => {
		if (memory.get(name)?.kind !== 'function') return null;
		const busy = resolving.get(memory) ?? new Set<string>();
		resolving.set(memory, busy);
		if (busy.has(name)) throw new ReciprocalUnavailable(`${name}⁻¹ se cite elle-même.`);
		const mark = atelierMark(memory);
		let known = formulas.get(memory);
		if (known === undefined || known.mark !== mark) {
			known = { mark, byName: new Map() };
			formulas.set(memory, known);
		}
		let found = known.byName.get(name);
		if (found === undefined) {
			busy.add(name);
			try {
				const outcome = memory.reciprocalOutcome(name);
				const formula = outcome.ok ? astOf(outcome.definition, 'text', memory.functionNames) : null;
				found = outcome.ok ? (formula ?? `${name}⁻¹ ne se lit pas.`) : outcome.message;
			} finally {
				busy.delete(name);
			}
			known.byName.set(name, found);
		}
		// Un message : le refus de `.réciproque f`
		if (typeof found === 'string') throw new ReciprocalUnavailable(found);
		return found;
	};
}

/** `expandDerivatives`, ou `null` si une réciproque citée est indisponible. */
function expandedOrSkipped(
	ast: MathNode,
	functions: Record<string, FunctionDefinition>,
	reciprocals: ReciprocalResolver
): MathNode | null {
	try {
		return expandDerivatives(ast, functions, reciprocals);
	} catch (error) {
		if (error instanceof ReciprocalUnavailable) return null;
		throw error;
	}
}

/** Les types de nœuds qui ne portent aucun nom (ni variable, ni appel, ni longueur `AB`). */
const NAMELESS_NODES: ReadonlySet<string> = new Set([
	'number',
	'constant',
	'addition',
	'subtraction',
	'multiplication',
	'division',
	'opposite',
	'positive',
	'percentage',
	'delimiter',
	'superscript',
	'unit'
]);

/**
 * L'arbre ne nomme-t-il rien que les liaisons pourraient remplacer ? Prudent :
 * un seul nœud d'un autre type (variable, lettre grecque, longueur, appel,
 * indice…) et la réponse est non.
 */
function namesNothing(node: unknown): boolean {
	if (node === null || typeof node !== 'object' || node instanceof Map) return true;
	if (Array.isArray(node)) return node.every(namesNothing);
	const type = (node as { type?: unknown }).type;
	if (typeof type === 'string' && !NAMELESS_NODES.has(type)) return false;
	return Object.entries(node).every(
		// L'unité d'une grandeur (`m`, `rad`) n'est pas un nom d'objet
		([key, child]) => (type === 'unit' && key === 'unit') || namesNothing(child)
	);
}

/** Les liaisons d'un arbre qui ne nomme rien : aucune (voir `namesNothing`). */
const NO_BINDINGS: ReturnType<typeof bindingsOf> = {
	variables: {},
	functions: {},
	derivableFunctions: {},
	reciprocals: () => null
};

/**
 * Les types de nœuds dont on sait lire les noms (`collectNames`) : les autres font tout lier.
 * `subscript` : un nom indicé (`c_2`) se lie sous son nom entier, que `collectNames`
 * ajoute ; `v_n` se lie comme l'appel `v(n)` (`subscriptsAsCalls`), dont la base
 * est une des chaînes de l'arbre.
 */
const NAMED_NODES: ReadonlySet<string> = new Set(['variable', 'greek', 'function', 'subscript']);

/**
 * Ajouter à `names` toutes les chaînes de l'arbre — un SUR-ensemble des noms
 * qu'il cite (`x`, `f`, `a`… et aussi `addition`, sans effet). Rend `false`
 * quand l'arbre porte un nœud dont on ne sait pas lire les noms (une longueur
 * `AB`, dont la liaison s'appelle « AB » ou « BA ») : l'appelant lie alors tout.
 */
function collectNames(node: unknown, names: Set<string>): boolean {
	if (typeof node === 'string') {
		names.add(node);
		return true;
	}
	if (node === null || typeof node !== 'object' || node instanceof Map) return true;
	if (Array.isArray(node)) return node.every((child) => collectNames(child, names));
	const type = (node as { type?: unknown }).type;
	if (typeof type === 'string' && !NAMELESS_NODES.has(type) && !NAMED_NODES.has(type)) {
		return false;
	}
	// `c_2` : la liaison porte le nom entier, absent des morceaux (`c`, `2`)
	const indexed = type === 'subscript' ? indexedNameOf(node as MathNode) : null;
	if (indexed !== null) names.add(indexed);
	return Object.entries(node).every(
		([key, child]) => (type === 'unit' && key === 'unit') || collectNames(child, names)
	);
}

/**
 * Les objets dont `root` peut avoir besoin : ceux qu'il nomme, puis ceux que
 * NOMMENT leurs définitions, jusqu'au point fixe (une dérivée `f'` et une
 * réciproque `f⁻¹` se développent avec la définition de f, déjà comptée).
 * `null` : on ne sait pas dire, tout lier (chantier perf du 2026-10-19 — une
 * coordonnée `a` relisait toutes les définitions, mesures comprises).
 */
function wantedNames(memory: ObjectMemory, root: MathNode): ReadonlySet<string> | null {
	const names = new Set<string>();
	if (!collectNames(root, names)) return null;
	const byName = new Map(derivable(memory).map((o) => [o.name, o]));
	// Un `Set` parcouru visite aussi ce qu'on y ajoute en route : c'est le point fixe
	for (const name of names) {
		const object = byName.get(name);
		if (object === undefined) continue;
		const ast = memory.definitionAst(object);
		if (ast !== null && !collectNames(ast, names)) return null;
	}
	return names;
}

/**
 * Les définitions des AUTRES objets, sous la forme qu'attend `substituteAll`.
 * Avec `root` : seulement celles dont cet arbre peut avoir besoin (`wantedNames`) —
 * les autres ne s'y appliqueraient à rien.
 */
function bindingsOf(memory: ObjectMemory, exclude: string, root?: MathNode) {
	const wanted = root === undefined ? null : wantedNames(memory, root);
	const reciprocals = reciprocalResolver(memory);
	const variables: Record<string, MathNode> = {};
	const functions: Record<string, FunctionDefinition> = {};

	// Premier passage : les arbres bruts, pour que le développement des dérivées
	// puisse s'appuyer sur eux (`f'` a besoin de connaître `f`).
	//
	// ⚠️ Ici on prend AUSSI les objets en attente : `k(x) = bx` ne s'évalue pas,
	// mais il se dérive — `k'` vaut `b`, sans qu'on sache ce que `b` vaut. Seul
	// ce qui ne se LIT pas est écarté.
	const raw: Record<string, FunctionDefinition> = {};
	for (const object of derivable(memory)) {
		if (wanted !== null && !wanted.has(object.name)) continue;
		// Compté en développement et en test seulement (garde-fou de performance)
		if (import.meta.env?.DEV) perfStats.boundDefinitions++;
		// Une mesure (`aire(A, B, C)`, `AM`) remplacée par sa valeur exacte (lot 2, L4)
		const plain = memory.definitionAst(object);
		// `g(x) = f⁻¹(x)` : la réciproque développée AVANT toute dérivée (`g'`)
		const ast = plain === null ? null : expandedOrSkipped(plain, {}, reciprocals);
		if (ast === null) continue;
		if (object.kind === 'function') raw[object.name] = { expression: ast, parameters: ['x'] };
		else if (object.kind === 'sequence' && object.mode === 'explicit')
			raw[object.name] = { expression: ast, parameters: ['n'] };
	}

	for (const object of usable(memory)) {
		if (object.name === exclude) continue;
		if (wanted !== null && !wanted.has(object.name)) continue;
		// La réciproque déjà développée au premier passage, quand il y en a un
		const plain = raw[object.name]?.expression ?? memory.definitionAst(object);
		// ⚠️ Développé ICI aussi : sans quoi une fonction qui cite `g` recevrait
		// `f'` par substitution, et le développement du niveau supérieur — déjà
		// passé — ne le verrait jamais.
		const ast = plain === null ? null : expandedOrSkipped(plain, raw, reciprocals);
		if (ast === null) continue;
		if (object.kind === 'function') functions[object.name] = { expression: ast, parameters: ['x'] };
		else if (object.kind === 'sequence' && object.mode === 'explicit')
			functions[object.name] = { expression: ast, parameters: ['n'] };
		else if (object.kind === 'value') variables[object.name] = ast;
	}

	return { variables, functions, derivableFunctions: raw, reciprocals };
}

/**
 * L'expression d'un objet, tous les noms qu'il cite remplacés par leur valeur.
 *
 * ⚠️ **C'est la règle du §6 bis, et elle vient d'une mesure.** Une commande à
 * qui on passe `f(x)` au lieu de l'expression rend un résultat **faux sans
 * erreur** : `.variations f(x)` affiche « Derivee : f'(x) = f'(x) » et
 * « Points critiques : aucun », soit un tableau de variations d'apparence
 * normale qui ne dit rien de la fonction. Avec `x^2-3x+1`, le même appel trouve
 * le point critique 3/2.
 *
 * La substitution est **récursive** (`substituteAll` itère) : sans ça, `f` qui
 * cite `g` reproduirait le défaut un étage plus bas.
 */
/**
 * L'ARBRE d'un objet, tous les noms qu'il cite remplacés — voir `expressionOf`.
 *
 * ⚠️ Les suites s'en servent directement : repasser par le texte (`toCustom`
 * puis relecture) perdait des constantes (revue du lot 5b) ; l'arbre ne perd rien.
 */
export function substitutedAstOf(
	memory: ObjectMemory,
	name: string,
	options?: {
		readonly forDerivation?: boolean;
		/**
		 * Garder les VALEURS citées en lettres (`a x + b`) : seules les fonctions
		 * sont remplacées. La carte `f⁻¹` garde ainsi ses curseurs (`reciprocal.ts`).
		 */
		readonly keepValues?: boolean;
		/**
		 * Garder en lettres CES valeurs seulement : les curseurs de la vue Figure
		 * (`figure-sync.ts`). `b = 2a` avec `a` gardé devient `2a`.
		 */
		readonly keepNames?: ReadonlySet<string>;
	}
):
	{ readonly ok: true; readonly ast: MathNode } | { readonly ok: false; readonly message: string } {
	const object = memory.get(name);
	if (object === undefined) {
		return { ok: false, message: `« ${name} » n'existe pas.` };
	}
	// ⚠️ **Évaluer et dériver n'ont pas les mêmes exigences.**
	//
	// `k(x) = bx` ne peut pas être ÉVALUÉ — on ne connaît pas `b` — mais il se
	// DÉRIVE parfaitement : `k'` vaut `b`. Confondre les deux refusait une
	// dérivée légitime (relevé par David) ; ne plus distinguer du tout laissait
	// passer des évaluations sur du vide, et trois tests l'ont montré aussitôt.
	const blocking =
		options?.forDerivation === true ? ['error', 'incomplete'] : ['error', 'incomplete', 'pending'];
	if (blocking.includes(object.status)) {
		// Le message de l'objet dit déjà ce qui manque ou ce qui cloche ; le
		// reformuler ici le ferait diverger de ce que montre le panneau.
		return {
			ok: false,
			message: object.message ?? `« ${name} » n'a pas encore de définition exploitable.`
		};
	}

	const ast = memory.definitionAst(object);
	if (ast === null) {
		return { ok: false, message: `« ${object.definition} » ne se lit pas.` };
	}
	return substitutedTree(memory, ast, name, options);
}

/**
 * L'arbre d'un TEXTE écrit dans l'atelier (une coordonnée de point), substitué
 * comme une définition d'objet — voir `substitutedAstOf`.
 */
export function substitutedTextOf(
	memory: ObjectMemory,
	text: string,
	provenance: Provenance | undefined,
	options?: { readonly keepNames?: ReadonlySet<string> }
):
	{ readonly ok: true; readonly ast: MathNode } | { readonly ok: false; readonly message: string } {
	// Une mesure dans ce texte (`(AM ; 0)`, `cercle(A ; AM)`, revue de la PR 2)
	const measured = memory.textAst(text, provenance ?? 'url');
	if (!measured.ok) return measured;
	const ast = measured.ast;
	if (ast === null) return { ok: false, message: `« ${text} » ne se lit pas.` };
	return substitutedTree(memory, ast, '', options);
}

/** Le cœur de `substitutedAstOf` : dérivées développées, puis noms remplacés. */
function substitutedTree(
	memory: ObjectMemory,
	ast: MathNode,
	name: string,
	options?: {
		readonly forDerivation?: boolean;
		readonly keepValues?: boolean;
		readonly keepNames?: ReadonlySet<string>;
	}
):
	{ readonly ok: true; readonly ast: MathNode } | { readonly ok: false; readonly message: string } {
	// Un arbre qui ne nomme rien (`0`, `3/2`, une mesure déjà remplacée par sa
	// valeur) : les liaisons ne s'y appliqueraient à rien — on ne les fabrique
	// pas (chantier perf du 2026-10-19 : chaque coordonnée `0` d'un point relisait
	// toutes les définitions, mesures comprises)
	const scoped = perfSwitches.scopedBindings;
	const { variables, functions, derivableFunctions, reciprocals } =
		scoped && namesNothing(ast) ? NO_BINDINGS : bindingsOf(memory, name, scoped ? ast : undefined);
	// Les dérivées AVANT le reste : `f'` doit devenir une expression avant que
	// `substituteAll` cherche à y remplacer des noms. Et on les développe avec
	// les bindings DÉRIVABLES — un objet en attente se dérive.
	// ⚠️ `differentiate` LÈVE sur ce qu'il ne sait pas dériver (`abs`, `floor`).
	// Avec la carte `f′` qui suit `f`, il suffisait de changer `f` en |x| pour
	// faire tomber la carte, le moteur et les tracés (revue du lot 3a) : un
	// échec de dérivation est une RÉPONSE, pas une panne.
	let expanded: MathNode;
	try {
		expanded = expandDerivatives(ast, derivableFunctions, reciprocals);
	} catch (error) {
		// `g(x) = f⁻¹(x)` avec f non bijective : le refus de `.réciproque f`
		if (error instanceof ReciprocalUnavailable) return { ok: false, message: error.message };
		// `g'(2)` avec g(x) = |x − 2| : la vraie raison (V204)
		if (error instanceof NotDifferentiableAt && error.studentMessage !== undefined) {
			const reason = error.studentMessage;
			return { ok: false, message: reason.charAt(0).toUpperCase() + reason.slice(1) };
		}
		const derivative = derivativeOf(name);
		return {
			ok: false,
			message:
				derivative !== null
					? `La dérivée de « ${derivative.base} » ne se calcule pas.`
					: `Une dérivée citée par « ${name} » ne se calcule pas.`
		};
	}
	// Une autre suite explicite écrite `v_n` (et non `v(n)`) est un APPEL : sans
	// cette réécriture elle n'était pas remplacée, et le grapheur refusait la
	// suite qui la cite (revue du lot 5b)
	const withCalls = subscriptsAsCalls(expanded, functions, name);
	// Pour dériver (et pour une fonction à paramètre, V56) : une fonction citée
	// EN ATTENTE est remplacée aussi — `g(x) = f(x)+1` avec `f(x) = a x` vaut
	// `a x + 1`, et `.dériver g` répondait f'(x)
	const cited: FunctionBindings =
		options?.forDerivation === true
			? {
					...Object.fromEntries(Object.entries(derivableFunctions).filter(([n]) => n !== name)),
					...functions
				}
			: functions;
	const keep = options?.keepNames;
	const values =
		options?.keepValues === true
			? {}
			: keep === undefined
				? variables
				: Object.fromEntries(Object.entries(variables).filter(([n]) => !keep.has(n)));
	const substituted = substituteAll(withCalls, values, substituteFunction, { functions: cited });

	// Un angle mesuré pris par un cos, un sin : un nombre de radians (le moteur
	// n'évalue pas le cos d'une grandeur dans une fonction — revue de la PR 2)
	return { ok: true, ast: radiansInTrigonometry(substituted) };
}

/**
 * L'ARBRE qu'affiche la carte `f′` : la dérivée calculée, noms et paramètres
 * substitués, mise au propre — sans jamais repasser par le texte.
 *
 * ⚠️ La carte relisait `expressionOf` (écriture maison) avec `astOf` : chaque
 * aller-retour texte rouvrait un défaut (`sin` relu `s i n`, `\\pi x` collé,
 * `x^{-2/3}/3` en barre oblique). Ici, l'arbre va droit à `toLatex`.
 *
 * La forme finale de f′ (D1 et Q18) calculée sur f DÉJÀ substituée, une seule
 * fois (`finalDerivativeOf`) : les paramètres (a = 3) et les fonctions citées
 * (`g(2x)`) n'arrivent qu'à la substitution — dériver avant, puis remettre en
 * forme après, appliquait la forme finale deux fois et la carte divergeait du
 * bouton « Dériver » (`−1/(2x²)` contre `−2/(4x²)`, revue du lot 5a). Même
 * calcul que le bouton et `.dériver` : étapes pédagogiques, puis
 * `finalDerivative` avec le domaine de f (S3). Un nom qui n'est pas une
 * dérivée, ou une f qui ne se substitue pas : la dérivée de `expandDerivatives`,
 * déjà mise en forme.
 */
export function derivativeAstOf(
	memory: ObjectMemory,
	name: string
):
	{ readonly ok: true; readonly ast: MathNode } | { readonly ok: false; readonly message: string } {
	// La carte elle-même d'abord : son état (erreur, en attente) décide de l'affichage
	const result = substitutedAstOf(memory, name);
	if (!result.ok) return result;
	const derivative = derivativeOf(name);
	if (derivative === null) return result;
	const f = substitutedAstOf(memory, derivative.base, { forDerivation: true });
	const ast = f.ok ? finalDerivativeOf(f.ast, derivative.order) : null;
	return ast === null ? result : { ok: true, ast };
}

export function expressionOf(
	memory: ObjectMemory,
	name: string,
	options?: { readonly forDerivation?: boolean }
): Substituted {
	const result = substitutedAstOf(memory, name, options);
	return result.ok ? { ok: true, expression: toCustom(result.ast) } : result;
}

/**
 * Ce qu'une cellule de la grille sait des objets de l'atelier (tableur, lot 2) :
 * préparé UNE fois par recalcul de la grille — `bindingsOf` relit chaque
 * définition, le refaire pour chaque cellule coûterait des milliers de lectures.
 *
 * `expand` fait ce que fait une ligne de Calcul : dérivées (`f'`) et
 * réciproques (`f⁻¹`) développées, appels de suites (`u_n`), puis valeurs et
 * fonctions de l'atelier remplacées. Rend le refus d'une `f⁻¹` impossible.
 */
export interface GridContext {
	/** Les VALEURS de l'atelier remplacées, seulement (contrôle d'intervalle de `f(b)`). */
	values(ast: MathNode): MathNode;
	expand(
		ast: MathNode
	):
		| { readonly ok: true; readonly ast: MathNode }
		| { readonly ok: false; readonly message: string };
}

export function gridContext(memory: ObjectMemory): GridContext {
	const { variables, functions, derivableFunctions, reciprocals } = bindingsOf(memory, '');
	return {
		values: (ast) => substituteAll(ast, variables, substituteFunction, { functions: {} }),
		expand(ast) {
			let expanded: MathNode;
			try {
				expanded = expandDerivatives(ast, derivableFunctions, reciprocals);
			} catch (error) {
				if (error instanceof ReciprocalUnavailable) return { ok: false, message: error.message };
				return { ok: false, message: 'Une dérivée citée ne se calcule pas.' };
			}
			const withCalls = subscriptsAsCalls(expanded, functions, '');
			return {
				ok: true,
				ast: substituteAll(withCalls, variables, substituteFunction, { functions })
			};
		}
	};
}

/** `v_n` → `v(n)` pour chaque autre suite explicite liée. */
function subscriptsAsCalls(
	ast: MathNode,
	functions: Readonly<Record<string, FunctionDefinition>>,
	self: string
): MathNode {
	return transformAST(ast, {
		enterSubscript: (node) =>
			node.base.type === 'variable' && node.base.name !== self && node.base.name in functions
				? { type: 'function', name: node.base.name, args: [node.subscript] }
				: undefined
	});
}

// =============================================================================
// Les termes d'une suite (lot 5)
// =============================================================================

/** Ce que rend `termsOf` : les termes, ou pourquoi on ne peut pas les calculer. */
export type Terms =
	| { readonly ok: true; readonly terms: readonly SequenceTerm[] }
	| { readonly ok: false; readonly message: string };

/**
 * Les termes d'une suite, du premier jusqu'au rang `lastIndex`.
 *
 * Réutilise le calcul du grapheur (`computeSequenceTerms`) : la définition
 * reçoit d'abord ses noms (valeurs, fonctions), puis le terme précédent —
 * écrit `u_n` ou `u(n)`, les deux (décision S2) — devient la variable que le
 * grapheur itère. Le premier terme est toute expression qui a une valeur (Q-C5-1).
 */
export function termsOf(memory: ObjectMemory, name: string, lastIndex: number): Terms {
	const object = memory.get(name);
	if (object === undefined || object.kind !== 'sequence') {
		return { ok: false, message: `« ${name} » n'est pas une suite.` };
	}
	const substituted = substitutedAstOf(memory, name);
	if (!substituted.ok) return substituted;
	const parsed = substituted.ast;

	let ast: MathNode;
	try {
		ast = previousTermAsVariable(parsed, name);
	} catch (error) {
		return { ok: false, message: error instanceof Error ? error.message : String(error) };
	}

	let firstTerm: number | null = null;
	if (object.mode === 'recurrence') {
		const first = firstTermValue(memory, object.firstTerm);
		if (typeof first === 'string') return { ok: false, message: first };
		firstTerm = first;
	}

	const terms = computeSequenceTerms(
		{ mode: object.mode, ast, firstIndex: object.firstIndex, firstTerm },
		lastIndex
	);
	return { ok: true, terms };
}

/**
 * Le premier terme d'une récurrence, lu : TOUTE expression qui a une valeur
 * (Q-C5-1, David, 2026-12-02 — `3/2`, `sqrt(2)`, `a + 1` qui suit a), ses noms
 * remplacés par les objets prêts de l'atelier. Le refus sinon : une lettre sans
 * valeur (`z`), une grandeur (elle perdrait son unité en silence — revue du lot
 * 5a, M1), un terme de la suite elle-même.
 */
function firstTermRead(
	memory: ObjectMemory,
	firstTerm: string
): { readonly ast: MathNode; readonly value: number } | string {
	const written = firstTerm.replace(/\{,\}/g, ',');
	const plain = readNumber(written);
	const number = plain === null ? null : astOf(written);
	if (plain !== null && number !== null) return { ast: number, value: plain };
	const noValue = `Le premier terme « ${firstTerm} » n'a pas de valeur : il faut un nombre, ou un calcul qui en donne un (3/2, a + 1).`;
	for (const { name } of referencesOf(firstTerm, 'text', memory.functionNames)) {
		const cited = memory.get(name);
		if (cited?.kind === 'value' && cited.unit !== undefined) {
			return `Le premier terme « ${firstTerm} » est une grandeur en ${cited.unit} : une suite prend un nombre.`;
		}
		const ready =
			cited?.status === 'ok' &&
			(cited.kind === 'value' ||
				cited.kind === 'function' ||
				(cited.kind === 'sequence' && cited.mode === 'explicit'));
		if (!ready) return noValue;
	}
	// `f(3)` avec f sur [0 ; 2] : pas de valeur — l'ensemble n'est pas dans la formule
	const outside = outsideIntervalRefusal((name) => memory.get(name), firstTerm);
	if (outside !== null) return outside;
	const substituted = substitutedTextOf(memory, firstTerm, 'text');
	if (!substituted.ok) return noValue;
	let value: unknown;
	try {
		const result = evaluate(substituted.ast, { mode: 'decimal' });
		value = result.status === 'value' ? result.value : null;
	} catch {
		return noValue;
	}
	return typeof value === 'number' && Number.isFinite(value)
		? { ast: substituted.ast, value }
		: noValue;
}

/** L'arbre du premier terme, ses noms remplacés ; `null` s'il n'a pas de valeur. */
function firstTermAst(memory: ObjectMemory, firstTerm: string): MathNode | null {
	const read = firstTermRead(memory, firstTerm);
	return typeof read === 'string' ? null : read.ast;
}

/** La valeur numérique du premier terme, ou la phrase du refus. */
export function firstTermValue(memory: ObjectMemory, firstTerm: string): number | string {
	const read = firstTermRead(memory, firstTerm);
	return typeof read === 'string' ? read : read.value;
}

/**
 * `u_n` et `u(n)` deviennent le terme précédent que le grapheur itère.
 *
 * ⚠️ Seul le terme de rang n est permis : `u(n-1)` ou `u_{n+1}` feraient une
 * récurrence d'un autre ordre, que le grapheur ne calcule pas — on le dit.
 */
function previousTermAsVariable(ast: MathNode, name: string): MathNode {
	const isN = (node: MathNode) => node.type === 'variable' && node.name === INDEX_VARIABLE;
	const shifted = () =>
		new Error(`Seul « ${name}(n) » est accepté : une récurrence d'ordre 1 ne décale pas le rang.`);
	return transformAST(ast, {
		enterSubscript: (node) => {
			if (node.base.type !== 'variable' || node.base.name !== name) return undefined;
			if (!isN(node.subscript)) throw shifted();
			return { type: 'variable', name: PREV_TERM_VARIABLE };
		},
		enterFunction: (node) => {
			if (node.name !== name) return undefined;
			if (node.args.length !== 1 || !isN(node.args[0])) throw shifted();
			return { type: 'variable', name: PREV_TERM_VARIABLE };
		}
	});
}

/**
 * Le LaTeX qu'attend le grapheur pour tracer une suite, ou `null`.
 *
 * Les autres noms sont remplacés (valeurs, fonctions explicites), et le terme
 * précédent est écrit `u_n` — la seule forme que `parseSequence` du grapheur
 * relit ; l'élève, lui, a pu écrire `u(n)` (décision S2).
 */
export function graphLatexOf(memory: ObjectMemory, name: string): string | null {
	const substituted = substitutedAstOf(memory, name);
	if (!substituted.ok) return null;
	const parsed = substituted.ast;
	const rewritten = transformAST(parsed, {
		enterFunction: (node) =>
			node.name === name && node.args.length === 1
				? { type: 'subscript', base: { type: 'variable', name }, subscript: node.args[0] }
				: undefined
	});
	return toLatex(rewritten);
}
