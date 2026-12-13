/**
 * Tableau projeté de la bataille contre le Czar (prof de la bataille) : état lu
 * par le serveur, jamais un nom ni un identifiant d'élève (`readBattleBoard`).
 * Bataille abandonnée ou effacée → 404.
 */
import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { CzarError, readBattleBoard } from '#lib/server/czar/battle.ts';
import { czarActors } from '#lib/server/czar/http.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw error(404, 'Bataille introuvable');
	try {
		const board = await readBattleBoard(
			czarActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return { board, userId: user.id };
	} catch (e) {
		if (e instanceof CzarError) throw error(e.status, e.message);
		throw e;
	}
};
