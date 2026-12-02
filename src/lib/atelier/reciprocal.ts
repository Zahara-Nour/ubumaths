/**
 * Atelier — la réciproque d'une fonction de l'atelier
 *
 * Lot 3 de `docs/archive/wip/atelier-reciproque-phase0.md` (R1-R4, Q5 = (b)) : le
 * moteur (`computeReciprocal`, `mathAST/reciprocal/`) calcule, l'atelier lui
 * passe f (noms remplacés), son intervalle et sa lettre, puis range la réponse
 * dans la carte `f⁻¹` — formule, et ensemble de départ comme `interval`.
 *
 * **Paramètres** (décision de David, cas 1) : f cite des valeurs de l'atelier
 * (`f(x) = a x + b`, curseurs). La réciproque est JUGÉE avec leurs valeurs
 * actuelles (bijectivité, ensembles, branche), et ÉCRITE avec leurs lettres
 * quand le solveur sait résoudre `y = a x + b` et que sa solution coïncide,
 * valeurs remplacées, avec la réciproque jugée (`(x − b)/a`). Sinon la formule
 * garde les nombres : juste, mais elle ne suit plus le curseur qu'au recalcul.
 *
 * @module atelier/reciprocal
 */

import type { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import type { MathNode, SubscriptNode } from '#lib/mathAST/types.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { computeReciprocal, type ReciprocalResult } from '#lib/mathAST/reciprocal/index.ts';
import {
	reciprocalAnswerLatex,
	reciprocalAnswerText
} from '#lib/mathAST/cli/core/reciprocal-answer.ts';
import { computeNumericValueOrInfinity } from '#lib/mathAST/eval/numeric-value.ts';
import { textbookWriting } from '#lib/mathAST/reciprocal/writing.ts';
import { solve } from '#lib/mathAST/solve/solve.ts';
import { isSolverFailure } from '#lib/mathAST/solve/types.ts';
import { equals, variable as variableNode } from '#lib/mathAST/factory.ts';
import { getVariables, substitute } from '#lib/mathAST/eval/substitute.ts';
import { hideIndexedNames } from '#lib/mathAST/common/indexed-names.ts';
import { containsValue, intersect, isEmpty } from '#lib/mathAST/domain/algebra.ts';
import { formatInterval } from '#lib/mathAST/domain/format.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import {
	citedReciprocalSet,
	citesReciprocal as citesWrittenReciprocal
} from '#lib/mathAST/cli/core/context-reciprocals.ts';
import { substitutedAstOf } from './engine';
import { derivativeOf, displayName, reciprocalOf } from './names';
import { intervalDomainOf, intervalText, readInterval, type CitedInterval } from './interval';
import { INTERNAL_LETTER, renameVariableIn, typedLetterOf } from './letter';
import { astOf } from './parse';

// =============================================================================
// Types
// =============================================================================

/** La ligne de Calcul : la réponse (formule et ensembles), les étapes, une note. */
export interface ReciprocalLine {
	readonly answer: string;
	readonly steps: readonly RenderedStep[];
	readonly note?: string;
}

/** La réciproque calculée pour la carte `f⁻¹`, ou le refus en français. */
export type ReciprocalOutcome =
	| {
			readonly ok: true;
			/** La formule en x, en notation texte (provenance `text`). */
			readonly definition: string;
			/** Le texte de la ligne : `f⁻¹(x) = (x-3)/2, ℝ → ℝ` */
			readonly text: string;
			/** L'ensemble de départ f(I), relisible par `readInterval` ; absent pour ℝ. */
			readonly interval?: string;
			readonly line: ReciprocalLine;
	  }
	| {
			readonly ok: false;
			readonly message: string;
			/** Le message cite des formules en `$…$` (réciproques par morceau). */
			readonly formulas?: true;
	  };

// =============================================================================
// Constantes
// =============================================================================

/** Lettres possibles pour le second membre de `y = f(x)` quand f garde ses paramètres. */
const SECOND_MEMBER_LETTERS = ['y', 'u', 'w', 'z', 'v', 's'];

/** Points où la formule à lettres doit rendre la même valeur que la réciproque jugée. */
const CHECK_POINTS = [-3.7, -1.3, -0.4, 0.35, 1.2, 2.6, 7.9, 23];

const TOLERANCE = 1e-7;

/** Au-delà, le plus ancien calcul est oublié (un curseur en produit un par cran). */
const CACHE_SIZE = 64;

/**
 * Les calculs déjà faits : `recomputeAll` refait la carte `f⁻¹` à chaque
 * mutation de l'atelier, et `computeReciprocal` (variations, solveur) n'est
 * pas gratuit. La clé contient tout ce dont dépend le résultat.
 */
