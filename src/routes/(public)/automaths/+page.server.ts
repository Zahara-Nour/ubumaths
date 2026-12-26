import { getSeenInClassNodes } from '#lib/server/seen-in-class.ts';
import type { SeenNode } from '#lib/questions/seen-in-class.ts';
import type { PageServerLoad } from './$types';

/**
 * « Vu en classe » (chantier `travail-libre`, PR 3) : les notions travaillées
 * dans les séances du cahier de texte, pour un élève connecté seulement. La RLS
 * borne la lecture à ses classes actives ; jamais bloquant (liste vide).
 */
export const load: PageServerLoad = async ({ locals }) => {
	const seenInClass: SeenNode[] =
		locals.profile?.role === 'student' ? await getSeenInClassNodes(locals.supabase) : [];
	return { seenInClass };
};
