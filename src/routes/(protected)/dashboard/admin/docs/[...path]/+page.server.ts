import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import {
	DOC_IMAGE_URLS,
	PUBLISHED_DOCS,
	docIsGenerated,
	docVerifiedOn,
	readDocFile,
	resolveDocPath
} from '#lib/server/docs-scanner.ts';
import { parseMarkdown } from '#lib/server/markdown-parser.ts';

/**
 * Une adresse sous la page : une doc (`systeme/auth`), le README d'un dossier
 * (`systeme/python`) ou la liste d'un dossier qui n'en a pas (`systeme/programmes`).
 * Seules les docs publiées se lisent (finding M7) ; une autre adresse : 404.
 */
export const load: PageServerLoad = async ({ locals, params }) => {
	await requireAdmin(locals);

	const resolved = resolveDocPath(params.path, [...PUBLISHED_DOCS]);
	if (resolved === null) error(404, `Doc introuvable : ${params.path}`);

	if (resolved.kind === 'dossier') {
		return { kind: 'dossier' as const, currentPath: resolved.dir, dir: resolved.dir };
	}

	const content = await readDocFile(resolved.file);
	if (content === null) error(404, `Doc introuvable : ${params.path}`);
	return {
		kind: 'doc' as const,
		currentPath: resolved.file,
		doc: await parseMarkdown(content, resolved.file, PUBLISHED_DOCS, DOC_IMAGE_URLS),
		verifiedOn: docVerifiedOn(resolved.file),
		generated: docIsGenerated(resolved.file)
	};
};
