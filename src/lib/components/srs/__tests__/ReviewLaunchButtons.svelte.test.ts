/**
 * Deux façons de lancer une révision (chantier `revision-saisie`) : des noms
 * explicites, chacun vers sa séance.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ReviewLaunchButtons from '../ReviewLaunchButtons.svelte';

describe('ReviewLaunchButtons', () => {
	it('« Lancer en flash-cards » et « Lancer en mode saisie », chacun vers son adresse', async () => {
		await render(ReviewLaunchButtons, {
			flashHref: '/dashboard/revisions/decks/d1/study',
			typingHref: '/dashboard/revisions/decks/d1/study?mode=saisie'
		});
		await expect
			.element(page.getByRole('link', { name: 'Lancer en flash-cards' }))
			.toHaveAttribute('href', '/dashboard/revisions/decks/d1/study');
		await expect
			.element(page.getByRole('link', { name: 'Lancer en mode saisie' }))
			.toHaveAttribute('href', '/dashboard/revisions/decks/d1/study?mode=saisie');
	});
});
