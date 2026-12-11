/**
 * /api/blockly-exercises/[id] — un exercice Blocs
 *
 * GET    : l'exercice, s'il est lisible sous la RLS de la personne (public, ou à elle) ; 404
 *          sinon. L'auteur reçoit aussi sa solution et sa configuration (lues sous SA RLS) ;
 *          les autres, la configuration publique (cas visibles, exigences), lue par le client
 *          service APRÈS la lecture de l'exercice sous leur RLS, et pas l'identifiant de l'auteur.
 * PUT    : l'auteur remplace l'exercice et sa solution d'un coup ; refusé si la solution ne
 *          réussit pas ses cas.
 * PATCH  : l'auteur archive (`{ archive: true }`) ou désarchive (`false`) ; `updated_at` ne bouge
 *          pas (il nomme le programme gardé par l'élève et ses essais). Archivé : hors des
 *          listes, ne se donne plus ; ce qui a été donné continue (`blockly-suites` § 2, Q6 A).
 * DELETE : l'auteur le supprime (la solution part avec, ON DELETE CASCADE) ; refusé (409) tant
 *          qu'il est donné, ou qu'il a des essais d'élèves (clés étrangères des affectations et
 *          des essais, migration `20261209183516_blocs_affectations_essais.sql`).
 */
import { error } from '@sveltejs/kit';

import {
	archivageSchema,
	COLONNES_EXERCICE,
	CORPS_EXERCICE_MAX,
	configurationPublique,
	enregistrerExercice,
	exerciceBlocsSchema,
	lireCorpsJson,
	lireSolution,
	messageZod,
	sansAuteur
} from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { problemesDeLaSolution } from '#lib/shared/blockly/exercices/verification.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/+server');

/** Corps d'un archivage : `{ "archive": true }`. */
const CORPS_ARCHIVAGE_MAX = 200;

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
		exercice: {
			...sansAuteur(exercice),
			configuration: configurationPublique(solution.configuration)
		}
	});
};

export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const exerciceId = validateUuidParam(params.id);
	await requireRole(locals, 'teacher');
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

	// Exercice et solution d'un coup ; un exercice qui n'est pas au prof → 404 (P0002)
	const ecrit = await enregistrerExercice(locals.supabase, saisi, exerciceId);
	if (!ecrit.ok) {
		if (ecrit.status === 500) {
			logger.error('Modification d’un exercice Blocs impossible :', ecrit.cause);
		}
		throw error(
			ecrit.status,
			ecrit.status === 404 ? 'Exercice introuvable' : 'Impossible de modifier l’exercice'
		);
	}

	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.select(COLONNES_EXERCICE)
		.eq('id', ecrit.id)
		.single();
	if (erreur) {
		logger.error('Exercice Blocs modifié mais illisible :', erreur);
		throw error(500, 'Exercice modifié, mais impossible de le relire');
	}

	return Response.json({
		exercice: { ...exercice, solution: saisi.solution, configuration: saisi.configuration }
	});
};

export const PATCH: RequestHandler = async ({ locals, params, request }) => {
	const exerciceId = validateUuidParam(params.id);
	const { user } = await requireRole(locals, 'teacher');
	const corps = archivageSchema.safeParse(await lireCorpsJson(request, CORPS_ARCHIVAGE_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));

	const { data, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.update({ archived_at: corps.data.archive ? new Date().toISOString() : null })
		.eq('id', exerciceId)
		.eq('author_id', user.id)
		.select('id, archived_at');
	if (erreur) {
		logger.error('Archivage d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible d’archiver l’exercice');
	}
	// RLS : zéro ligne sans erreur si l'exercice n'est pas à lui
	const exercice = data?.[0];
	if (!exercice) throw error(404, 'Exercice introuvable');
	return Response.json({ exercice });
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
	if (erreur?.code === '23503') {
		throw error(
			409,
			'Cet exercice a été donné à des élèves : retire-le d’abord des classes. S’ils ont déjà fait des essais, il reste pour garder leur travail.'
		);
	}
	if (erreur) {
		logger.error('Suppression d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de supprimer l’exercice');
	}
	if (!data || data.length === 0) throw error(404, 'Exercice introuvable');
	return new Response(null, { status: 204 });
};
