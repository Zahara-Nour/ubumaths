/**
 * API — distributions à la classe des fiches citées par les travaux à faire.
 *
 * POST /api/teacher/journal/cited-worksheets
 * { classId, worksheetIds } → { distributions: { "<worksheetId>": [{ id, title, openedAt }] } }
 *
 * L'éditeur du cahier de texte (ADR 0053, « Fiche citée ») montre, sous chaque
 * ligne, l'état de chaque fiche citée : pas encore ouverte à la classe, ouverte,
 * ou plusieurs distributions entre lesquelles choisir (la plus récente d'abord).
 * Rien n'est écrit. POST : la liste des fiches peut être longue.
 *
 * Professeur ou admin ; les distributions sont lues sous RLS.
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { citedWorksheetsSchema } from '#lib/server/validation/journal.ts';
import { readClassDistributions } from '#lib/server/journal-homework-worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/cited-worksheets/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = citedWorksheetsSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const distributions = await readClassDistributions(
			locals.supabase,
			parsed.data.classId,
			parsed.data.worksheetIds
		);
		return Response.json({ distributions: Object.fromEntries(distributions) });
	} catch (e) {
		logger.error('[cahier] distributions des fiches citées illisibles :', e);
		return Response.json({ error: 'Distributions illisibles' }, { status: 500 });
	}
};
