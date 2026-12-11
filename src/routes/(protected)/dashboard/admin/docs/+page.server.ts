import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { PUBLISHED_DOCS, readDocFile } from '#lib/server/docs-scanner.ts';
import { parseMarkdown } from '#lib/server/markdown-parser.ts';

/** Accueil : la carte de la doc (`docs/README.md`). */
export const load: PageServerLoad = async ({ locals }) => {
	await requireAdmin(locals);

	const readme = await readDocFile('README.md');
	if (readme === null) error(500, 'docs/README.md introuvable');

	return { doc: await parseMarkdown(readme, 'README.md', PUBLISHED_DOCS) };
};
