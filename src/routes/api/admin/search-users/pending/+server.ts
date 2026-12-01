/**
 * Pending Users API Endpoint
 * ==========================
 *
 * GET /api/admin/search-users/pending
 *
 * Returns all users with status='pending' awaiting approval.
 * Security: Admin and Teacher roles only
 *
 * @module api/admin/search-users/pending
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { activeClassIds } from '#lib/server/admin-user-classes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/search-users/pending/+server');

export const GET: RequestHandler = async ({ locals }) => {
	// Allow admin and teacher roles
	await requireRoles(locals, ['admin', 'teacher']);

	const { supabase } = locals;

	try {
		// Fetch all pending users with school relation
		const { data: users, error: fetchError } = await supabase
			.from('profiles')
			.select(
				`
				*,
				schools (name),
				class_members (class_id, status)
			`
			)
			.eq('status', 'pending')
			.order('created_at', { ascending: false });

		if (fetchError) {
			logger.error('Error fetching pending users:', fetchError);
			throw error(500, 'Impossible de charger les comptes en attente');
		}

		// Classes d'aujourd'hui : une classe quittée garde son inscription, archivée
		const usersWithClasses = (users || []).map((user) => ({
			...user,
			class_ids: activeClassIds(user.class_members)
		}));

		return Response.json({ users: usersWithClasses });
	} catch (err) {
		logger.error('Error in GET /api/admin/search-users/pending:', err);

		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Une erreur inattendue s’est produite');
	}
};
