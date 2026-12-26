/**
 * Le Polonais masqué, duel — écoute du canal privé `polonais:<id>` (lot 3c)
 * ========================================================================
 *
 * Seul le serveur y annonce, et seulement `moved` { version } (annonceur :
 * `#lib/server/polonais-masque/announce.ts`). La page relit alors la partie par
 * l'API. Une annonce perdue ne casse rien : la page relit aussi toutes les 30 s
 * (D21), au retour au premier plan et au retour du réseau. Calqué sur
 * `#lib/czar/czar-channel.ts`.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { supabaseRealtimeManager } from '#lib/stores/supabaseRealtime.svelte.ts';
import { createLogger } from '#lib/utils/logger.ts';

// Constantes
const logger = createLogger('games/polonais-masque/duel-channel');

const movedSchema = z.object({ version: z.number().int().min(0).max(1_000_000) });

// Functions
/** Nom du canal d'un duel : le même que celui de l'annonceur et de la policy */
export function duelChannelTopic(duelId: string): string {
	return `polonais:${duelId}`;
}

/**
 * Rejoint le canal du duel.
 * @returns de quoi quitter le canal
 */
export async function openDuelChannel(
	supabase: SupabaseClient<Database>,
	userId: string,
	duelId: string,
	onMoved: (version: number) => void
): Promise<() => void> {
	supabaseRealtimeManager.init(supabase, userId);
	const name = duelChannelTopic(duelId);
	const channel = supabaseRealtimeManager.createChannel(name, { private: true });

	channel.on('broadcast', { event: 'moved' }, ({ payload }) => {
		const parsed = movedSchema.safeParse(payload);
		if (!parsed.success) {
			logger.warn('[polonais] Annonce illisible');
			return;
		}
		onMoved(parsed.data.version);
	});

	// Canal privé : le jeton de session AVANT la jonction
	try {
		await supabase.realtime.setAuth();
		await supabaseRealtimeManager.subscribeChannel(name);
	} catch (e) {
		await supabaseRealtimeManager.unsubscribeChannel(name).catch(() => {});
		throw e;
	}

	return () => {
		supabaseRealtimeManager.unsubscribeChannel(name).catch((e: unknown) => {
			logger.warn('[polonais] Canal mal quitté :', e);
		});
	};
}
