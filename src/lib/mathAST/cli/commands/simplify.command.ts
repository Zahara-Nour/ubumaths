/**
 * Simplify Command
 *
 * Simplifies a mathematical expression using rewrite rules and displays
 * the simplified result with LaTeX, custom syntax, and hash outputs.
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import {
	DIVISION_BY_ZERO_MESSAGE,
	domainRefusalIn,
	powerRefusalIn,
	valueRefusalOf,
	zeroDivisionRefusalIn
} from '../core/value-refusal';
import { withSessionValues } from '../core/session-values';
import type { CommandContext, CommandResult } from '../types';
import { toLatex, toCustom } from '../../index';
import { simplifyWithCondition } from '../../pedagogical-simplify/under-condition';
import { numberCalculationRemark } from '../../pedagogical-simplify/number-calculation';
import { preprocess } from '../../normal/rules';
import { normalize, hashNormalForm } from '../../normal';
import { mapNode } from '../../transforms';
import type { MathNode } from '../../types';

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les signes tapés au clavier, écrits comme l'Atelier les affiche : la division
 * en ligne (`1/2`) en fraction, l'étoile (`x*0`) en croix — `toLatex` écrirait
 * `1 / 2` et `x * 0` quand le domaine garde l'expression telle quelle.
 */
function typedSigns(node: MathNode): MathNode {
	return mapNode(node, (n) => {
		if (n.type === 'division' && n.displayStyle === 'inline')
			return { ...n, displayStyle: 'fraction' };
		if (n.type === 'multiplication' && n.displayStyle === 'star')
			return { ...n, displayStyle: 'cross' };
		return n;
	});
}

/**
 * La phrase d'une expression dont un morceau n'a pas de valeur, ou `null`.
 * `arcsin(2)` et `(1,5)!`, sans lettre, restent écrits : l'Atelier les note
 * (outil 122) ; `arcsin(2) + x`, qu'il ne note pas, est refusé.
 */
function noValueRefusalIn(node: MathNode): string | null {
	const zeroDivision = zeroDivisionRefusalIn(node);
	if (zeroDivision !== null) return zeroDivision;
	if (numberCalculationRemark(node) !== null) return null;
	return domainRefusalIn(node) ?? powerRefusalIn(node);
}

// =============================================================================
// Simplify Command
// =============================================================================

/**
 * Simplify command - simplifies expressions and shows canonical form.
 *
 * La réponse simplifie sans changer le domaine (`keep-domain.ts`, ADR 0032
 * S3) ; le hash vient de la forme normale.
 *
 * @example
 * ```
 * > simplify 2x + 3x
 * Simplified: 5x
 * LaTeX: 5 x
 * Custom: 5x
 * Hash: poly:1:[5/1:[]:[x:1/1]]
 * ```
 */
export class SimplifyCommand extends BaseCommand {
	readonly name = 'simplify';
	readonly aliases = ['s', 'simp'] as const;
	readonly description = 'Simplify mathematical expression';
	readonly usage = 'simplify <expression>';

	execute(ctx: CommandContext): CommandResult {
		if (!ctx.ast && ctx.input.trim() === '') {
			return {
				success: false,
				output: '',
				// Tapée seule : un refus écrit pour l'élève (V247)
				error: {
					code: 'INPUT_REFUSED',
					message:
						'Rien à simplifier : écris une expression après « simplifier », comme simplifier (x^2-1)/(x+1).'
				}
			};
		}

		if (!ctx.ast) {
			return {
				success: false,
				output: '',
				error: { code: 'NO_AST', message: 'No expression to simplify' }
			};
		}

		try {
			// La forme propre qui garde le domaine (ADR 0032, S3) : `x/x` reste
			// écrit, `e^{2x}/e^x` → `e^x` — la réponse de l'Atelier. Une division
			// tapée `1/2` est une fraction : le parseur maison la lit « en ligne »,
			// que `toLatex` écrirait `1 / 2`
			// À côté, ce qu'on écrirait en changeant le domaine (`1`, pour x ≠ 0) :
			// `avec` / `dans` le permettent, lus par le registre (`mathAST/hypotheses`)
			const typed = typedSigns(withSessionValues(ctx.ast, ctx.evalState));
			// V275 : `ln(-1/2)`, `2/0` n'ont pas de valeur — la phrase du calcul seul
			const refusal = noValueRefusalIn(typed);
			if (refusal !== null) {
				return {
					success: false,
					output: '',
					error: { code: 'INPUT_REFUSED', message: refusal }
				};
			}
			const { shown: result, under: underCondition } = simplifyWithCondition(typed);

			// Generate hash from normal form (for structural comparison)
			const normalForm = normalize(preprocess(result));
			const hash = hashNormalForm(normalForm);

			// Generate outputs
			const latex = toLatex(result);
			const custom = toCustom(result);

			// Build output
			const lines = [
				colors.bold('Simplified:') + ' ' + colors.green(custom),
				'',
				colors.dim('LaTeX:') + '  ' + latex,
				colors.dim('Custom:') + ' ' + custom,
				colors.dim('Hash:') + '   ' + colors.cyan(hash)
			];

			return {
				success: true,
				output: lines.join('\n'),
				ast: result,
				answer: latex,
				answerText: custom,
				...(underCondition !== undefined && { underCondition })
			};
		} catch (err) {
			const message = err instanceof Error ? err.message : 'Unknown error during simplification';
			// `1/(x-x)` : nul pour tout x, le moteur le découvre en calculant
			if (valueRefusalOf(message) === DIVISION_BY_ZERO_MESSAGE) {
				return {
					success: false,
					output: '',
					error: { code: 'INPUT_REFUSED', message: DIVISION_BY_ZERO_MESSAGE }
				};
			}
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message }
			};
		}
	}
}
