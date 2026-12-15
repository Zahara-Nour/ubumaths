/**
 * Grand Prix : ce que partagent les routes `/api/grand-prix/**`
 */
import { json } from '@sveltejs/kit';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createRaceAnnouncer } from '#lib/server/grand-prix/announce.ts';
import { GrandPrixError, type RaceActors } from '#lib/server/grand-prix/race.ts';

/** Acteurs d'une requête : l'utilisateur de la session, jamais un identifiant reçu */
export function raceActors(locals: App.Locals, user: { userId: string; role: string }): RaceActors {
	return {
		userClient: locals.supabase,
		service: createServiceRoleClient(),
		userId: user.userId,
		role: user.role,
		announce: createRaceAnnouncer()
	};
}

/** Erreur attendue → réponse JSON ; le reste remonte (500) */
export function raceErrorResponse(e: unknown): Response {
	if (e instanceof GrandPrixError) {
		return json({ error: e.message, ...e.details }, { status: e.status });
	}
	throw e;
}
