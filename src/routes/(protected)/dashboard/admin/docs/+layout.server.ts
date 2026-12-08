import type { LayoutServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { filterDocCategories, scanDocumentation } from '#lib/server/docs-scanner.ts';

// Constantes

const searchQuerySchema = z.string().trim().max(100);

/**
 * Navigation commune à l'accueil et aux docs : les rubriques, filtrées par la
 * recherche (`?q=`, titre et chemin, V116), bornée comme le champ de saisie.
 */
export const load: LayoutServerLoad = async ({ locals, url }) => {
	await requireAdmin(locals);

	const parsed = searchQuerySchema.safeParse(url.searchParams.get('q') ?? '');
	if (!parsed.success) error(400, 'Recherche trop longue (100 caractères au plus)');
	const searchQuery = parsed.data || null;

	return {
		categories: filterDocCategories(await scanDocumentation(), searchQuery),
		searchQuery
	};
};
