/**
 * POST /api/games/comptes — Les Comptes de Mère Ubu : une grille validée
 * ======================================================================
 *
 * AUTH : élève connecté, consentement parental (`play_games`).
 *
 * CORPS : `{ partie: { kind: 'registre', numero } | { kind: 'libre', graine } |
 * { kind: 'jour', date }, rayees: [{ ligne, col }], renvoi? }` (Zod `comptesGrilleSchema`).
 *
 * Le serveur retire la grille de la partie et rejuge les cases rayées
 * (`#lib/server/games/comptes.ts`). Juste ou fausse, la réponse est enregistrée sur le modèle
 * de même sorte (ADR 0060) ; juste, le Compte du jour est gardé et la gidouille du jour versée.
 * `renvoi` : « Réessayer » la gidouille, sans compter la réponse une seconde fois.
 *
 * RÉPONSE : `{ juste, recompense: 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec' | null,
 * compte_du_jour_nouveau }` (`recompense` null si la grille est fausse).
 *
 * ERREURS : 429 (plus de 20 grilles par minute), 400 (corps invalide, `{ error: 'grille_inconnue' | 'cases_invalides' }`), 401, 403,
 * 409 (`{ error: 'compte_perime' }` : le Compte d'hier rendu après minuit), 500.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { comptesGrilleResponseSchema, comptesGrilleSchema } from '#lib/server/validation/games.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { ComptesRefus, rendreGrille } from '#lib/server/games/comptes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/games/comptes/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'play_games');
	// Une grille se résout en quelques secondes au mieux : 20 par minute laisse jouer et
	// borne les rejeux d'un même corps (chacun écrit une trace, et une ligne de
	// daily_game_rewards si la grille est juste)
	await rateLimit(`comptes:${user.id}`, 20, 60_000);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps JSON invalide');
	}
	const validation = comptesGrilleSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	try {
		const resultat = await rendreGrille(
			{
				service: createServiceRoleClient(),
				eleve: locals.supabase,
				studentId: user.id,
				schoolId: profile.school_id ?? null
			},
			validation.data
		);
		return json(
			validateJsonResponse(comptesGrilleResponseSchema, resultat, 'POST /api/games/comptes')
		);
	} catch (e) {
		if (e instanceof ComptesRefus) {
			return json({ error: e.code }, { status: e.code === 'compte_perime' ? 409 : 400 });
		}
		logger.error('Grille non enregistrée :', e);
		throw error(500, 'Grille non enregistrée');
	}
};
