import { CONSTRUCTION_AUTHOR_ROLES } from '#lib/server/constructions-access.ts';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => {
	// Essais de constructions : le prof seul (chantier demo-debug, phase 8).
	await requireRoles(locals, CONSTRUCTION_AUTHOR_ROLES);
	return {};
};
