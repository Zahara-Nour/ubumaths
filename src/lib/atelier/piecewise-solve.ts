/**
 * Atelier — résoudre une équation qui cite une fonction par morceaux, morceau
 * par morceau (chantier `morceaux-etude`, PR 2, phase 0 validée par David le
 * 2026-11-29 ; Q1 : une étape par morceau, comme sur papier).
 *
 *   .résoudre f(x) = 4, avec f(x) = x pour x < 0, x² sinon
 *   1. Pour x < 0, f(x) = x : x = 4, que l'on ne garde pas (4 n'est pas < 0)
 *   2. Pour x ≥ 0, f(x) = x² : x = −2 ou x = 2, seul 2 est gardé
 *   3. On réunit : S = {2}
 *
 * Chaque morceau passe par `solveSteps` sur son ensemble : les étapes et le tri
 * des solutions sont ceux de `.résoudre … dans I`. Un morceau constant (`2 pour
 * x < 0`, `1 pour x = 0`) donne une égalité sans inconnue : vraie, tout son
 * ensemble est solution ; fausse, aucun nombre.
 *
 * Une inéquation (PR 3, Q1 validée par David le 2026-11-29) : chaque morceau
 * résout l'inéquation sur ℝ, avec ses étapes habituelles, puis « On ne garde
 * que les nombres du morceau » (`inequalityStepsWithin`) ; on réunit les
 * ensembles gardés.
 *
 *   .résoudre f(x) < 4 → pour x < 0 : ]−∞ ; 0[ ; pour x ≥ 0 : [0 ; 2[ ;
 *   S = ]−∞ ; 2[
 *
 * Hors champ, refusé (le refus de `piecewise-refusals.ts`) : `≠`, une double
 * inéquation, `dans`, une fonction qui CITE une fonction par morceaux, f
 * appelée en autre chose que sa lettre (`f(2x)`), `f′`. Deux fonctions par
 * morceaux : refus qui le dit.
 *
 * @module atelier/piecewise-solve
 */

import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import type { MathNode, RelationNode } from '#lib/mathAST/types.ts';
import type { Atelier } from './atelier.svelte';
import { isEmpty, isUniversal, union } from '#lib/mathAST/domain/algebra.ts';
import { computeDomain } from '#lib/mathAST/domain/compute.ts';
import { simplify } from '#lib/mathAST/simplify/simplify.ts';
import { subtract } from '#lib/mathAST/factory.ts';
import { hasDecimalLiteral } from '#lib/mathAST/tidy/decimal.ts';
import { closedInterval, intervalSet } from '#lib/mathAST/domain/factory.ts';
import { formatCondition } from '#lib/mathAST/domain/format.ts';
import { inequalitySolutionLatex, PLAIN_WRITING } from '#lib/mathAST/cli/commands/solve-latex.ts';
import { evaluate } from '#lib/mathAST/eval/index.ts';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { transformAST } from '#lib/mathAST/visitor.ts';
import { withImpliedParentheses } from '#lib/mathAST/tidy/index.ts';
import { substitutedAstOf } from './engine';
import { displayName } from './names';
import { astOf, variablesOf } from './parse';
import { INTERNAL_LETTER, renameVariableIn } from './letter';
import { intervalText, pieceDomainsOf, piecesNamesOf, type IntervalValues } from './interval';
import { escaped, piecewiseCommandMessage, piecewiseFunctionsCitedIn } from './piecewise-refusals';
import {
	inequalityStepsWithin,
	withoutStrayExclusions,
	solveSteps,
	solutionsSetLatex,
	type SolvedSteps
} from './solve-steps';

// =============================================================================
// Types
// =============================================================================

/** Ce que dit une équation tapée : pas de fonction par morceaux, un refus, ou à résoudre. */
export type PiecewiseEquation =
	| { readonly kind: 'none' }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'solvable'; readonly name: string; readonly letter: string };

/** Un morceau : sa formule (lettre de la fonction) et son ensemble. */
interface Piece {
	readonly value: MathNode;
	readonly domain: Domain;
}

// =============================================================================
// Constantes
// =============================================================================

/** Ce qui fait d'une saisie autre chose qu'une (in)équation seule (`≠`, `dans`, `;`). */
const NOT_A_PLAIN_RELATION = /≠|!=|\\neq?(?![a-z])|\bdans\b|;/;

/** Les signes que `relationText` écrit entourés d'espaces, tels quels. */
const SPACED_SIGNS: ReadonlySet<string> = new Set(['=', '<', '>', '<=', '>=']);

