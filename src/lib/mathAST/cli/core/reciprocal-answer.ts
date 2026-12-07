/**
 * La réponse brute d'une réciproque (chantier `registre-reference`, Q1) : le
 * calcul commun à la commande `.réciproque` du registre et à l'Atelier.
 *
 * Phase 0 validée par David le 2026-11-30 :
 * - la réponse dit TOUJOURS les deux ensembles, départ → arrivée (Q-R1) : une
 *   fonction et sa réciproque n'ont pas le même domaine
 *   (`(2x+1)/(x-3)` : ℝ∖{3}, sa réciproque : ℝ∖{2}) ;
 * - pas de `f⁻¹` quand la fonction n'a pas été nommée : `.réciproque 2x+3` →
 *   `(x−3)/2, ℝ → ℝ` ; nommée (`.réciproque f`) → `f⁻¹(x) = (x−3)/2, ℝ → ℝ` ;
 * - la lettre tapée est gardée, texte compris (Q-R2) ;
 * - une équation est refusée (Q-R3).
 *
 * Les cartes `f⁻¹`, les curseurs et `f⁻¹` citée dans Calcul restent à
 * l'Atelier (`atelier/reciprocal.ts`).
 *
 * @module mathAST/cli/core/reciprocal-answer
 */

import type { MathNode, SubscriptNode } from '../../types';
import type { Domain } from '../../domain/types';
import type { RenderedStep } from '../../common/step-renderer-base';
import {
	computeReciprocal,
	reciprocalFormulaLatex,
	reciprocalSetsLatex,
	type ReciprocalResult
} from '../../reciprocal/index';
import { hideIndexedNames } from '../../common/indexed-names';
import { getVariables } from '../../eval/substitute';
import { formatInterval } from '../../domain/format';
import { isRelation } from '../../guards';
import { dependsOnMessage, lettersText } from './parameter-refusal';
import { readableText, withPiSymbol } from './limit-answer';
import { readWrittenSet } from './written-set';
import { intervalWord } from './interval-words';
import { parse } from './pipeline';
import { readHypotheses, splitHypotheses } from '../../hypotheses';

// =============================================================================
// Types
// =============================================================================

/** La réciproque calculée, écrite pour la ligne ; ou le refus en français. */
export type ReciprocalConclusion =
	| {
			readonly ok: true;
			/** La réponse brute, en LaTeX : `\dfrac{x - 3}{2}\text{,}\quad \mathbb{R} \to \mathbb{R}` */
			readonly answer: string;
			/** Le texte de la ligne : `(x-3)/2, ℝ → ℝ` */
			readonly output: string;
			/** La formule, dans la lettre tapée */
			readonly expression: MathNode;
			readonly departure: Domain;
			readonly arrival: Domain;
			readonly steps: readonly RenderedStep[];
	  }
	| {
			readonly ok: false;
			readonly message: string;
			/** Le message cite des formules en `$…$` (réciproques par morceau) */
			readonly formulas?: true;
	  };

// =============================================================================
// Constantes
// =============================================================================

export const RECIPROCAL_MISSING =
	'Écris la fonction après la commande : .réciproque f, ou .réciproque f sur [0;+∞[.';

/** « sur » en fin de saisie, rien derrière (`.réciproque x^2 sur`). */
const DANGLING_SUR = /(?<![A-Za-z\\])sur\s*$/;

/** La lettre d'une fonction quand rien ne la dit. */
const DEFAULT_LETTER = 'x';

/** Un nom cité seul (`f`, `u_1`) : une fonction de la session, rangée en x. */
const NAME_ALONE = /^[A-Za-z](?:_\d+)?$/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Le refus de ce qui est tapé avant « sur », avant toute lecture : rien
 * (`.réciproque`, `.réciproque sur [0;1]`), ou « sur » sans ensemble derrière —
 * il se lisait s·u·r, « Le résultat dépend de r, s et u » (phase 0, trouvé 2).
 */
export function reciprocalLineRefusal(body: string): string | null {
	const typed = body.trim();
	if (typed === '') return RECIPROCAL_MISSING;
	const dangling = DANGLING_SUR.exec(typed);
	if (dangling === null) return null;
	const before = typed.slice(0, dangling.index).trim();
	if (before === '') return RECIPROCAL_MISSING;
	return `Il manque l'intervalle après « sur » : .réciproque ${before} sur [0;+∞[, par exemple.`;
}

