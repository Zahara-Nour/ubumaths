/**
 * Les conditions de `tidyWithConditions`, réunies et écrites (chantier
 * tidy-conditions, David 2026-10-26).
 *
 * Une condition se dit une fois, la plus forte : `x > 0` contient `x ≠ 0` et
 * `x ≥ 0`, et `x ≥ 0` avec `x ≠ 0` donnent `x > 0`. Elle s'écrit sur la
 * variable quand l'expression est affine en une seule lettre (`x + 1 ≠ 0` →
 * `x ≠ −1`), sinon entière (`x² − 1 ≠ 0`).
 *
 * @module mathAST/tidy/conditions
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import type { DomainCondition, TidyCondition } from './types';
import type { TypeContext } from '../numtype';
import { domainConditions, writable, type AcquiredDomain } from './sign';
import { hashMathNode } from '../normal/hash';
import { extractExactRational, extractRational, rationalToNode } from '../common/numeric';
import { divRational, isNegative, negRational } from '../normal/rational';
import { toPolynomial } from '../factor/polynomial';
import { getVariables } from '../eval/substitute';
import { toLatex } from '../latex-generator';
import { toCustom } from '../custom-generator';
import { stripUnnecessaryBrackets } from '../transforms';
import { tidyNode } from './collect';
import type { Domain } from '../domain/types';
import { computeDomain } from '../domain/compute';
import { singlePeriodicFamily } from '../domain/periodic-families';
import { difference, excludePoints, intersect, isEmpty } from '../domain/algebra';
import { expandExcludedPoints } from '../domain/validation/compare-domains';
import { divide, func, number, opposite, subtract, variable } from '../factory';
import { findNodes, mapNode } from '../transforms';
import { isNumber } from '../guards';
import { evaluate } from '../eval/evaluate';
import { formatEndpointValue } from '#lib/math/intervals/format.ts';
import type { Interval } from '#lib/math/intervals/types.ts';

/** Une condition écrite, pour la ligne (LaTeX) et pour le texte. */
export interface ConditionText {
	readonly latex: string;
	readonly text: string;
}

/** Ce que la réécriture `before → after` fait du domaine (§ 4.2). */
export interface DomainChangeDetail {
	/** Les conditions où la réécriture vaut ; `[]` : le domaine ne change pas. */
	readonly conditions: TidyCondition[];
	/** Le domaine rétrécit : `ln(x²) → 2 ln x` ne vaut que pour x > 0. */
	readonly narrows: boolean;
}

/** Les domaines que l'inclusion (`difference`) lit : pas de famille périodique. */
const INCLUSION_READABLE: ReadonlySet<Domain['kind']> = new Set([
	'empty',
	'universal',
	'interval_set'
]);

/** En dessous, la valeur décimale d'un nombre peut être un zéro mal arrondi. */
const NONZERO_TOLERANCE = 1e-9;

const SYMBOLS: Record<TidyCondition['relation'], { text: string; latex: string }> = {
	nonzero: { text: '≠', latex: '\\neq' },
	positive: { text: '>', latex: '>' },
	nonnegative: { text: '≥', latex: '\\geq' }
};

/** L'expression d'une condition, mise au propre et rangée : `1+x` et `(x+1)` sont `x+1`. */
function canonical(expression: MathNode): MathNode {
	return tidyNode(stripUnnecessaryBrackets(expression));
}

/**
 * La clé d'une condition, qui ne dépend pas de son écriture (revue, 2026-10-26 :
 * `1/(1+x)` rangé en `1/(x+1)` passait pour une perte de domaine). Affine en une
 * lettre : la lettre, la racine et le sens (`2x+2` et `x+1` disent tous deux
 * x ≠ −1 ; le sens ne compte pas pour « ≠ ») ; sinon le hash de la forme rangée.
 */
export function conditionKey(condition: DomainCondition): string {
	if (condition.relation === 'defined') return `D${hashMathNode(canonical(condition.expression))}`;
	const affine = affineRoot(condition.expression);
	if (affine !== null) {
		const sense = condition.relation === 'nonzero' || !isNegative(affine.a) ? '+' : '-';
		return `A${affine.letter}:${affine.root.n}/${affine.root.d}:${sense}`;
	}
	return `V${hashMathNode(canonical(condition.expression))}`;
}

/** Un nombre sans lettre (`e`, `√2`), non nul de façon certaine : le calcul décimal arrondit. */
function isNonZeroConstant(node: MathNode): boolean {
	if (getVariables(node).size > 0) return false;
	const value = decimalValue(node);
	return value !== null && Math.abs(value) > NONZERO_TOLERANCE;
}

/**
 * Les conditions sur les expressions qui comptent : `√u ≠ 0` et `uⁿ ≠ 0`
 * disent `u ≠ 0` (le domaine de `√u` dit déjà `u ≥ 0`), un produit non nul a
 * chaque facteur non nul (`4x ≠ 0` → `x ≠ 0`), et `−u ≠ 0` dit `u ≠ 0`.
 */
function essential<C extends DomainCondition>(condition: C): C[] {
	const { expression, relation } = condition;
	if (relation === 'positive' || relation === 'nonnegative') return signOfPower(condition);
	if (relation !== 'nonzero') return [condition];
	// V276 : un nombre non nul ne demande rien (`x·eˣ ≠ 0` disait « x ≠ 0 et e ≠ 0 »)
	if (isNonZeroConstant(expression)) return [];
	const inner = (node: MathNode) => essential({ ...condition, expression: node });
	switch (expression.type) {
		case 'number':
			return [];
		case 'delimiter':
			return inner(expression.content);
		case 'opposite':
		case 'positive':
			return inner(expression.operand);
		case 'multiplication':
			return [...inner(expression.left), ...inner(expression.right)];
		case 'superscript':
			return inner(expression.base);
		case 'function':
			if (expression.name === 'sqrt' && expression.args.length === 1) {
				return inner(expression.args[0]);
			}
			return [condition];
		default:
			return [condition];
	}
}

/**
 * Le signe d'une puissance entière (§ 4.2) : `u²ᵏ > 0` dit `u ≠ 0`, `u²ᵏ ≥ 0`
 * ne dit rien, `u²ᵏ⁺¹` a le signe de `u` (`x³ > 0` → `x > 0`). Revue : la note
 * de `ln(x²) − ln(x²)` disait « pour x^2 > 0 ». Un exposant négatif et `a/u`
 * (`a > 0`) ne sont jamais nuls : `> 0` comme `≥ 0` y disent `u⁻ⁿ > 0`
 * (2ᵉ revue : `ln(x⁻²) − ln(x⁻²)` disait « 1/x^2 > 0 »).
 */