/** Les signes de relation : il en faut un seul (`0 < f(x) < 4` est refusée). */
const RELATION_SIGNS = /<=|>=|[<>≤≥=]|\\[lg]eq?(?:slant)?(?![a-z])/g;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * L'équation tapée après `.résoudre` (ou `f(x) = 0` du bouton) cite-t-elle une
 * fonction par morceaux, et sait-on la résoudre morceau par morceau ?
 */
export function piecewiseEquationOf(atelier: Atelier, typed: string): PiecewiseEquation {
	const cited = piecewiseFunctionsCitedIn(atelier, typed);
	if (cited.length === 0) return { kind: 'none' };
	const refused: PiecewiseEquation = {
		kind: 'refusal',
		message: piecewiseCommandMessage(cited[0], '.résoudre')
	};
	if (cited.length > 1) {
		const names = cited.map((c) => displayName(c.name));
		return {
			kind: 'refusal',
			message: `${names.slice(0, -1).join(', ')} et ${names.at(-1)} sont définies par morceaux : .résoudre ne résout pas encore une équation entre deux fonctions par morceaux.`
		};
	}
	const [only] = cited;
	if (!only.itself) return refused;
	if (NOT_A_PLAIN_RELATION.test(typed) || (typed.match(RELATION_SIGNS)?.length ?? 0) !== 1) {
		return refused;
	}
	const object = atelier.get(only.name);
	const letter = (object?.kind === 'function' ? object.letter : undefined) ?? INTERNAL_LETTER;
	// Chaque fois que f est citée, c'est en f(x) : `f(2x)`, `f'(x)` ne se résolvent pas ainsi
	const all = typed.match(citedPattern(only.name, 'g'))?.length ?? 0;
	const calls = typed.match(callPattern(only.name, letter, 'g'))?.length ?? 0;
	if (all !== calls) return refused;
	return { kind: 'solvable', name: only.name, letter };
}

/**
 * Les étapes de la résolution, une par morceau puis la réunion, ou le refus.
 *
 * @param typed - L'équation telle que tapée (`f(x) + 1 = 5`), f encore là
 * @param substitute - Remplace les autres noms de l'atelier, comme pour toute
 *   commande (`g(x)`, une valeur `a`) ; `null` : illisible
 */
export function solvePiecewiseEquation(
	atelier: Atelier,
	equation: Extract<PiecewiseEquation, { kind: 'solvable' }>,
	typed: string,
	substitute: (text: string) => string | null
):
	| { readonly ok: true; readonly solved: SolvedSteps }
	| { readonly ok: false; readonly message: string } {
	const { name, letter } = equation;
	const pieces = piecesOfFunction(atelier, name, letter);
	if (pieces === null) {
		return { ok: false, message: piecewiseCommandMessage({ name, itself: true }, '.résoudre') };
	}
	// L'appel f(x) remplacé dans l'ARBRE : en texte, `(x) = 4` gardait ses
	// parenthèses jusque dans les étapes ; l'arbre ne met que celles qu'impose la
	// priorité (`2f(x)` → `2(x + 1)`)
	const typedTree = astOf(typed, 'text', atelier.functionNames);
	if (typedTree === null) return { ok: false, message: `Je n'ai pas su lire l'équation.` };
	const steps: RenderedStep[] = [];
	const points: MathNode[] = [];
	let whole: Domain | null = null;
	let decimal = false;
	for (const piece of pieces) {
		const condition = conditionText(piece.domain, letter);
		const replaced = withImpliedParentheses(
			transformAST(typedTree, {
				enterFunction: (node) =>
					node.name === name &&
					node.args.length === 1 &&
					node.args[0].type === 'variable' &&
					node.args[0].name === letter
						? piece.value
						: undefined
			})
		);
		const text = substitute(relationText(replaced));
		const node = text === null ? null : astOf(text, 'text');
		if (text === null || node === null || node.type !== 'relation') {
			return { ok: false, message: `Pour ${condition} : je n'ai pas su lire l'équation.` };
		}
		const latex = toLatex(node);
		const title = `Pour ${condition}, $${name}(${letter}) = ${toLatex(piece.value)}$`;
		if (hasDecimalLiteral(node)) decimal = true;
		const constant = variablesOf(node, atelier.functionNames).size === 0;
		const argument = letter === INTERNAL_LETTER ? text : `${text} ; ${letter}`;
		// `x ≥ x + 2` sur le morceau x : vraie ou fausse pour tout nombre (revue PR 3)
		const identity = node.relation !== '=' && !constant ? identityHolds(node, letter) : null;
		if (node.relation !== '=' && !constant && identity === null) {
			// Une inéquation : résolue sur ℝ, puis les nombres du morceau gardés
			const within = inequalityStepsWithin(argument, piece.domain);
			if (within === null) {
				return {
					ok: false,
					message: `Pour ${condition} : je ne sais pas encore résoudre ${toCustom(node)}.`
				};
			}
			if (!isEmpty(within.kept)) {
				whole = whole === null ? within.kept : union(whole, within.kept);
			}
			steps.push({
				id: steps.length + 1,
				rule: 'piecewise-piece',
				title,
				expressionLatex: within.solved.steps[0]?.expressionLatex ?? latex,
				subSteps: within.solved.steps
			});
			continue;
		}
		const solved = constant || identity !== null ? null : solveSteps(argument, piece.domain);
		if (solved === null || solved.kept === undefined) {
			// `2 = 2`, `2 < 4` (morceau constant), `x = x` (f(x) = x sur le morceau x) :
			// vraie ou fausse pour tous les nombres du morceau
			const holds = constant ? relationHolds(node) : (identity ?? identityHolds(node, letter));
			if (holds === null) {
				return {
					ok: false,
					// En texte : le refus du bouton ne compose pas les formules
					message: `Pour ${condition} : je ne sais pas encore résoudre ${toCustom(node)}.`
				};
			}
			// Un morceau en un point (`1 pour x = 0`) donne une solution isolée : `S = {0 ; 1}`
			const point = singlePoint(piece.domain);
			if (holds && point !== null) points.push(point);
			else if (holds) whole = whole === null ? piece.domain : union(whole, piece.domain);
			const where = intervalText(piece.domain);
			steps.push({
				id: steps.length + 1,
				rule: 'piecewise-piece',
				title,
				expressionLatex: latex,
				subSteps: [
					{
						id: 1,
						rule: holds ? 'equation-always-true' : 'equation-always-false',
						title: holds
							? `$${latex}$ est vraie${constant ? '' : ' pour tout nombre'} : tous les nombres de ${where} sont solutions`
							: `$${latex}$ est fausse : aucun nombre de ${where} n'est solution`,
						expressionLatex: holds ? setLatex(piece.domain, decimal) : 'S = \\emptyset'
					}
				]
			});
			continue;
		}
		points.push(...solved.kept);
		steps.push({
			id: steps.length + 1,
			rule: 'piecewise-piece',
			title,
			// Écrite comme la première sous-étape (`2x + 1 = 9`, pas `2 x + 1 = 9`)
			expressionLatex: solved.steps[0]?.expressionLatex ?? latex,
			subSteps: solved.steps
		});
	}
	const answer = answerOf(points, whole, decimal);
	steps.push({
		id: steps.length + 1,
		rule: 'piecewise-union',
		title: 'On réunit les solutions des morceaux',
		expressionLatex: answer
	});
	return { ok: true, solved: { steps, answer } };
}

