/**
 * /api/blockly-exercises/[id] — un exercice Blocs
 *
 * GET    : l'exercice, s'il est lisible sous la RLS de la personne (public, ou à elle) ; 404
 *          sinon. L'auteur reçoit aussi sa solution et sa configuration (lues sous SA RLS) ;
 *          les autres, la configuration publique (cas visibles, exigences), lue par le client
 *          service APRÈS la lecture de l'exercice sous leur RLS.
 * PUT    : l'auteur remplace l'exercice ; refusé si la solution ne réussit pas ses cas.
 * DELETE : l'auteur le supprime (la solution part avec, ON DELETE CASCADE).
 */
import { error } from '@sveltejs/kit';

import {
	COLONNES_EXERCICE,
	CORPS_EXERCICE_MAX,
	configurationPublique,
	enregistrerSolution,
	exerciceBlocsSchema,
	lireCorpsJson,
	lireSolution,
	messageZod
} from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { problemesDeLaSolution } from '#lib/shared/blockly/exercices/verification.ts';
import type { JsonRequis } from '#lib/types/database-helpers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/+server');

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, params }) => {
	const exerciceId = validateUuidParam(params.id);

	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.select(COLONNES_EXERCICE)
		.eq('id', exerciceId)
		.maybeSingle();
	if (erreur) {
		logger.error('Lecture d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger l’exercice');
	}
	if (!exercice) throw error(404, 'Exercice introuvable');

	const estAuteur = locals.user?.id === exercice.author_id;
	// L'auteur lit sa solution sous sa propre RLS ; les autres passent par le client service,
	// seulement pour cet exercice qu'ils viennent de lire, et n'en reçoivent que la part publique.
	const client = estAuteur ? locals.supabase : createServiceRoleClient();
	const { solution, erreur: erreurSolution } = await lireSolution(client, exerciceId);
	if (erreurSolution || !solution) {
		logger.error('Solution d’un exercice Blocs illisible :', erreurSolution ?? 'absente');
		throw error(500, 'Impossible de charger l’exercice');
	}

	if (estAuteur) {
		return Response.json({
			exercice: { ...exercice, solution: solution.solution, configuration: solution.configuration }
		});
	}
	return Response.json({
		exercice: { ...exercice, configuration: configurationPublique(solution.configuration) }
	});
};

export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const exerciceId = validateUuidParam(params.id);
	const { user } = await requireRole(locals, 'teacher');
	const corps = exerciceBlocsSchema.safeParse(await lireCorpsJson(request, CORPS_EXERCICE_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));
	const saisi = corps.data;

	const problemes = problemesDeLaSolution({
		configuration: saisi.configuration,
		depart: saisi.starter,
		solution: saisi.solution
	});
	if (problemes.length > 0) {
		return Response.json(
			{ message: 'La solution ne réussit pas ses propres cas.', problemes },
			{ status: 400 }
		);
	}

	// La RLS ne laisse modifier que l'auteur ; `author_id` filtré aussi, et zéro ligne = 404.
	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.update({
			title: saisi.title,
			instructions: saisi.instructions,
			level: saisi.level,
			is_public: saisi.is_public,
			starter: saisi.starter as JsonRequis,
			updated_at: new Date().toISOString()
		})
		.eq('id', exerciceId)
		.eq('author_id', user.id)
		.select(COLONNES_EXERCICE)
		.maybeSingle();
	if (erreur) {
		logger.error('Modification d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de modifier l’exercice');
	}
	if (!exercice) throw error(404, 'Exercice introuvable');

	const ecrite = await enregistrerSolution(locals.supabase, exerciceId, {
		solution: saisi.solution,
		configuration: saisi.configuration
	});
	if (!ecrite.ok) {
		logger.error('Solution d’un exercice Blocs non écrite :', ecrite.raison);
		throw error(500, 'Impossible d’enregistrer la solution');
	}

	return Response.json({
		exercice: { ...exercice, solution: saisi.solution, configuration: saisi.configuration }
	});
};

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const exerciceId = validateUuidParam(params.id);
	const { user } = await requireRole(locals, 'teacher');

	const { data, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.delete()
		.eq('id', exerciceId)
		.eq('author_id', user.id)
		.select('id');
	if (erreur) {
		logger.error('Suppression d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de supprimer l’exercice');
	}
	if (!data || data.length === 0) throw error(404, 'Exercice introuvable');
	return new Response(null, { status: 204 });
};
