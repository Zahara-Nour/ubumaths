/**
 * L'ensemble de définition des fonctions de l'appelant, lu dans une ligne
 * (ADR 0048 ; registre-reference, étape C, PR C6a) : ce que l'Atelier faisait à
 * la main avant d'appeler le registre (`atelier/interval.ts`), et que `pnpm math`
 * et la calculatrice n'avaient pas.
 *
 * - `f(5)` avec f sur [0 ; 2] : le refus d'une image hors de l'ensemble (I4) ;
 * - `.résoudre f(x) = 4`, `.variations f` : l'ensemble sur lequel la commande
 *   étudie les fonctions qu'elle cite (lot 2), `f(2x)` compris quand l'argument
 *   est affine (chantier composees), refusé sinon ;
 * - `.évaluer f en x=5`, `.intégrer f de a à b` : le refus de ce qui sort de
 *   l'ensemble (décision b).
 *
 * Les fonctions lisent les ensembles par un `SetLookup` : le registre le
 * fabrique d'après le contexte de calcul (`setLookupOf`), la mémoire des objets
 * d'après ses objets (elle hérite les ensembles avec `citedSet`).
 *
 * @module mathAST/cli/core/context-sets
 */

import type { MathNode } from '../../types';
import type { Domain, Endpoint, Interval } from '../../domain/types';
import type { CalculationContext } from './calculation-context';
import { containsValue, difference, intersect, isEmpty } from '../../domain/algebra';
import { expandExcludedPoints } from '../../domain/validation/compare-domains';
import { computeDomain } from '../../domain/compute';
import { formatInterval } from '../../domain/format';
import { bound, endpointToNumber } from '#lib/math/intervals/index.ts';
import { divide, number, subtract } from '../../factory';
import { polynomialCoefficients } from '../../normal/canonical-form';
import { computeNumericValue } from '../../eval/numeric-value';
import { exactValueToShow } from '../../eval/exact-value';
import { evaluate } from '../../eval';
import { getVariables, substitute } from '../../eval/substitute';
import { hideIndexedNames } from '../../common/indexed-names';
import { evaluateNodeToApproximatedNumber } from '../../eval/evaluate';
import { pointTextOf, type LimitPoint } from './limit-answer';
import { findNodes } from '../../transforms';
import { isUnit } from '../../guards';
import { parse } from './pipeline';
import { createEvalState } from './eval-state';

// =============================================================================
// Types
// =============================================================================

/** Ce que la lecture des ensembles a besoin de savoir des objets de l'appelant. */
export interface SetLookup {
	/** L'ensemble de la fonction `name` (choisi, hérité), ou `null` : définie sur son domaine. */
	readonly domainOf: (name: string) => Domain | null;
	/** La valeur d'un argument écrit (`2+3`, `b` qui vaut 5), ou `null` s'il dépend d'une lettre libre. */
	readonly constant: (written: string) => number | null;
	/** Un objet porte-t-il ce nom (`f_3`) ? */
	readonly has: (name: string) => boolean;
	/** L'arbre d'une expression écrite, ou `null`. */
	readonly parse: (written: string) => MathNode | null;
}

/** Ce que l'étude d'une commande tire des fonctions qu'elle cite (`citedSet`). */
export type CitedSet =
	| {
			readonly kind: 'restricted';
			readonly domain: Domain;
			readonly name: string;
			/** Les composées traduites (`f(2x)`, u affine) : la condition de chacune */
			readonly conditions: readonly ComposedCondition[];
	  }
	/** `f(x²)` : u n'est pas affine, l'ensemble de x ne se calcule pas — refusé (Q1) */
	| {
			readonly kind: 'composed';
			readonly call: string;
			readonly name: string;
			readonly argument: string;
			readonly set: Domain;
	  };

/**
 * Chantier composees (2026-10-26) : dans `f(2x)`, avec f définie sur I,
 * `argument` (2x) doit être dans `set` (I), donc x dans `within`.
 */
export interface ComposedCondition {
	readonly argument: string;
	readonly set: Domain;
	readonly within: Domain;
}

// =============================================================================
// Constantes
// =============================================================================

/**
 * Le début d'un appel `f(`, dérivée comprise (`f'(5)`, `f′(5)` : f′ hérite de
 * l'ensemble de f, lot 2) ; l'argument va jusqu'à la parenthèse qui ferme
 * (`f(sqrt(9))`, `f((-1))`, V179).
 */