function signOfPower<C extends DomainCondition>(condition: C): C[] {
	const { expression } = condition;
	const node = expression.type === 'delimiter' ? expression.content : expression;
	if (node.type === 'division') {
		const numerator = extractRational(node.numerator);
		if (numerator === null || numerator.n <= 0n) return [condition];
		return essential({ ...condition, expression: node.denominator, relation: 'positive' } as C);
	}
	if (node.type !== 'superscript') return [condition];
	const exponent = extractRational(node.superscript);
	if (exponent === null || exponent.d !== 1n || exponent.n === 0n) return [condition];
	const relation = exponent.n < 0n ? 'positive' : condition.relation;
	const odd = (exponent.n < 0n ? -exponent.n : exponent.n) % 2n === 1n;
	if (odd) return essential({ ...condition, expression: node.base, relation } as C);
	if (relation === 'nonnegative') return [];
	return essential({ ...condition, expression: node.base, relation: 'nonzero' } as C);
}

/** Deux conditions sur la même expression : la plus forte, ou leur réunion. */
function strongest<R extends DomainCondition['relation']>(a: R, b: R): R {
	if (a === b) return a;
	return 'positive' as R;
}

/** Les conditions sans doublon, la plus forte par expression, dans l'ordre de lecture. */
export function mergeConditions<C extends DomainCondition>(conditions: readonly C[]): C[] {
	const merged = new Map<string, C>();
	for (const condition of conditions.flatMap((c) => essential(c))) {
		// « est définie » se compare à part : `sec(x) ≠ 0` ne dit pas que `sec(x)` existe
		const key = conditionKey(condition);
		const existing = merged.get(key);
		merged.set(
			key,
			existing === undefined
				? condition
				: // La même sorte de condition, renforcée : `C` garde sa forme
					({ ...existing, relation: strongest(existing.relation, condition.relation) } as C)
		);
	}
	return [...merged.values()];
}

/** `a` est-elle au moins aussi forte que `b` ? `x > 0` dit `x ≠ 0` et `x ≥ 0`. */
function implies(a: DomainCondition['relation'], b: DomainCondition['relation']): boolean {
	return a === b || (a === 'positive' && b !== 'defined');
}

const NOTHING_ACQUIRED: AcquiredDomain = { nonZero: new Set(), positive: new Set() };

/**
 * Ce que `after` a perdu du domaine de `before` (chantier tidy-conditions) :
 * les conditions qui définissent `before` et que `after` ne dit plus. `[]` :
 * le domaine est gardé, la réécriture est permise sans rien dire ; `null` :
 * une condition de `before` ne s'écrit pas simplement (`sec`), on ne sait pas
 * le dire. La comparaison est STRUCTURELLE (une condition par expression,
 * écrite comme `tidy` l'écrit) : au pire elle redit une condition vraie.
 */
export function domainLoss(
	before: MathNode,
	after: MathNode,
	typeCtx?: TypeContext
): TidyCondition[] | null {
	const still = mergeConditions(domainConditions(after, typeCtx, NOTHING_ACQUIRED));
	const lost = mergeConditions(domainConditions(before, typeCtx, NOTHING_ACQUIRED)).filter(
		(condition) =>
			!still.some(
				(other) =>
					conditionKey(other) === conditionKey(condition) &&
					implies(other.relation, condition.relation)
			)
	);
	return writable(lost);
}

/** Les conditions de `conditions` que `others` ne dit pas. */
function notSaidBy<C extends DomainCondition>(
	conditions: readonly C[],
	others: readonly DomainCondition[]
): C[] {
	return conditions.filter(
		(condition) =>
			!others.some(
				(other) =>
					conditionKey(other) === conditionKey(condition) &&
					implies(other.relation, condition.relation)
			)
	);
}

/** `n` est-il le cube d'un entier (8, 27, 1000) ? */
function hasIntegerCubeRoot(n: bigint): boolean {
	const root = evaluate(func('cbrt', [number(n.toString())]), { mode: 'exact' });
	return root.status === 'value' && extractRational(root.node) !== null;
}

/**
 * La racine EXACTE de `a·x³ + b` quand elle n'est pas rationnelle (V276) :
 * `∛2` pour `x³ − 2`, `−∛2` pour `x³ + 2` — `computeDomain` n'en connaît que la
 * valeur approchée, 1,2599… `null` : une autre forme, ou une racine rationnelle,
 * que `computeDomain` dit déjà.
 */
function cubeRootOf(expression: MathNode, letter: string): MathNode | null {
	const poly = toPolynomial(expression, letter);
	if (poly === null || poly.length !== 4 || poly[1].n !== 0n || poly[2].n !== 0n) return null;
	const cube = divRational(negRational(poly[0]), poly[3]);
	if (cube.n === 0n) return null;
	const negative = isNegative(cube);
	const positive = negative ? negRational(cube) : cube;
	// Numérateur et dénominateur à part : `evaluate` laisse `∛(1/8)` écrit
	if (hasIntegerCubeRoot(positive.n) && hasIntegerCubeRoot(positive.d)) return null;
	const root = func('cbrt', [rationalToNode(positive)]);
	return negative ? opposite(root) : root;
}

/**
 * L'ensemble où une condition vaut, pour sa lettre : celui où `1/u`, `ln(u)`
 * ou `√u` est défini. `null` : plusieurs lettres, « est définie » (`sec`), ou
 * un domaine que l'inclusion ne lit pas.
 */
export function conditionSet(
	condition: DomainCondition
): { letter: string; domain: Domain } | null {
	const { expression, relation } = condition;
	if (relation === 'defined') return null;
	const letters = getVariables(expression);
	if (letters.size !== 1) return null;
	const [letter] = letters;
	const inverse = relation === 'nonzero' ? inverseCircularZero(expression, letter) : null;
	if (inverse !== null) return { letter, domain: inverse };
	// `x − tan(1) ≠ 0`, écrit par `asPoints` : le point se dit tel quel
	const point = relation === 'nonzero' ? pointOf(expression) : null;
	if (point !== null && isExactPoint(point.point) && decimalValue(point.point) !== null) {
		return { letter, domain: excludePoints({ kind: 'universal' }, [point.point]) };
	}
	const root = relation === 'nonzero' ? cubeRootOf(expression, letter) : null;
	if (root !== null) return { letter, domain: excludePoints({ kind: 'universal' }, [root]) };
	const witness: MathNode =
		relation === 'nonzero'
			? divide(number(1), expression, 'fraction')
			: func(relation === 'positive' ? 'ln' : 'sqrt', [expression]);
	const computed = computeDomain(witness, letter);
	if ((computed.unresolved?.length ?? 0) > 0) return null;
	// Des intervalles et des points seulement (`1/ln x` → ]0;+∞[ \ {1}) : `cos(x) ≠ 0`
	// exclut une famille π/2 + kπ que l'inclusion ne voit pas (revue : `cos(x)/cos(x)
	// avec x > 0` donnait 1) — on ne sait pas, on ne garantit rien
	if (!INCLUSION_READABLE.has(computed.domain.kind)) return null;
	return { letter, domain: computed.domain };
}

