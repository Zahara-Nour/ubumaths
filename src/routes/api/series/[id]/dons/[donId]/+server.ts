/**
 * DELETE /api/series/[id]/dons/[donId] — retirer une série donnée à un élève
 *
 * Ses passages partent avec elle (redonnée, elle repart de zéro) ; ses réponses restent.
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { withdrawSeries } from '#lib/server/series-assignments.ts';
import { SeriesError } from '#lib/server/series.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';

export const DELETE: RequestHandler = async ({ locals, params }) => {
	await requireRole(locals, 'teacher');
	const seriesId = validateUuidParam(params.id);
	const assignmentId = validateUuidParam(params.donId);
	try {
		await withdrawSeries(locals.supabase, seriesId, assignmentId);
		return new Response(null, { status: 204 });
	} catch (e) {
		if (e instanceof SeriesError) throw error(e.status, e.message);
		throw e;
	}
};
