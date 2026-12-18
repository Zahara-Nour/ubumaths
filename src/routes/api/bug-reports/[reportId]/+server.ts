/**
 * Bug Report Detail API
 * ======================
 *
 * GET   /api/bug-reports/[reportId] - Get report details
 * PATCH /api/bug-reports/[reportId] - Update report (user: pending only, admin: all)
 * DELETE /api/bug-reports/[reportId] - Delete report (admin only)
 *
 * AUTH: Authenticated users (own reports) or admin
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import {
	updateBugReportUserSchema,
	updateBugReportAdminSchema
} from '#lib/server/validation/bug-reports.ts';
import { z } from 'zod';
import type { TablesUpdate } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { deleteBugReportWithScreenshot } from '#lib/server/bug-report-screenshots.ts';

const logger = createServerLogger('api/bug-reports/[reportId]/+server');

const reportIdSchema = z.string().uuid('ID de rapport invalide');

// =============================================================================
// GET /api/bug-reports/[reportId] - Get report details
// =============================================================================

export const GET: RequestHandler = async ({ params, locals }) => {
	const { user, profile } = await requireAuth(locals);
	const isAdmin = profile.role === 'admin';

	// Validate report ID
	const idValidation = reportIdSchema.safeParse(params.reportId);
	if (!idValidation.success) {
		throw error(400, idValidation.error.issues[0].message);
	}

	try {
		const { data: report, error: queryError } = await locals.supabase
			.from('bug_reports')
			.select(
				`
				*,
				author:profiles!bug_reports_user_id_fkey (
					id,
					full_name,
					email,
					role
				),
				resolver:profiles!bug_reports_resolved_by_fkey (
					id,
					full_name
				)
			`
			)
			.eq('id', params.reportId)
			.single();

		if (queryError) {
			if (queryError.code === 'PGRST116') {
				throw error(404, 'Rapport non trouvé');
			}
			logger.error('[API] Error fetching bug report:', queryError);
			throw error(500, 'Erreur lors de la récupération du rapport');
		}

		// Check access: user can only see their own reports (RLS handles this, but double-check)
		if (!isAdmin && report.user_id !== user.id) {
			throw error(403, 'Accès non autorisé');
		}

		return Response.json({ report });
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in GET /api/bug-reports/[reportId]:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};

// =============================================================================
// PATCH /api/bug-reports/[reportId] - Update report
// =============================================================================

export const PATCH: RequestHandler = async ({ params, request, locals }) => {
	const { user, profile } = await requireAuth(locals);
	const isAdmin = profile.role === 'admin';

	// Validate report ID
	const idValidation = reportIdSchema.safeParse(params.reportId);
	if (!idValidation.success) {
		throw error(400, idValidation.error.issues[0].message);
	}

	// Corps illisible → 400 avant toute lecture de la base (une SyntaxError rendait 500)
	const body: unknown = await request.json().catch(() => null);
	if (body === null) {
		throw error(400, 'Corps de requête invalide');
	}

	try {
		// First, fetch the current report to check ownership and status
		const { data: existingReport, error: fetchError } = await locals.supabase
			.from('bug_reports')
			.select('id, user_id, status')
			.eq('id', params.reportId)
			.single();

		if (fetchError) {
			if (fetchError.code === 'PGRST116') {
				throw error(404, 'Rapport non trouvé');
			}
			throw error(500, 'Erreur lors de la récupération du rapport');
		}

		// Determine which schema to use based on role
		if (isAdmin) {
			// Admin can update status and resolution notes
			const validation = updateBugReportAdminSchema.safeParse(body);
			if (!validation.success) {
				throw error(400, validation.error.issues[0].message);
			}

			// Le type généré décrit exactement les colonnes acceptées ; un
			// `Record<string, unknown>` laissait passer n'importe quel nom de champ.
			const updateData: TablesUpdate<'bug_reports'> = {};

			if (validation.data.status !== undefined) {
				updateData.status = validation.data.status;

				// Résolu : qui et quand. Rouvert (tout autre statut) : la résolution
				// passée s'efface, sinon un rapport en attente garderait un nom de
				// résolveur (écart L125).
				if (['resolved', 'wont_fix', 'duplicate'].includes(validation.data.status)) {
					updateData.resolved_by = user.id;
					updateData.resolved_at = new Date().toISOString();
				} else {
					updateData.resolved_by = null;
					updateData.resolved_at = null;
				}
			}

			if (validation.data.resolutionNotes !== undefined) {
				updateData.resolution_notes = validation.data.resolutionNotes;
			}

			const { data: updatedReport, error: updateError } = await locals.supabase
				.from('bug_reports')
				.update(updateData)
				.eq('id', params.reportId)
				.select()
				.single();

			if (updateError) {
				logger.error('[API] Error updating bug report:', updateError);
				throw error(500, 'Erreur lors de la mise à jour du rapport');
			}

			return Response.json({ success: true, report: updatedReport });
		} else {
			// User can only update their own pending reports
			if (existingReport.user_id !== user.id) {
				throw error(403, 'Accès non autorisé');
			}

			if (existingReport.status !== 'pending') {
				throw error(400, 'Seuls les rapports en attente peuvent être modifiés');
			}

			const validation = updateBugReportUserSchema.safeParse(body);
			if (!validation.success) {
				throw error(400, validation.error.issues[0].message);
			}

			// Le type généré décrit exactement les colonnes acceptées ; un
			// `Record<string, unknown>` laissait passer n'importe quel nom de champ.
			const updateData: TablesUpdate<'bug_reports'> = {};

			if (validation.data.title !== undefined) {
				updateData.title = validation.data.title;
			}

			if (validation.data.description !== undefined) {
				updateData.description = validation.data.description;
			}

			const { data: updatedReport, error: updateError } = await locals.supabase
				.from('bug_reports')
				.update(updateData)
				.eq('id', params.reportId)
				.select()
				.single();

			if (updateError) {
				logger.error('[API] Error updating bug report:', updateError);
				throw error(500, 'Erreur lors de la mise à jour du rapport');
			}

			return Response.json({ success: true, report: updatedReport });
		}
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in PATCH /api/bug-reports/[reportId]:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};

// =============================================================================
// DELETE /api/bug-reports/[reportId] - Delete report (admin only)
// =============================================================================

export const DELETE: RequestHandler = async ({ params, locals }) => {
	const { profile } = await requireAuth(locals);

	if (profile.role !== 'admin') {
		throw error(403, 'Seuls les administrateurs peuvent supprimer des rapports');
	}

	// Validate report ID
	const idValidation = reportIdSchema.safeParse(params.reportId);
	if (!idValidation.success) {
		throw error(400, idValidation.error.issues[0].message);
	}

	try {
		// La capture d'écran part avec le rapport, et avant lui (écart T25).
		const outcome = await deleteBugReportWithScreenshot(locals.supabase, idValidation.data);

		if (outcome === 'screenshot_failed') {
			throw error(500, 'Suppression impossible : la capture n’a pas pu être effacée');
		}
		if (outcome === 'delete_failed') {
			throw error(500, 'Erreur lors de la suppression du rapport');
		}
		if (outcome === 'not_found') {
			throw error(404, 'Rapport non trouvé : rien n’a été supprimé');
		}

		return Response.json({ success: true });
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in DELETE /api/bug-reports/[reportId]:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};
