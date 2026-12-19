/**
 * POST /api/games/comptes — Les Comptes de Mère Ubu : une grille réussie
 * ======================================================================
 *
 * AUTH : élève connecté, consentement parental (`play_games`).
 *
 * CORPS : `{ partie: { kind: 'registre', numero } | { kind: 'libre', graine } |
 * { kind: 'jour', date }, rayees: [{ ligne, col }] }` (Zod `comptesReussiteSchema`).
 *
 * Le serveur retire la grille de la partie et rejuge les cases rayées
 * (`#lib/server/games/comptes.ts`) avant de garder le Compte du jour et de verser la
 * gidouille du jour.
 *
 * RÉPONSE : `{ recompense: 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec',
 * compte_du_jour_nouveau }`.
 *
 * ERREURS : 429 (plus de 20 grilles par minute), 400 (corps invalide, `{ error: 'grille_inconnue' | 'grille_fausse' }`), 401, 403,
 * 409 (`{ error: 'compte_perime' }` : le Compte d'hier rendu après minuit), 500.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import {
	comptesReussiteResponseSchema,
	comptesReussiteSchema
} from '#lib/server/validation/games.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { ComptesRefus, enregistrerReussite } from '#lib/server/games/comptes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/games/comptes/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'play_games');
	// Une grille se résout en quelques secondes au mieux : 20 par minute laisse jouer et
	// borne les rejeux d'un même corps (chacun écrit une ligne de daily_game_rewards)
	await rateLimit(`comptes:${user.id}`, 20, 60_000);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps JSON invalide');
	}
	const validation = comptesReussiteSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	try {
		const resultat = await enregistrerReussite(
			{
				service: createServiceRoleClient(),
				studentId: user.id,
				schoolId: profile.school_id ?? null
			},
			validation.data
		);
		return json(
			validateJsonResponse(comptesReussiteResponseSchema, resultat, 'POST /api/games/comptes')
		);
	} catch (e) {
		if (e instanceof ComptesRefus) {
			return json({ error: e.code }, { status: e.code === 'compte_perime' ? 409 : 400 });
		}
		logger.error('Grille réussie non enregistrée :', e);
		throw error(500, 'Grille non enregistrée');
	}
};