/** Les réciproques circulaires : leur réciproque, l'image de 0, leurs valeurs. */
const INVERSE_CIRCULAR: Record<
	string,
	{ inverse: string; atZero: number; low: number; high: number }
> = {
	arctan: { inverse: 'tan', atZero: 0, low: -Math.PI / 2, high: Math.PI / 2 },
	arcsin: { inverse: 'sin', atZero: 0, low: -Math.PI / 2, high: Math.PI / 2 },
	arccos: { inverse: 'cos', atZero: 1, low: 0, high: Math.PI }
};

/** La valeur décimale d'un nombre sans lettre (π et e compris) ; `null` sinon. */
function decimalValue(node: MathNode): number | null {
	try {
		const result = evaluate(node, { mode: 'decimal' });
		return result.status === 'value' && typeof result.value === 'number' && isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}

/**
 * `f(u) − c ≠ 0`, f réciproque circulaire, c sans lettre (§ 5, L3) :
 * `computeDomain` ne le résout pas. `f(u) = c` ⇔ `u = F(c)` quand c est une
 * valeur de f (`arctan(x) − 1 ≠ 0` → x ≠ tan(1), `arcsin(x) ≠ 0` → x ≠ 0 et
 * −1 ≤ x ≤ 1) ; sinon f ne vaut jamais c, reste le domaine de f(u). `null` :
 * une autre forme. Une valeur au bord (`arcsin(x) − π/2`) : `null`, prudent.
 */
function inverseCircularZero(expression: MathNode, letter: string): Domain | null {
	const node = expression.type === 'delimiter' ? expression.content : expression;
	let call: MathNode = node;
	let shift: MathNode | null = null;
	let negated = false;
	if (node.type === 'subtraction' || node.type === 'addition') {
		call = node.left;
		shift = node.right;
		negated = node.type === 'addition';
	}
	if (call.type !== 'function' || call.args.length !== 1) return null;
	const known = INVERSE_CIRCULAR[call.name];
	if (known === undefined) return null;
	if (shift !== null && getVariables(shift).size > 0) return null;
	const [inner] = call.args;
	const own = computeDomain(call, letter);
	if ((own.unresolved?.length ?? 0) > 0 || !INCLUSION_READABLE.has(own.domain.kind)) return null;
	const value = shift === null ? 0 : decimalValue(shift);
	if (value === null) return null;
	const target = negated ? -value : value;
	const epsilon = 1e-9;
	if (Math.abs(target - known.low) < epsilon || Math.abs(target - known.high) < epsilon)
		return null;
	if (target < known.low || target > known.high) return own.domain;
	const point: MathNode =
		shift === null
			? number(known.atZero)
			: func(known.inverse, [negated ? opposite(shift) : shift]);
	// `computeDomain` ne résout pas `tan(1)` (il cherche où tan existe) : la lettre
	// seule (`arctan(x)`) se dit directement, sinon il faut une résolution sans reste
	if (inner.type === 'variable' && inner.name === letter) {
		return excludePoints(own.domain, [point]);
	}
	const zero = computeDomain(divide(number(1), subtract(inner, point), 'fraction'), letter);
	if ((zero.unresolved?.length ?? 0) > 0 || !INCLUSION_READABLE.has(zero.domain.kind)) return null;
	return intersect(own.domain, zero.domain);
}

/**
 * `assumed` évite-t-il tous les points d'une famille `a + kp` (`cos(x) ≠ 0`,
 * π/2 + kπ) ? Seulement sur des intervalles bornés, où ils se comptent
 * (§ 5, L4) : `cos(x)/cos(x) avec 0 < x < 1` → 1. Un point sur une borne
 * (à 1e-9 près pour une borne écrite avec π, exactement sinon) ne compte que si elle est ouverte : `]−π/2 ; π/2[` oui,
 * `]−π/2 ; π/2]` non.
 */
export function avoidsPeriodicPoints(condition: DomainCondition, assumed: Domain): boolean {
	if (condition.relation !== 'nonzero') return false;
	// `cos u` ou `sin u` seul : `computeDomain(1/(sin x cos x))` rend kπ au lieu
	// de kπ/2, une famille fausse qu'on ne doit pas croire (revue Opus)
	const { expression } = condition;
	if (expression.type !== 'function' || !['cos', 'sin'].includes(expression.name)) return false;
	const letters = getVariables(expression);
	if (letters.size !== 1 || assumed.kind !== 'interval_set') return false;
	const [letter] = letters;
	const computed = computeDomain(divide(number(1), condition.expression, 'fraction'), letter);
	if ((computed.unresolved?.length ?? 0) > 0) return false;
	if (computed.domain.kind !== 'periodic_exclusion') return false;
	// Une seule famille sans point isolé ; sinon, refus (ADR 0047)
	const family = singlePeriodicFamily(computed.domain);
	if (family === null) return false;
	const base = decimalValue(family.basePoint);
	const period = decimalValue(family.period);
	if (base === null || period === null || period <= 0) return false;
	const epsilon = 1e-9;
	// Seule une borne écrite avec π peut tomber sur un point a + kπ : la tolérance
	// ne vaut que pour elle ; une borne décimale (`1.5707963267`) se compare
	// exactement, sinon π/2, à l'intérieur, passerait pour la borne (revue Opus)
	const hasPi = (value: MathNode) =>
		findNodes(value, (n) => n.type === 'constant' && n.constant === 'pi').length > 0;
	const onBound = (point: number, value: number, symbolic: boolean) =>
		symbolic ? Math.abs(point - value) < epsilon : point === value;
	return assumed.intervals.every((interval) => {
		const low = decimalValue(interval.lower.value);
		const high = decimalValue(interval.upper.value);
		if (low === null || high === null) return false;
		const [lowPi, highPi] = [hasPi(interval.lower.value), hasPi(interval.upper.value)];
		// Un point sur une borne ouverte n'est pas dans l'intervalle (`]0 ; π[`)
		for (let k = Math.ceil((low - epsilon - base) / period) - 1; ; k++) {
			const point = base + k * period;
			if (onBound(point, low, lowPi)) {
				if (interval.lower.type === 'open') continue;
				return false;
			}
			if (onBound(point, high, highPi)) return interval.upper.type === 'open';
			if (point < low) continue;
			return point > high;
		}
	});
}

/** `a ⊆ b`, points exclus compris. */
export function isIncluded(a: Domain, b: Domain): boolean {
	return isEmpty(difference(expandExcludedPoints(a), expandExcludedPoints(b)));
}

/** L'ensemble où toutes les conditions valent, pour `letter` ; `null` si l'une ne se lit pas. */
function setOf(conditions: readonly DomainCondition[], letter: string): Domain | null {
	let domain: Domain = { kind: 'universal' };
	for (const condition of conditions) {
		const where = conditionSet(condition);
		if (where === null || where.letter !== letter) return null;
		domain = intersect(domain, where.domain);
	}
	return domain;
}

/**
 * Les conditions sans celles que les autres impliquent : `x² > 0` et `x > 0`
 * → `x > 0`. `context` (les conditions communes aux deux écritures) compte
 * parmi les autres sans être rendu. Une condition qu'on ne lit pas reste.
 */
function pruned(
	conditions: readonly TidyCondition[],
	context: readonly DomainCondition[],
	letter: string
): TidyCondition[] {
	const kept = [...conditions];
	for (const condition of conditions) {
		const where = conditionSet(condition);
		if (where === null) continue;
		const others = [...kept.filter((c) => c !== condition), ...context];
		const elsewhere = setOf(others, letter);
		if (elsewhere !== null && isIncluded(elsewhere, where.domain)) {
			kept.splice(kept.indexOf(condition), 1);
		}
	}
	return kept;
}

/**
 * Ce que la réécriture `before → after` fait du domaine (§ 4.2). Une lettre,
 * domaines lisibles : les ENSEMBLES se comparent (`ln(x³) → 3 ln x` garde
 * ]0 ; +∞[, `[]`). Sinon, ou s'ils diffèrent : les conditions perdues puis
 * gagnées (`ln(x²) → 2 ln x` : `x² > 0`, `x > 0`), chacune retirée si les
 * autres l'impliquent (« x > 0 ») ; plusieurs lettres, domaine élargi : tout
 * est dit, sans élagage ; rétréci : `narrowedByLetters` (§ 5, L5). Jamais une
 * condition fausse. `null` : une condition ne s'écrit pas (`sec`).
 */
export function domainChanges(
	before: MathNode,
	after: MathNode,
	typeCtx?: TypeContext
): DomainChangeDetail | null {
	const was = mergeConditions(domainConditions(before, typeCtx, NOTHING_ACQUIRED));
	const now = mergeConditions(domainConditions(after, typeCtx, NOTHING_ACQUIRED));
	const lost = notSaidBy(was, now);
	const gained = notSaidBy(now, was);
	if (lost.length === 0 && gained.length === 0) return { conditions: [], narrows: false };
	const letters = new Set([...getVariables(before), ...getVariables(after)]);
	const letter = letters.size === 1 ? [...letters][0] : null;
	const setBefore = letter === null ? null : setOf(was, letter);
	const setAfter = letter === null ? null : setOf(now, letter);
	const readable = setBefore !== null && setAfter !== null;
	// Plusieurs lettres, lues lettre par lettre (V81, L65) : le même domaine, ou
	// élargi, se voit sur les ensembles et non sur l'écriture des conditions
	if (letter === null) {
		const byLetters = widenedByLetters(was, now, lost, [...letters]);
		if (byLetters !== undefined) return byLetters;
	}
	const narrows = readable ? !isIncluded(setBefore, setAfter) : gained.length > 0;
	if (narrows && letter === null) return narrowedByLetters(was, now, lost, gained);
	// Le domaine rétrécit sans qu'on lise les ensembles (une lettre, famille périodique) :
	// on ne voit pas s'il reste un point — ne rien dire. Lus et sans point commun
	// (revue : `ln(x²) + ln(−x)`, défini pour x < 0, donnait « pour x > 0 ») : idem
	if (narrows && (!readable || isEmpty(intersect(setBefore, setAfter)))) return null;
	// Jamais définie (2ᵉ revue : `ln(x)/ln(x) + √(−x)`) : aucune condition n'a de sens
	if (setBefore !== null && isEmpty(setBefore)) return null;
	if (!narrows && readable && isIncluded(setAfter, setBefore)) {
		return { conditions: [], narrows };
	}
	const written = writable([...lost, ...gained]);
	if (written === null) return null;
	const common = was.filter((c) => !lost.includes(c));
	return { conditions: letter === null ? written : pruned(written, common, letter), narrows };
}

/**
 * Plusieurs lettres, le domaine rétrécit (§ 5, L5) : accepté quand chaque
 * condition d'après porte sur une seule lettre, ou est affine en plusieurs
 * lettres qu'aucune autre condition ne partage (`x + y > 0` avec `z > 0`, L62)
 * — l'ensemble d'après est alors un produit, non vide si chaque morceau garde
 * un point — et que chaque condition perdue s'en déduit par les signes de ses
 * facteurs (`xy > 0` ⇐ `x > 0 et y > 0`, `(x+y)z > 0` ⇐ `x + y > 0 et z > 0`).
 * La condition : celles gagnées, élaguées lettre par lettre. Sinon `null`,
 * comme avant : jamais une condition fausse.
 */
function narrowedByLetters(
	was: readonly DomainCondition[],
	now: readonly DomainCondition[],
	lost: readonly DomainCondition[],
	gained: readonly DomainCondition[]
): DomainChangeDetail | null {
	const sets = new Map<string, Domain>();
	const atoms = new Map<string, number>();
	const atomLetters: string[] = [];
	for (const condition of now) {
		const where = conditionSet(condition);
		if (where !== null) {
			sets.set(
				where.letter,
				intersect(sets.get(where.letter) ?? { kind: 'universal' }, where.domain)
			);
			continue;
		}
		const atom = affineAtom(condition);
		if (atom === null) return null;
		atoms.set(atom.key, atom.signs);
		atomLetters.push(...getVariables(condition.expression));
	}
	// Un morceau affine ne partage aucune lettre : sinon on ne voit plus s'il reste un point
	const letters = [...atomLetters, ...sets.keys()];
	if (new Set(letters).size !== letters.length) return null;
	if ([...sets.values()].some(isEmpty)) return null;
	if (!lost.every((condition) => impliedBySigns(condition, sets, atoms))) return null;
	const written = writable(gained);
	if (written === null) return null;
	const common = was.filter((c) => !lost.includes(c));
	const byLetter = (c: DomainCondition) => conditionSet(c)?.letter;
	const conditions = [...sets.keys()].flatMap((letter) =>
		pruned(
			written.filter((c) => byLetter(c) === letter),
			common.filter((c) => byLetter(c) === letter),
			letter
		)
	);
	return {
		conditions: written.filter((c) => byLetter(c) === undefined || conditions.includes(c)),
		narrows: true
	};
}

/**
 * Plusieurs lettres, lues lettre par lettre (V81, L65) : chaque condition porte
 * sur une lettre, ou s'en déduit par les signes (`xy > 0` avec `x > 0` et
 * `y > 0`), ou en fait déduire une (`xy > 0` avec `y > 0` dit `x > 0`). Les deux
 * domaines sont alors des produits, comparés lettre par lettre : le même →
 * `[]` ; élargi → le domaine d'avant, pour chaque lettre que la perte touche
 * (`ln(xy) − ln y → ln x` : « x > 0 et y > 0 », l'écriture tapée le dit).
 * `undefined` : ni l'un ni l'autre, la lecture d'avant décide.
 */
function widenedByLetters(
	was: readonly DomainCondition[],
	now: readonly DomainCondition[],
	lost: readonly DomainCondition[],
	letters: readonly string[]
): DomainChangeDetail | null | undefined {
	const before = byLetters(was);
	const after = byLetters(now);
	if (before === null || after === null) return undefined;
	const setIn = (read: ByLetters, letter: string): Domain =>
		read.sets.get(letter) ?? { kind: 'universal' };
	// Jamais définie : aucune condition n'a de sens
	if (letters.some((letter) => isEmpty(setIn(before, letter)))) return null;
	const widens = letters.every((letter) => isIncluded(setIn(before, letter), setIn(after, letter)));
	if (!widens) return undefined;
	const same = letters.every((letter) => isIncluded(setIn(after, letter), setIn(before, letter)));
	if (same) return { conditions: [], narrows: false };
	const touched = new Set(lost.flatMap((c) => [...getVariables(c.expression)]));
	const conditions: TidyCondition[] = [];
	for (const letter of letters) {
		if (!touched.has(letter)) continue;
		const written = writable(before.conditions.get(letter) ?? []);
		if (written === null) return null;
		conditions.push(...pruned(written, [], letter));
	}
	return { conditions, narrows: false };
}

/** Des conditions lues lettre par lettre : l'ensemble de chaque lettre, et ses conditions. */
interface ByLetters {
	readonly sets: ReadonlyMap<string, Domain>;
	readonly conditions: ReadonlyMap<string, readonly DomainCondition[]>;
}

/**
 * Les conditions lues lettre par lettre, `null` si l'une ne s'y ramène pas :
 * celles d'une lettre donnent son ensemble ; une condition de plusieurs lettres
 * est impliquée par les signes des autres (`xy > 0` ⇐ `x > 0 et y > 0`), ou
 * en fait déduire une d'une lettre (`xy > 0` et `y > 0` → `x > 0`), qui la
 * remplace : elles disent le même ensemble.
 */
function byLetters(conditions: readonly DomainCondition[]): ByLetters | null {
	const sets = new Map<string, Domain>();
	const perLetter = new Map<string, DomainCondition[]>();
	const add = (condition: DomainCondition): boolean => {
		const where = conditionSet(condition);
		if (where === null) return false;
		sets.set(
			where.letter,
			intersect(sets.get(where.letter) ?? { kind: 'universal' }, where.domain)
		);
		perLetter.set(where.letter, [...(perLetter.get(where.letter) ?? []), condition]);
		return true;
	};
	let pending = conditions.filter((condition) => !add(condition));
	let progress = pending.length > 0;
	while (progress) {
		progress = false;
		pending = pending.filter((condition) => {
			if (impliedBySigns(condition, sets)) {
				progress = true;
				return false;
			}
			const deduced = deducedFactor(condition, sets);
			if (deduced !== null && add(deduced)) {
				progress = true;
				return false;
			}
			return true;
		});
	}
	return pending.length === 0 ? { sets, conditions: perLetter } : null;
}

/** Les facteurs d'un produit, parenthèses traversées : `x(2y)` → x, 2, y. */
function factorsOf(node: MathNode): MathNode[] {
	if (node.type === 'delimiter') return factorsOf(node.content);
	if (node.type === 'multiplication') return [...factorsOf(node.left), ...factorsOf(node.right)];
	return [node];
}

/**
 * Un produit dont tous les facteurs sauf un ont un signe connu, strict : la
 * condition sur le facteur qui reste, d'une seule lettre (`xy > 0` et `y > 0`
 * → `x > 0` ; `y < 0` → `−x > 0`). `null` sinon.
 */
function deducedFactor(
	condition: DomainCondition,
	sets: ReadonlyMap<string, Domain>
): DomainCondition | null {
	if (condition.relation === 'defined') return null;
	const factors = factorsOf(condition.expression);
	if (factors.length < 2) return null;
	let unknown: MathNode | null = null;
	let negative = false;
	for (const factor of factors) {
		const signs = signsOf(factor, sets);
		if (signs === POSITIVE) continue;
		if (signs === NEGATIVE) {
			negative = !negative;
			continue;
		}
		if (unknown !== null) return null;
		unknown = factor;
	}
	if (unknown === null || getVariables(unknown).size !== 1) return null;
	const expression = negative && condition.relation !== 'nonzero' ? opposite(unknown) : unknown;
	return { ...condition, expression };
}

/**
 * Une condition affine en plusieurs lettres (`x + y > 0`, `2x − y ≠ 0`) : elle
 * garde toujours un point (un coefficient n'est pas nul). Sa clé et les signes
 * qu'elle laisse à son expression ; `null` sinon.
 */
function affineAtom(condition: DomainCondition): { key: string; signs: number } | null {
	if (condition.relation === 'defined') return null;
	if (getVariables(condition.expression).size < 2 || !isAffine(condition.expression)) return null;
	const signs =
		condition.relation === 'positive'
			? POSITIVE
			: condition.relation === 'nonnegative'
				? POSITIVE | ZERO
				: NEGATIVE | POSITIVE;
	return { key: hashMathNode(canonical(condition.expression)), signs };
}

/** Une somme de nombres et de lettres au premier degré, chacune seule dans son terme. */
function isAffine(node: MathNode): boolean {
	switch (node.type) {
		case 'number':
		case 'variable':
			return true;
		case 'delimiter':
			return isAffine(node.content);
		case 'opposite':
		case 'positive':
			return isAffine(node.operand);
		case 'addition':
		case 'subtraction':
			return isAffine(node.left) && isAffine(node.right);
		case 'multiplication': {
			const letters = getVariables(node).size;
			const numbers = [node.left, node.right].filter((side) => getVariables(side).size === 0);
			return letters === 1 && numbers.length === 1 && isAffine(node.left) && isAffine(node.right);
		}
		default:
			return false;
	}
}

/** Les signes qu'une expression peut prendre : −, 0, + (masque). */
const NEGATIVE = 1;
const ZERO = 2;
const POSITIVE = 4;
const ANY_SIGN = NEGATIVE | ZERO | POSITIVE;

/** La condition vaut-elle partout où chaque lettre est dans son ensemble ? */
function impliedBySigns(
	condition: DomainCondition,
	sets: ReadonlyMap<string, Domain>,
	atoms?: ReadonlyMap<string, number>
): boolean {
	const signs = signsOf(condition.expression, sets, atoms);
	switch (condition.relation) {
		case 'positive':
			return signs === POSITIVE;
		case 'nonnegative':
			return (signs & NEGATIVE) === 0;
		case 'nonzero':
			return (signs & ZERO) === 0;
		default:
			return false;
	}
}

/**
 * Les signes de `node` quand chaque lettre est dans son ensemble : par
 * facteurs (produit, quotient, opposé, puissance entière) ; un facteur d'une
 * seule lettre se lit sur son ensemble, un nombre par sa valeur. Ce qu'on ne
 * sait pas lire (`x + y`) : tous les signes.
 */
function signsOf(
	node: MathNode,
	sets: ReadonlyMap<string, Domain>,
	atoms?: ReadonlyMap<string, number>
): number {
	const letters = getVariables(node);
	// Une expression de plusieurs lettres dont une condition dit le signe (`x + y > 0`)
	if (atoms !== undefined && atoms.size > 0 && letters.size > 1) {
		const known = atoms.get(hashMathNode(canonical(node)));
		if (known !== undefined) return known;
	}
	if (letters.size === 0) {
		const value = decimalValue(node);
		if (value === null) return ANY_SIGN;
		return value > 0 ? POSITIVE : value < 0 ? NEGATIVE : ZERO;
	}
	if (letters.size === 1) {
		const [letter] = letters;
		const assumed = sets.get(letter);
		return assumed === undefined ? ANY_SIGN : letterSigns(node, assumed);
	}
	switch (node.type) {
		case 'delimiter':
			return signsOf(node.content, sets, atoms);
		case 'opposite':
			return negated(signsOf(node.operand, sets, atoms));
		case 'multiplication':
			return product(signsOf(node.left, sets, atoms), signsOf(node.right, sets, atoms));
		case 'division':
			// Le dénominateur nul est exclu par sa propre condition
			return product(
				signsOf(node.numerator, sets, atoms),
				signsOf(node.denominator, sets, atoms) & ~ZERO
			);
		case 'superscript': {
			const exponent = extractRational(node.superscript);
			if (exponent === null || exponent.d !== 1n || exponent.n === 0n) return ANY_SIGN;
			const base = signsOf(node.base, sets, atoms) & (exponent.n < 0n ? ~ZERO : ANY_SIGN);
			const odd = (exponent.n < 0n ? -exponent.n : exponent.n) % 2n === 1n;
			if (odd) return base;
			return (base & ZERO) | (base & (NEGATIVE | POSITIVE) ? POSITIVE : 0);
		}
		default:
			return ANY_SIGN;
	}
}

/** Les signes d'une expression d'une lettre sur l'ensemble `assumed`. */
function letterSigns(node: MathNode, assumed: Domain): number {
	const within = (expression: MathNode, relation: TidyCondition['relation']) => {
		const where = conditionSet({ expression, relation });
		return where !== null && isIncluded(assumed, where.domain);
	};
	if (within(node, 'positive')) return POSITIVE;
	if (within(opposite(node), 'positive')) return NEGATIVE;
	let signs = ANY_SIGN;
	if (within(node, 'nonnegative')) signs &= ~NEGATIVE;
	if (within(opposite(node), 'nonnegative')) signs &= ~POSITIVE;
	if (within(node, 'nonzero')) signs &= ~ZERO;
	return signs;
}

function negated(signs: number): number {
	return (signs & ZERO) | (signs & NEGATIVE ? POSITIVE : 0) | (signs & POSITIVE ? NEGATIVE : 0);
}

function product(a: number, b: number): number {
	let signs = 0;
	for (const s of [NEGATIVE, ZERO, POSITIVE]) {
		for (const t of [NEGATIVE, ZERO, POSITIVE]) {
			if ((a & s) === 0 || (b & t) === 0) continue;
			signs |= s === ZERO || t === ZERO ? ZERO : s === t ? POSITIVE : NEGATIVE;
		}
	}
	return signs;
}

/**
 * `u ≠ 0` dit en points exclus, quand `u` ne s'annule qu'en des nombres
 * (`ln(x) ≠ 0` → `x ≠ 1`, revue du § 4.2) : l'ensemble de `1/u` est celui de
 * `u` privé de ces points. Le domaine de `u` (x > 0) n'est redit que si
 * `context` (la réponse, les autres conditions) ne le garantit pas :
 * `(ln x)²/ln x → ln x` dit `x ≠ 1`, `ln(x)/ln(x) → 1` dit `x > 0 et x ≠ 1`.
 */
function asPoints(
	condition: TidyCondition,
	context: readonly DomainCondition[],
	typeCtx?: TypeContext
): TidyCondition[] {
	if (condition.relation !== 'nonzero' || affineRoot(condition.expression) !== null) {
		return [condition];
	}
	const where = conditionSet(condition);
	if (where === null || where.domain.kind !== 'interval_set') return [condition];
	// Lus en rationnels : `x² − 1 ≠ 0` exclut `−1` écrit en opposé, `4x² − 1`, `±1/2` ;
	// sinon exacts (`±√2`, `(−1 ± √5)/2`, `tan(1)`, § 5, L2) — jamais un décimal
	// approché (`x³ − 2` → 1.2599…)
	const excludedPoints = where.domain.excludedPoints.map((p) => p.value);
	if (excludedPoints.length === 0 || !excludedPoints.every(isExactPoint)) return [condition];
	const points = excludedPoints.map((value) => {
		const rational = extractExactRational(value);
		return rational === null ? value : rationalToNode(rational);
	});
	const own = computeDomain(condition.expression, where.letter);
	if ((own.unresolved?.length ?? 0) > 0 || !INCLUSION_READABLE.has(own.domain.kind)) {
		return [condition];
	}
	const withoutPoints: Domain = { ...where.domain, excludedPoints: [] };
	if (!isIncluded(withoutPoints, own.domain) || !isIncluded(own.domain, withoutPoints)) {
		return [condition];
	}
	const excluded = points.map((p): TidyCondition => ({
		expression: subtract(variable(where.letter), p),
		relation: 'nonzero'
	}));
	const ownConditions = writable(
		mergeConditions(domainConditions(condition.expression, typeCtx, NOTHING_ACQUIRED))
	);
	if (ownConditions === null) return [condition];
	const assumed = setOf(context, where.letter);
	const implied = assumed !== null && isIncluded(assumed, own.domain);
	return implied ? excluded : [...ownConditions, ...excluded];
}

/** Un point exclu écrit exactement : sans lettre, ses nombres entiers (pas `1.2599…`). */
function isExactPoint(value: MathNode): boolean {
	return (
		getVariables(value).size === 0 &&
		findNodes(value, isNumber).every((n) => /^-?\d+$/.test(n.value))
	);
}

/** La fonction dont `f(u) ≠ 0` sous-entend `g(u) ≠ 0` : tan → cos, cot → sin. */
const IMPLIED_NONZERO: Readonly<Record<string, string>> = { tan: 'cos', cot: 'sin' };

/** `f(u) ≠ 0`, pour une fonction `f` à un argument : la clé `f|u`, sinon null. */
function nonzeroFunctionKey(condition: TidyCondition, names: readonly string[]): string | null {
	const { expression } = condition;
	if (condition.relation !== 'nonzero' || expression.type !== 'function') return null;
	if (expression.args.length !== 1 || !names.includes(expression.name)) return null;
	return `${expression.name}|${hashMathNode(canonical(expression.args[0]))}`;
}

/**
 * `tan(u) ≠ 0` sous-entend que `tan(u)` existe, comme `ln(x) ≠ 0` que `ln x`
 * existe : `cos(u) ≠ 0` n'est pas redit (§ 5, Q11). De même `cot(u) ≠ 0`
 * sous-entend `sin(u) ≠ 0` (L64).
 */
function withoutImpliedExistence(conditions: readonly TidyCondition[]): TidyCondition[] {
	const implied = new Set(
		conditions.flatMap((c) => {
			const key = nonzeroFunctionKey(c, Object.keys(IMPLIED_NONZERO));
			if (key === null) return [];
			const [name, arg] = key.split('|');
			return [`${IMPLIED_NONZERO[name]}|${arg}`];
		})
	);
	if (implied.size === 0) return [...conditions];
	return conditions.filter((c) => {
		const key = nonzeroFunctionKey(c, Object.values(IMPLIED_NONZERO));
		return key === null || !implied.has(key);
	});
}

/**
 * Les conditions écrites au plus simple pour la réponse `answer` : `u ≠ 0`
 * en points exclus quand on sait (`asPoints`), sans doublon.
 */
export function plainConditions(
	conditions: readonly TidyCondition[],
	answer: MathNode,
	typeCtx?: TypeContext
): TidyCondition[] {
	const kept = withoutImpliedExistence(conditions);
	if (kept.length < conditions.length) return mergeConditions(kept);
	const domainOfAnswer = mergeConditions(domainConditions(answer, typeCtx, NOTHING_ACQUIRED));
	const written = mergeConditions(
		conditions.flatMap((condition) =>
			asPoints(
				condition,
				[...domainOfAnswer, ...conditions.filter((c) => c !== condition)],
				typeCtx
			)
		)
	);
	// Deux `ln(…) ≠ 0` se garantissaient l'un l'autre x > 0 (revue : `ln(x)/ln(x) +
	// ln(x/2)/ln(x/2)` disait « x ≠ 1 et x ≠ 2 ») : l'ensemble écrit, avec la
	// réponse, doit tenir dans celui des conditions d'origine — sinon elles restent
	const letters = new Set(conditions.flatMap((c) => [...getVariables(c.expression)]));
	if (letters.size !== 1) return mergeConditions([...conditions]);
	const [letter] = letters;
	const said = setOf([...written, ...domainOfAnswer], letter);
	const meant = setOf(conditions, letter);
	if (said === null || meant === null || !isIncluded(said, meant)) {
		return mergeConditions([...conditions]);
	}
	return written;
}

/**
 * Ce que la réécriture `before → after` change du domaine : `[]` s'il ne
 * change pas, sinon les conditions où elle vaut (`domainChanges`) ; `null` si
 * une condition ne s'écrit pas.
 */
export function domainChange(
	before: MathNode,
	after: MathNode,
	typeCtx?: TypeContext
): TidyCondition[] | null {
	return domainChanges(before, after, typeCtx)?.conditions ?? null;
}

/** `a x + b`, une seule lettre, `a ≠ 0` : la lettre et la racine −b/a. */
function affineRoot(expression: MathNode): { letter: string; root: Rational; a: Rational } | null {
	const letters = [...getVariables(expression)];
	if (letters.length !== 1) return null;
	const poly = toPolynomial(expression, letters[0]);
	if (poly === null || poly.length !== 2) return null;
	const [b, a] = poly;
	return { letter: letters[0], root: divRational(negRational(b), a), a };
}

/** Le texte d'une condition se lit comme un titre d'étape : le vrai signe moins, `x ≠ −1`. */
function readable(text: string): string {
	return text.replace(/-/g, '−').replace(/\\pi/g, 'π');
}

/** `x − c`, c sans lettre (`x − √2`, écrit par `asPoints`) : la lettre et c. */
function pointOf(expression: MathNode): { letter: string; point: MathNode } | null {
	if (expression.type !== 'subtraction' || expression.left.type !== 'variable') return null;
	if (getVariables(expression.right).size > 0) return null;
	return { letter: expression.left.name, point: expression.right };
}

/** Un nombre exact dans une condition : `√2`, `(−1−√5)/2` en texte, `\dfrac` en LaTeX. */
function writtenNumber(value: MathNode): ConditionText {
	const fraction = mapNode(value, (n) =>
		n.type === 'division' ? { ...n, displayStyle: 'fraction' as const } : n
	);
	return { text: readable(formatEndpointValue(value)), latex: toLatex(fraction) };
}

/** `x < a`, `x ≥ b`, `a < x ≤ b` : un intervalle aux bornes exactes ; `null` sinon. */
function describeInterval(interval: Interval, letter: string): ConditionText | null {
	const finite = (value: MathNode) => value.type !== 'infinity';
	const { lower, upper } = interval;
	for (const end of [lower, upper]) {
		if (finite(end.value) && !isExactPoint(end.value)) return null;
	}
	const below = (open: boolean) =>
		open ? { text: '<', latex: '<' } : { text: '≤', latex: '\\leq' };
	const above = (open: boolean) =>
		open ? { text: '>', latex: '>' } : { text: '≥', latex: '\\geq' };
	if (finite(lower.value) && finite(upper.value)) {
		const [a, b] = [writtenNumber(lower.value), writtenNumber(upper.value)];
		// [0 ; 0] : « x = 0 », pas « 0 ≤ x ≤ 0 »
		if (a.text === b.text)
			return { text: `${letter} = ${a.text}`, latex: `${letter} = ${a.latex}` };
		const [l, u] = [below(lower.type === 'open'), below(upper.type === 'open')];
		return {
			text: `${a.text} ${l.text} ${letter} ${u.text} ${b.text}`,
			latex: `${a.latex} ${l.latex} ${letter} ${u.latex} ${b.latex}`
		};
	}
	if (finite(upper.value)) {
		const [b, u] = [writtenNumber(upper.value), below(upper.type === 'open')];
		return { text: `${letter} ${u.text} ${b.text}`, latex: `${letter} ${u.latex} ${b.latex}` };
	}
	if (finite(lower.value)) {
		const [a, l] = [writtenNumber(lower.value), above(lower.type === 'open')];
		return { text: `${letter} ${l.text} ${a.text}`, latex: `${letter} ${l.latex} ${a.latex}` };
	}
	return null;
}

/**
 * `x² − 2 > 0` dit sur la lettre, d'après son ensemble (§ 5, L2) :
 * « x < −√2 ou x > √2 », « −1 < x < 1 ». `null` : des points exclus, une
 * borne approchée, une autre forme.
 */
function describeAsIntervals(condition: TidyCondition): ConditionText | null {
	if (condition.relation === 'nonzero') return null;
	const where = conditionSet(condition);
	if (where === null || where.domain.kind !== 'interval_set') return null;
	const { intervals, excludedPoints } = where.domain;
	if (excludedPoints.length > 0 || intervals.length === 0 || intervals.length > 2) return null;
	const pieces = intervals.map((interval) => describeInterval(interval, where.letter));
	if (pieces.some((p) => p === null)) return null;
	const written = pieces as ConditionText[];
	return {
		text: written.map((p) => p.text).join(' ou '),
		latex: written.map((p) => p.latex).join('\\text{ ou }')
	};
}

/** Une condition écrite : sur la lettre si l'expression est affine, entière sinon. */
function describe({ expression, relation }: TidyCondition): ConditionText {
	const point = relation === 'nonzero' ? pointOf(expression) : null;
	if (point !== null && affineRoot(expression) === null) {
		const value = writtenNumber(point.point);
		return {
			text: `${point.letter} ≠ ${value.text}`,
			latex: `${point.letter} \\neq ${value.latex}`
		};
	}
	const affine = affineRoot(expression);
	if (affine !== null) {
		// Un coefficient négatif renverse l'inégalité : `1 − x > 0` → `x < 1`
		const flipped = relation !== 'nonzero' && isNegative(affine.a);
		const text = flipped ? (relation === 'positive' ? '<' : '≤') : SYMBOLS[relation].text;
		const latex = flipped ? (relation === 'positive' ? '<' : '\\leq') : SYMBOLS[relation].latex;
		const root = rationalToNode(affine.root);
		return {
			text: readable(`${affine.letter} ${text} ${toCustom(root)}`),
			latex: `${affine.letter} ${latex} ${toLatex(root)}`
		};
	}
	const written = canonical(expression);
	return {
		text: readable(`${toCustom(written)} ${SYMBOLS[relation].text} 0`),
		latex: `${toLatex(written)} ${SYMBOLS[relation].latex} 0`
	};
}

/** `x ≥ a` (ou `>`) d'une lettre : la lettre, la borne, ouverte ou non ; `null` sinon. */
function boundOf(
	condition: TidyCondition
): { letter: string; side: 'lower' | 'upper'; open: boolean; root: Rational } | null {
	if (condition.relation === 'nonzero') return null;
	const affine = affineRoot(condition.expression);
	if (affine === null) return null;
	return {
		letter: affine.letter,
		side: isNegative(affine.a) ? 'upper' : 'lower',
		open: condition.relation === 'positive',
		root: affine.root
	};
}

/**
 * Les conditions écrites, telles que `tidyWithConditions` les rend (déjà
 * réunies). Une seule, non affine, se dit sur la lettre quand on sait
 * (« x < −√2 ou x > √2 ») ; `x ≥ −1` et `x ≤ 1` se disent « −1 ≤ x ≤ 1 » ;
 * les inégalités avant les points exclus (`−1 ≤ x ≤ 1 et x ≠ 0`).
 */
export function describeConditions(conditions: readonly TidyCondition[]): ConditionText[] {
	if (conditions.length === 1) {
		const intervals = describeAsIntervals(conditions[0]);
		if (intervals !== null) return [intervals];
	}
	const ordered = [
		...conditions.filter((c) => c.relation !== 'nonzero'),
		...conditions.filter((c) => c.relation === 'nonzero')
	];
	const written: ConditionText[] = [];
	const used = new Set<TidyCondition>();
	for (const condition of ordered) {
		if (used.has(condition)) continue;
		const bound = boundOf(condition);
		const partner =
			bound === null
				? undefined
				: ordered.find((other) => {
						const b = boundOf(other);
						return (
							!used.has(other) && b !== null && b.letter === bound.letter && b.side !== bound.side
						);
					});
		if (bound === null || partner === undefined) {
			written.push(describe(condition));
			used.add(condition);
			continue;
		}
		const other = boundOf(partner)!;
		const [low, high] = bound.side === 'lower' ? [bound, other] : [other, bound];
		used.add(condition).add(partner);
		const a = rationalToNode(low.root);
		const b = rationalToNode(high.root);
		if (toCustom(a) === toCustom(b)) {
			written.push({
				text: readable(`${bound.letter} = ${toCustom(a)}`),
				latex: `${bound.letter} = ${toLatex(a)}`
			});
			continue;
		}
		const l = low.open ? { text: '<', latex: '<' } : { text: '≤', latex: '\\leq' };
		const u = high.open ? { text: '<', latex: '<' } : { text: '≤', latex: '\\leq' };
		written.push({
			text: readable(`${toCustom(a)} ${l.text} ${bound.letter} ${u.text} ${toCustom(b)}`),
			latex: `${toLatex(a)} ${l.latex} ${bound.letter} ${u.latex} ${toLatex(b)}`
		});
	}
	return written;
}
