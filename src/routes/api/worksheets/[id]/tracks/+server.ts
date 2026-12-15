/**
 * API Route: /api/worksheets/[id]/tracks — déclinaisons d'une fiche (ADR 0050, PR 2b-2)
 * GET  - les déclinaisons (principale d'abord), chacune avec ses affectations, et les exercices
 *        réservés de la version demandée (`?version=<id>`, sinon la dernière)
 * POST - « Ajouter une déclinaison » : nommée, elle contient tous les exercices (B2, B3)
 *
 * Auteur de la fiche, ou admin de son école (la RLS de `worksheet_tracks` le tient aussi). Une
 * déclinaison appartient à la fiche (B7) : elle s'ajoute à tout moment, fiche publiée comprise.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createWorksheetTrackSchema } from '#lib/server/validation/worksheet-tracks.ts';
import { requireWorksheetVersionsAccess } from '#lib/server/worksheets/worksheet-versions.ts';
import {
	requestedWorksheetVersionId,
	resolveEditedWorksheetVersion
} from '#lib/server/worksheets/worksheet-version.ts';
import {
	createWorksheetTrack,
	listWorksheetTracks,
	trackRefusalMessage
} from '#lib/server/worksheets/worksheet-tracks.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { assertNotArchived } from '#lib/server/worksheets/worksheet-tracks.ts';

const logger = createServerLogger('api/worksheets/[id]/tracks/+server');

export const GET: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);
	assertNotArchived(worksheet.status);
	const version = await resolveEditedWorksheetVersion(
		locals.supabase,
		worksheet.id,
		requestedWorksheetVersionId(url)
	);

	try {
		return Response.json(await listWorksheetTracks(locals.supabase, worksheet.id, version.id));
	} catch (e) {
		logger.error('Déclinaisons illisibles :', e);
		throw error(500, 'Impossible de charger les déclinaisons de la fiche');
	}
};

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const parsed = createWorksheetTrackSchema.safeParse(await request.json().catch(() => null));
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
		result = await createWorksheetTrack(locals.supabase, worksheet.id, parsed.data.name);
	} catch (e) {
		logger.error('Déclinaison non créée :', e);
		throw error(500, 'Impossible d’ajouter la déclinaison');
	}
	if (result.ok) return Response.json({ track: result.track }, { status: 201 });
	throw error(
		result.reason === 'not_found' ? 404 : 409,
		trackRefusalMessage(result.reason, result.assignments)
	);
};