const cache = new Map<string, ReciprocalOutcome>();

// =============================================================================
// Fonctions
// =============================================================================

/** Ce que rend le moteur, mis en cache. */
function cached(key: string, compute: () => ReciprocalOutcome): ReciprocalOutcome {
	const known = cache.get(key);
	if (known !== undefined) return known;
	const fresh = compute();
	if (cache.size >= CACHE_SIZE) cache.delete(cache.keys().next().value as string);
	cache.set(key, fresh);
	return fresh;
}

/**
 * ⚠️ `formulas` (composées par `{@html}`) seulement pour un refus `not-bijective`
 * du moteur : ses `$…$` viennent de `toLatex`, jamais d'un texte saisi.
 */
function refused(message: string, formulas = false): ReciprocalOutcome {
	return { ok: false, message, ...(formulas && { formulas: true as const }) };
}

/** Le type d'un objet, dans la phrase de refus (« a est une valeur »). */
const KIND_NAMES = {
	value: 'une valeur',
	sequence: 'une suite',
	list: 'une liste',
	point: 'un point',
	curve: 'une courbe'
} as const;

/**
 * La réciproque de la fonction `base` de l'atelier, sur `on` (tapé après
 * « sur ») s'il est donné, sinon sur l'intervalle de f, sinon sur son domaine.
 *
 * ⚠️ `on` est CROISÉ avec l'ensemble de f, recalculé à chaque appel : f définie
 * sur [0 ; +∞[ n'existe pas sur ]−∞ ; 0], et une f redéfinie plus tard n'est
 * jamais écrasée par un intervalle figé (revue de #1328). Vide → refus.
 */
export function reciprocalOfFunction(
	memory: ObjectMemory,
	base: string,
	on?: string
): ReciprocalOutcome {
	const object = memory.get(base);
	if (object === undefined) return refused(`« ${base} » n'existe pas dans l'atelier.`);
	const shown = displayName(base);
	if (object.kind !== 'function') {
		return refused(
			`Seule une fonction a une réciproque : « ${shown} » est ${KIND_NAMES[object.kind]}.`
		);
	}
	const owner = reciprocalOf(base);
	if (owner !== null) return refused(`La réciproque de ${shown}, c'est ${owner}.`);
	if (derivativeOf(base) !== null) {
		return refused(
			`${shown} suit sa fonction : pas de carte réciproque pour une dérivée. Tape .réciproque suivi de sa formule.`
		);
	}
	if (object.status !== 'ok') {
		return refused(
			object.definition.trim() === ''
				? `« ${shown} » est vide : il n'y a rien à inverser.`
				: (object.message ?? `« ${shown} » ne se lit pas : il faut la corriger d'abord.`)
		);
	}

	const letter = typedLetterOf(memory, object);
	const own = intervalDomainOf(object);
	let domain: Domain | null = own;
	if (on !== undefined) {
		const read = readInterval(on, letter);
		if (!read.ok) return refused(read.message);
		domain = read.domain === null ? own : own === null ? read.domain : intersect(read.domain, own);
		if (domain !== null && isEmpty(domain)) {
			return refused(`${shown} n'est définie que sur ${intervalText(own!)}.`);
		}
		// Réduite à un point : le moteur y verrait une constante (revue de #1328)
		const point = domain === null ? null : singlePoint(domain);
		if (point !== null && read.domain !== null && own !== null) {
			return refused(
				`${shown} n'est définie que sur ${intervalText(own)} : sur ${intervalText(read.domain)}, il ne reste que ${toCustom(point).replace(/-/g, '−')}.`
			);
		}
	}

	const numeric = substitutedAstOf(memory, base);
	const lettered = substitutedAstOf(memory, base, { keepValues: true });
	if (!numeric.ok) return refused(numeric.message);
	if (!lettered.ok) return refused(lettered.message);
	// `x_1` est UN paramètre, pas x : ses noms indicés deviennent des variables
	// (`hideIndexedNames`), que le solveur ne confond plus avec x (2026-10-19)
	const letteredAst = hideIndexedNames(lettered.ast, latinBase).node;
	const parameters = [...getVariables(letteredAst)].filter((v) => v !== INTERNAL_LETTER).sort();
	const values = parameterValues(memory, parameters);

	const key = [
		toCustom(numeric.ast),
		toCustom(letteredAst),
		domain === null ? '' : formatInterval(domain),
		letter,
		shown,
		JSON.stringify(values)
	].join('|');
	return cached(key, () => {
		const result = computeReciprocal(inLetter(numeric.ast, letter), {
			variable: letter,
			name: shown,
			...(domain !== null && { interval: domain })
		});
		return outcomeOf(result, { lettered: letteredAst, values, letter, name: shown });
	});
}

