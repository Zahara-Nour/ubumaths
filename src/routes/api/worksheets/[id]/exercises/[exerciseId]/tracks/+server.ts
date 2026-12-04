/**
 * API Route: /api/worksheets/[id]/exercises/[exerciseId]/tracks — déclinaisons d'un exercice
 * PUT - les déclinaisons qui contiennent cet exercice de la fiche (cases cochées, Principale
 *       comprise, ADR 0050 Q25) ; les autres l'excluent
 *
 * Comme le reste du contenu (Q19) : au brouillon, ou dans une version en préparation (la base
 * refuse aussi, VF011). Refus lisibles : aucune déclinaison (B12), un « + » en tête (Q26, VF013).
 * Auteur de la fiche, ou admin de son école.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { setLineTracksSchema } from '#lib/server/validation/worksheet-tracks.ts';
import { verifyWorksheetLineAccess } from '#lib/server/worksheets/worksheet-line-access.ts';
import {
	assertWorksheetVersionEditable,
	requestedWorksheetVersionId
} from '#lib/server/worksheets/worksheet-version.ts';
import { setLineTracks, trackRefusalMessage } from '#lib/server/worksheets/worksheet-tracks.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/exercises/[exerciseId]/tracks/+server');

export const PUT: RequestHandler = async ({ locals, params, request, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const parsed = setLineTracksSchema.safeParse(await request.json().catch(() => null));
	if (!parsed.success) {
		throw error(400, parsed.error.issues[0]?.message ?? 'Données invalides');
	}

	const { worksheet, worksheetExercise, version } = await verifyWorksheetLineAccess(
		locals.supabase,
		params.id,
		params.exerciseId,
		user.id,
		profile.role as string,
		profile.school_id,
		// La ligne de la version affichée par l'éditeur (ADR 0050)
		requestedWorksheetVersionId(url)
	);
	assertWorksheetVersionEditable(worksheet.status, version, 'changer les déclinaisons');

	let result;
	try {
		result = await setLineTracks(
			locals.supabase,
			worksheet.id,
			worksheetExercise.id,
			parsed.data.track_ids
		);
	} catch (e) {
		logger.error('Déclinaisons de l’exercice non modifiées :', e);
		throw error(500, 'Impossible de changer les déclinaisons de l’exercice');
	}
	if (result.ok) return Response.json({ success: true });
	throw error(result.reason === 'not_found' ? 404 : 409, trackRefusalMessage(result.reason));
};
