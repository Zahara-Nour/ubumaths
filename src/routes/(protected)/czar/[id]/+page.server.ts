/**
 * Page de l'élève inscrit à la bataille contre le Czar : son état lu par le
 * serveur (`readFighterState`) — question en cours, attente après une erreur,
 * bilan. Pas inscrit, ou bataille effacée → retour à « Rejoindre ».
 */
import { redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { CzarError, readFighterState } from '#lib/server/czar/battle.ts';
import { czarActors } from '#lib/server/czar/http.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = await requireAuth(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw redirect(303, '/czar');
	try {
		const state = await readFighterState(
			czarActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return { state, userId: user.id };
	} catch (e) {
		if (e instanceof CzarError && e.status === 404) throw redirect(303, '/czar');
		throw e;
	}
};
