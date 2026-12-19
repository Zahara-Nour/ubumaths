/**
 * Bandeau « choisis ton Palotin » (chantier `palotin-par-defaut`, décisions de David du
 * 2026-12-08) : montré tant que le Palotin tiré au hasard n'est pas choisi et que le bandeau
 * n'est pas fermé ; « Choisir » ouvre le quiz ; × le ferme pour de bon (en base).
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import PalotinChoiceReminder from '../PalotinChoiceReminder.svelte';
import { studentCache } from '#lib/stores/studentDashboardCache.svelte.ts';
import type { BuddyState } from '#lib/types/buddy.ts';

function buddy(overrides: Partial<BuddyState> = {}): BuddyState {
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
		chosen_at: null,
		choice_reminder_dismissed_at: null,
		...overrides
	};
}

describe('PalotinChoiceReminder', () => {
	beforeEach(() => {
		vi.stubGlobal(
			'fetch',
			vi.fn().mockResolvedValue(new Response(JSON.stringify({ dismissed: true })))
		);
	});

	afterEach(() => {
		studentCache.hydrateBuddy(null);
		vi.unstubAllGlobals();
	});

	it('Palotin tiré, pas choisi : nomme le Palotin et propose de choisir', async () => {
		studentCache.hydrateBuddy(buddy());
		const screen = await render(PalotinChoiceReminder);

		await expect.element(screen.getByText(/Ton Palotin, c'est Pile/)).toBeVisible();
		await expect.element(screen.getByRole('button', { name: 'Choisir' })).toBeVisible();
	});

	it('Palotin déjà choisi : rien', async () => {
		studentCache.hydrateBuddy(buddy({ chosen_at: '2026-12-08T09:00:00Z' }));
		const screen = await render(PalotinChoiceReminder);

		expect(screen.container.textContent?.trim()).toBe('');
	});

	it('bandeau déjà fermé : rien', async () => {
		studentCache.hydrateBuddy(buddy({ choice_reminder_dismissed_at: '2026-12-08T09:00:00Z' }));
		const screen = await render(PalotinChoiceReminder);

		expect(screen.container.textContent?.trim()).toBe('');
	});

	it('× : le bandeau disparaît et la fermeture part au serveur', async () => {
		studentCache.hydrateBuddy(buddy());
		const screen = await render(PalotinChoiceReminder);

		await screen.getByRole('button', { name: 'Fermer le rappel' }).click();

		await expect.element(screen.getByText(/Ton Palotin, c'est Pile/)).not.toBeInTheDocument();
		expect(fetch).toHaveBeenCalledWith('/api/student/buddy/choice-reminder', { method: 'POST' });
	});

	it('Choisir : ouvre le quiz, qu’on peut quitter par « Plus tard »', async () => {
		studentCache.hydrateBuddy(buddy());
		const screen = await render(PalotinChoiceReminder);

		await screen.getByRole('button', { name: 'Choisir' }).click();
		await expect
			.element(screen.getByRole('heading', { level: 2, name: 'Choisis ton Palotin !' }))
			.toBeVisible();

		await screen.getByRole('button', { name: 'Plus tard' }).click();
		await expect
			.element(screen.getByRole('heading', { level: 2, name: 'Choisis ton Palotin !' }))
			.not.toBeInTheDocument();
	});

	it('quiz commencé : « Plus tard » reste là (le quiz couvre l’écran)', async () => {
		studentCache.hydrateBuddy(buddy());
		const screen = await render(PalotinChoiceReminder);

		await screen.getByRole('button', { name: 'Choisir' }).click();
		await screen.getByRole('button', { name: "C'est parti !" }).click();
		await screen.getByRole('button', { name: 'Plus tard' }).click();

		await expect.element(screen.getByText(/Ton Palotin, c'est Pile/)).toBeVisible();
		await expect.poll(() => screen.container.querySelector('.fixed.inset-0')).toBeNull();
	});
});
