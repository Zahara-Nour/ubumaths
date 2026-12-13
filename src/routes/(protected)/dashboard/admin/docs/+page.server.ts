import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { PUBLISHED_DOCS, readDocFile, searchPublishedDocs } from '#lib/server/docs-scanner.ts';
import { parseMarkdown } from '#lib/server/markdown-parser.ts';

// Constantes

const searchQuerySchema = z.string().trim().max(100);

/**
 * Accueil : la carte de la doc (`docs/README.md`) ; avec `?q=`, les docs dont le titre, le chemin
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

	const readme = await readDocFile('README.md');
	if (readme === null) error(500, 'docs/README.md introuvable');
	return {
		kind: 'carte' as const,
		searchQuery: '',
		doc: await parseMarkdown(readme, 'README.md', PUBLISHED_DOCS)
	};
};
