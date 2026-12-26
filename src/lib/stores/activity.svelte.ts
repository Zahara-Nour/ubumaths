/**
 * Activity Store
 *
 * Provides manual refresh functionality for activity counters (notifications, messages).
 * Fetches unread counts from two separate API endpoints in parallel:
 * - /api/notifications/unread-count
 * - /api/messages/unread-count
 *
 * ARCHITECTURE:
 * - No automatic polling - counters update on user actions only
 * - Manual refresh via refresh() method
 * - Used in dashboard layout for initial data load
 * - Updates both notificationStore.unreadCount and privateMessages.unreadCount
 *
 * USAGE:
 * ```typescript
 * import { activityStore } from '#lib/stores/activity.svelte.ts';
 *
 * // Fetch initial data on dashboard load
 * activityStore.refresh();
 *
 * // After user action that may change counts
 * await markNotificationAsRead(notificationId);
 * activityStore.refresh(); // Refresh counts
 * ```
 *
 * ERROR HANDLING:
 * - On error (network or HTTP), preserves existing counts to avoid UI flicker
 * - Errors are logged but don't throw
 *
 * Les deux API ne nomment pas leur nombre pareil : `{ count }` pour les
 * notifications, `{ unreadCount }` pour les messages (écart E104).
 */

import { z } from 'zod';
import { notificationStore } from './notifications.svelte';
import { privateMessages } from './privateMessages.svelte';

/** Réponses des deux API : elles ne nomment pas leur nombre pareil (écart E104). */
const countSchemas = {
	count: z.object({ count: z.number().int().min(0) }),
	unreadCount: z.object({ unreadCount: z.number().int().min(0) })
};

/**
 * Lit un compteur dans la réponse d'une API.
 *
 * @returns le nombre, ou null si la réponse est en erreur ou illisible
 */
async function readCount(res: Response, key: 'count' | 'unreadCount'): Promise<number | null> {
	if (!res.ok) {
		console.error(`Error fetching unread count (${res.url}): HTTP ${res.status}`);
		return null;
	}
	const body: unknown = await res.json();
	if (key === 'count') {
		const parsed = countSchemas.count.safeParse(body);
		return parsed.success ? parsed.data.count : null;
	}
	const parsed = countSchemas.unreadCount.safeParse(body);
	return parsed.success ? parsed.data.unreadCount : null;
}

/**
 * Activity store class
 * Manages manual refresh for notifications and messages
 */
class ActivityStore {
	/**
	 * Fetch unread counts from individual API endpoints
	 *
	 * Updates both notificationStore.unreadCount and privateMessages.unreadCount
	 * On error (network or HTTP), preserves existing counts to avoid UI flicker
	 *
	 * @throws No errors - failures are logged and existing state preserved
	 */
	async fetchUnreadCounts(): Promise<void> {
		try {
			// Fetch both counts in parallel
			const [notificationsRes, messagesRes] = await Promise.all([
				fetch('/api/notifications/unread-count'),
				fetch('/api/messages/unread-count')
			]);

			// Chaque compteur ne change que sur une réponse lisible ; une réponse en
			// erreur garde l'ancienne valeur (écart L156).
			const notificationsCount = await readCount(notificationsRes, 'count');
			const messagesCount = await readCount(messagesRes, 'unreadCount');

			if (notificationsCount !== null) notificationStore.unreadCount = notificationsCount;
			if (messagesCount !== null) privateMessages.unreadCount = messagesCount;
		} catch (err) {
			console.error('Error fetching activity counts:', err);
			// On error, don't reset counts to avoid UI flicker
		}
	}

	/**
	 * Manually trigger a refresh (useful after user actions)
	 */
	async refresh(): Promise<void> {
		await this.fetchUnreadCounts();
	}
}

// Export singleton instance
export const activityStore = new ActivityStore();
