/**
 * Grand Prix — écoute du canal privé `grand-prix:<id>` (tableau et cavalier)
 * ==========================================================================
 *
 * Seul le serveur y annonce (aucune policy d'émission, PR 1) ; chaque payload
 * est quand même validé par Zod avant d'être lu. Une annonce perdue ne casse
 * rien : l'écran relit l'état par l'API à la jonction, au retour au premier
 * plan, au retour du réseau et toutes les 12 s pendant l'attente et la course.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { supabaseRealtimeManager } from '#lib/stores/supabaseRealtime.svelte.ts';
import { createLogger } from '#lib/utils/logger.ts';
import { MAX_SOLO_RIDERS, raceTopic, type RaceEvents } from './rules.ts';

// Types
export interface RaceChannelHandlers {
	rider_joined?: (payload: RaceEvents['rider_joined']) => void;
	started?: (payload: RaceEvents['started']) => void;
	strides?: (payload: RaceEvents['strides']) => void;
	finished?: (payload: RaceEvents['finished']) => void;
	abandoned?: () => void;
	flagged?: (payload: RaceEvents['flagged']) => void;
}

// Constantes
const logger = createLogger('grand-prix/race-channel');

const teamIndex = z
	.number()
	.int()
	.min(0)
	.max(MAX_SOLO_RIDERS - 1);
const count = z.number().int().min(0).max(100_000);

const SCHEMAS = {
	rider_joined: z.object({
		teamIndex,
		raceName: z.string().min(1).max(60),
		riderCount: count
	}),
	started: z.object({
		teams: z.array(z.object({ teamIndex, finishLine: count })).max(MAX_SOLO_RIDERS)
	}),
	strides: z.object({ teamIndex, strides: count }),
	finished: z.object({
		winnerTeam: teamIndex.nullable(),
		stopped: z.boolean(),
		standings: z
			.array(z.object({ teamIndex, strides: count, finishLine: count.nullable() }))
			.max(MAX_SOLO_RIDERS)
	}),
	flagged: z.object({ flagCount: count })
} as const;

// Functions
/**
 * Rejoint le canal de la course et y branche les écouteurs.
 * @returns de quoi quitter le canal
 */
export async function openRaceChannel(
	supabase: SupabaseClient<Database>,
	userId: string,
	raceId: string,
	handlers: RaceChannelHandlers
): Promise<() => void> {
	supabaseRealtimeManager.init(supabase, userId);
	const name = raceTopic(raceId);
	const channel = supabaseRealtimeManager.createChannel(name, { private: true });

	for (const event of Object.keys(SCHEMAS) as Array<keyof typeof SCHEMAS>) {
		channel.on('broadcast', { event }, ({ payload }) => {
			const parsed = SCHEMAS[event].safeParse(payload);
			if (!parsed.success) {
				logger.warn('[grand-prix] Annonce illisible :', event);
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
			logger.warn('[grand-prix] Canal mal quitté :', e);
		});
	};
}
