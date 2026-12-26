/**
 * Bataille contre le Czar : ce que partagent les routes `/api/czar/**`
 */
import { json } from '@sveltejs/kit';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createCzarAnnouncer } from '#lib/server/czar/announce.ts';
import { CzarError, type CzarActors } from '#lib/server/czar/battle.ts';

/** Acteurs d'une requête : l'utilisateur de la session, jamais un identifiant reçu */
export function czarActors(locals: App.Locals, user: { userId: string; role: string }): CzarActors {
	return {
		userClient: locals.supabase,
		service: createServiceRoleClient(),
		userId: user.userId,
		role: user.role,
		announce: createCzarAnnouncer()
	};
}

/** Erreur attendue → réponse JSON ; le reste remonte (500) */
export function czarErrorResponse(e: unknown): Response {
	if (e instanceof CzarError) {
		return json({ error: e.message, ...e.details }, { status: e.status });
	}
	throw e;
}
