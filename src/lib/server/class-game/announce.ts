/**
 * Jeux de classe : annonces du serveur sur le canal PRIVÉ d'une partie
 * ===================================================================
 *
 * Le serveur diffuse lui-même l'avancée de la partie après avoir corrigé une
 * réponse : aucun client ne peut émettre sur le canal d'une partie (aucune
 * policy d'émission). Diffusion par l'API REST de Realtime, avec la clé
 * service_role, TOUJOURS en `private: true` : un canal PUBLIC de même nom existe
 * à côté, ouvert à tous, et ne reçoit pas les diffusions privées.
 *
 * Jamais un prénom ni une réponse dans une annonce (chaque jeu type ses
 * annonces : `RaceEvents`, `CzarEvents`).
 *
 * Non bloquant : la partie est déjà écrite en base ; une annonce perdue se
 * rattrape à la relecture de la partie par le tableau.
 */

import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/class-game/announce');

// Types
/** Annonceur d'un jeu : `Events` associe à chaque annonce la forme de son contenu */
export type ChannelAnnouncer<Events extends object> = <E extends keyof Events & string>(
	gameId: string,
	event: E,
	payload: Events[E]
) => Promise<void>;

export interface AnnouncerOptions {
	url?: string;
	serviceKey?: string;
	fetcher?: typeof fetch;
}

// Constantes
const BROADCAST_TIMEOUT_MS = 3_000;

// Functions
/** Annonceur réel d'un jeu (variables d'environnement du serveur par défaut) */
export function createChannelAnnouncer<Events extends object>(
	topicOf: (gameId: string) => string,
	logLabel: string,
	options: AnnouncerOptions = {}
): ChannelAnnouncer<Events> {
	const url = options.url ?? process.env.PUBLIC_SUPABASE_URL;
	const key = options.serviceKey ?? process.env.SUPABASE_SERVICE_ROLE_KEY;
	const fetcher = options.fetcher ?? fetch;

	return async (gameId, event, payload) => {
		if (!url || !key) {
			logger.error(`${logLabel} Annonce impossible : variables Supabase absentes`);
			return;
		}
		try {
			const response = await fetcher(`${url}/realtime/v1/api/broadcast`, {
				method: 'POST',
				headers: {
					apikey: key,
					Authorization: `Bearer ${key}`,
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					messages: [{ topic: topicOf(gameId), event, payload, private: true }]
				}),
				signal: AbortSignal.timeout(BROADCAST_TIMEOUT_MS)
			});
			if (response.status !== 202 && !response.ok) {
				logger.error(`${logLabel} Annonce refusée :`, { event, status: response.status });
			}
		} catch (e) {
			logger.error(`${logLabel} Annonce perdue :`, { event, error: e });
		}
	};
}
