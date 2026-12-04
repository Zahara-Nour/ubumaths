/**
 * Résolution élève d'une référence « exercice de fiche ».
 *
 * Pendant du chemin professeur (`contenu/worksheets/exercice/[id]`), mais l'élève
 * n'atteint pas une fiche : il atteint une **distribution** de cette fiche
 * (`worksheet_assignments`). La traduction est donc double — jonction → fiche,
 * puis fiche → distribution qui le concerne.
 *
 * La sélection ne filtre pas sur l'élève : les RLS de `worksheet_assignments` ne
 * laissent déjà passer que ce qui lui est destiné. Filtrer ici en plus ferait
 * croire que c'est ce filtre qui protège, ce qui est faux.
 */

import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { resolve } from '$app/paths';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

/** Distributions examinées : une par classe de l'élève, plus les individuelles */
const MAX_CANDIDATES = 10;

const logger = createServerLogger(
	'(protected)/dashboard/student/worksheets/exercice/[id]/+page.server'
);

export const load: PageServerLoad = async ({ params, locals }) => {
	await requireRole(locals, 'student');

	const id = validateUuidParam(params.id, 'exercice de fiche');

	const { data: link, error: linkError } = await locals.supabase
		.from('worksheet_exercises')
		.select('worksheet_id, worksheet_version_id')
		.eq('id', id)
		.maybeSingle();

	if (linkError) {
		logger.error('[worksheet-exercise/élève] résolution impossible:', linkError);
		throw error(500, 'Erreur lors de la résolution de la référence');
	}

	if (!link) {
		throw error(404, 'Cet exercice ne fait plus partie de la fiche référencée');
	}

	// Plusieurs distributions de la même fiche sont possibles (une par classe, ou
	// une individuelle) : la plus récemment ouverte est celle dont on parle.
	const { data: candidates, error: assignmentError } = await locals.supabase
		.from('worksheet_assignments')
		.select('id')
		.eq('worksheet_id', link.worksheet_id)
		// Une distribution qui montre CETTE ligne : celle de sa version (ADR 0050)
		.eq('worksheet_version_id', link.worksheet_version_id)
		.eq('status', 'active')
		.order('available_from', { ascending: false, nullsFirst: false })
		.limit(MAX_CANDIDATES);

	if (assignmentError) {
		logger.error('[worksheet-exercise/élève] distribution introuvable:', assignmentError);
		throw error(500, 'Erreur lors de la résolution de la référence');
	}

	// …et dont la déclinaison contient la ligne (ADR 0050, B10) : deux distributions de la même
	// version peuvent viser deux déclinaisons ; la ligne réservée à l'une n'est pas sur l'autre copie
	let assignment: { id: string } | null = null;
	for (const candidate of candidates ?? []) {
		const { data: inCopy, error: copyError } = await locals.supabase.rpc(
			'student_can_report_worksheet_line',
			{ p_assignment_id: candidate.id, p_line_id: id }
		);
		if (copyError) {
			logger.error('[worksheet-exercise/élève] copie illisible:', copyError);
			throw error(500, 'Erreur lors de la résolution de la référence');
		}
		if (inCopy === true) {
			assignment = candidate;
			break;
		}
	}

	// La fiche existe, mais elle ne lui a pas été distribuée : le dire plutôt que
	// de renvoyer vers une liste où il la chercherait en vain.
	if (!assignment) {
		throw error(404, "Cette fiche n'a pas encore été distribuée");
	}

	redirect(
		303,
		resolve('/(protected)/dashboard/student/worksheets/[assignmentId]', {
			assignmentId: assignment.id
		})
	);
};
