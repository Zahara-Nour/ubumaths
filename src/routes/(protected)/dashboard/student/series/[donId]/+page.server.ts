/**
 * Ouvrir une série donnée (carte de « Mon travail »)
 *
 * La composition est relue au clic : une série modifiée depuis se joue dans sa nouvelle version.
 * Saisie, nombres neufs ; `don` dit à la page de fin quel travail est fait.
 */
import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import {
	FROM_PARAM,
	FROM_STUDENT_WORK,
	SERIES_ASSIGNMENT_PARAM
} from '#lib/navigation/return-links.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { resolveSeriesLaunch } from '#lib/server/series-launch.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'student');
	const assignmentId = validateUuidParam(params.donId);
	const { data, error: readError } = await locals.supabase
		.from('series_assignments')
		.select('series_id')
		.eq('id', assignmentId)
		.eq('student_id', user.id)
		.maybeSingle();
	if (readError) throw error(503, 'La série ne peut pas être lue pour l’instant : réessaie');
	if (!data) throw error(404, 'Cette série ne t’est plus donnée');

	const launch = await resolveSeriesLaunch(locals.supabase, data.series_id);
	if (launch.status === 'panne') {
		throw error(503, 'La série ne peut pas être lue pour l’instant : réessaie');
	}
	if (launch.status !== 'pret') throw error(404, 'Cette série n’a plus de question à te proposer');

	const extra = new URLSearchParams({
		[FROM_PARAM]: FROM_STUDENT_WORK,
		[SERIES_ASSIGNMENT_PARAM]: assignmentId
	});
	redirect(303, `${launch.href}&${extra.toString()}`);
};
