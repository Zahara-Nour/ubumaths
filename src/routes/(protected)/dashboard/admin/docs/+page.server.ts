import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { docsToReverify, searchPublishedDocs } from '#lib/server/docs-scanner.ts';

// Constantes

const searchQuerySchema = z.string().trim().max(100);

/**
 * Accueil (chantier accueil-doc) : les rubriques et leurs docs (données du layout), le nombre de
 * docs à revérifier ; la carte (`docs/README.md`) est jointe par un lien. Avec `?q=`, les docs dont le titre, le chemin
 * ou le texte contient la recherche, chacune avec la phrase trouvée (Q3 du 2026-12-08).
 */
export const load: PageServerLoad = async ({ locals, url }) => {
	await requireAdmin(locals);

	const parsed = searchQuerySchema.safeParse(url.searchParams.get('q') ?? '');
	if (!parsed.success) error(400, 'Recherche trop longue (100 caractères au plus)');
	const searchQuery = parsed.data;

	if (searchQuery) {
		return {
			kind: 'recherche' as const,
			searchQuery,
			search: await searchPublishedDocs(searchQuery)
		};
	}

	return {
		kind: 'accueil' as const,
		searchQuery: '',
		/** Nombre de docs à revérifier ; `null` : liste indisponible. */
		toReverify: docsToReverify()?.docs.length ?? null
	};
};
