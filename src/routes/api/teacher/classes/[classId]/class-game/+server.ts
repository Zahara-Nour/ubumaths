/**
 * GET /api/teacher/classes/[classId]/class-game?game=grand_prix|czar
 *
 * Bouton « Grand Prix » ou « Czar » de la carte « Ma classe » (dashboard prof,
 * chantier grand-prix-dashboard) : la partie déjà ouverte dans la classe, sinon
 * les séries du prof à proposer, les plus récentes en premier.
 *
 * Sécurité : prof seulement ; tout est lu sous sa RLS (ses classes, ses parties,
 * ses séries). Réponse : { openGame: { kind, id } | null, series: { id, title }[] }.
 * Erreurs : 400 (classe ou jeu invalide), 403, 404 (classe), 500.
 */
import { json } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { classIdParamSchema } from '#lib/server/validation/teacher-analytics.ts';
import {
	ClassGameLaunchError,
	readClassGameLaunch
} from '#lib/server/class-game/launch-context.ts';

const querySchema = z.object({ game: z.enum(['grand_prix', 'czar']) });

export const GET: RequestHandler = async ({ params, url, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	const paramCheck = classIdParamSchema.safeParse(params);
	if (!paramCheck.success) {
		return json({ error: paramCheck.error.issues[0].message }, { status: 400 });
	}
	const queryCheck = querySchema.safeParse({ game: url.searchParams.get('game') });
	if (!queryCheck.success) {
		return json({ error: 'Jeu inconnu' }, { status: 400 });
	}

	try {
		return json(
			await readClassGameLaunch(
				locals.supabase,
				user.id,
				paramCheck.data.classId,
				queryCheck.data.game
			)
		);
	} catch (e) {
		if (e instanceof ClassGameLaunchError) {
			return json({ error: e.message }, { status: e.status });
		}
		throw e;
	}
};
