/**
 * Bataille contre le Czar — écoute du canal privé `czar:<id>` (tableau et élève)
 * ==============================================================================
 *
 * Seul le serveur y annonce ; chaque payload est validé par Zod avant d'être lu.
 * Une annonce perdue ne casse rien : l'écran relit l'état par l'API à la jonction,
 * au retour au premier plan, au retour du réseau, régulièrement, et à la fin du
 * sablier (+ 2 s). Calqué sur `#lib/grand-prix/race-channel.ts`.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { supabaseRealtimeManager } from '#lib/stores/supabaseRealtime.svelte.ts';
import { createLogger } from '#lib/utils/logger.ts';
import { czarTopic, type CzarEvents } from './rules.ts';

// Types
export interface CzarChannelHandlers {
	fighter_joined?: (payload: CzarEvents['fighter_joined']) => void;
	started?: (payload: CzarEvents['started']) => void;
	hit?: (payload: CzarEvents['hit']) => void;
	finished?: (payload: CzarEvents['finished']) => void;
	abandoned?: () => void;
	flagged?: (payload: CzarEvents['flagged']) => void;
}

// Constantes
const logger = createLogger('czar/czar-channel');

const count = z.number().int().min(0).max(1_000_000);

const SCHEMAS = {
	fighter_joined: z.object({ fighterCount: count }),
	started: z.object({ maxHp: count, endsAt: z.string().min(1).max(64) }),
	hit: z.object({ hp: count }),
	finished: z.object({
		result: z.enum(['victory', 'defeat']),
		hp: count,
		stopped: z.boolean()
	}),
	flagged: z.object({ flagCount: count })
} as const;

// Functions
/**
 * Rejoint le canal de la bataille et y branche les écouteurs.
 * @returns de quoi quitter le canal
 */
export async function openCzarChannel(
	supabase: SupabaseClient<Database>,
	userId: string,
	battleId: string,
	handlers: CzarChannelHandlers
): Promise<() => void> {
	supabaseRealtimeManager.init(supabase, userId);
	const name = czarTopic(battleId);
	const channel = supabaseRealtimeManager.createChannel(name, { private: true });

	for (const event of Object.keys(SCHEMAS) as Array<keyof typeof SCHEMAS>) {
		channel.on('broadcast', { event }, ({ payload }) => {
			const parsed = SCHEMAS[event].safeParse(payload);
			if (!parsed.success) {
				logger.warn('[czar] Annonce illisible :', event);
				return;
			}
			const handler = handlers[event] as ((p: typeof parsed.data) => void) | undefined;
			handler?.(parsed.data);
		});
	}
	channel.on('broadcast', { event: 'abandoned' }, () => handlers.abandoned?.());

	// Canal privé : le jeton de session AVANT la jonction
	try {
		await supabase.realtime.setAuth();
		await supabaseRealtimeManager.subscribeChannel(name);
	} catch (e) {
		// Canal raté : retiré du cache, sinon un remontage le reprendrait mort
		await supabaseRealtimeManager.unsubscribeChannel(name).catch(() => {});
		throw e;
	}

	return () => {
		supabaseRealtimeManager.unsubscribeChannel(name).catch((e: unknown) => {
			logger.warn('[czar] Canal mal quitté :', e);
		});
	};
}
