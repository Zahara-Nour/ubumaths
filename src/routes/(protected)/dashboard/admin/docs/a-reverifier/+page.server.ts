import type { PageServerLoad } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { docsToReverify } from '#lib/server/docs-scanner.ts';

/**
 * « À revérifier » (chantier accueil-doc) : les docs dont le code a changé depuis leur date
 * `verifie:`, la plus touchée d'abord ; `null` : liste indisponible. D'où elle vient :
 * `scripts/docs-index/a-reverifier.ts`.
 */
export const load: PageServerLoad = async ({ locals }) => {
	await requireAdmin(locals);
	return { reverify: docsToReverify() };
};