/**
 * La ligne coupée : la fonction, et l'ensemble où on la prend — écrit après
 * « sur » (ou « pour »), ou donné par `avec` / `dans` (V154, David,
 * 2026-12-07) : `x^2 avec x > 0` se lit `x^2 sur ]0 ; +∞[`. La condition est
 * lue comme celle de `.simplifier … avec` (`mathAST/hypotheses`).
 */
export function reciprocalLineParts(
	typed: string
):
	| { readonly ok: true; readonly body: string; readonly on?: string }
	| { readonly ok: false; readonly message: string } {
	const word = intervalWord(typed.trim(), 'detect');
	if (word !== null) return { ok: true, body: word.before.trim(), on: word.after.trim() };
	const split = splitHypotheses(typed.trim());
	if (split === null) return { ok: true, body: typed.trim() };
	const ast = parse(split.expression).ast;
	const letters = ast === undefined ? [] : [...getVariables(hideIndexedNames(ast, latinBase).node)];
	const letter = variableAmong(letters);
	const read = readHypotheses(split, new Set([letter]));
	if (!read.ok) return read;
	// La condition ne vaut que sur la variable (revue : `avec y > 0` devenait x > 0) ;
	// une fonction de la session citée seule (`f`) est rangée en x (#905)
	const named = [...read.hypotheses.keys()];
	const own =
		named.length === 1 &&
		(named[0] === letter ||
			(NAME_ALONE.test(split.expression.trim()) && named[0] === DEFAULT_LETTER));
	const domain = own ? read.hypotheses.get(named[0]) : undefined;
	if (domain === undefined) {
		return {
			ok: false,
			message: `« ${split.keyword} ${split.written} » doit porter sur ${letter}, la variable de la fonction.`
		};
	}
	return { ok: true, body: split.expression, on: formatInterval(domain) };
}

/**
 * Une équation ou une inéquation n'a pas de réciproque (Q-R3, David,
 * 2026-11-30 : `.réciproque x=2` répondait « Je ne sais pas calculer… »).
 */
export function reciprocalRelationRefusal(ast: MathNode): string | null {
	let node = ast;
	while (node.type === 'delimiter') node = node.content;
	if (!isRelation(node)) return null;
	const kind = node.relation === '=' ? 'équation' : 'inéquation';
	return `On cherche la réciproque d'une fonction, pas d'une ${kind}.`;
}

/** La variable parmi les lettres d'une expression : x, sinon la seule lettre, sinon x. */
function variableAmong(letters: readonly string[]): string {
	if (letters.includes(DEFAULT_LETTER)) return DEFAULT_LETTER;
	return letters.length === 1 ? letters[0] : DEFAULT_LETTER;
}

/**
 * La variable de l'expression TAPÉE, à lire avant d'y remplacer les valeurs
 * de la session : `x := 3` puis `.réciproque 2x+3` cherche la réciproque de
 * x ↦ 2x+3, pas celle de la constante 9.
 */
export function typedVariable(ast: MathNode): string {
	return variableAmong([...getVariables(hideIndexedNames(ast, latinBase).node)]);
}

/**
 * La réciproque d'une EXPRESSION tapée, sans nom (`.réciproque 2x+3 [sur I]`).
 *
 * @param ast - L'expression lue, noms de la session déjà remplacés
 * @param on - Ce qui est écrit après « sur » (ou « pour »), s'il y en a
 * @param cited - L'expression telle qu'elle est tapée, pour la commande que
 *   propose un refus (« par exemple .réciproque x^2 sur [0 ; +∞[ »)
 */
