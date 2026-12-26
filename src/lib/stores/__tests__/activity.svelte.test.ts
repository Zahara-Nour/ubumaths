/**
 * activityStore.fetchUnreadCounts : compteurs non lus (écarts E104, L156).
 *
 * - E104 : `/api/notifications/unread-count` répond `{ count }` ; le compteur
 *   doit prendre ce nombre (il était lu sous `unreadCount`, donc toujours 0).
 * - L156 : une réponse HTTP en erreur garde l'ancienne valeur, comme une
 *   exception réseau.
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';

// ============================================================================
// MOCKS
// ============================================================================

const notificationStore = vi.hoisted(() => ({ unreadCount: 0 }));
const privateMessages = vi.hoisted(() => ({ unreadCount: 0 }));

vi.mock('../notifications.svelte', () => ({ notificationStore }));
vi.mock('../privateMessages.svelte', () => ({ privateMessages }));

import { activityStore } from '../activity.svelte.ts';

// ============================================================================
// HELPERS
// ============================================================================

function repondre(notifications: Response, messages: Response): void {
	vi.stubGlobal(
		'fetch',
		vi.fn((url: string) =>
			Promise.resolve(url.includes('/api/notifications/') ? notifications : messages)
		)
	);
}

function json(body: unknown, status = 200): Response {
	return new Response(JSON.stringify(body), {
		status,
		headers: { 'Content-Type': 'application/json' }
	});
}

// ============================================================================
// TESTS
// ============================================================================

describe('activityStore.fetchUnreadCounts', () => {
	beforeEach(() => {
		notificationStore.unreadCount = 0;
		privateMessages.unreadCount = 0;
	});

	afterEach(() => {
		vi.unstubAllGlobals();
	});

	it('prend le nombre de notifications non lues rendu par l’API ({ count }) (E104)', async () => {
		repondre(json({ count: 3 }), json({ unreadCount: 2 }));

		await activityStore.fetchUnreadCounts();

		expect(notificationStore.unreadCount).toBe(3);
		expect(privateMessages.unreadCount).toBe(2);
	});

	it('garde les compteurs quand l’API répond en erreur (L156)', async () => {
		notificationStore.unreadCount = 4;
		privateMessages.unreadCount = 5;
		repondre(json({ message: 'boom' }, 500), json({ message: 'boom' }, 500));

		await activityStore.fetchUnreadCounts();

		expect(notificationStore.unreadCount).toBe(4);
		expect(privateMessages.unreadCount).toBe(5);
	});

	it('met à jour un compteur quand seule l’autre API est en erreur', async () => {
		notificationStore.unreadCount = 4;
		privateMessages.unreadCount = 5;
		repondre(json({ count: 1 }), json({ message: 'boom' }, 500));

		await activityStore.fetchUnreadCounts();

		expect(notificationStore.unreadCount).toBe(1);
		expect(privateMessages.unreadCount).toBe(5);
	});

	it('garde les compteurs sur une exception réseau', async () => {
		notificationStore.unreadCount = 4;
		privateMessages.unreadCount = 5;
		vi.stubGlobal(
			'fetch',
			vi.fn(() => Promise.reject(new Error('réseau')))
		);
		const erreur = vi.spyOn(console, 'error').mockImplementation(() => {});

		await activityStore.fetchUnreadCounts();

		expect(notificationStore.unreadCount).toBe(4);
		expect(privateMessages.unreadCount).toBe(5);
		erreur.mockRestore();
	});
});
