/**
 * POST /api/blockly-exercises/[id]/verifier — « Vérifier » d'un exercice Blocs
 *
 * Ouvert sans compte (exercice public), borné en fréquence. Le programme de l'élève est
 * rejoué par l'interpréteur de Chiphre (ADR 0039), jamais évalué en JavaScript. La solution et
 * les cas cachés ne quittent pas le serveur : lus par le client service, seulement pour un
 * exercice que la personne vient de lire sous sa propre RLS ; un cas caché ne rend que son
 * verdict (`verifierExercice`). Rien n'est enregistré (étape 3 du chantier).
 */
import { error } from '@sveltejs/kit';

import {
	CORPS_VERIFIER_MAX,
	lireCorpsJson,
	lireSolution,
	messageZod,
	verifierSchema
} from '#lib/server/blockly-exercises.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { verifierExercice } from '#lib/shared/blockly/exercices/verification.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/verifier/+server');

/** Une vérification coûte jusqu'à 2 × `BUDGET_DE_PAS` : 20 par minute et par personne. */
export const VERIFICATIONS_PAR_MINUTE = 20;

// ============================================================================
// HANDLERS
// ============================================================================

export const POST: RequestHandler = async ({ locals, params, request, getClientAddress }) => {
	const exerciceId = validateUuidParam(params.id);
	const qui = locals.user ? `u:${locals.user.id}` : `ip:${getClientAddress()}`;
	await rateLimit(`blocs-verifier:${qui}`, VERIFICATIONS_PAR_MINUTE, 60_000);

	const corps = verifierSchema.safeParse(await lireCorpsJson(request, CORPS_VERIFIER_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));

	// (1) L'exercice, sous la RLS de la personne : public, ou à elle. Sinon 404.
	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.select('id, starter')
		.eq('id', exerciceId)
		.maybeSingle();
	if (erreur) {
		logger.error('Lecture d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de vérifier');
	}
	if (!exercice) throw error(404, 'Exercice introuvable');

	// (2) Sa solution, par le client service : l'exercice vient d'être lu ci-dessus.
	const { solution, erreur: erreurSolution } = await lireSolution(
		createServiceRoleClient(),
		exercice.id
	);
	if (erreurSolution || !solution) {
		logger.error('Solution d’un exercice Blocs illisible :', erreurSolution ?? 'absente');
		throw error(500, 'Impossible de vérifier');
	}

	// (3) La vérification ne lève pas (verdict « programme » si illisible). Seul un programme
	// pathologique qui dépasse la pile reste une faute de l'envoi (400) ; le reste est un
	// incident serveur (500, journalisé).
	try {
		const verdict = verifierExercice(
			{
				configuration: solution.configuration,
				depart: exercice.starter,
				solution: solution.solution
			},
			corps.data.programme
		);
		return Response.json({ verdict });
	} catch (cause) {
		if (cause instanceof RangeError) throw error(400, 'Programme illisible.');
		logger.error('Vérification d’un exercice Blocs impossible :', cause);
		throw error(500, 'Impossible de vérifier');
	}
};
