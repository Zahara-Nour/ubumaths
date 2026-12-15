/**
 * API Route: /api/worksheets/[id]/versions — versions d'une fiche (ADR 0050)
 * GET  - les versions, chacune avec ses affectations et ses signalements
 * POST - « Nouvelle version » : recopie de la dernière, en préparation, note facultative ;
 *        refusée (409) tant que la dernière est en préparation (Q10)
 *
 * Auteur de la fiche, ou admin de son école (la RLS de `worksheet_versions` le tient aussi).
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createWorksheetVersionSchema } from '#lib/server/validation/worksheet-versions.ts';
import {
	createWorksheetVersion,
	listWorksheetVersions,
	requireWorksheetVersionsAccess
} from '#lib/server/worksheets/worksheet-versions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/versions/+server');

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	try {
		return Response.json({ versions: await listWorksheetVersions(locals.supabase, worksheet.id) });
	} catch (e) {
		logger.error('Versions de fiche illisibles :', e);
		throw error(500, 'Impossible de charger les versions de la fiche');
	}
};

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const parsed = createWorksheetVersionSchema.safeParse(await request.json().catch(() => null));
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

	let result;
	try {
		result = await createWorksheetVersion(locals.supabase, worksheet.id, parsed.data.note ?? null);
	} catch (e) {
		logger.error('Version de fiche non créée :', e);
		throw error(500, 'Impossible de créer la nouvelle version');
	}
	if (result.created) return Response.json({ version: result.version }, { status: 201 });
	if (result.reason === 'preparing') {
		throw error(
			409,
			`La v${result.number} est encore en préparation : marquez-la prête avant d’en créer une autre.`
		);
	}
	throw error(404, 'Fiche introuvable');
};
