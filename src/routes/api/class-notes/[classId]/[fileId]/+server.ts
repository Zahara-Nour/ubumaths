/**
 * GET /api/class-notes/[classId]/[fileId]            - affiche la note (inline)
 * GET /api/class-notes/[classId]/[fileId]?download    - la télécharge
 *
 * Le PDF vient du Drive du professeur et traverse le serveur au fil de l'eau : l'élève
 * n'a ni compte Google ni lien Drive. Les droits sont vérifiés par `findReadableNote`.
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { driveIdSchema, openNoteContent } from '#lib/server/class-notes/drive.ts';
import { findReadableNote } from '#lib/server/class-notes/notes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassNote } from '#lib/types/class-notes.ts';

const logger = createServerLogger('api/class-notes/[classId]/[fileId]/+server');

/** Le quota Google est commun à toutes les classes : une boucle les priverait toutes. */
const OPENINGS_PER_MINUTE = 30;

const paramsSchema = z.object({ classId: z.string().uuid(), fileId: driveIdSchema });

export const GET: RequestHandler = async ({ params, url, locals }) => {
	const { profile } = await requireAuth(locals);

	const parsed = paramsSchema.safeParse(params);
	if (!parsed.success) error(400, 'Adresse de note invalide');

	// Hors du `try` : un 429 ne doit pas devenir un 503.
	await rateLimit(`class-notes:${profile.id}`, OPENINGS_PER_MINUTE, 60_000);

	let note: ClassNote | null;
	let content: ReadableStream<Uint8Array> | null = null;
	try {
		note = await findReadableNote({ client: locals.supabase, profile, ...parsed.data });
		if (note) content = await openNoteContent(note.id);
	} catch (cause) {
		logger.error('Note illisible :', parsed.data.classId, cause);
		error(503, 'Notes indisponibles pour l’instant');
	}
	// La même réponse pour « pas le droit » et « n'existe pas » : rien à deviner.
	if (!note || !content) error(404, 'Note introuvable');

	const disposition = url.searchParams.has('download') ? 'attachment' : 'inline';
	const fileName = encodeURIComponent(`${note.title}.pdf`).replace(
		/['()*]/g,
		(char) => `%${char.charCodeAt(0).toString(16).toUpperCase()}`
	);
	return new Response(content, {
		headers: {
			'Content-Type': 'application/pdf',
			'Content-Disposition': `${disposition}; filename="note.pdf"; filename*=UTF-8''${fileName}`,
			'X-Content-Type-Options': 'nosniff',
			// Une note masquée ne doit pas rester lisible dans le cache du navigateur.
			'Cache-Control': 'private, no-store'
		}
	});
};
