/**
 * POST /api/games/peages — Les Péages d'Empoche-les-Bains : une grille vérifiée
 * =============================================================================
 *
 * AUTH : élève connecté, consentement parental (`play_games`).
 *
 * CORPS : `{ partie: { kind: 'grille', campagne, numero } | { kind: 'libre', campagne, graine } |
 * { kind: 'jour', campagne, date }, chemin: [{ ligne, col }], renvoi? }` (Zod
 * `peagesGrilleSchema`).
 *
 * Le serveur retire la grille de la partie et refait le calcul du chemin
 * (`#lib/server/games/peages.ts`). Juste ou fausse, la réponse est enregistrée sur le modèle de
 * même sorte (ADR 0060) ; juste, le jour est gardé et la gidouille du jour versée.
 * `renvoi` : « Réessayer » la gidouille, sans compter la réponse une seconde fois.
 *
 * RÉPONSE : `{ juste, recompense: 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec' | null }`
 * (`recompense` null si la grille est fausse).
 *
 * ERREURS : 429 (plus de 20 grilles par minute), 400 (corps invalide, `{ error:
 * 'grille_inconnue' | 'grille_apprentissage' | 'chemin_invalide' }`), 401, 403, 409 (`{ error:
 * 'grille_perimee' }` : la grille d'hier rendue après minuit), 500.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { peagesGrilleResponseSchema, peagesGrilleSchema } from '#lib/server/validation/games.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { PeagesRefus, rendrePeage } from '#lib/server/games/peages.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/games/peages/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'play_games');
	// Même borne que les Comptes : 20 par minute laisse jouer et limite les rejeux d'un même corps
	await rateLimit(`peages:${user.id}`, 20, 60_000);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps JSON invalide');
	}
	const validation = peagesGrilleSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	try {
		const resultat = await rendrePeage(
			{
				service: createServiceRoleClient(),
				eleve: locals.supabase,
				studentId: user.id,
				schoolId: profile.school_id ?? null
			},
			validation.data
		);
		return json(
			validateJsonResponse(peagesGrilleResponseSchema, resultat, 'POST /api/games/peages')
		);
	} catch (e) {
		if (e instanceof PeagesRefus) {
			return json({ error: e.code }, { status: e.code === 'grille_perimee' ? 409 : 400 });
		}
		logger.error('Grille non enregistrée :', e);
		throw error(500, 'Grille non enregistrée');
	}
};