/**
 * Les morceaux de f, formules en sa lettre (valeurs remplacées), ensembles
 * lus avec les valeurs du moment (`x < k`) ; `null` si quelque chose ne se lit
 * pas.
 */
function piecesOfFunction(atelier: Atelier, name: string, letter: string): Piece[] | null {
	const object = atelier.get(name);
	if (object?.kind !== 'function') return null;
	const provenance = object.provenance ?? 'url';
	const values = valuesOf(atelier, piecesNamesOf(object.definition, provenance));
	if (values === null) return null;
	const domains = pieceDomainsOf(object.definition, provenance, values);
	const substituted = substitutedAstOf(atelier.memory, name);
	if (domains === null || !substituted.ok || substituted.ast.type !== 'piecewise') return null;
	const ast = substituted.ast;
	if (ast.pieces.length !== domains.pieces.length) return null;
	const inLetter = (node: MathNode) =>
		letter === INTERNAL_LETTER ? node : renameVariableIn(node, INTERNAL_LETTER, letter);
	const pieces: Piece[] = ast.pieces.map((piece, i) => ({
		value: inLetter(piece.value),
		domain: domains.pieces[i]
	}));
	if (ast.otherwise !== undefined && domains.otherwise !== null) {
		pieces.push({ value: inLetter(ast.otherwise), domain: domains.otherwise });
	}
	return pieces;
}

/** Les valeurs citées par les conditions (`k`), `undefined` sans nom, `null` si une manque. */
function valuesOf(atelier: Atelier, names: readonly string[]): IntervalValues | undefined | null {
	if (names.length === 0) return undefined;
	const values = new Map<string, MathNode>();
	for (const name of names) {
		if (atelier.get(name)?.kind !== 'value') return null;
		const substituted = substitutedAstOf(atelier.memory, name);
		if (!substituted.ok) return null;
		values.set(name, substituted.ast);
	}
	return values;
}

