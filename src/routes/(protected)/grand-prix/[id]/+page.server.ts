/**
 * Page du cavalier (élève inscrit à la course) : son état lu par le serveur
 * (`readRiderState`) — écurie, nom de course, question en cours, trébuchement,
 * bilan. Pas cavalier, ou course effacée → retour à « Rejoindre ».
 */
import { redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { GrandPrixError, readRiderState } from '#lib/server/grand-prix/race.ts';
import { raceActors } from '#lib/server/grand-prix/http.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = await requireAuth(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw redirect(303, '/grand-prix');
	try {
		const state = await readRiderState(
			raceActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return { state, userId: user.id };
	} catch (e) {
		if (e instanceof GrandPrixError && e.status === 404) throw redirect(303, '/grand-prix');
		throw e;
	}
};
