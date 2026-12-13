/**
 * Résoudre une équation ou une inéquation qui cite une fonction par morceaux,
 * morceau par morceau (chantier `morceaux-etude`, PR 2 et 3, phases 0 validées
 * par David le 2026-11-29) — la RÉPONSE, dans le registre depuis la PR C6a
 * (registre-reference) ; les étapes restent à l'Atelier (`atelier/piecewise-solve.ts`).
 *
 *   .solve f(x) = 4, avec f(x) = x pour x < 0, x² sinon
 *   pour x < 0, x = 4 n'est pas gardé ; pour x ≥ 0, seul 2 l'est : S = {2}
 *
 * Un morceau constant (`2 pour x < 0`) donne une égalité sans inconnue : vraie,
 * tout son ensemble est solution ; fausse, aucun nombre. Une inéquation est
 * résolue sur ℝ, puis seuls les nombres du morceau sont gardés.
 *
 * Hors champ, refusé : `≠`, une double inéquation, `dans`, une fonction qui CITE
 * une fonction par morceaux, f appelée en autre chose que sa lettre (`f(2x)`),
 * `f′`, deux fonctions par morceaux.
 *
 * @module mathAST/cli/core/piecewise-solve
 */

import type { MathNode, RelationNode } from '../../types';
import type { Domain } from '../../domain/types';
import type { PiecewiseFunction } from './calculation-context';
import { containsValue, intersect, isEmpty, isUniversal, union } from '../../domain/algebra';
import { computeDomain } from '../../domain/compute';
import { closedInterval, intervalSet } from '../../domain/factory';
import { formatInterval } from '../../domain/format';
import { canonicalForm } from '../../normal/canonical-form';
import { subtract } from '../../factory';
import { hasDecimalLiteral } from '../../tidy/decimal';
import { withImpliedParentheses } from '../../tidy';
import { evaluate } from '../../eval';
import { exactValueToShow } from '../../eval/exact-value';
import { getVariables, substitute } from '../../eval/substitute';
import { variable as variableNode } from '../../factory';
import { toLatex } from '../../latex-generator';
import { toCustom } from '../../custom-generator';
import { transformAST } from '../../visitor';
import { solve } from '../../solve/solve';
import { hasPeriodicFamily, isSolverFailure } from '../../solve/types';
import { solveInequality } from '../../solve/inequality';
import { inequalitySolutionLatex, PLAIN_WRITING } from '../commands/solve-latex';
import { piecewiseCommandMessage, type CitedPiecewise } from './context-pieces';

// =============================================================================
// Types
// =============================================================================

/** Ce que dit une équation tapée : pas de fonction par morceaux, un refus, ou à résoudre. */
export type PiecewiseEquation =
	| { readonly kind: 'none' }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'solvable'; readonly name: string; readonly letter: string };

