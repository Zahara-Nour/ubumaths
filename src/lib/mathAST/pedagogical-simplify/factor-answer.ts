/**
 * La réponse de `.factoriser` — le calcul commun au registre des commandes
 * (`cli/commands/factor.command.ts`) et à l'Atelier (`atelier/factor-steps.ts`),
 * descendu de l'Atelier le 2026-11-29 (chantier `registre-reference`, Q1).
 *
 * ⚠️ **Sans moteur derrière, il n'y a pas de repli.** Le cas « je n'ai pas su »
 * doit se DIRE : rendre l'entrée inchangée ferait passer `3x + 6` pour une
 * forme factorisée. D'où trois issues, et jamais « un résultat ou `null` ».
 *
 * Le domaine est gardé (David, 2026-10-26) : `x/x` n'a rien à factoriser, la
 * simplification par x est rendue À CÔTÉ, sous sa condition (`under`).
 *
 * @module pedagogical-simplify/factor-answer
 */

import type { MathNode } from '../types';
import type { RenderedStep } from '../common/step-renderer-base';
import { generatePedagogicalSimplifySteps } from './pipeline';
import { PedagogicalSimplifyRenderer } from './renderer';
import { keepingDomain } from './keep-domain';
import { engineUnderCondition, type UnderCondition } from './under-condition';
import { toLatex } from '../latex-generator';
import { toCustom } from '../custom-generator';

// =============================================================================
// Types
// =============================================================================

/** Les étapes du moteur pédagogique, avant leur rédaction. */
export type FactorRawSteps = Parameters<PedagogicalSimplifyRenderer['renderAll']>[0];

/** La simplification qui changerait le domaine, et le calcul qui y mène. */
export interface FactorUnderCondition {
	readonly under: UnderCondition;
	/**
	 * Absentes quand elles ne mènent pas à la réponse, ou ne valent pas là où la
	 * condition le dit (`engineUnderCondition`)
	 */
	readonly rawSteps?: FactorRawSteps;
}