/** Les valeurs actuelles des paramètres cités par f (`a = 2`). */
function parameterValues(
	memory: ObjectMemory,
	parameters: readonly string[]
): Record<string, number> {
	const values: Record<string, number> = {};
	for (const name of parameters) {
		const read = substitutedAstOf(memory, name);
		const value = read.ok ? computeNumericValueOrInfinity(read.ast) : null;
		if (value !== null) values[name] = value;
	}
	return values;
}

/**
 * Seuls les noms indicés LATINS deviennent des variables (`x_1`), comme dans le
 * pipeline du moteur : `\alpha_1` reste un indice, nommé « α₁ » dans un refus
 * (avec la variable `alpha_1`, il demandait « alpha_1 = 2 », qui ne se tape pas).
 */
function latinBase(_name: string, node: SubscriptNode): boolean {
	return node.base.type === 'variable';
}

/** L'arbre de f, rangé en x, écrit dans la lettre de l'élève. */
function inLetter(ast: MathNode, letter: string): MathNode {
	return letter === INTERNAL_LETTER ? ast : renameVariableIn(ast, INTERNAL_LETTER, letter);
}

/** `a = 0,5` : la valeur d'un paramètre dans un message. */
function valueText(name: string, value: number): string {
	return `${name} = ${String(Number(value.toPrecision(12))).replace('.', ',')}`;
}

/** `a = 2 et b = 3` */
function valuesText(values: Readonly<Record<string, number>>): string {
	const parts = Object.entries(values).map(([name, value]) => valueText(name, value));
	return parts.length <= 1 ? parts.join('') : `${parts.slice(0, -1).join(', ')} et ${parts.at(-1)}`;
}

function outcomeOf(
	result: ReciprocalResult,
	context: {
		readonly lettered: MathNode;
		readonly values: Readonly<Record<string, number>>;
		readonly letter: string;
		readonly name: string;
	}
): ReciprocalOutcome {
	const { lettered, values, letter, name } = context;
	const withParameters = Object.keys(values).length > 0;
	if (!result.ok) {
		const { refusal } = result;
		const formulas = refusal.kind === 'not-bijective' && refusal.message.includes('$');
		if (!withParameters) return refused(refusal.message, formulas);
		// Cas 1 de David : « pour a = 0, f est constante : pas de réciproque »
		return refused(
			refusal.kind === 'constant'
				? `Pour ${valuesText(values)}, ${name} est constante : pas de réciproque.`
				: `Pour ${valuesText(values)} : ${refusal.message}`,
			formulas
		);
	}

	const numericFormula =
		letter === INTERNAL_LETTER
			? result.expression
			: renameVariableIn(result.expression, letter, INTERNAL_LETTER);
	const formula = withParameters
		? (letteredFormula(lettered, numericFormula, result.departure, values) ?? numericFormula)
		: numericFormula;

	const departure = formatInterval(result.departure);
	const read = readInterval(departure);
	const [solveStep, renameStep, setsStep] = result.steps;
	// `f⁻¹(x) = …, départ → arrivée` : la forme du registre (`reciprocal-answer.ts`)
	const shownFormula = inLetter(formula, letter);
	const sets = [result.departure, result.arrival] as const;
	return {
		ok: true,
		definition: toCustom(formula),
		text: reciprocalAnswerText(name, letter, shownFormula, ...sets),
		// `ℝ` ne restreint rien ; un ensemble illisible (borne par conditions) non
		// plus : la courbe se trace alors entière, comme pour une fonction
		...(read.ok && read.domain !== null && { interval: departure }),
		line: {
			answer: reciprocalAnswerLatex(name, letter, shownFormula, ...sets),
			steps: [solveStep, renameStep, setsStep].filter((s) => s !== undefined),
			...(withParameters && {
				note:
					formula === numericFormula
						? `Calculée avec ${valuesText(values)} ; la carte ${name}⁻¹ suit les curseurs.`
						: `Étapes faites avec ${valuesText(values)} ; la carte ${name}⁻¹ suit les curseurs.`
			})
		}
	};
}

/**
 * La réciproque écrite avec les lettres des paramètres (`(x − b)/a`), ou
 * `null` : le solveur ne sait pas résoudre `y = f(x)` avec ses lettres, ou
 * aucune de ses solutions ne rend, valeurs remplacées, la réciproque jugée.
 */
