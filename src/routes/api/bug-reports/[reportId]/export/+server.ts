/**
 * Bug Report Export API
 * ======================
 *
 * GET /api/bug-reports/[reportId]/export - Export bug report for Claude Code
 *
 * AUTH: Admin only (prof en mode administration compris, écart L178)
 *
 * Returns: Markdown formatted bug report optimized for Claude Code debugging
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { generateClaudeCodeExport } from '#lib/server/bug-report-export.ts';
import { attachReportErrors } from '#lib/server/bug-report-errors.ts';
import { attachReportWork } from '#lib/server/bug-report-work.ts';
import {
	signBugReportScreenshot,
	EXPORT_SIGNED_URL_TTL
} from '#lib/server/bug-report-screenshots.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/bug-reports/[reportId]/export/+server');

const reportIdSchema = z.string().uuid('ID de rapport invalide');

export const GET: RequestHandler = async ({ params, locals }) => {
	const { supabase } = await requireAdmin(locals);

	// Validate report ID
	const idValidation = reportIdSchema.safeParse(params.reportId);
	if (!idValidation.success) {
		throw error(400, idValidation.error.issues[0].message);
	}

	try {
		// Fetch the complete report with author info
		const { data: report, error: fetchError } = await supabase
			.from('bug_reports')
			.select(
				`
				*,
				author:profiles!bug_reports_user_id_fkey (
					id,
					full_name,
					email,
					role
				)
			`
			)
			.eq('id', params.reportId)
			.single();

		if (fetchError || !report) {
			if (fetchError?.code === 'PGRST116') {
				throw error(404, 'Rapport non trouvé');
			}
			logger.error('[API] Error fetching bug report for export:', fetchError);
			throw error(500, 'Erreur lors de la récupération du rapport');
		}

		// Sign the screenshot URL with a longer TTL so the exported markdown link
		// stays openable after download (private bucket).
		await signBugReportScreenshot(supabase, report, EXPORT_SIGNED_URL_TTL);

		// Erreurs de l'auteur avant le signalement : lues ici, réservées à l'admin.
		await attachReportErrors(supabase, [report]);
		// Modèle d'une question de contrôle ou de jeu : retrouvé ici, pour l'admin seul.
		await attachReportWork([report]);

		// Generate the export
		const exportData = generateClaudeCodeExport(report);

		// Return as downloadable markdown file
		return new Response(exportData.markdown, {
			status: 200,
			headers: {
				'Content-Type': 'text/markdown; charset=utf-8',
				'Content-Disposition': `attachment; filename="${exportData.filename}"`,
				'Cache-Control': 'no-cache'
			}
		});
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in GET /api/bug-reports/[reportId]/export:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};