/** Ce qu'une demande de factorisation produit. */
export type FactorAnswer =
	/** Le module a factorisé : la réponse et son raisonnement. */
	| {
			readonly kind: 'factorisee';
			readonly ast: MathNode;
			/** La forme factorisée en LaTeX — la réponse brute. */
			readonly answer: string;
			/** La même en syntaxe texte, pour le cas où le LaTeX ne se compose pas. */
			readonly text: string;
			/** Les étapes rédigées en détail */
			readonly steps: readonly RenderedStep[];
			readonly rawSteps: FactorRawSteps;
			readonly condition?: FactorUnderCondition;
	  }
	/** Rien n'a bougé : ce n'est pas une erreur, c'est une réponse. */
	| {
			readonly kind: 'inchangee';
			readonly message: string;
			readonly condition?: FactorUnderCondition;
	  }
	/** La demande elle-même ne tient pas : refus. */
	| { readonly kind: 'illisible'; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/** Le refus d'une commande tapée seule. */
export const FACTOR_MISSING =
	'Il manque l’expression à factoriser. Par exemple : .factoriser x^2-4';

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Retirer les parenthèses qui enveloppent toute l'expression.
 *
 * ⚠️ Mesuré : `.factoriser f(x)` rendait `\\left( \\left( x + 2 \\right)
 * \\left( x - 2 \\right) \\right)` — une paire de parenthèses en trop autour
 * de toute la réponse. La substitution des noms écrit `(x^2-4)` avec ses
 * parenthèses, **nécessaires** pour que l'expression se relise correctement ;
 * mais là où dériver ou réduire remplacent le nœud racine et emportent
 * l'enveloppe avec lui, factoriser la laisse en place.
 *
 * On ne touche qu'aux parenthèses de GROUPEMENT : `[0;1]` est un intervalle,
 * et le dépouiller changerait le sens.
 */
function unwrapGrouping(node: MathNode): MathNode {
	if (node.type !== 'delimiter') return node;
	if (node.semantic !== undefined && node.semantic !== 'grouping') return node;
	return unwrapGrouping(node.content);
}

/**
 * Cette expression est-elle une somme ?
 *
 * C'est la seule forme qu'on cherche à factoriser : dire « je ne sais pas
 * factoriser » devant `(x+1)(x-1)` serait faux, il n'y a simplement rien à y
 * faire. Les parenthèses de tête sont traversées — `(a + b)` est une somme.
 */
function isSum(node: MathNode): boolean {
	if (node.type === 'delimiter') return isSum(node.content);
	return node.type === 'addition' || node.type === 'subtraction';
}

/** La forme texte d'un arbre, ou sa forme LaTeX si le générateur refuse. */
function plainFormOf(node: MathNode, latex: string): string {
	try {
		return toCustom(node);
	} catch {
		return latex;
	}
}

/**
 * Factoriser une expression, et dire ce qui s'est passé.
 *
 * ⚠️ Aucun chemin ne jette — dans l'Atelier, une exception remonterait jusqu'à
 * `desk.submit`, qui n'afficherait alors AUCUNE ligne.
 *
 * @param parsed - L'expression lue (`null` : elle ne se lit pas)
 * @param written - L'expression telle qu'écrite, citée par les refus
 */
export function factorAnswer(parsed: MathNode | null, written: string): FactorAnswer {
	try {
		if (parsed === null) {
			return { kind: 'illisible', message: `« ${written} » n'est pas une expression valide.` };
		}
		const node = unwrapGrouping(parsed);

		const full = generatePedagogicalSimplifySteps(node, {
			intent: 'factoriser',
			schoolLevel: 'lycee',
			verbosity: 'detailed'
		});
		// Le domaine est gardé (David, 2026-10-26) : `x/x` n'a rien à factoriser,
		// la simplification par x se rend à côté, avec sa condition
		const { kept: result } = keepingDomain(node, full);
		// À côté : le calcul entier, fini sous condition (V80 : `ln(xy) − ln(xy)`
		// → `0`, pour xy > 0), comme celui de `.simplifier`
		const engine = engineUnderCondition(node, full);
		const withCondition =
			engine === undefined
				? {}
				: {
						condition: {
							under: engine.under,
							...(engine.stepsValid && { rawSteps: engine.calc.steps })
						}
					};

		const latex = toLatex(result.result);
		const plain = plainFormOf(result.result, latex);

		if (result.steps.length === 0 || latex.trim() === '') {
			// ⚠️ Deux silences très différents, et l'élève a besoin de savoir
			// lequel il a devant lui. `(x+1)(x-1)` n'a rien à factoriser ;
			// `x^2 + 1` est une somme qu'aucune stratégie ne factorise. On dit
			// alors « je ne sais pas », jamais « ne se factorise pas » : le
			// module ne le prouve pas (ADR 0024).
			return isSum(result.result)
				? {
						kind: 'inchangee',
						message: `Je ne sais pas factoriser « ${plain} ».`,
						...withCondition
					}
				: {
						kind: 'inchangee',
						message: `« ${plain} » n’est pas une somme : il n’y a rien à factoriser.`,
						...withCondition
					};
		}

		const steps = new PedagogicalSimplifyRenderer().renderAll(result.steps, {
			schoolLevel: 'lycee',
			verbosity: 'detailed'
		});
		if (steps.length === 0) {
			return { kind: 'inchangee', message: `Je ne sais pas factoriser « ${plain} ».` };
		}

		return {
			kind: 'factorisee',
			ast: result.result,
			answer: latex,
			text: plain,
			steps,
			rawSteps: result.steps,
			...withCondition
		};
	} catch {
		// `PedagogicalSimplifyNotImplemented` (inéquation, matrice…), ou un
		// générateur qui refuse ce qu'on lui donne.
		return {
			kind: 'illisible',
			message: `« ${written} » n’est pas une expression qu’on sait factoriser.`
		};
	}
}
