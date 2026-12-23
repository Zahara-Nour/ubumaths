/**
 * Rejouer la question d'un signalement (admin) : même tirage, avec la réponse de l'élève.
 *
 * SECURITY : `requireAdmin` avant toute lecture ; le modèle caché d'un contrôle ou d'un jeu n'est
 * cherché qu'ensuite (`bug-report-work.ts`).
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { PageServerLoad } from './$types';
import type { BugReportSessionContext } from '#lib/types/bug-reports.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { attachReportWork, replayReportWork } from '#lib/server/bug-report-work.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/admin/bug-reports/[reportId]/rejouer');

const questionSchema = z.coerce.number().int().min(0).max(100).default(0);

export const load: PageServerLoad = async ({ locals, params, url }) => {
	const { supabase } = await requireAdmin(locals);
	const reportId = validateUuidParam(params.reportId);
	const question = questionSchema.safeParse(url.searchParams.get('question') ?? undefined);
	if (!question.success) throw error(400, 'Question invalide');

	const { data: report, error: queryError } = await supabase
		.from('bug_reports')
		.select('id, title, user_id, created_at, session_context')
		.eq('id', reportId)
		.maybeSingle();
	if (queryError) {
		logger.error('Signalement illisible :', queryError);
		throw error(500, 'Impossible de charger le signalement');
	}
	if (!report) throw error(404, 'Signalement introuvable');

	await attachReportWork([report]);
	const context = report.session_context as unknown as BugReportSessionContext | null;
	const work = context?.work?.[question.data];
	if (!work || work.kind !== 'question') {
		throw error(404, 'Ce signalement ne porte pas cette question');
	}

	return {
		reportId,
		title: report.title,
		work,
		replay: await replayReportWork(supabase, report, work)
	};
};
