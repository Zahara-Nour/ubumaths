/**
 * Erreurs prévues d'une case choix écrite par l'auteur (outil 124)
 * ================================================================
 *
 * Un message par mauvaise option : `expectedErrors` de la case, `answer` = indice
 * d'ORIGINE de l'option (0 = la première écrite), calculable (`{{k}}`). Phase 0
 * validée par David le 2026-12-23 :
 *
 * - l'élève lit le message de CHAQUE mauvaise option cochée (`plusieurs: oui`) ;
 *   une bonne option oubliée ne dit rien ;
 * - bonne réponse ou numéro calculés qui tombent sur la même option : message
 *   retiré de ce tirage ; tout écrit en dur : refus, l'auteur s'est trompé ;
 * - option inexistante, deux messages en dur pour une option : refus.
 *
 * Ne pas confondre avec la case de saisie posée en QCM (`choice-from-errors.ts`),
 * où `expectedErrors[k]` est le choix `k + 1`.
 *
 * @module questions/choice-errors
 */

import { parseChoiceAnswer } from './choice-case';
import type { ExpectedError, InstanceBlank, InstanceExpectedError } from './types';

// Types
interface ChoiceErrorsContext {
	/** Erreurs du modèle, dans l'ordre de l'auteur */
	errors: readonly ExpectedError[];
	/** Résout les variables d'un numéro d'option */
	resolve: (answer: string) => string;
	/** Nombre de choix de la case */
	count: number;
	/** Indices d'origine des bons choix de ce tirage */
	correct: readonly number[];
	/** Bonne réponse calculée (`{{…}}`) : une coïncidence n'est pas une faute de l'auteur */
	computedAnswer: boolean;
}

// Functions

/** Un indice de choix, seul ; `null` : autre chose (`1;2`, du texte, vide) */
function readIndex(value: string): number | null {
	return /^(?:0|[1-9]\d{0,2})$/.test(value) ? Number(value) : null;
}

/** Le numéro d'option est-il calculé par le tirage ? */
export function isComputedChoice(answer: string): boolean {
	return answer.includes('{{');
}

/** Le choix que vise une erreur prévue écrite en dur ; `null` : calculée, ou aucun des `count` choix */
export function choiceOfError(answer: string, count: number): number | null {
	const index = readIndex(answer.trim());
	return index !== null && index < count ? index : null;
}

/** Erreurs prévues d'une case choix pour un tirage ; lève (message situé) si l'auteur s'est trompé */
export function resolveChoiceErrors(context: ChoiceErrorsContext): InstanceExpectedError[] {
	const { errors, resolve, count, correct, computedAnswer } = context;
	const kept: InstanceExpectedError[] = [];
	const literal = new Set<number>();
	errors.forEach((error, k) => {
		const where = `erreur prévue ${k + 1}`;
		const computed = isComputedChoice(error.answer);
		let answer: string;
		try {
			answer = resolve(error.answer).trim();
		} catch (cause) {
			throw new Error(`${where} : ${cause instanceof Error ? cause.message : String(cause)}`, {
				cause
			});
		}
		// Calculée et vide après tirage : retirée, comme sur une case texte
		if (computed && answer === '') return;
		const index = readIndex(answer);
		if (index === null) {
			throw new Error(
				`${where} : « ${answer} » illisible (un seul indice de choix, 0 pour le premier)`
			);
		}
		if (index >= count) {
			throw new Error(`${where} : « ${answer} » hors des choix (0 à ${count - 1})`);
		}
		if (!computed) {
			if (literal.has(index)) throw new Error(`${where} : le choix ${index} a déjà un message`);
			literal.add(index);
		}
		if (correct.includes(index)) {
			if (computed || computedAnswer) return;
			throw new Error(`${where} : le choix ${index} est une bonne réponse`);
		}
		// Coïncidence d'un numéro calculé : le premier écrit l'emporte
		if (kept.some((other) => other.answer === answer)) return;
		kept.push({
			answer,
			answerLatex: answer,
			message: error.message,
			...(error.label !== undefined && { label: error.label })
		});
	});
	return kept;
}

/** Erreurs prévues des options cochées, dans l'ordre des choix écrits */
export function expectedErrorsOfChecked(
	blank: InstanceBlank,
	answer: string
): InstanceExpectedError[] {
	const checked = parseChoiceAnswer(answer, blank.choice?.choices.length ?? 0) ?? [];
	return checked.flatMap(
		(index) => blank.expectedErrors?.find((error) => error.answer === String(index)) ?? []
	);
}