const CALL_START = /(?<![A-Za-z_\\])([A-Za-z](?:_\d+)?)(['′]*)\(/g;

/** `\left(` et `\right)` du champ de maths : des parenthèses (V179). */
const SIZED_PARENTHESIS = /\\(?:left|right)(?=[()])/g;

/**
 * `f_3`, `f_{12}` : la valeur f(3) écrite avec un indice — pas après une lettre
 * (`ab_3`, `\\mu_3`), ni devant une parenthèse (`f_3(2)` appelle la fonction `f_3`).
 */
const INDEXED_CALL =
	/(?<![A-Za-z_\\])([A-Za-z])_(?:(\d+)|\{\s*(\d+)\s*\})(?![\d'’]|\s*(?:\(|\\left))/g;

/** Un nom de fonction cité, dérivée comprise : `f`, `f'`, `f′`, `f_1`. */
const CITED_NAME = /(?<![A-Za-z_\\])([A-Za-z](?:_\d+)?)(['′]*)/g;

/** Les signes primes typographiques, jusqu'à la tierce. */
const PRIMES = ['', '′', '″', '‴'];

// =============================================================================
// Fonctions
// =============================================================================

/** `f` et ses primes tels qu'on les AFFICHE : `f'` s'écrit `f′`. */
function shownName(name: string, primes: number): string {
	return `${name}${PRIMES[primes] ?? '′'.repeat(primes)}`;
}

/**
 * L'ensemble à l'écran : `[0 ; +∞[`, signe moins typographique, virgule
 * décimale (`]1,5 ; +∞[` — le moteur écrit `1.5`). Les bornes sont séparées
 * par « ; » : la virgule ne s'y confond pas.
 */
export function intervalText(domain: Domain): string {
	return formatInterval(domain)
		.replace(/-/g, '−')
		.replace(/(\d)\.(\d)/g, '$1,$2');
}

/** « 5 n'est pas dans l'ensemble de définition de f, [0 ; 2]. » */
export function outsideIntervalMessage(name: string, written: string, domain: Domain): string {
	return `${written} n'est pas dans l'ensemble de définition de ${name}, ${intervalText(domain)}.`;
}

/** Les appels `f(…)` d'un texte, argument entier (parenthèses équilibrées). */
function callsIn(input: string): { name: string; primes: string; argument: string }[] {
	const calls: { name: string; primes: string; argument: string }[] = [];
	for (const match of input.matchAll(CALL_START)) {
		const start = (match.index ?? 0) + match[0].length;
		let depth = 1;
		let end = start;
		while (end < input.length && depth > 0) {
			if (input[end] === '(') depth++;
			else if (input[end] === ')') depth--;
			end++;
		}
		if (depth === 0)
			calls.push({ name: match[1], primes: match[2], argument: input.slice(start, end - 1) });
	}
	return calls;
}

/**
 * I4 : le refus d'un calcul qui évalue une fonction hors de son ensemble
 * (`f(5)` avec f sur [0 ; 2]), ou `null`. Seuls les arguments NOMBRES sont
 * jugés (`f(2+3)`, `f(sqrt(9))`, `f\left(-1\right)` compris) ; `f(x+1)` est
 * une expression, pas une image.
 */
export function outsideSetRefusal(lookup: SetLookup, typed: string): string | null {
	const input = typed.replace(SIZED_PARENTHESIS, '');
	for (const { name, primes, argument } of callsIn(input)) {
		const domain = lookup.domainOf(name);
		if (domain === null) continue;
		const value = lookup.constant(argument);
		if (value === null || containsValue(domain, value)) continue;
		return outsideIntervalMessage(
			shownName(name, primes.length),
			shownWritten(unwrapped(argument)),
			domain
		);
	}
	// `f_3` : f(3), que le registre lit lui-même dans l'arbre (PR C5)
	for (const [, name, plain, braced] of input.matchAll(INDEXED_CALL)) {
		const index = plain ?? braced;
		if (lookup.has(`${name}_${index}`)) continue;
		const domain = lookup.domainOf(name);
		if (domain === null || containsValue(domain, Number(index))) continue;
		return outsideIntervalMessage(name, index, domain);
	}
	return null;
}

/**
 * Lot 2 : l'ensemble sur lequel une commande étudie les fonctions qu'elle cite
 * (`.variations f`, `.résoudre f(x) = 4`, `f′` compris) — l'intersection de
 * leurs ensembles —, ou `null` si aucune n'en a.
 *
 * Une fonction citée SEULE ou appelée sur l'inconnue (`f`, `f(x)`, `f'(t)`)
 * restreint l'inconnue. Appelée sur un nombre ou une autre lettre (`f(a)`),
 * elle vaut un nombre : rien à restreindre. Appelée sur une expression de
 * l'inconnue (`f(2x)`), c'est 2x qui doit être dans l'ensemble : traduit pour
 * une expression affine, refusé sinon (`composed`).
 *
 * @param typed - L'expression tapée, AVANT le remplacement des noms
 * @param variable - L'inconnue étudiée
 */
export function citedSet(lookup: SetLookup, typed: string, variable: string): CitedSet | null {
	const unknown = new RegExp(`(?<![A-Za-z_\\\\])${variable}(?![A-Za-z_0-9])`);
	let domain: Domain | null = null;
	let first: string | null = null;
	const conditions: ComposedCondition[] = [];
	for (const match of typed.matchAll(CITED_NAME)) {
		const [whole, name, primes] = match;
		const after = typed.slice(match.index + whole.length);
		// Un mot plus long (`sin`, `ln`) n'est pas un nom
		if (/^[A-Za-z0-9_]/.test(after)) continue;
		const own = lookup.domainOf(name);
		if (own === null) continue;
		const shown = shownName(name, primes.length);
		const argument = callArgument(after);
		let within = own;
		if (argument !== null && argument !== variable) {
			if (!unknown.test(argument)) continue;
			const node = lookup.parse(argument);
			const preimage = node === null ? null : affinePreimage(node, variable, own);
			if (preimage === null) {
				return { kind: 'composed', call: `${shown}(${argument})`, name: shown, argument, set: own };
			}
			within = preimage;
			conditions.push({ argument, set: own, within });
		}
		domain = domain === null ? within : intersect(domain, within);
		first ??= shown;
	}
	return domain === null || first === null
		? null
		: { kind: 'restricted', domain, name: first, conditions };
}

/**
 * `f(x²)` quand f a un ensemble : x² devrait y être, mais seule une expression
 * affine se traduit en un ensemble pour x (chantier composees, Q1 ; E1 : le
 * message dit quelle expression, et dans quel ensemble).
 */
export function composedMessage(cited: {
	readonly call: string;
	readonly name: string;
	readonly argument: string;
	readonly set: Domain;
}): string {
	const call = cited.call.replace(/-/g, '−');
	return `${cited.name} est définie sur ${intervalText(cited.set)} : dans ${call}, ${cited.argument.replace(/-/g, '−')} doit y être, et l'atelier ne sait en tirer l'ensemble de l'inconnue que pour une expression de la forme ax + b (2x, x − 3, 2x + 1). Écris l'expression de ${call} en toutes lettres.`;
}

/** La condition d'une composée, en français : « 2x doit être dans [0 ; +∞[ ». */
export function conditionText(condition: ComposedCondition): string {
	return `${condition.argument.replace(/-/g, '−')} doit être dans ${intervalText(condition.set)}`;
}

/**
 * Chantier composees (Q1) : {x : ax + b ∈ I}, bornes EXACTES — chaque borne e
 * devient (e − b)/a, les bornes échangées quand a < 0. `null` quand u n'est pas
 * affine à coefficients nombres (`x²`, `ln x`, `ax` avec a libre) ou que I
 * n'est pas une réunion d'intervalles.
 */
export function affinePreimage(u: MathNode, variable: string, set: Domain): Domain | null {
	let coefficients: MathNode[] | null;
	try {
		coefficients = polynomialCoefficients(u, variable, 1);
	} catch {
		return null;
	}
	if (coefficients === null) return null;
	const [b, a] = coefficients;
	const slope = computeNumericValue(a);
	const intercept = computeNumericValue(b);
	if (slope === null || intercept === null || Math.abs(slope) < 1e-12) return null;
	// La forme lue doit VALOIR u : un terme mal classé (`ln x` pris pour une constante) ne passe pas
	for (const t of [0.37, 2.9]) {
		const value = computeNumericValue(substitute(u, { [variable]: number(String(t)) }));
		if (value === null || Math.abs(value - (slope * t + intercept)) > 1e-9) return null;
	}
	const image = (value: MathNode): MathNode => {
		const infinite = endpointToNumber(value);
		if (infinite === Infinity || infinite === -Infinity) {
			return slope > 0 ? value : bound(infinite > 0 ? '-inf' : '+inf');
		}
		const result = evaluate(divide(subtract(value, b), a, 'fraction'), { mode: 'exact' });
		return result.status === 'value'
			? exactValueToShow(result.node)
			: divide(subtract(value, b), a, 'fraction');
	};
	const endpointOf = (e: Endpoint): Endpoint => ({ value: image(e.value), type: e.type });
	// La forme lue est SIMPLIFIÉE : `(x²−1)/(x−1)` y vaut x + 1, mais pas en 1
	// (revue) — l'ensemble se croise avec le domaine de u tel qu'écrit
	const natural = computeDomain(u, variable);
	if (natural.unresolved !== undefined) return null;
	const preimage = preimageOf(set, slope > 0, endpointOf, image);
	return preimage === null ? null : intersect(preimage, natural.domain);
}

/** L'image de `set` par x ↦ (x − b)/a, bornes données par `endpointOf` / `image`. */
function preimageOf(
	set: Domain,
	increasing: boolean,
	endpointOf: (e: Endpoint) => Endpoint,
	image: (value: MathNode) => MathNode
): Domain | null {
	const slope = increasing ? 1 : -1;
	switch (set.kind) {
		case 'empty':
		case 'universal':
			return set;
		case 'interval_set': {
			const intervals = set.intervals.map((i): Interval =>
				slope > 0
					? { kind: 'interval', lower: endpointOf(i.lower), upper: endpointOf(i.upper) }
					: { kind: 'interval', lower: endpointOf(i.upper), upper: endpointOf(i.lower) }
			);
			return {
				kind: 'interval_set',
				intervals: slope > 0 ? intervals : intervals.reverse(),
				// a < 0 renverse l'ordre : remis croissant pour l'affichage (revue)
				excludedPoints: set.excludedPoints
					.map((p) => ({ ...p, value: image(p.value) }))
					.sort((p, q) => (computeNumericValue(p.value) ?? 0) - (computeNumericValue(q.value) ?? 0))
			};
		}
		default:
			return null;
	}
}

/** L'argument de l'appel qui ouvre `after` (`(2x)…` → `2x`, parenthèses imbriquées comprises), ou `null`. */
function callArgument(after: string): string | null {
	const open = /^\s*\(/.exec(after);
	if (open === null) return null;
	let depth = 0;
	for (let i = open[0].length - 1; i < after.length; i++) {
		if (after[i] === '(') depth++;
		else if (after[i] === ')' && --depth === 0) return after.slice(open[0].length, i).trim();
	}
	return null;
}

/**
 * Décision b : `.évaluer f en x=5` hors de l'ensemble — même refus que `f(5)`,
 * ou `null` (valeur dedans, ou qui dépend d'une lettre libre).
 */
export function valueOutsideRefusal(
	lookup: SetLookup,
	cited: { readonly domain: Domain; readonly name: string },
	written: string
): string | null {
	const value = lookup.constant(written);
	if (value === null || containsValue(cited.domain, value)) return null;
	return outsideIntervalMessage(cited.name, shownWritten(written), cited.domain);
}

/**
 * Décision b : `.intégrer f de a à b` — la borne qui sort, sinon la partie de
 * [a ; b] qui sort (un trou entre deux morceaux), ou `null`.
 */
export function segmentOutsideRefusal(
	lookup: SetLookup,
	cited: { readonly domain: Domain; readonly name: string },
	lower: string,
	upper: string
): string | null {
	const a = lookup.constant(lower);
	const b = lookup.constant(upper);
	if (a === null || b === null) return null;
	return segmentRefusal(cited, [
		{ written: shownWritten(lower), value: a },
		{ written: shownWritten(upper), value: b }
	]);
}

/** La valeur décimale d'un arbre sans lettre, ou `null`. */
export function numericValue(node: MathNode): number | null {
	try {
		const result = evaluate(node, { mode: 'decimal' });
		return result.status === 'value' &&
			typeof result.value === 'number' &&
			Number.isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}

/** Une borne hors de l'ensemble (nommée), sinon la partie de [a ; b] qui sort, sinon `null`. */
export function segmentRefusal(
	cited: { readonly domain: Domain; readonly name: string },
	bounds: readonly { readonly written: string; readonly value: number }[]
): string | null {
	const [low, high] = [...bounds].sort((p, q) => p.value - q.value);
	const endpoint = (value: number) => ({
		type: 'closed' as const,
		value: { type: 'number' as const, value: String(value) }
	});
	const segment: Domain = {
		kind: 'interval_set',
		intervals: [{ kind: 'interval', lower: endpoint(low.value), upper: endpoint(high.value) }],
		excludedPoints: []
	};
	const outside = difference(segment, expandExcludedPoints(cited.domain));
	if (isEmpty(outside)) return null;
	// Seule une partie de longueur NON NULLE compte : une borne ouverte ou un point
	// exclu ne changent pas l'intégrale (]0;2] de 0 à 2 vaut 8/3) ; une divergence
	// en un point, `.intégrer` la dit lui-même (revue de #1337)
	if (outside.kind === 'interval_set') {
		const pieces = outside.intervals.map((interval) => ({
			from: numericValue(interval.lower.value),
			to: numericValue(interval.upper.value)
		}));
		const long = pieces.filter((p) => p.from === null || p.to === null || p.to > p.from);
		if (long.length === 0) return null;
		// Une borne dans une partie qui sort : c'est elle qu'on nomme
		for (const bound of bounds) {
			const inside = long.some(
				(p) => p.from !== null && p.to !== null && p.from <= bound.value && bound.value <= p.to
			);
			if (inside && !containsValue(cited.domain, bound.value)) {
				return outsideIntervalMessage(cited.name, bound.written, cited.domain);
			}
		}
	}
	const whole = `[${low.written} ; ${high.written}]`.replace(/-/g, '−');
	return `Une partie de ${whole}, ${intervalText(outside)}, n'est pas dans l'ensemble de définition de ${cited.name}, ${intervalText(cited.domain)}.`;
}

/** `(-1)`, `((2))` : la valeur sans les parenthèses qui l'entourent toute (V179). */
function unwrapped(written: string): string {
	let text = written.trim();
	while (text.startsWith('(') && text.endsWith(')')) {
		let depth = 0;
		const closesAtEnd = [...text].every((c, i) => {
			depth += c === '(' ? 1 : c === ')' ? -1 : 0;
			return depth > 0 || i === text.length - 1;
		});
		if (!closesAtEnd) break;
		text = text.slice(1, -1).trim();
	}
	return text;
}

/** Une valeur tapée dans une commande, à l'écran : `\pi` (relu ainsi par Calcul) redevient π. */
function shownWritten(written: string): string {
	return written.trim().replace(/\\pi(?![A-Za-z])/g, 'π');
}

/**
 * Le point est-il au bord ou dans l'ensemble choisi ? Le côté, s'il n'est
 * pas tapé, devient le côté intérieur d'un bord (`.limit`, I4) (`en 0` sur [0 ; +∞[ → 0⁺) ;
 * un côté tapé hors de l'ensemble, un point loin de lui : refus.
 */
export function sideWithinSet(
	cited: { readonly domain: Domain; readonly name: string },
	point: LimitPoint,
	side: 'left' | 'right' | null,
	pointText: string
): { ok: true; side: 'left' | 'right' | null } | { ok: false; message: string } {
	const set = intervalText(cited.domain);
	if (point.kind === 'infinite') {
		// Un grand nombre du bon signe : un ensemble borné de ce côté ne le contient pas
		const far = point.sign === 'positive' ? 1e12 : -1e12;
		return containsValue(cited.domain, far)
			? { ok: true, side }
			: {
					ok: false,
					message: `${cited.name} n'est pas définie au voisinage de ${pointText} : son ensemble de définition est ${set}.`
				};
	}
	let at: number;
	try {
		at = evaluateNodeToApproximatedNumber(point.node);
	} catch {
		return { ok: true, side };
	}
	const step = 1e-9 * Math.max(1, Math.abs(at));
	const leftIn = containsValue(cited.domain, at - step);
	const rightIn = containsValue(cited.domain, at + step);
	const shown = pointTextOf(point, null);
	if (!leftIn && !rightIn) {
		return { ok: false, message: outsideIntervalMessage(cited.name, shown, cited.domain) };
	}
	if ((side === 'left' && !leftIn) || (side === 'right' && !rightIn)) {
		const where = side === 'left' ? 'à gauche' : 'à droite';
		return {
			ok: false,
			message: `${cited.name} n'est pas définie ${where} de ${shown} : son ensemble de définition est ${set}.`
		};
	}
	if (side !== null || (leftIn && rightIn)) return { ok: true, side };
	return { ok: true, side: leftIn ? 'left' : 'right' };
}

/** `.domaine f`, `.domaine f(x)`, `.domaine f'` : le nom visé. */
const DOMAIN_TARGET = /^([A-Za-z](?:_\d+)?)(['′]*)\s*(?:\(\s*[A-Za-z]\s*\))?$/;

/**
 * Décision a : `.domain f` quand f a un ensemble — « f est définie sur
 * [0 ; +∞[ (ensemble choisi) ; sans ce choix, elle le serait sur ℝ. » La
 * seconde moitié se tait quand l'ensemble EST le domaine (ou qu'il ne se
 * calcule pas). Une fonction par morceaux : la réunion des conditions de ses
 * morceaux. `null` : pas une fonction à ensemble, la commande suit son cours.
 *
 * @param typed - L'argument tapé (`f`, `f(x)`)
 * @param expression - Son expression, noms remplacés (`(x^2)`)
 */
export function chosenSetAnswer(
	context: CalculationContext,
	typed: string,
	expression: string
): string | null {
	const match = DOMAIN_TARGET.exec(typed.trim());
	if (match === null) return null;
	const name = match[1] + "'".repeat(match[2].length);
	const shown = shownName(match[1], match[2].length);
	const set = context.sets?.get(name);
	// Par morceaux : l'ensemble est la réunion des conditions, ℝ compris (sans trou, ou « sinon »)
	const pieces = match[2] === '' ? context.piecewise?.get(name) : undefined;
	if (pieces?.itself === true && pieces.ready) {
		return `${shown} est définie sur ${set === undefined ? 'ℝ' : intervalText(set.domain)} (réunion des conditions de ses morceaux).`;
	}
	// En erreur (`f(2x)`, ensemble vide) : la commande suit son cours, rien à affirmer
	if (set === undefined || !set.ready || isEmpty(set.domain)) return null;
	// Sans « sur » à elle, l'ensemble vient des fonctions citées (décision d)
	const origin = set.origin === 'inherited' ? 'ensemble hérité' : 'ensemble choisi';
	// Q2 du chantier composees : `g(x) = f(2x)` dit pourquoi
	const why =
		set.origin === 'inherited' && set.conditions.length > 0
			? `${origin} : ${set.conditions.join(' et ')}`
			: origin;
	const chosen = `${shown} est définie sur ${intervalText(set.domain)} (${why})`;
	const ast = setLookupOf(context).parse(expression);
	const natural = ast === null ? null : computeDomain(ast, 'x');
	if (natural === null || natural.unresolved !== undefined) return `${chosen}.`;
	const a = expandExcludedPoints(set.domain);
	const b = expandExcludedPoints(natural.domain);
	const same = isEmpty(difference(a, b)) && isEmpty(difference(b, a));
	return same
		? `${chosen}.`
		: `${chosen} ; sans ${set.origin === 'inherited' ? 'cet héritage' : 'ce choix'}, elle le serait sur ${intervalText(natural.domain)}.`;
}

/**
 * La lecture des ensembles d'après le contexte de calcul : les ensembles que la
 * mémoire y a mis (`sets`), les valeurs prêtes (`values`).
 */
export function setLookupOf(context: CalculationContext): SetLookup {
	const parseWritten = (written: string): MathNode | null => {
		const state = createEvalState();
		for (const name of Object.keys(context.functions)) state.functionNames.add(name);
		for (const name of Object.keys(context.pending?.functions ?? {})) state.functionNames.add(name);
		return parse(written, { evalState: state }).ast ?? null;
	};
	return {
		domainOf: (name) => context.sets?.get(name)?.domain ?? null,
		has: (name) => context.names.has(name),
		parse: parseWritten,
		constant: (written) => {
			const ast = written.trim() === '' ? null : parseWritten(written);
			if (ast === null) return null;
			// `a_1` sous son nom entier : la valeur de a_1, jamais celle de a
			const hidden = hideIndexedNames(ast);
			const bindings: Record<string, MathNode> = {};
			for (const variable of getVariables(hidden.node)) {
				const value = context.values.get(variable);
				// Une grandeur (`d = 3 km`) n'est pas un nombre : l'appel dira son refus de l'unité
				if (value === undefined || findNodes(value, isUnit).length > 0) return null;
				bindings[variable] = value;
			}
			return numericValue(substitute(hidden.node, bindings));
		}
	};
}
