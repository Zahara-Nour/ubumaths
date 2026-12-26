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
import type { MathNode } from '#lib/mathAST/types.ts';
import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isEmpty, union } from '#lib/mathAST/domain/algebra.ts';
import { hasDecimalLiteral } from '#lib/mathAST/tidy/decimal.ts';
import { closedInterval, intervalSet } from '#lib/mathAST/domain/factory.ts';
import { formatCondition } from '#lib/mathAST/domain/format.ts';
import { inequalitySolutionLatex, PLAIN_WRITING } from '#lib/mathAST/cli/commands/solve-latex.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { transformAST } from '#lib/mathAST/visitor.ts';
import { withImpliedParentheses } from '#lib/mathAST/tidy/index.ts';
import { calculationContextOf } from './engine';
import { astOf, variablesOf } from './parse';
import { INTERNAL_LETTER, renameVariableIn } from './letter';
import { intervalText } from './interval';
import { piecewiseCommandMessage } from '#lib/mathAST/cli/core/context-pieces.ts';
import {
	identityHolds,
	relationHolds,
	singlePoint
} from '#lib/mathAST/cli/core/piecewise-solve.ts';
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

/** Un morceau : sa formule (lettre de la fonction) et son ensemble. */
interface Piece {
	readonly value: MathNode;
	readonly domain: Domain;
}

// =============================================================================
// Constantes
// =============================================================================

/** Les signes que `relationText` écrit entourés d'espaces, tels quels. */
const SPACED_SIGNS: ReadonlySet<string> = new Set(['=', '<', '>', '<=', '>=']);

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les étapes de la résolution, une par morceau puis la réunion, ou le refus.
 *
 * @param typed - L'équation telle que tapée (`f(x) + 1 = 5`), f encore là
 * @param substitute - Remplace les autres noms de l'atelier, comme pour toute
 *   commande (`g(x)`, une valeur `a`) ; `null` : illisible
 */
export function solvePiecewiseEquation(
	atelier: CalcHolder,
	equation: { readonly name: string; readonly letter: string },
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
function piecesOfFunction(atelier: CalcHolder, name: string, letter: string): Piece[] | null {
	// Les morceaux que le registre résout : ceux du contexte de calcul (PR C6a)
	const pieces = calculationContextOf(atelier.memory).piecewise?.get(name)?.pieces;
	if (pieces === undefined) return null;
	return pieces.map((piece) => ({
		value:
			letter === INTERNAL_LETTER
				? piece.value
				: renameVariableIn(piece.value, INTERNAL_LETTER, letter),
		domain: piece.domain
	}));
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
