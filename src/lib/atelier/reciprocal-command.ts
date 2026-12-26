/**
 * Atelier — `.réciproque` en ligne de Calcul, et le bouton « Réciproque »
 *
 * Les GESTES de la réciproque : ils créent ou mettent à jour la carte `f⁻¹`
 * (une étape d'Annuler), donc ils connaissent l'atelier. La LECTURE de la ligne
 * (un nom, une expression, les refus) est celle du registre
 * (`context-reciprocals.ts`, PR C6b) ; le calcul vit dans `reciprocal.ts`, qui ne
 * lit que la mémoire des objets.
 *
 * @module atelier/reciprocal-command
 */

import type { Atelier } from './atelier.svelte';
import type { CalcResult } from '#lib/conduite/line.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { NOT_BIJECTIVE } from '#lib/mathAST/cli/core/context-reciprocals.ts';
import { displayName } from './names';
import type { ReciprocalOutcome } from './reciprocal';

/**
 * `.réciproque f [sur I]` et `.réciproque 2x+3 [sur I]` dans Calcul : la réponse
 * du registre, habillée.
 *
 * Sur une fonction de l'atelier, le registre dit laquelle (`reciprocal`) : la
 * carte `f⁻¹` est créée ou mise à jour, comme par le bouton « Réciproque ». Sur
 * une expression, la ligne seule : aucune carte.
 *
 * @param answered - Ce que le registre a répondu à la ligne
 */
export function reciprocalLine(
	atelier: Atelier | undefined,
	input: string,
	answered: ReplExecutionResult
): CalcResult {
	if (!answered.success) {
		return {
			kind: 'refus',
			message: answered.error?.message ?? answered.output,
			...(answered.error?.code === NOT_BIJECTIVE && { formulas: true as const })
		};
	}
	// Sans écran (`pnpm math`), pas de carte : la ligne du registre seule
	if (answered.reciprocal !== undefined && atelier !== undefined) {
		return reciprocalResult(atelier, answered.reciprocal.base, answered.reciprocal.on, input);
	}
	return {
		kind: 'commande',
		input,
		output: answered.output,
		...(answered.answer !== undefined && { latex: answered.answer }),
		...(answered.steps !== undefined && { steps: answered.steps })
	};
}

/**
 * La réciproque d'une fonction de l'atelier, carte comprise, en ligne de
 * Calcul. Partagée par `.réciproque f` et le bouton « Réciproque » : les deux
 * disent la même chose.
 */
export function reciprocalResult(
	atelier: Atelier,
	base: string,
	on: string | undefined,
	input: string
): CalcResult {
	const created = atelier.createReciprocal(base, on);
	if (!created.ok) {
		return {
			kind: 'refus',
			message: created.message,
			...('formulas' in created && created.formulas === true && { formulas: true as const })
		};
	}
	const note =
		created.existed === 'same'
			? `${displayName(created.object.name)} existe déjà.`
			: created.existed === 'updated'
				? `${displayName(created.object.name)} mise à jour.`
				: null;
	return calcResultOf(created.outcome, input, note);
}

function calcResultOf(outcome: ReciprocalOutcome, input: string, note: string | null): CalcResult {
	if (!outcome.ok) {
		return {
			kind: 'refus',
			message: outcome.message,
			...(outcome.formulas === true && { formulas: true as const })
		};
	}
	const notes = [outcome.line.note, note].filter((n): n is string => n !== undefined && n !== null);
	return {
		kind: 'commande',
		input,
		output: outcome.text,
		latex: outcome.line.answer,
		steps: outcome.line.steps,
		...(notes.length > 0 && { note: notes.join(' ') })
	};
}
