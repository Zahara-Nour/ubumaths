/**
 * POST /api/series/dons/[donId]/passages — l'élève a terminé une série donnée
 *
 * Le navigateur a corrigé (ADR 0001) : le résultat est une indication pour le prof, pas une note.
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { recordSeriesRun, seriesRunSchema } from '#lib/server/series-assignments.ts';
import { SeriesError } from '#lib/server/series.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user } = await requireRole(locals, 'student');
	const assignmentId = validateUuidParam(params.donId);
	const body = seriesRunSchema.safeParse(await request.json().catch(() => null));
	if (!body.success) throw error(400, 'Résultat de série invalide');
	try {
		await recordSeriesRun(
			locals.supabase,
			createServiceRoleClient(),
			user.id,
			assignmentId,
			body.data
		);
		return Response.json({ recorded: true }, { status: 201 });
	} catch (e) {
		if (e instanceof SeriesError) throw error(e.status, e.message);
		throw e;
	}
};
