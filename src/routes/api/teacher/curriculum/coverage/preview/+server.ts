/**
 * API — bilan « Programme travaillé » calculé À BLANC, sur le texte non enregistré.
 *
 * POST /api/teacher/curriculum/coverage/preview
 * { class_id, entry_id | null, contents: [séance, ...travaux] }
 * → { coverage: [{ pointId, origins }], pointsByReference: { "<referenceKey>": [pointId…] } }
 *
 * Chantier `cahier-de-texte`, PR 4 (David, 2026-12-09) : après une pause de
 * frappe, l'éditeur montre derrière chaque référence les points qu'elle apporte
 * (pastilles automatiques) et le bilan se met à jour, sans attendre
 * « Enregistrer » (A1, A2). Rien n'est écrit (A3) : `reconcileCoverage` reste
 * l'affaire de l'enregistrement.
 *
 * POST et non GET : le texte d'une séance dépasse la longueur d'une adresse.
 * Professeur ou admin ; la classe et la séance sont relues sous RLS.
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { coveragePreviewSchema } from '#lib/server/validation/curriculum.ts';
import {
	ClassNotReadableError,
	EntryNotReadableError,
	previewCoverage
} from '#lib/server/curriculum-coverage.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/curriculum/coverage/preview/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = coveragePreviewSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const { origins, pointsByReference } = await previewCoverage(locals.supabase, {
			classId: parsed.data.class_id,
			entryId: parsed.data.entry_id,
			contents: parsed.data.contents
		});
		return Response.json({
			coverage: [...origins.entries()].map(([pointId, list]) => ({ pointId, origins: list })),
			pointsByReference: Object.fromEntries(pointsByReference)
		});
	} catch (e) {
		if (e instanceof ClassNotReadableError || e instanceof EntryNotReadableError) {
			return Response.json({ error: 'Séance introuvable' }, { status: 404 });
		}
		logger.error('[curriculum] coverage preview failed:', e);
		return Response.json({ error: 'Échec du calcul du bilan' }, { status: 500 });
	}
};
