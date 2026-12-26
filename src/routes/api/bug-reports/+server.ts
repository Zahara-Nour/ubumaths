/**
 * Bug Reports API
 * ================
 *
 * GET  /api/bug-reports - List bug reports (user: own reports, admin: all)
 * POST /api/bug-reports - Create a new bug report
 *
 * AUTH: Authenticated users only
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { adminContext, requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import {
	createBugReportSchema,
	listBugReportsQuerySchema
} from '#lib/server/validation/bug-reports.ts';
import {
	BUG_REPORT_CATEGORY_LABELS,
	BUG_REPORT_CHOICES,
	type BugReportWithAuthor,
	type ListBugReportsResponse
} from '#lib/types/bug-reports.ts';
import { reportPageUrl } from '#lib/server/report-page-url.ts';
import { notifyAdminsOfNewBugReport } from '#lib/server/notifications.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/bug-reports/+server');

/** Titre composé : « Ça ne marche pas : Révisions » (le choix, puis la page). */
function composeTitle(
	category: keyof typeof BUG_REPORT_CATEGORY_LABELS,
	pageTitle: string | undefined,
	pageUrl: string | undefined
): string {
	const choice =
		BUG_REPORT_CHOICES.find((c) => c.category === category)?.label ??
		BUG_REPORT_CATEGORY_LABELS[category];
	const place = pageTitle || (pageUrl && new URL(pageUrl).pathname);
	return (place ? `${choice} : ${place}` : choice).slice(0, 200);
}

// =============================================================================
// GET /api/bug-reports - List bug reports
// =============================================================================

export const GET: RequestHandler = async ({ locals, url }) => {
	const { user } = await requireAuth(locals);
	// Admin ou prof en mode administration : tous les rapports, client admin (la RLS
	// réserve la lecture de tous les rapports à `is_admin()`, écart L178)
	const admin = adminContext(locals);
	const db = admin?.supabase ?? locals.supabase;

	// Validate query parameters
	const queryResult = listBugReportsQuerySchema.safeParse(
		Object.fromEntries(url.searchParams.entries())
	);
	if (!queryResult.success) {
		throw error(400, queryResult.error.issues[0].message);
	}

	const { status, category, severity, limit, offset } = queryResult.data;

	try {
		// Build query
		let query = db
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
			`,
				{ count: 'exact' }
			)
			.order('created_at', { ascending: false });

		// Users can only see their own reports (RLS enforces this too)
		if (!admin) {
			query = query.eq('user_id', user.id);
		}

		// Apply filters
		if (status) {
			query = query.eq('status', status);
		}
		if (category) {
			query = query.eq('category', category);
		}
		if (severity) {
			query = query.eq('severity', severity);
		}

		// Apply pagination
		query = query.range(offset, offset + limit - 1);

		const { data: reports, error: queryError, count } = await query;

		if (queryError) {
			logger.error('[API] Error fetching bug reports:', queryError);
			throw error(500, 'Erreur lors de la récupération des rapports');
		}

		const response: ListBugReportsResponse = {
			reports: (reports as BugReportWithAuthor[]) || [],
			total: count || 0,
			limit,
			offset
		};

		return Response.json(response);
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in GET /api/bug-reports:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};

// =============================================================================
// POST /api/bug-reports - Create a new bug report
// =============================================================================

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireAuth(locals);

	// Chaque signalement notifie les admins : 10 par heure et par compte suffisent,
	// et empêchent un élève d'inonder leurs notifications.
	await rateLimit(`bug-report:${user.id}`, 10, 60 * 60 * 1000);

	// Corps illisible → null, que Zod refuse (400), au lieu d'une SyntaxError (500)
	const body: unknown = await request.json().catch(() => null);
	const validation = createBugReportSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const data = validation.data;
	const pageUrl = reportPageUrl(data.pageUrl);
	const title = data.title ?? composeTitle(data.category, data.pageTitle, pageUrl);

	try {
		// Les erreurs du journal ne sont pas copiées ici : le signalement est relu
		// par son auteur, et ces erreurs sont réservées à l'admin, qui les voit
		// jointes à la lecture (`attachReportErrors`, décision du 2026-10-13).
		const enrichedContext = {
			...data.sessionContext,
			capturedAt: new Date().toISOString()
		};

		// Insert the bug report
		const { data: report, error: insertError } = await locals.supabase
			.from('bug_reports')
			.insert({
				user_id: user.id,
				category: data.category,
				severity: data.severity,
				title,
				description: data.description,
				page_url: pageUrl,
				user_agent: data.userAgent,
				viewport_size: data.viewportSize,
				session_context: enrichedContext,
				// screenshots are attached later via the dedicated upload endpoint
				auto_generated: data.autoGenerated
			})
			.select()
			.single();

		if (insertError) {
			logger.error('[API] Error creating bug report:', insertError);
			throw error(500, 'Erreur lors de la création du rapport');
		}

		// Notify admins of new report
		try {
			await notifyAdminsOfNewBugReport({
				reportId: report.id,
				userId: user.id,
				userName: profile.full_name || profile.email || 'Utilisateur',
				category: data.category,
				severity: data.severity,
				title
			});
		} catch (notifyError) {
			// Don't fail the request if notification fails
			logger.error('[API] Failed to notify admins:', notifyError);
		}

		return Response.json({ success: true, report }, { status: 201 });
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}
		logger.error('[API] Unexpected error in POST /api/bug-reports:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};
