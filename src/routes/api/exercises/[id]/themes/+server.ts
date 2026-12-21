/**
 * /api/exercises/[id]/themes — thèmes choisis d'un exercice (ADR 0058, PR 2)
 *
 * PUT { theme_ids: uuid[] } — remplace les thèmes de l'exercice (liste vide :
 * plus aucun thème). Rend `{ theme_ids }`, la liste à jour.
 *
 * Prof auteur de l'exercice seulement (mêmes droits que la base : policies
 * « prof ET auteur »). Un thème inconnu ou archivé est refusé (400).
 */
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { setExerciseThemes } from '#lib/server/exercise-themes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Constantes
// ============================================================================

/** Bien au-delà des 59 thèmes de la liste, assez bas pour borner la requête. */
const MAX_THEMES = 100;

const exerciseIdSchema = z.string().uuid();
const bodySchema = z.object({ theme_ids: z.array(z.string().uuid()).max(MAX_THEMES) }).strict();

const logger = createServerLogger('api/exercises/[id]/themes/+server');

// ============================================================================
// Routes
// ============================================================================

export const PUT: RequestHandler = async ({ params, request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	const id = exerciseIdSchema.safeParse(params.id);
	if (!id.success) return Response.json({ error: 'Identifiant invalide' }, { status: 400 });

	let raw: unknown;
	try {
		raw = await request.json();
	} catch {
		return Response.json({ error: 'Thèmes invalides' }, { status: 400 });
	}
	const body = bodySchema.safeParse(raw);
	if (!body.success) return Response.json({ error: 'Thèmes invalides' }, { status: 400 });

	const { data, error } = await locals.supabase
		.from('exercises')
		.select('created_by')
		.eq('id', id.data)
		.maybeSingle();
	if (error) {
		logger.error('[thèmes] exercice illisible :', error);
		return Response.json({ error: 'Erreur serveur' }, { status: 500 });
	}
	if (!data) return Response.json({ error: 'Exercice introuvable' }, { status: 404 });
	if (data.created_by !== user.id) {
		return Response.json(
			{ error: 'Seul l’auteur de l’exercice peut choisir ses thèmes' },
			{ status: 403 }
		);
	}

	const change = await setExerciseThemes(locals.supabase, id.data, body.data.theme_ids);
	if (!change.ok) return Response.json({ error: change.message }, { status: change.status });
	return Response.json({ theme_ids: change.themeIds });
};
