/**
 * API Route: /api/worksheets/[id]/tracks/[trackId] — une déclinaison d'une fiche (ADR 0050, 2b-2)
 * PATCH  - la renomme (à tout moment : son nom n'est jamais lu par un élève, D6, Q20)
 * DELETE - la supprime avec ses exercices réservés ; refusé (409) si une affectation la désigne
 *          (le refus les nomme, B11) ou si un exercice n'est que dans elle (B12)
 *
 * La principale ne se renomme ni ne se supprime. Auteur de la fiche, ou admin de son école.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { renameWorksheetTrackSchema } from '#lib/server/validation/worksheet-tracks.ts';
import { requireWorksheetVersionsAccess } from '#lib/server/worksheets/worksheet-versions.ts';
import {
	deleteWorksheetTrack,
	renameWorksheetTrack,
	trackRefusalMessage,
	type TrackRefused
} from '#lib/server/worksheets/worksheet-tracks.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { assertNotArchived } from '#lib/server/worksheets/worksheet-tracks.ts';

const logger = createServerLogger('api/worksheets/[id]/tracks/[trackId]/+server');

function refuse(result: TrackRefused): never {
	throw error(
		result.reason === 'not_found' ? 404 : 409,
		trackRefusalMessage(result.reason, result.assignments)
	);
}

export const PATCH: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const trackId = validateUuidParam(params.trackId, 'trackId');

	const parsed = renameWorksheetTrackSchema.safeParse(await request.json().catch(() => null));
	if (!parsed.success) {
		throw error(400, parsed.error.issues[0]?.message ?? 'Données invalides');
	}
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);
	assertNotArchived(worksheet.status);

	let result;
	try {
		result = await renameWorksheetTrack(locals.supabase, worksheet.id, trackId, parsed.data.name);
	} catch (e) {
		logger.error('Déclinaison non renommée :', e);
		throw error(500, 'Impossible de renommer la déclinaison');
	}
	if (!result.ok) refuse(result);
	return Response.json({ success: true });
};

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const trackId = validateUuidParam(params.trackId, 'trackId');
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);
	assertNotArchived(worksheet.status);

	let result;
	try {
		result = await deleteWorksheetTrack(locals.supabase, worksheet.id, trackId);
	} catch (e) {
		logger.error('Déclinaison non supprimée :', e);
		throw error(500, 'Impossible de supprimer la déclinaison');
	}
	if (!result.ok) refuse(result);
	return Response.json({ success: true });
};
