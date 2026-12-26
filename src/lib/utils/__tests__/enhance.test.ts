/**
 * `enhance` du projet : une coupure garde la page et la saisie
 * ============================================================
 *
 * Avant (2026-12-11) : le prof crée un modèle de chapitre pendant une coupure,
 * `update()` affiche la page d'erreur « 500 — Failed to fetch » et la saisie
 * est perdue. Désormais `update()` devient un toast sur une coupure, et le
 * callback du formulaire est quand même appelé (il réactive le bouton).
 * Tout autre résultat passe tel quel.
 */

import { afterEach, describe, expect, it, vi } from 'vitest';
import type { ActionResult } from '$app/forms';

const { toastError, kitApplyAction } = vi.hoisted(() => ({
	toastError: vi.fn(),
	kitApplyAction: vi.fn(async () => undefined)
}));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({ toaster: { error: toastError } }));
vi.mock('$app/forms', () => ({ enhance: vi.fn(), applyAction: kitApplyAction }));

const { afterSubmit, applyAction } = await import('#lib/utils/enhance.ts');
const { CONNEXION_PERDUE_MESSAGE } = await import('#lib/utils/connexion-perdue.ts');

// Types
type Input = Parameters<ReturnType<typeof afterSubmit>>[0];

// Constants
const COUPURE: ActionResult = {
	type: 'error',
	// SvelteKit pose `status: 500` sur l'erreur, faute de réponse du serveur
	error: { status: 500, message: 'Connexion perdue', connexionPerdue: true }
};
const PANNE_SERVEUR: ActionResult = {
	type: 'error',
	status: 500,
	error: { status: 500, message: 'Internal Error' },
	location: '/dashboard/teacher/contenu/templates/new'
};
const REDIRECTION: ActionResult = {
	type: 'redirect',
	status: 303,
	location: '/dashboard/teacher/contenu/templates/1'
};

// Functions
function inputFor(result: ActionResult) {
	const update = vi.fn(async () => undefined);
	const input = {
		action: new URL('https://www.chiph.re/?/create'),
		formData: new FormData(),
		formElement: {} as HTMLFormElement,
		result,
		update
	} as unknown as Input;
	return { input, update };
}

afterEach(() => {
	toastError.mockClear();
	kitApplyAction.mockClear();
});

describe('afterSubmit — coupure réseau', () => {
	it('sans callback : un toast, et pas de page d’erreur', async () => {
		const { input, update } = inputFor(COUPURE);
		await afterSubmit(undefined)(input);

		expect(update).not.toHaveBeenCalled();
		expect(toastError).toHaveBeenCalledExactlyOnceWith(CONNEXION_PERDUE_MESSAGE);
	});

	it('avec callback : il est appelé, et son update() devient le toast', async () => {
		const { input, update } = inputFor(COUPURE);
		let isSubmitting = true;
		const callback = vi.fn(async ({ update: maj }: Input) => {
			isSubmitting = false;
			await maj();
		});

		await afterSubmit(callback)(input);

		expect(callback).toHaveBeenCalledOnce();
		expect(isSubmitting).toBe(false);
		expect(update).not.toHaveBeenCalled();
		expect(toastError).toHaveBeenCalledExactlyOnceWith(CONNEXION_PERDUE_MESSAGE);
	});
});

describe('afterSubmit — tout le reste passe tel quel', () => {
	it.each([
		['une panne du serveur', PANNE_SERVEUR],
		['une redirection', REDIRECTION]
	])('sans callback, %s : update() de SvelteKit', async (_cas, result) => {
		const { input, update } = inputFor(result);
		await afterSubmit(undefined)(input);

		expect(update).toHaveBeenCalledOnce();
		expect(toastError).not.toHaveBeenCalled();
	});

	it('avec callback, une panne du serveur : le callback reçoit le vrai update()', async () => {
		const { input, update } = inputFor(PANNE_SERVEUR);
		const callback = vi.fn(async ({ update: maj }: Input) => maj());

		await afterSubmit(callback)(input);

		expect(update).toHaveBeenCalledOnce();
		expect(toastError).not.toHaveBeenCalled();
	});
});

describe('applyAction', () => {
	it('coupure : un toast, pas la page d’erreur de SvelteKit', async () => {
		await applyAction(COUPURE);

		expect(kitApplyAction).not.toHaveBeenCalled();
		expect(toastError).toHaveBeenCalledExactlyOnceWith(CONNEXION_PERDUE_MESSAGE);
	});

	it('panne du serveur : l’applyAction de SvelteKit, inchangé', async () => {
		await applyAction(PANNE_SERVEUR);

		expect(kitApplyAction).toHaveBeenCalledExactlyOnceWith(PANNE_SERVEUR);
		expect(toastError).not.toHaveBeenCalled();
	});
});
