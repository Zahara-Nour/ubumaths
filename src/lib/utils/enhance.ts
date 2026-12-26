/**
 * `use:enhance` du projet
 * =======================
 *
 * Le `enhance` de SvelteKit, avec un seul changement : quand la connexion est
 * perdue pendant l'envoi, le formulaire reste sur la page avec sa saisie, et un
 * toast dit « Connexion perdue ». Sans lui, SvelteKit affichait sa page
 * d'erreur avec « 500 » et la saisie était perdue (2026-12-11).
 *
 * Même signature que celui de SvelteKit : seul l'import change,
 * `import { enhance } from '#lib/utils/enhance.ts'`. Une règle de lint
 * (`eslint.config.js`) interdit l'`enhance` et l'`applyAction` de `$app/forms`
 * ailleurs qu'ici : un callback qui appelle `applyAction(result)` au lieu de
 * `update()` afficherait sinon la page d'erreur sur une coupure.
 *
 * Le callback du formulaire est toujours appelé (il remet par exemple
 * « Création… » en bouton cliquable) ; seul son `update()` devient un toast,
 * pour ne pas afficher la page d'erreur.
 *
 * @module utils/enhance
 */

import { applyAction as kitApplyAction, enhance as kitEnhance } from '$app/forms';
import type { ActionResult, SubmitFunction } from '$app/forms';
import { toaster } from '#lib/stores/toaster.svelte.ts';
import { CONNEXION_PERDUE_MESSAGE, isConnexionPerdue } from '#lib/utils/connexion-perdue.ts';

// ============================================================================
// TYPES
// ============================================================================

type Data = Record<string, unknown> | undefined;

/** Le callback rendu par la fonction passée à `use:enhance`, appelé après l'envoi. */
type AfterSubmit<Success extends Data, Failure extends Data> = Exclude<
	Awaited<ReturnType<SubmitFunction<Success, Failure>>>,
	void
>;

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Vrai pour le résultat d'un envoi qui n'a obtenu aucune réponse. */
export function isConnexionPerdueResult(result: ActionResult<Data, Data>): boolean {
	return result.type === 'error' && isConnexionPerdue(result.error);
}

/**
 * Le callback à appeler après l'envoi : celui du formulaire (ou le
 * comportement par défaut, `update()`), avec un `update()` qui se contente du
 * toast si la connexion est perdue.
 */
export function afterSubmit<Success extends Data, Failure extends Data>(
	callback: AfterSubmit<Success, Failure> | void
): AfterSubmit<Success, Failure> {
	return async (input: Parameters<AfterSubmit<Success, Failure>>[0]) => {
		if (!isConnexionPerdueResult(input.result)) {
			if (callback) return callback(input);
			return input.update();
		}

		const update = async () => {
			toaster.error(CONNEXION_PERDUE_MESSAGE);
		};
		if (callback) return callback({ ...input, update });
		return update();
	};
}

/**
 * `use:enhance` de SvelteKit, qui garde la page quand la connexion est perdue.
 *
 * Reprend la signature `use:enhance` de SvelteKit, pour que les callbacks écrits
 * en ligne (`({ result, update }) => …`) restent typés pareil. L'autre forme,
 * `{@attach enhance(…)}` (SvelteKit 3.7), n'est pas couverte : TypeScript la refuse.
 */
export function enhance<Success extends Data, Failure extends Data>(
	form: HTMLFormElement,
	submit?: SubmitFunction<Success, Failure>
): { destroy(): void } {
	return kitEnhance<Success, Failure>(form, async (input) => {
		const callback = submit ? await submit(input) : undefined;
		return afterSubmit(callback);
	});
}

/**
 * `applyAction` de SvelteKit, sauf sur une coupure réseau : un toast au lieu de
 * la page d'erreur, comme `update()` dans `enhance`.
 */
export const applyAction: typeof kitApplyAction = async (result) => {
	if (isConnexionPerdueResult(result)) {
		toaster.error(CONNEXION_PERDUE_MESSAGE);
		return;
	}
	await kitApplyAction(result);
};
