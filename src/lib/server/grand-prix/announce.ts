/**
 * Annonces d'un Grand Prix sur son canal PRIVÉ `grand-prix:<id>` (décision A,
 * 2026-12-10) : l'annonceur commun aux jeux de classe
 * (`#lib/server/class-game/announce.ts`), avec les annonces du Grand Prix.
 *
 * Jamais un prénom ni une réponse dans une annonce : des index d'écurie, des
 * foulées, des noms de course.
 */

import { raceTopic, type RaceEvents } from '#lib/grand-prix/rules.ts';
import {
	createChannelAnnouncer,
	type AnnouncerOptions,
	type ChannelAnnouncer
} from '#lib/server/class-game/announce.ts';

// Types
export type RaceAnnouncer = ChannelAnnouncer<RaceEvents>;

// Functions
/** Annonceur réel (variables d'environnement du serveur) */
export function createRaceAnnouncer(options: AnnouncerOptions = {}): RaceAnnouncer {
	return createChannelAnnouncer<RaceEvents>(raceTopic, '[grand-prix]', options);
}
