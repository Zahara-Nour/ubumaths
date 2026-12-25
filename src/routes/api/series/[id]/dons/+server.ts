/**
 * /api/series/[id]/dons — donner sa série à des élèves choisis (chantier `donner-serie`)
 *
 * GET  : les élèves proposés, et ceux qui ont déjà la série avec leur résultat.
 * POST : donne la série ; prévient les élèves qui ne l'avaient pas.
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { notifySeriesGiven } from '#lib/server/auto-notifications.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	getSeriesAssignments,
	giveSeries,
	giveSeriesSchema
} from '#lib/server/series-assignments.ts';
import { SeriesError } from '#lib/server/series.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'teacher');
	const seriesId = validateUuidParam(params.id);
	try {
		return Response.json(await getSeriesAssignments(locals.supabase, user.id, seriesId));
	} catch (e) {
		if (e instanceof SeriesError) throw error(e.status, e.message);
		throw e;
	}
};

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const seriesId = validateUuidParam(params.id);
	const body = giveSeriesSchema.safeParse(await request.json().catch(() => null));
	if (!body.success) throw error(400, body.error.issues[0].message);

	try {
		const { title, givenTo, alreadyGiven } = await giveSeries(
			locals.supabase,
			user.id,
			seriesId,
			body.data
		);
		if (givenTo.length > 0) {
			await notifySeriesGiven({
				seriesTitle: title,
				teacherName:
					`${profile.firstname ?? ''} ${profile.lastname ?? ''}`.trim() || 'Ton professeur',
				studentIds: givenTo
			});
		}
		return Response.json({ given: givenTo.length, alreadyGiven }, { status: 201 });
	} catch (e) {
		if (e instanceof SeriesError) throw error(e.status, e.message);
		throw e;
	}
};
