import { throwServerError } from '#lib/server/utils/error-handler.ts';
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { classStudentsQuerySchema } from '#lib/server/validation/admin.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { activeClassIds } from '#lib/server/admin-user-classes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/class-students/+server');

/**
 * GET /api/admin/class-students
 *
 * Fetches all students in a specific class (admin-only endpoint).
 *
 * FEATURES:
 * - Returns students with their profile data and school information
 * - Includes class_ids array for frontend use
 *
 * SECURITY:
 * - Verifies user is authenticated
 * - Verifies user is an admin (no teacher ownership check)
 *
 * QUERY PARAMETERS:
 * - class_id: UUID of the class to filter students (optional but typically required)
 *
 * RETURNS:
 * Object with users array: { users: [...] }
 * Each user has: id, firstname, lastname, email, role, status, avatar_url, schools, class_members, class_ids
 * (`status` : la fiche ne montre « Réinitialiser le mot de passe » qu'à un élève approuvé, V320)
 *
 * @example
 * fetch('/api/admin/class-students?class_id=abc-123')
 *   .then(res => res.json())
 *   .then(data => {
 *     console.log('Students:', data.users);
 *   });
 */
export const GET: RequestHandler = async ({ url, locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged reads run via the
	// returned admin-context client so RLS attributes them to the admin.
	const { supabase } = await requireAdmin(locals);

	// ✅ SECURITY: Validate query parameters with Zod
	const validation = classStudentsQuerySchema.safeParse({
		class_id: url.searchParams.get('class_id')
	});

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { class_id: classId } = validation.data;

	if (!classId) {
		// Return empty array if no class_id provided
		return Response.json({ users: [] });
	}

	try {
		// Query class_members table and join with profiles
		// Filter for students only (role = 'student')
		const { data: members, error: queryError } = await supabase
			.from('class_members')
			.select(
				`
				student_id,
				profiles!class_members_student_id_fkey (
					id,
					firstname,
					lastname,
					full_name,
					email,
					avatar_url,
					role,
					status,
					school_id,
					is_test,
					schools (name),
					class_members (class_id, status)
				)
			`
			)
			.eq('class_id', classId)
			.eq('status', 'active');

		if (queryError) {
			throwServerError(
				'api/admin/class-students',
				queryError,
				'Impossible de charger les élèves de la classe'
			);
		}

		// Transform the nested structure to flat user objects
		const users = (members || [])
			.map((member) => {
				const profile = Array.isArray(member.profiles) ? member.profiles[0] : member.profiles;
				if (!profile) return null;

				// Only include students (admin endpoint may have joined other roles)
				if (profile.role !== 'student') return null;

				return {
					...profile,
					// Classes d'aujourd'hui : une classe quittée garde son inscription, archivée
					class_ids: activeClassIds(profile.class_members)
				};
			})
			.filter((user) => user !== null)
			.sort((a, b) => (a?.firstname || '').localeCompare(b?.firstname || '')); // Sort alphabetically

		return Response.json({ users });
	} catch (err) {
		logger.error('[GET /api/admin/class-students] Error:', err);

		// Re-throw SvelteKit errors (they have proper status codes)
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		// Generic error for unexpected issues
		throw error(500, 'Une erreur inattendue s’est produite');
	}
};
