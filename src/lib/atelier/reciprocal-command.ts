/**
 * Atelier — `.réciproque` en ligne de Calcul, et le bouton « Réciproque »
 *
 * Les GESTES de la réciproque : ils créent ou mettent à jour la carte `f⁻¹`
 * (une étape d'Annuler), donc ils connaissent l'atelier. Le calcul, lui, vit
 * dans `reciprocal.ts`, qui ne lit que la mémoire des objets.
 *
 * @module atelier/reciprocal-command
 */

import type { Atelier } from './atelier.svelte';
import type { CalcResult } from './calcul';
import {
	reciprocalLineRefusal,
	reciprocalOfExpression
} from '#lib/mathAST/cli/core/reciprocal-answer.ts';
import { expandCommandArgument } from './engine';
import { splitInterval } from './interval';
import { displayName, hasObjectNameShape } from './names';
import { astOf } from './parse';
import { typedReciprocalBase, type ReciprocalOutcome } from './reciprocal';

/**
 * `.réciproque f [sur I]` et `.réciproque 2x+3 [sur I]` dans Calcul.
 *
 * Sur une fonction de l'atelier, crée (ou met à jour) la carte `f⁻¹`, comme le
 * bouton « Réciproque ». Sur une expression, la ligne seule : aucune carte.
 *
 * @param prepare - la mise au propre de Calcul (virgule décimale, π)
 */
export function reciprocalCommand(
	atelier: Atelier,
	input: string,
	typedArgument: string,
	prepare: (text: string) => string
): CalcResult {
	const memory = atelier.memory;
	const { body, written } = splitInterval(typedArgument.trim(), 'detect');
	const missing = reciprocalLineRefusal(body);
	if (missing !== null) return { kind: 'refus', message: missing };
	const on = written ?? undefined;
	// `f^-1`, `f^{-1}`, `f^(-1)`, `f⁻¹` : la réciproque de f⁻¹ est f
	const follows = typedReciprocalBase(body);
	if (follows !== null) {
		return { kind: 'refus', message: `La réciproque de ${follows}⁻¹, c'est ${follows}.` };
	}
	const target = /^([A-Za-z](?:_\d+)?'*)\s*(?:\(\s*[A-Za-z]\s*\))?$/.exec(body)?.[1];
	if (target !== undefined && memory.get(target) !== undefined) {
		return reciprocalResult(atelier, target, on, input);
	}
	// Un nom d'objet qui n'existe pas (`g`) : jamais lu comme l'expression `g`
	if (target !== undefined && hasObjectNameShape(target.replace(/'+$/, ''))) {
		return { kind: 'refus', message: `« ${target} » n'existe pas dans l'atelier.` };
	}

	// Une expression : la ligne seule, sans nom — le calcul du registre
	// (`reciprocal-answer.ts` : lettre, paramètres, ensemble, formule et ensembles)
	const expanded = expandCommandArgument(memory, prepare(body));
	const read = expanded === null ? null : astOf(expanded, 'text', memory.functionNames);
	if (read === null) return { kind: 'refus', message: `Je n'ai pas su lire « ${body} ».` };
	const conclusion = reciprocalOfExpression(read, on, body);
	if (!conclusion.ok) {
		return {
			kind: 'refus',
			message: conclusion.message,
			...(conclusion.formulas === true && { formulas: true as const })
		};
	}
	return {
		kind: 'commande',
		input,
		output: conclusion.output,
		latex: conclusion.answer,
		steps: conclusion.steps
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