export function reciprocalOfExpression(
	ast: MathNode,
	on: string | undefined,
	cited: string
): ReciprocalConclusion {
	const relation = reciprocalRelationRefusal(ast);
	if (relation !== null) return { ok: false, message: relation };
	// `x_1` est une autre lettre que x, et une variable pour le calcul (`.réciproque x_1^2 + 1`)
	const expression = hideIndexedNames(ast, latinBase).node;
	const letters = [...getVariables(expression)];
	const letter = variableAmong(letters);
	// Des lettres en plus de la variable (`.réciproque a x + b`) : le refus de
	// toute commande à paramètres (mesuré le 2026-10-14)
	const parameters = letters.filter((name) => name !== letter).sort();
	// Sans x et à plusieurs lettres (`a t + b`), la variable n'est pas connue :
	// « dépend de a, b et t » ferait donner une valeur à t
	if (parameters.length > 0 && !letters.includes(letter)) {
		return {
			ok: false,
			message: `Je ne sais pas quelle lettre est la variable parmi ${lettersText(letters.sort())} : écris la fonction avec x, par exemple .réciproque a x + b.`
		};
	}
	if (parameters.length > 0) return { ok: false, message: dependsOnMessage(parameters) };
	let domain: Domain | null = null;
	if (on !== undefined) {
		const read = readWrittenSet(on, letter);
		if (!read.ok) return { ok: false, message: read.message };
		domain = read.domain;
	}
	const result = computeReciprocal(expression, {
		variable: letter,
		name: null,
		cited: cited.trim(),
		...(domain !== null && { interval: domain })
	});
	return concludeReciprocal(result, null);
}

/**
 * La réciproque d'une fonction NOMMÉE (`.réciproque f`), dont la définition
 * ne cite plus que sa lettre : `f⁻¹(x) = (x−3)/2, ℝ → ℝ`.
 */
export function reciprocalOfNamedFunction(
	name: string,
	definition: MathNode,
	letter: string,
	on: string | undefined
): ReciprocalConclusion {
	const expression = hideIndexedNames(definition, latinBase).node;
	const parameters = [...getVariables(expression)].filter((l) => l !== letter).sort();
	if (parameters.length > 0) return { ok: false, message: dependsOnMessage(parameters) };
	let domain: Domain | null = null;
	if (on !== undefined) {
		const read = readWrittenSet(on, letter);
		if (!read.ok) return { ok: false, message: read.message };
		domain = read.domain;
	}
	const result = computeReciprocal(expression, {
		variable: letter,
		name,
		...(domain !== null && { interval: domain })
	});
	return concludeReciprocal(result, name);
}

/** Écrire ce qu'a rendu le moteur : la réponse et son texte, ou le refus. */
export function concludeReciprocal(
	result: ReciprocalResult,
	name: string | null
): ReciprocalConclusion {
	if (!result.ok) {
		const { refusal } = result;
		const formulas = refusal.kind === 'not-bijective' && refusal.message.includes('$');
		return { ok: false, message: refusal.message, ...(formulas && { formulas: true as const }) };
	}
	const { expression, variable, departure, arrival } = result;
	return {
		ok: true,
		answer: reciprocalAnswerLatex(name, variable, expression, departure, arrival),
		output: reciprocalAnswerText(name, variable, expression, departure, arrival),
		expression,
		departure,
		arrival,
		steps: result.steps
	};
}

/**
 * La réponse brute en LaTeX : la formule (précédée de `f^{-1}(x) =` pour une
 * fonction nommée), puis les deux ensembles, départ → arrivée.
 */
export function reciprocalAnswerLatex(
	name: string | null,
	letter: string,
	expression: MathNode,
	departure: Domain,
	arrival: Domain
): string {
	const formula = reciprocalFormulaLatex(name, letter, expression);
	return `${formula}\\text{,}\\quad ${reciprocalSetsLatex(departure, arrival)}`;
}

/** La même réponse en texte : `f⁻¹(x) = (x-3)/2, ℝ → ℝ`. */
export function reciprocalAnswerText(
	name: string | null,
	letter: string,
	expression: MathNode,
	departure: Domain,
	arrival: Domain
): string {
	const formula = withPiSymbol(readableText(expression));
	const named = name === null ? formula : `${name}⁻¹(${letter}) = ${formula}`;
	return `${named}, ${formatInterval(departure)} → ${formatInterval(arrival)}`;
}

/**
 * Seuls les noms indicés LATINS deviennent des variables (`x_1`), comme dans le
 * pipeline du moteur : `\alpha_1` reste un indice, nommé « α₁ » dans un refus.
 */
function latinBase(_name: string, node: SubscriptNode): boolean {
	return node.base.type === 'variable';
}
