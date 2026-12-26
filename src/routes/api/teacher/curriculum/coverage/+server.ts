/**
 * API — bilan « Programme travaillé » d'une séance du cahier de texte.
 *
 * GET /api/teacher/curriculum/coverage?entry_id=<uuid> — points travaillés,
 * chacun avec ses origines (pastille, ressource citée, activité).
 *
 * Lecture seule : le texte de la séance fait foi (chantier `cahier-de-texte`,
 * décision 3). Plus de point coché ni décoché à la main : on écrit ou on efface
 * une pastille `[[point:…]]`, et l'enregistrement réconcilie
 * (`reconcileCoverage`). Professeur ou admin.
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { coverageListQuerySchema } from '#lib/server/validation/curriculum.ts';
import { computeEntryCoverage, EntryNotReadableError } from '#lib/server/curriculum-coverage.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/curriculum/coverage/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = coverageListQuerySchema.safeParse({ entry_id: url.searchParams.get('entry_id') });
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const { origins } = await computeEntryCoverage(locals.supabase, parsed.data.entry_id);
		return Response.json({
			coverage: [...origins.entries()].map(([pointId, list]) => ({ pointId, origins: list }))
		});
	} catch (e) {
		if (e instanceof EntryNotReadableError) {
			return Response.json({ error: 'Séance introuvable' }, { status: 404 });
		}
		logger.error('[curriculum] coverage GET failed:', e);
		return Response.json({ error: 'Échec du chargement de la couverture' }, { status: 500 });
	}
};