function letteredFormula(
	lettered: MathNode,
	numeric: MathNode,
	departure: Domain,
	values: Readonly<Record<string, number>>
): MathNode | null {
	const used = getVariables(lettered);
	const y = SECOND_MEMBER_LETTERS.find((l) => !used.has(l) && !(l in values));
	if (y === undefined) return null;
	let solutions;
	try {
		const solved = solve(equals(variableNode(y), lettered), { variable: INTERNAL_LETTER });
		if (isSolverFailure(solved) || solved.periodicSolutions) return null;
		solutions = solved.solutions;
	} catch {
		return null;
	}
	const at = (node: MathNode, t: number) =>
		computeNumericValueOrInfinity(substitute(node, { [INTERNAL_LETTER]: t }));
	const points = CHECK_POINTS.filter((t) => {
		if (!containsValue(departure, t)) return false;
		const expected = at(numeric, t);
		return expected !== null && Number.isFinite(expected);
	});
	if (points.length < 2) return null;
	for (const solution of solutions) {
		const candidate = substitute(textbookWriting(solution.value, y), {
			[y]: variableNode(INTERNAL_LETTER)
		});
		const valued = substitute(candidate, values);
		const agrees = points.every((t) => {
			const [got, expected] = [at(valued, t), at(numeric, t)];
			return (
				got !== null &&
				expected !== null &&
				Math.abs(got - expected) <= TOLERANCE * Math.max(1, Math.abs(expected))
			);
		});
		if (agrees) return candidate;
	}
	return null;
}

/** Une fonction de l'atelier, qui a donc une réciproque à calculer (`f⁻¹`). */
function isAtelierFunction(memory: ObjectMemory, name: string): boolean {
	return memory.get(name)?.kind === 'function';
}

/** La saisie (réciproques écrites `f^{-1}`) cite-t-elle une réciproque ? */
export function citesReciprocal(memory: ObjectMemory, text: string): boolean {
	return citesWrittenReciprocal(text, (name) => isAtelierFunction(memory, name));
}

/** L'ensemble de départ de f⁻¹ calculée, ou `null` (ℝ, ou un ensemble que l'atelier ne relit pas). */
export function departureOf(outcome: ReciprocalOutcome): Domain | null {
	if (!outcome.ok || outcome.interval === undefined) return null;
	const read = readInterval(outcome.interval);
	return read.ok ? read.domain : null;
}

/**
 * L'ensemble sur lequel une définition qui cite `f⁻¹` est étudiée — celui que la
 * mémoire hérite (`citedReciprocalSet`, la lecture du registre), d'après les objets.
 */
export function citedReciprocalInterval(
	memory: ObjectMemory,
	typed: string,
	variable: string,
	others: (typed: string) => CitedInterval | null
): CitedInterval | null {
	return citedReciprocalSet(
		{
			isFunction: (name) => isAtelierFunction(memory, name),
			departureOf: (base) => departureOf(memory.reciprocalOutcome(base)),
			parse: (written) => astOf(written, 'text')
		},
		typed,
		variable,
		others
	);
}

/** Un morceau d'un message : du texte, ou une formule LaTeX (entre `$…$`). */
export interface MessagePart {
	readonly math: boolean;
	readonly text: string;
}

/**
 * Un refus de réciproque coupé en texte et formules (`$f^{-1}(x) = \sqrt{x}$`),
 * pour que la vue compose les formules. Un `$` sans son pair reste du texte.
 */
export function messageParts(message: string): MessagePart[] {
	const parts: MessagePart[] = [];
	const pattern = /\$([^$]+)\$/g;
	let last = 0;
	for (const match of message.matchAll(pattern)) {
		if (match.index > last) parts.push({ math: false, text: message.slice(last, match.index) });
		parts.push({ math: true, text: match[1] });
		last = match.index + match[0].length;
	}
	if (last < message.length) parts.push({ math: false, text: message.slice(last) });
	return parts;
}

/** Le seul point d'un ensemble réduit à `[a ; a]`, ou `null`. */
function singlePoint(domain: Domain): MathNode | null {
	if (domain.kind !== 'interval_set' || domain.intervals.length !== 1) return null;
	const { lower, upper } = domain.intervals[0];
	if (lower.type !== 'closed' || upper.type !== 'closed') return null;
	const a = computeNumericValueOrInfinity(lower.value);
	const b = computeNumericValueOrInfinity(upper.value);
	return a !== null && b !== null && Math.abs(a - b) < 1e-12 ? lower.value : null;
}