/** `x < 0`, `x ≥ 0`, `x = 0` : la condition d'un morceau, en texte. */
function conditionText(domain: Domain, letter: string): string {
	const point = singlePoint(domain);
	if (point !== null) return `${letter} = ${toCustom(point).replace(/-/g, '−')}`;
	// ℝ privé de points (`sin(x)/x pour x ≠ 0`) : « x ≠ 0 », pas « x ∈ ℝ et x ≠ 0 »
	const excluded = realLineExcluded(domain);
	if (excluded !== null) {
		return excluded.map((p) => `${letter} ≠ ${toCustom(p).replace(/-/g, '−')}`).join(' et ');
	}
	return formatCondition(domain, letter).replace(/-/g, '−');
}

/** Les points ôtés de ℝ (`ℝ \ {0}`), ou `null` pour un autre ensemble. */
function realLineExcluded(domain: Domain): readonly MathNode[] | null {
	if (domain.kind !== 'interval_set' || domain.intervals.length !== 1) return null;
	if (domain.excludedPoints.length === 0) return null;
	const [only] = domain.intervals;
	const infinite = (value: MathNode) => value.type === 'infinity';
	if (!infinite(only.lower.value) || !infinite(only.upper.value)) return null;
	return domain.excludedPoints.map((p) => p.value);
}

/** Le nombre seul d'un ensemble `[a ; a]`, ou `null`. */
function singlePoint(domain: Domain): MathNode | null {
	if (domain.kind !== 'interval_set' || domain.intervals.length !== 1) return null;
	if (domain.excludedPoints.length > 0) return null;
	const [only] = domain.intervals;
	if (only.lower.type !== 'closed' || only.upper.type !== 'closed') return null;
	return toLatex(only.lower.value) === toLatex(only.upper.value) ? only.lower.value : null;
}

/**
 * Une (in)équation vraie pour tout nombre (`x = x`, `2(x + 1) = 2x + 2`,
 * `x < x + 1`) : `true` ; fausse pour tout nombre (`x = x + 1`, `x ≥ x + 2` : la
 * différence est un nombre qui ne convient pas) :
 * `false` ; `null` quand on ne sait pas le dire. « Vraie » seulement sans
 * dénominateur ni racine (ensemble de définition ℝ) : `x/x = 1` n'est pas
 * vraie en 0.
 */
function identityHolds(node: RelationNode, letter: string): boolean | null {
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
function relationHolds(node: RelationNode): boolean | null {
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
	// Trop près pour trancher en décimal : on ne dit rien de faux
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
 * `gauche − droite` simplifiée (exacte : `1/3 − 0,333333333333` donne
 * `1/3000000000000`), quand elle ne porte plus de lettre : 0 si elle s'écrit 0,
 * sa valeur sinon ; `null` quand on ne sait pas trancher.
 */
function exactDifference(left: MathNode, right: MathNode): number | null {
	const difference = simplify(subtract(left, right)).result;
	if (getVariables(difference).size > 0) return null;
	if (difference.type === 'number' && Number(difference.value) === 0) return 0;
	const value = numberOf(difference);
	// Non nulle à l'écriture, nulle en décimal : on ne tranche pas
	return value === null || value === 0 ? null : value;
}

function numberOf(node: MathNode): number | null {
	const result = evaluate(node, { mode: 'decimal' });
	return result.status === 'value' &&
		typeof result.value === 'number' &&
		Number.isFinite(result.value)
		? result.value
		: null;
}

/** `S = ]−∞ ; 0[` : l'ensemble d'un morceau, en LaTeX. */
function setLatex(domain: Domain, decimal: boolean): string {
	return (
		inequalitySolutionLatex(domain, undefined, { ...PLAIN_WRITING, decimal }) ??
		`S = ${intervalText(domain)}`
	);
}

/**
 * La réponse : `S = {a ; b}` quand les solutions sont des nombres isolés, la
 * réunion des ensembles sinon (`S = ]−∞ ; 0[ ∪ {2}`).
 */
function answerOf(points: readonly MathNode[], whole: Domain | null, decimal: boolean): string {
	if (whole === null) return solutionsSetLatex(points, decimal);
	const all = points.reduce<Domain>(
		(set, point) => union(set, intervalSet([closedInterval(point, point)])),
		whole
	);
	return setLatex(withoutStrayExclusions(all), decimal);
}

/**
 * L'(in)équation en texte, le signe entouré d'espaces : `toCustom` écrit
 * `x<-2`, que le parseur ne relit pas (`<-`) ; `x < -2` se relit.
 */
function relationText(node: MathNode): string {
	if (node.type !== 'relation' || !SPACED_SIGNS.has(node.relation)) return toCustom(node);
	return `${toCustom(node.left)} ${node.relation} ${toCustom(node.right)}`;
}

/** f citée (`f`, `f'`, `f(2x)`) : le nom seul, comme `piecewiseCitedIn` le cherche. */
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
