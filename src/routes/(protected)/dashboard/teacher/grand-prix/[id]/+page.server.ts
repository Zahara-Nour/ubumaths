/**
 * Tableau projeté du Grand Prix (prof de la course) : état lu par le serveur,
 * jamais un identifiant d'élève (`readRaceBoard`). Course abandonnée ou
 * effacée → 404.
 */
import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { GrandPrixError, readRaceBoard } from '#lib/server/grand-prix/race.ts';
import { raceActors } from '#lib/server/grand-prix/http.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw error(404, 'Course introuvable');
	try {
		const board = await readRaceBoard(
			raceActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return { board, userId: user.id };
	} catch (e) {
		if (e instanceof GrandPrixError) throw error(e.status, e.message);
		throw e;
	}
};
