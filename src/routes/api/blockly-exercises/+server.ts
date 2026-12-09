/**
 * /api/blockly-exercises — exercices Blocs
 *
 * GET  : exercices publics (anon compris) ; `?mine=true` : ceux du prof connecté (publics ou non).
 * POST : un prof crée un exercice ; refusé si sa solution ne réussit pas ses propres cas.
 *
 * Accès : `src/lib/server/blockly-exercises.ts` (la RLS fait la frontière, l'API n'élargit rien).
 */
import { error } from '@sveltejs/kit';

import {
	COLONNES_EXERCICE,
	CORPS_EXERCICE_MAX,
	enregistrerSolution,
	exerciceBlocsSchema,
	lireCorpsJson,
	listeSchema,
	messageZod
} from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { problemesDeLaSolution } from '#lib/shared/blockly/exercices/verification.ts';
import type { JsonRequis } from '#lib/types/database-helpers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/+server');

/** Liste : sans le programme de départ (il peut peser 200 000 caractères). */
const COLONNES_LISTE = 'id, author_id, title, level, is_public, created_at, updated_at';

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, url }) => {
	const requete = listeSchema.safeParse(Object.fromEntries(url.searchParams));
	if (!requete.success)
		throw error(400, `Paramètres invalides : ${messageZod(requete.error.issues)}`);
	const { mine, level, limit, offset } = requete.data;

	let query = locals.supabase.from('blockly_exercises').select(COLONNES_LISTE, { count: 'exact' });
	if (mine === 'true') {
		const { user } = await requireRole(locals, 'teacher');
		query = query.eq('author_id', user.id);
	} else {
		query = query.eq('is_public', true);
	}
	if (level) query = query.eq('level', level);

	const {
		data,
		error: erreur,
		count
	} = await query.order('updated_at', { ascending: false }).range(offset, offset + limit - 1);
	if (erreur) {
		logger.error('Lecture des exercices Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger les exercices');
	}
	return Response.json({ exercices: data ?? [], total: count ?? 0, limit, offset });
};

export const POST: RequestHandler = async ({ locals, request }) => {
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

	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.insert({
			author_id: user.id,
			title: saisi.title,
			instructions: saisi.instructions,
			level: saisi.level,
			is_public: saisi.is_public,
			starter: saisi.starter as JsonRequis
		})
		.select(COLONNES_EXERCICE)
		.single();
	if (erreur || !exercice) {
		logger.error('Création d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de créer l’exercice');
	}

	const ecrite = await enregistrerSolution(locals.supabase, exercice.id, {
		solution: saisi.solution,
		configuration: saisi.configuration
	});
	if (!ecrite.ok) {
		// Pas d'exercice sans solution : on retire celui qu'on vient de créer.
		await locals.supabase.from('blockly_exercises').delete().eq('id', exercice.id).select('id');
		logger.error('Solution d’un exercice Blocs non écrite :', ecrite.raison);
		throw error(500, 'Impossible d’enregistrer la solution');
	}

	return Response.json(
		{ exercice: { ...exercice, solution: saisi.solution, configuration: saisi.configuration } },
		{ status: 201 }
	);
};
