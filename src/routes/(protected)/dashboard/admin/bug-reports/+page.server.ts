/**
 * Admin Bug Reports Page - Server Load
 *
 * Load all bug reports with filtering support.
 * Only accessible to admins.
 */

import type { PageServerLoad } from './$types';
import type { BugReportWithAuthor } from '#lib/types/bug-reports.ts';
import { signBugReportScreenshots } from '#lib/server/bug-report-screenshots.ts';
import { attachReportErrors } from '#lib/server/bug-report-errors.ts';
import { attachReportWork } from '#lib/server/bug-report-work.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { error } from '@sveltejs/kit';
import { createServerLogger } from '#lib/utils/logger.ts';
import { adminBugReportsFiltersSchema } from '#lib/server/validation/bug-reports.ts';

const logger = createServerLogger('(protected)/dashboard/admin/bug-reports/+page.server');

export const load: PageServerLoad = async ({ locals, url }) => {
	// Admin gate (admin login OR step-up elevation)
	const { supabase } = await requireAdmin(locals);

	// Filtres de l'adresse : vide = pas de filtre ; valeur inconnue = 400
	const parsed = adminBugReportsFiltersSchema.safeParse({
		status: url.searchParams.get('status') || undefined,
		category: url.searchParams.get('category') || undefined,
		severity: url.searchParams.get('severity') || undefined
	});
	if (!parsed.success) {
		throw error(400, 'Filtres invalides');
	}
	const { status, category, severity } = parsed.data;

	// Fetch all bug reports with author info
	let query = supabase
		.from('bug_reports')
		.select(
			`
			*,
			author:profiles!bug_reports_user_id_fkey(id, full_name, email, role),
			resolver:profiles!bug_reports_resolved_by_fkey(id, full_name)
		`
		)
		.order('created_at', { ascending: false });

	if (status) {
		query = query.eq('status', status);
	}
	if (category) {
		query = query.eq('category', category);
	}
	if (severity) {
		query = query.eq('severity', severity);
	}

	const { data: reports, error: queryError } = await query;

	if (queryError) {
		logger.error('Error fetching bug reports:', queryError);
		return {
			reports: [] as BugReportWithAuthor[],
			filters: { status, category, severity },
			stats: { total: 0, pending: 0, critical: 0, today: 0 }
		};
	}

	// Get stats
	const { data: allReports, error: allReportsError } = await supabase
		.from('bug_reports')
		.select('status, severity, created_at');

	if (allReportsError) {
		logger.error('Lecture impossible :', allReportsError);
		throw error(500, 'Impossible de charger les données');
	}

	// Replace stored screenshot_url with fresh signed URLs (private bucket)
	await signBugReportScreenshots(supabase, (reports ?? []) as BugReportWithAuthor[]);

	// Erreurs de l'auteur avant le signalement : lues ici, réservées à l'admin.
	await attachReportErrors(supabase, reports ?? []);
	// Modèle d'une question de contrôle ou de jeu : retrouvé ici, jamais écrit dans le signalement.
	await attachReportWork(reports ?? []);

	const today = new Date();
	today.setHours(0, 0, 0, 0);

	const stats = {
		total: allReports?.length ?? 0,
		pending: allReports?.filter((r) => r.status === 'pending').length ?? 0,
		critical:
			allReports?.filter((r) => r.severity === 'critical' && r.status !== 'resolved').length ?? 0,
		today: allReports?.filter((r) => new Date(r.created_at) >= today).length ?? 0
	};

	return {
		reports: (reports ?? []) as BugReportWithAuthor[],
		filters: { status, category, severity },
		stats
	};
};
