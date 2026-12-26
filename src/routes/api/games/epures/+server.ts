/**
 * POST /api/games/epures — Les Épures d'Achras : une construction vérifiée
 * ========================================================================
 *
 * AUTH : élève connecté, consentement parental (`play_games`).
 *
 * CORPS : `{ numero, construction, renvoi? }` (campagne) ou `{ date, empreinte, construction, renvoi? }`
 * (épure du jour) (Zod `epuresConstructionSchema`).
 *
 * Le serveur retire l'épure de son modèle publié et rejuge la construction
 * (`#lib/server/games/epures.ts`). La réponse est enregistrée sur ce modèle (ADR 0060) ;
 * épure gagnée (juste, dans le budget), la gidouille du jour est versée, et l'épure du jour
 * gardée pour le classement de l'école. `renvoi` :
 * « Réessayer » la gidouille, sans compter la réponse une seconde fois.
 *
 * RÉPONSE : `{ verdict: 'gagnee' | 'trop_longue' | 'fausse',
 * recompense: 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec' | null }`.
 *
 * ERREURS : 429 (plus de 20 constructions par minute), 400 (corps invalide,
 * `{ error: 'construction_illisible' | 'date_invalide' }`), 401, 403, 404
 * (`{ error: 'epure_indisponible' }` : modèle dépublié, ou épure du jour changée), 409 (`{ error: 'epure_perimee' }` :
 * l'épure d'hier rendue après minuit), 500.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createAnonymousSupabase } from '#lib/server/anonymous-supabase.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import {
	epuresConstructionResponseSchema,
	epuresConstructionSchema
} from '#lib/server/validation/games.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { EpuresRefus, rendreEpure, type EpuresRefusCode } from '#lib/server/games/epures.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/games/epures/+server');

const STATUTS: Record<EpuresRefusCode, number> = {
	construction_illisible: 400,
	date_invalide: 400,
	epure_indisponible: 404,
	epure_perimee: 409
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'play_games');
	// Comme les Comptes : laisse jouer, borne les rejeux d'un même corps (une trace chacun)
	await rateLimit(`epures:${user.id}`, 20, 60_000);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps JSON invalide');
	}
	const validation = epuresConstructionSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	try {
		const resultat = await rendreEpure(
			{
				service: createServiceRoleClient(),
				eleve: locals.supabase,
				modeles: createAnonymousSupabase(),
				studentId: user.id,
				schoolId: profile.school_id ?? null
			},
			validation.data
		);
		return json(
			validateJsonResponse(epuresConstructionResponseSchema, resultat, 'POST /api/games/epures')
		);
	} catch (e) {
		if (e instanceof EpuresRefus) {
			return json({ error: e.code }, { status: STATUTS[e.code] });
		}
		logger.error('Construction non enregistrée :', e);
		throw error(500, 'Construction non enregistrée');
	}
};