/** Les solutions réunies : des nombres isolés, un ensemble, et l'écriture (décimale ou non). */
export interface PiecesSolved {
	readonly latex: string;
	readonly text: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Ce qui fait d'une saisie autre chose qu'une (in)équation seule (`≠`, `dans`, `;`). */
const NOT_A_PLAIN_RELATION = /≠|!=|\\neq?(?![a-z])|\bdans\b|;/;

/** Les signes de relation : il en faut un seul (`0 < f(x) < 4` est refusée). */
const RELATION_SIGNS = /<=|>=|[<>≤≥=]|\\[lg]eq?(?:slant)?(?![a-z])/g;

const INTERNAL_LETTER = 'x';

// =============================================================================
// Fonctions
// =============================================================================

function escaped(name: string): string {
	return name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** Le nom cité, dérivée comprise : `f`, `f'`. */
function citedPattern(name: string, flags: string): RegExp {
	return new RegExp(`(?<![A-Za-z_\\\\])${escaped(name)}(?![A-Za-z0-9_])`, flags);
}

/** `f(x)` : f appelée en sa lettre, espaces permis. */
function callPattern(name: string, letter: string, flags: string): RegExp {
	return new RegExp(
		`(?<![A-Za-z_\\\\])${escaped(name)}\\s*\\(\\s*${escaped(letter)}\\s*\\)`,
		flags
	);
}

/**
 * L'équation tapée après `.solve` cite-t-elle une fonction par morceaux, et
 * sait-on la résoudre morceau par morceau ?
 *
 * @param label - Le mot de la commande dans le refus (`.résoudre`)
 */
export function piecewiseEquationOf(
	piecewise: ReadonlyMap<string, PiecewiseFunction> | undefined,
	typed: string,
	label: string
): PiecewiseEquation {
	const cited: CitedPiecewise[] = [];
	for (const [name, known] of piecewise ?? []) {
		if (citedPattern(name, '').test(typed)) cited.push({ name, itself: known.itself });
	}
	if (cited.length === 0) return { kind: 'none' };
	const refused: PiecewiseEquation = {
		kind: 'refusal',
		message: piecewiseCommandMessage(cited[0], label)
	};
	if (cited.length > 1) {
		const names = cited.map((c) => c.name);
		return {
			kind: 'refusal',
			message: `${names.slice(0, -1).join(', ')} et ${names.at(-1)} sont définies par morceaux : ${label} ne résout pas encore une équation entre deux fonctions par morceaux.`
		};
	}
	const [only] = cited;
	if (!only.itself) return refused;
	if (NOT_A_PLAIN_RELATION.test(typed) || (typed.match(RELATION_SIGNS)?.length ?? 0) !== 1) {
		return refused;
	}
	const letter = piecewise?.get(only.name)?.letter ?? INTERNAL_LETTER;
	// Chaque fois que f est citée, c'est en f(x) : `f(2x)`, `f'(x)` ne se résolvent pas ainsi
	const all = typed.match(citedPattern(only.name, 'g'))?.length ?? 0;
	const calls = typed.match(callPattern(only.name, letter, 'g'))?.length ?? 0;
	if (all !== calls) return refused;
	return { kind: 'solvable', name: only.name, letter };
}

/**
 * La réponse de la résolution, morceau par morceau, ou le refus.
 *
 * @param tree - L'(in)équation lue, l'appel `f(lettre)` encore là, les autres noms remplacés
 * @param pieces - Les morceaux de f : formule en x, ensemble
 */
export function solveOnPieces(
	tree: MathNode,
	equation: Extract<PiecewiseEquation, { kind: 'solvable' }>,
	pieces: NonNullable<PiecewiseFunction['pieces']>,
	unsolved: string
):
	| { readonly ok: true; readonly solved: PiecesSolved }
	| { readonly ok: false; readonly message: string } {
	const { name, letter } = equation;
	const points: MathNode[] = [];
	let whole: Domain | null = null;
	let decimal = false;
	for (const piece of pieces) {
		const value =
			letter === INTERNAL_LETTER
				? piece.value
				: substitute(
						piece.value,
						{ [INTERNAL_LETTER]: variableNode(letter) },
						{ maxIterations: 1 }
					);
		const node = withImpliedParentheses(
			transformAST(tree, {
				enterFunction: (call) =>
					call.name === name &&
					call.args.length === 1 &&
					call.args[0].type === 'variable' &&
					call.args[0].name === letter
						? value
						: undefined
			})
		);
		if (node.type !== 'relation') return { ok: false, message: unsolved };
		if (hasDecimalLiteral(node)) decimal = true;
		const constant = getVariables(node).size === 0;
		const identity = node.relation !== '=' && !constant ? identityHolds(node, letter) : null;
		if (node.relation !== '=' && !constant && identity === null) {
			// Une inéquation : résolue sur ℝ, puis les nombres du morceau gardés
			const kept = inequalityWithin(node, letter, piece.domain);
			if (kept === null) return { ok: false, message: unsolved };
			if (!isEmpty(kept)) whole = whole === null ? kept : union(whole, kept);
			continue;
		}
		const kept = constant || identity !== null ? null : equationWithin(node, letter, piece.domain);
		if (kept === null) {
			// `2 = 2`, `2 < 4` (morceau constant), `x = x` : vraie ou fausse pour tous les nombres du morceau
			const holds = constant ? relationHolds(node) : (identity ?? identityHolds(node, letter));
			if (holds === null) return { ok: false, message: unsolved };
			// Un morceau en un point (`1 pour x = 0`) donne une solution isolée : `S = {0 ; 1}`
			const point = singlePoint(piece.domain);
			if (holds && point !== null) points.push(point);
			else if (holds) whole = whole === null ? piece.domain : union(whole, piece.domain);
			continue;
		}
		points.push(...kept);
	}
	return { ok: true, solved: answerOf(points, whole, decimal) };
}

/** Les solutions d'une équation qui sont dans le morceau, ou `null` : pas un nombre fini de solutions sûres. */
function equationWithin(node: RelationNode, letter: string, within: Domain): MathNode[] | null {
	let result;
	try {
		result = solve(node, { variable: letter });
	} catch {
		return null;
	}
	if (isSolverFailure(result)) return null;
	if (hasPeriodicFamily(result) || result.periodicityNote !== undefined) return null;
	if (result.status === 'infinite' || result.status === 'approximate') return null;
	const kept: MathNode[] = [];
	for (const solution of result.solutions) {
		if (solution.condition !== undefined) return null;
		const at = numberOf(solution.value);
		if (at === null) return null;
		if (containsValue(within, at)) kept.push(solution.value);
	}
	return kept;
}

/** Les solutions d'une inéquation qui sont dans le morceau, ou `null` si elle ne se résout pas. */
function inequalityWithin(node: RelationNode, letter: string, within: Domain): Domain | null {
	try {
		const result = solveInequality(node, { variable: letter });
		if (result.status === 'partial') return null;
		return withoutStrayExclusions(intersect(result.solution, within));
	} catch {
		return null;
	}
}

/** Le nombre seul d'un ensemble `[a ; a]`, ou `null`. */
export function singlePoint(domain: Domain): MathNode | null {
	if (domain.kind !== 'interval_set' || domain.intervals.length !== 1) return null;
	if (domain.excludedPoints.length > 0) return null;
	const [only] = domain.intervals;
	if (only.lower.type !== 'closed' || only.upper.type !== 'closed') return null;
	return toLatex(only.lower.value) === toLatex(only.upper.value) ? only.lower.value : null;
}

/**
 * Une (in)équation vraie pour tout nombre (`x = x`, `2(x + 1) = 2x + 2`,
 * `x < x + 1`) : `true` ; fausse pour tout nombre (`x = x + 1`, `x ≥ x + 2` : la
 * différence est un nombre qui ne convient pas) : `false` ; `null` quand on ne
 * sait pas le dire. « Vraie » seulement sans dénominateur ni racine (ensemble de
 * définition ℝ) : `x/x = 1` n'est pas vraie en 0.
 */
export function identityHolds(node: RelationNode, letter: string): boolean | null {
	const difference = exactDifference(node.left, node.right);
	if (difference === null) return null;
	const holds = differenceHolds(node.relation, difference);
	if (holds !== true) return holds;
	for (const side of [node.left, node.right]) {
		const domain = computeDomain(side, letter);
		if (domain.unresolved !== undefined || !isUniversal(domain.domain)) return null;
	}
	return true;
}

/** Une relation sans inconnue (`1 = 1`, `2 < 4`) : vraie, fausse, ou `null`. */
export function relationHolds(node: RelationNode): boolean | null {
	if (node.relation === '=') return equalityHolds(node.left, node.right);
	const difference = signedDifference(node.left, node.right);
	return difference === null ? null : differenceHolds(node.relation, difference);
}

/** La relation est-elle vraie quand `gauche − droite` vaut `difference` ? */
function differenceHolds(relation: RelationNode['relation'], difference: number): boolean | null {
	switch (relation) {
		case '=':
			return difference === 0;
		case '<':
			return difference < 0;
		case '<=':
			return difference <= 0;
		case '>':
			return difference > 0;
		case '>=':
			return difference >= 0;
		default:
			return null;
	}
}

/** `gauche − droite`, exacte d'abord (`0` vraiment nul), le décimal en repli. */
function signedDifference(left: MathNode, right: MathNode): number | null {
	const exact = exactDifference(left, right);
	if (exact !== null) return exact;
	const a = numberOf(left);
	const b = numberOf(right);
	if (a === null || b === null) return null;
	const gap = a - b;
	return Math.abs(gap) <= 1e-12 * Math.max(1, Math.abs(a), Math.abs(b)) ? null : gap;
}

/**
 * Une égalité sans inconnue (`1 = 1`, `2 = 4`) : vraie, fausse, ou `null`.
 * Exacte d'abord (revue : `1/3` n'est pas `0,333333333333`), le décimal en repli.
 */
function equalityHolds(left: MathNode, right: MathNode): boolean | null {
	const difference = exactDifference(left, right);
	if (difference !== null) return difference === 0;
	const a = numberOf(left);
	const b = numberOf(right);
	if (a === null || b === null) return null;
	return Math.abs(a - b) <= 1e-12 * Math.max(1, Math.abs(a), Math.abs(b));
}

/**
 * `gauche − droite` en forme canonique (exacte : `1/3 − 0,333333333333` donne
 * `1/3000000000000`), quand elle ne porte plus de lettre : 0 si elle s'écrit 0,
 * sa valeur sinon ; `null` quand on ne sait pas trancher.
 */
function exactDifference(left: MathNode, right: MathNode): number | null {
	let difference: MathNode;
	try {
		difference = canonicalForm(subtract(left, right));
	} catch {
		return null;
	}
	if (getVariables(difference).size > 0) return null;
	if (difference.type === 'number' && Number(difference.value) === 0) return 0;
	const value = numberOf(difference);
	return value === null || value === 0 ? null : value;
}

function numberOf(node: MathNode): number | null {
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

/**
 * Un ensemble sans les points exclus qui ne sont dans aucun de ses intervalles
 * (revue PR 3 : `1/x > 1` sur ℝ \ {0} écrivait `]0 ; 1[ \setminus \{0\}`).
 */
export function withoutStrayExclusions(domain: Domain): Domain {
	if (domain.kind !== 'interval_set' || domain.excludedPoints.length === 0) return domain;
	const intervals = intervalSet(domain.intervals);
	const inside = domain.excludedPoints.filter((point) => {
		const value = numberOf(point.value);
		return value === null || containsValue(intervals, value);
	});
	return inside.length === domain.excludedPoints.length
		? domain
		: intervalSet(domain.intervals, inside);
}

/** Les solutions dans l'ordre croissant de leur valeur ; l'ordre du calcul si l'une n'a pas de valeur. */
function ascending(values: readonly MathNode[]): readonly MathNode[] {
	const numeric = values.map((value) => ({ value, at: numberOf(value) }));
	if (numeric.some(({ at }) => at === null)) return values;
	return [...numeric].sort((a, b) => (a.at ?? 0) - (b.at ?? 0)).map(({ value }) => value);
}

/**
 * La réponse : `S = {a ; b}` quand les solutions sont des nombres isolés, la
 * réunion des ensembles sinon (`S = ]−∞ ; 0[ ∪ {2}`) — en LaTeX, et en texte.
 */
function answerOf(
	points: readonly MathNode[],
	whole: Domain | null,
	decimal: boolean
): PiecesSolved {
	if (whole === null) {
		const ordered = ascending(points).map((value) => exactValueToShow(value, { decimal }));
		if (ordered.length === 0) return { latex: 'S = \\emptyset', text: 'S = ∅' };
		return {
			latex: `S = \\left\\{ ${ordered.map((value) => toLatex(value)).join(' \\,;\\, ')} \\right\\}`,
			text: `S = {${ordered.map((value) => toCustom(value)).join(' ; ')}}`
		};
	}
	const all = withoutStrayExclusions(
		points.reduce<Domain>(
			(set, point) => union(set, intervalSet([closedInterval(point, point)])),
			whole
		)
	);
	const text = `S = ${formatInterval(all)}`;
	return {
		latex: inequalitySolutionLatex(all, undefined, { ...PLAIN_WRITING, decimal }) ?? text,
		text
	};
}
