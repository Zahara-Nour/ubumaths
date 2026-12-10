/**
 * Annonces d'un Grand Prix sur son canal PRIVÉ (décision A, 2026-12-10)
 * =====================================================================
 *
 * Le serveur diffuse lui-même l'avancée des écuries après avoir corrigé une
 * réponse : aucun client ne peut émettre sur `grand-prix:<id>` (aucune policy
 * d'émission, PR 1). Diffusion par l'API REST de Realtime, avec la clé
 * service_role, TOUJOURS en `private: true` : un canal PUBLIC de même nom existe
 * à côté, ouvert à tous, et ne reçoit pas les diffusions privées.
 *
 * Jamais un prénom ni une réponse dans une annonce : des index d'écurie, des
 * foulées, des noms de course.
 *
 * Non bloquant : la course est déjà écrite en base ; une annonce perdue se
 * rattrape à la relecture de la course par le tableau.
 */

import { raceTopic, type RaceEventName, type RaceEvents } from '#lib/grand-prix/rules.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/grand-prix/announce');

// Types
export type RaceAnnouncer = <E extends RaceEventName>(
	raceId: string,
	event: E,
	payload: RaceEvents[E]
) => Promise<void>;

// Constantes
const BROADCAST_TIMEOUT_MS = 3_000;

// Functions
/** Annonceur réel (variables d'environnement du serveur) */
export function createRaceAnnouncer(
	options: {
		url?: string;
		serviceKey?: string;
		fetcher?: typeof fetch;
	} = {}
): RaceAnnouncer {
	const url = options.url ?? process.env.PUBLIC_SUPABASE_URL;
	const key = options.serviceKey ?? process.env.SUPABASE_SERVICE_ROLE_KEY;
	const fetcher = options.fetcher ?? fetch;

	return async (raceId, event, payload) => {
		if (!url || !key) {
			logger.error('[grand-prix] Annonce impossible : variables Supabase absentes');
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
					messages: [{ topic: raceTopic(raceId), event, payload, private: true }]
				}),
				signal: AbortSignal.timeout(BROADCAST_TIMEOUT_MS)
			});
			if (response.status !== 202 && !response.ok) {
				logger.error('[grand-prix] Annonce refusée :', { event, status: response.status });
			}
		} catch (e) {
			logger.error('[grand-prix] Annonce perdue :', { event, error: e });
		}
	};
}
