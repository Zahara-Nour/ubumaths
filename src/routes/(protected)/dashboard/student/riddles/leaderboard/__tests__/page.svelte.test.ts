/**
 * Classement des énigmes à l'écran : le message de consentement remplace la liste
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Page from '../+page.svelte';
import type { PageData } from '../$types';

const donnees = (d: Partial<PageData>) =>
	({ consentRequired: false, leaderboard: [], currentUserRank: null, ...d }) as PageData;

describe('Classement des énigmes', () => {
	it('sans consentement : le message, pas de classement', async () => {
		await render(Page, { data: donnees({ consentRequired: true }) });
		await expect.element(page.getByText(/Consentement parental requis/)).toBeVisible();
		await expect.element(page.getByText('Classement complet')).not.toBeInTheDocument();
	});

	it('avec consentement : le classement, pas de message', async () => {
		const ligne = {
			rank: 1,
			firstname: 'Élève fictif',
			riddles_gidouilles: 10,
			riddles_completed: 1,
			is_me: true
		};
		await render(Page, { data: donnees({ leaderboard: [ligne], currentUserRank: 1 }) });
		await expect.element(page.getByText('Classement complet')).toBeVisible();
		await expect.element(page.getByText('Élève fictif')).toBeVisible();
		await expect.element(page.getByText(/Consentement parental requis/)).not.toBeInTheDocument();
	});
});
