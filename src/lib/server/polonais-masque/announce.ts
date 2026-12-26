/**
 * Le Polonais masqué : annonces d'un duel sur son canal PRIVÉ `polonais:<id>`
 * (migration `20261219143731_polonais_duel_base.sql`). Le serveur seul diffuse,
 * et seulement un numéro de version : la page relit alors la partie par l'API.
 * Jamais un prénom, une carte ni une réponse dans une annonce.
 */

import {
	createChannelAnnouncer,
	type AnnouncerOptions,
	type ChannelAnnouncer
} from '#lib/server/class-game/announce.ts';

// Types
export interface DuelEvents {
	moved: { version: number };
}

export type DuelAnnouncer = ChannelAnnouncer<DuelEvents>;

// Functions
/** Nom du canal d'un duel (même forme que la policy de réception) */
export function duelTopic(duelId: string): string {
	return `polonais:${duelId}`;
}

/** Annonceur réel (variables d'environnement du serveur) */
export function createDuelAnnouncer(options: AnnouncerOptions = {}): DuelAnnouncer {
	return createChannelAnnouncer<DuelEvents>(duelTopic, '[polonais]', options);
}
