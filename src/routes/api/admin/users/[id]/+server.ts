/**
 * Admin User Profile API by ID
 * ==============================
 *
 * Endpoints:
 * - PATCH: Update user profile fields (partial update for inline editing)
 *
 * Security: Admin only
 * Validation: Zod (all inputs validated, see updateUserFieldsSchema)
 *
 * @module api/admin/users/[id]
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { updateUserFieldsSchema } from '#lib/server/validation/admin.ts';
import type { Database } from '#lib/types/database.ts';
import type { TablesUpdate } from '#lib/types/database.ts';
import { activeClassIds } from '#lib/server/admin-user-classes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/users/[id]/+server');

type Profile = Database['public']['Tables']['profiles']['Row'];
type ExtendedProfile = Profile & {
	schools?: { name: string } | null;
	class_members?: { class_id: string; status: string }[];
	class_ids?: string[];
};

/**
 * PATCH /api/admin/users/[id]
 *
 * Update user profile fields (partial update)
 * Used by admin dashboard inline editing feature
 *
 * Request body: Partial user profile fields (at least one field required)
 * {
 *   firstname?: string | null,
 *   lastname?: string | null,
 *   role?: 'admin' | 'teacher' | 'student',
 *   school_id?: string | null,  // UUID
 *   is_test?: boolean
 * }
 * Le courriel ne se modifie pas ici : le schéma l'ignore.
 *
 * Response: 200 with updated full profile including relations
 * {
 *   success: boolean,
 *   profile: ExtendedProfile
 * }
 *
 * Errors:
 *   - 400: Validation error or no fields provided
 *   - 401: Not authenticated
 *   - 403: Not admin
 *   - 404: User not found
 *   - 500: Server error
 */
export const PATCH: RequestHandler = async ({ request, locals, params }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged ops run via the
	// returned admin-context client so RLS + audit attribute them to the admin.
	const { supabase } = await requireAdmin(locals);
	const userId = params.id;

	// Validate UUID format for userId
	const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
	if (!uuidRegex.test(userId)) {
		throw error(400, 'Identifiant d’utilisateur invalide');
	}

	try {
		// ✅ SECURITY: Input validation with Zod
		const body = await request.json();
		const validation = updateUserFieldsSchema.safeParse(body);

		if (!validation.success) {
			throw error(400, validation.error.issues[0].message);
		}

		const data = validation.data;

		// 1. Check if user exists
		const { data: existing, error: checkError } = await supabase
			.from('profiles')
			.select('id')
			.eq('id', userId)
			.maybeSingle();

		if (checkError) {
			logger.error('Error checking user existence:', checkError);
			throw error(500, 'Impossible de vérifier le compte');
		}

		if (!existing) {
			throw error(404, 'Utilisateur introuvable');
		}

		// Single-teacher invariant: never promote another account to teacher.
		// (Belt-and-suspenders with the DB trigger trg_enforce_single_teacher.)
		if (data.role === 'teacher') {
			const { data: currentTeacher, error: currentTeacherError } = await supabase
				.from('profiles')
				.select('id')
				.eq('role', 'teacher')
				.maybeSingle();

			// PGRST116 = la ligne n'existe pas, ce que la suite traite déjà. Une AUTRE
			// panne prenait le même visage et faisait conclure « rien ici », donc créer
			// par-dessus ce qu'on n'avait simplement pas su lire.
			if (currentTeacherError && currentTeacherError.code !== 'PGRST116') {
				logger.error('Lecture impossible :', currentTeacherError);
				throw error(500, 'Impossible de vérifier l’état actuel');
			}
			if (currentTeacher && currentTeacher.id !== userId) {
				throw error(400, 'Un seul professeur est autorisé : impossible de promouvoir ce compte.');
			}
		}

		// 2. Build update object (only include provided fields)
		const updateData: TablesUpdate<'profiles'> = {};

		if (data.firstname !== undefined) updateData.firstname = data.firstname;
		if (data.lastname !== undefined) updateData.lastname = data.lastname;
		if (data.role !== undefined) updateData.role = data.role;
		if (data.school_id !== undefined) updateData.school_id = data.school_id;
		if (data.is_test !== undefined) updateData.is_test = data.is_test;

		// Always update timestamp
		updateData.updated_at = new Date().toISOString();

		logger.info('🔧 [API] Updating user:', {
			userId,
			receivedData: data,
			updateData
		});

		// 3. Update profile
		const { error: updateError } = await supabase
			.from('profiles')
			.update(updateData)
			.eq('id', userId);

		if (updateError) {
			logger.error('❌ [API] Error updating profile:', updateError);
			// Single-teacher invariant enforced at DB level (trigger raises check_violation).
			if (updateError.code === '23514' || /mono-professeur/i.test(updateError.message)) {
				throw error(400, 'Un seul professeur est autorisé.');
			}
			throw error(500, 'Impossible de modifier le profil');
		}

		logger.info('✅ [API] Profile updated successfully');

		// 4. Fetch updated profile with relations (schools + class_members)
		const { data: updatedProfile, error: fetchError } = await supabase
			.from('profiles')
			.select(
				`
				*,
				schools (name),
				class_members (class_id, status)
			`
			)
			.eq('id', userId)
			.single();

		if (fetchError) {
			logger.error('❌ [API] Error fetching updated profile:', fetchError);
			throw error(500, 'Impossible de recharger le profil');
		}

		logger.info('📥 [API] Fetched updated profile:', {
			school_id: updatedProfile?.school_id,
			schools: updatedProfile?.schools
		});

		// 5. Transform response to match ExtendedProfile type
		const extendedProfile: ExtendedProfile = {
			...updatedProfile,
			// Classes d'aujourd'hui : une classe quittée garde son inscription, archivée
			class_ids: activeClassIds(updatedProfile.class_members)
		};

		// 6. Return success response
		return Response.json({
			success: true,
			profile: extendedProfile
		});
	} catch (err) {
		logger.error('Error in PATCH /api/admin/users/[id]:', err);

		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		// Catch-all for unexpected errors
		throw error(500, 'Une erreur inattendue s’est produite');
	}
};
