/**
 * Annonces d'une Bataille contre le Czar sur son canal PRIVÉ `czar:<id>`
 * (ADR 0056) : l'annonceur commun aux jeux de classe, avec les annonces de la
 * bataille (des nombres, jamais un identifiant ni un nom d'élève).
 */

import { czarTopic, type CzarEvents } from '#lib/czar/rules.ts';
import {
	createChannelAnnouncer,
	type AnnouncerOptions,
	type ChannelAnnouncer
} from '#lib/server/class-game/announce.ts';

// Types
export type CzarAnnouncer = ChannelAnnouncer<CzarEvents>;

// Functions
/** Annonceur réel (variables d'environnement du serveur) */
export function createCzarAnnouncer(options: AnnouncerOptions = {}): CzarAnnouncer {
	return createChannelAnnouncer<CzarEvents>(czarTopic, '[czar]', options);
}
