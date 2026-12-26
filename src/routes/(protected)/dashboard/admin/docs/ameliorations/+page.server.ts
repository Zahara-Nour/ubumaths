import type { PageServerLoad } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { DOC_IMAGE_URLS, PUBLISHED_DOCS, publishedImprovements } from '#lib/server/docs-scanner.ts';
import { parseMarkdown } from '#lib/server/markdown-parser.ts';

/**
 * « Ce qu'on pourrait améliorer » (chantier accueil-doc) : la liste de ce nom de chaque doc
 * publiée qui en a une, par rubrique puis par doc. Le HTML vient de `parseMarkdown` (docs du
 * dépôt, admin seulement) : les liens de la liste mènent où ils mènent dans la doc.
 */
export const load: PageServerLoad = async ({ locals }) => {
	await requireAdmin(locals);

	const categories = await Promise.all(
		(await publishedImprovements()).map(async ({ slug, name, icon, docs }) => ({
			slug,
			name,
			icon,
			docs: await Promise.all(
				docs.map(async ({ key, title, markdown }) => ({
					key,
					title,
					html: (await parseMarkdown(markdown, key, PUBLISHED_DOCS, DOC_IMAGE_URLS)).html
				}))
			)
		}))
	);
	return { improvements: categories };
};
