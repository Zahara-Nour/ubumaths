/**
 * Changer de Palotin, refus du serveur (écart V311, décision de David du 2026-12-19) :
 * l'élève lit le message du serveur (« Palotin modifié entre-temps, réessaie »…) ; sans
 * message lisible, le message général « Erreur lors du changement de Palotin ».
 */

import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ChangePalotinModal from '../ChangePalotinModal.svelte';
import { toaster } from '#lib/stores/toaster.svelte.ts';
import { PALOTIN_INFO } from '#lib/config/buddy-quiz.ts';
import type { BuddyState } from '#lib/types/buddy.ts';

function buddy(): BuddyState {
	return {
		student_id: 'eleve-1',
		palotin_type: 'pile',
		xp: 0,
		level: 1,
		current_streak: 0,
		longest_streak: 0,
		last_activity_date: null,
		xp_earned_today: 0,
		last_xp_date: null,
		themes_explored: [],
		change_count: 0,
		equipped_skin_id: null,
		constance_week_start: null,
		constance_days_this_week: 0,
		chosen_at: '2026-12-08T09:00:00Z',
		choice_reminder_dismissed_at: null
	};
}

async function changeWith(response: Response | Error) {
	const fetchMock =
		response instanceof Error
			? vi.fn().mockRejectedValue(response)
			: vi.fn().mockResolvedValue(response);
	vi.stubGlobal('fetch', fetchMock);
	const errorSpy = vi.spyOn(toaster, 'error').mockImplementation(() => {});
	const onClose = vi.fn();

	const screen = await render(ChangePalotinModal, { open: true, buddy: buddy(), onClose });
	await screen.getByText(PALOTIN_INFO.giron.name).click();
	await screen.getByRole('button', { name: 'Changer (gratuit)' }).click();
	await vi.waitFor(() => expect(errorSpy).toHaveBeenCalled());

	return { errorSpy, onClose, fetchMock };
}

describe('ChangePalotinModal, refus du serveur', () => {
	afterEach(() => {
		vi.unstubAllGlobals();
		vi.restoreAllMocks();
	});

	it('409 : le message du serveur arrive à l’élève', async () => {
		const { errorSpy, onClose } = await changeWith(
			new Response(JSON.stringify({ message: 'Palotin modifié entre-temps, réessaie' }), {
				status: 409
			})
		);

		expect(errorSpy).toHaveBeenCalledWith('Palotin modifié entre-temps, réessaie');
		expect(onClose).not.toHaveBeenCalled();
	});

	it('400 gidouilles : le message du serveur arrive à l’élève', async () => {
		const { errorSpy } = await changeWith(
			new Response(
				JSON.stringify({ message: '50 gidouilles nécessaires pour changer de Palotin' }),
				{ status: 400 }
			)
		);

		expect(errorSpy).toHaveBeenCalledWith('50 gidouilles nécessaires pour changer de Palotin');
	});

	it('corps illisible : message général', async () => {
		const { errorSpy } = await changeWith(new Response('<html>502</html>', { status: 502 }));

		expect(errorSpy).toHaveBeenCalledWith('Erreur lors du changement de Palotin');
	});

	it('réseau coupé : message général', async () => {
		const { errorSpy } = await changeWith(new TypeError('Failed to fetch'));

		expect(errorSpy).toHaveBeenCalledWith('Erreur lors du changement de Palotin');
	});
});
