/**
 * Page Amis : le suivi de présence démarre dès la première visite (écart V252).
 *
 * `friendsManager.loadFriendships()` lance `presenceManager.startPresenceTracking`,
 * qui sort tôt tant que `presenceManager.init` n'a pas été appelé. La page
 * appelait `init` APRÈS : à la première visite, aucun ami n'était suivi et tous
 * apparaissaient « hors ligne ».
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FriendsPage from '../+page.svelte';

// ============================================================================
// MOCKS
// ============================================================================

const presence = vi.hoisted(() => {
	let initialise = false;
	return {
		suiviDemarre: false,
		init: () => {
			initialise = true;
		},
		// Comme le vrai : sort tôt si `init` n'a pas été appelé.
		startPresenceTracking: function (this: { suiviDemarre: boolean }) {
			if (initialise) this.suiviDemarre = true;
			return Promise.resolve();
		},
		stopPresenceTracking: () => {},
		getFriendPresence: () => 'offline'
	};
});

vi.mock('#lib/stores/presence.svelte.ts', () => ({ presenceManager: presence }));

vi.mock('#lib/stores/friends.svelte.ts', () => ({
	friendsManager: {
		pendingIncoming: [],
		friendships: [],
		loading: false,
		init: () => {},
		loadFriendships: () => presence.startPresenceTracking()
	}
}));

// Les listes lisent la base : seul compte ici l'ordre des appels de la page.
vi.mock('#lib/components/FriendsList.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('#lib/components/FriendRequests.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));
vi.mock('#lib/components/AddFriend.svelte', async () => ({
	default: (await import('./ComposantVide.svelte')).default
}));

// ============================================================================
// TESTS
// ============================================================================

describe('/dashboard/friends', () => {
	it('démarre le suivi de présence à la première visite (V252)', async () => {
		const data = { user: { id: 'eleve-1' }, supabase: {} };
		await render(FriendsPage, { data } as unknown as Parameters<
			typeof render<typeof FriendsPage>
		>[1]);

		await vi.waitFor(() => expect(presence.suiviDemarre).toBe(true));
	});
});
