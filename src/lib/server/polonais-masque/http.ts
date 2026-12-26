/**
 * Le Polonais masqué : ce que partagent les routes `/api/games/polonais-masque/duel/**`
 */
import { json } from '@sveltejs/kit';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createDuelAnnouncer } from '#lib/server/polonais-masque/announce.ts';
import { DUEL_NOT_FOUND, DuelError, type DuelActors } from '#lib/server/polonais-masque/duel.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';

/** Acteurs d'une requête : l'utilisateur de la session, jamais un identifiant reçu */
export function duelActors(userId: string): DuelActors {
	return { service: createServiceRoleClient(), userId, announce: createDuelAnnouncer() };
}

/** Identifiant de partie de l'adresse, ou null (→ 404, comme une partie inconnue) */
export function duelIdOf(params: { id?: string }): string | null {
	const id = uuidSchema.safeParse(params.id);
	return id.success ? id.data : null;
}

export function duelNotFound(): Response {
	return json({ error: DUEL_NOT_FOUND }, { status: 404 });
}

/** Erreur attendue → réponse JSON ; le reste remonte (500) */
export function duelErrorResponse(e: unknown): Response {
	if (e instanceof DuelError) {
		return json({ error: e.message, ...e.details }, { status: e.status });
	}
	throw e;
}
