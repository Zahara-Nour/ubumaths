import type { LayoutServerLoad } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { docCategories } from '#lib/server/docs-scanner.ts';

/** Navigation commune à l'accueil et aux docs : les rubriques des docs publiées. */
export const load: LayoutServerLoad = async ({ locals }) => {
	await requireAdmin(locals);
	return { categories: docCategories() };
};
