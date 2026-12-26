/**
 * Page Server: /python-notebook/[id]/present
 *
 * Loads the notebook for the presentation mode (full-screen, cell-by-cell).
 * Permissions mirror the editor route — owner-teacher or shared-class student.
 * The presentation route is always read-only on the notebook content itself
 * (cells can still be re-executed and checkpoints clicked, but edits go
 * through the editor route).
 */

import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { isForeignStudentNotebook } from '#lib/utils/notebook-foreign-content.ts';
import { findStudentCopy, readAssignmentAccess } from '#lib/server/python/notebook-student-copy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/python-notebook/[id]/present/+page.server');

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = locals;

	if (!user || !profile) {
		throw error(401, 'Non autorisé - Authentification requise');
	}

	const idValidation = uuidSchema.safeParse(params.id);
	if (!idValidation.success) {
		throw error(400, 'ID de notebook invalide');
	}
	const notebookId = idValidation.data;

	const { data: notebook, error: queryError } = await locals.supabase
		.from('python_notebooks')
		.select(
			`
				id,
				title,
				description,
				content,
				author_id,
				is_public,
				created_at,
				updated_at,
				profiles!python_notebooks_author_id_fkey (
					firstname,
					lastname,
					role
				)
			`
		)
		.eq('id', notebookId)
		.single();

	if (queryError) {
		if (queryError.code === 'PGRST116') throw error(404, 'Notebook introuvable');
		logger.error('Error loading notebook for presentation:', queryError);
		throw error(500, 'Erreur lors du chargement du notebook');
	}
	if (!notebook) throw error(404, 'Notebook introuvable');

	// Same access rules as the editor route: owner, public+teacher, or assigned student.
	const isOwner = notebook.author_id === user.id;
	const isPublicAndTeacher = notebook.is_public && profile.role === 'teacher';
	let isAssigned = false;

	let isReadonly = false;
	if (profile.role === 'student') {
		try {
			const access = await readAssignmentAccess(locals.supabase, notebookId);
			isAssigned = access.assigned;
			isReadonly = access.readonly;
		} catch (accessError) {
			logger.error('Contrôle d’accès impossible :', accessError);
			throw error(500, 'Impossible de vérifier l’accès');
		}
	}

	if (!isOwner && !isPublicAndTeacher && !isAssigned) {
		throw error(403, 'Accès interdit à ce notebook');
	}

	// Carnet d'élève lu par un autre : rendu restreint, exécution interdite
	// (décision de David, 2026-10-04 ; cf. `notebook-foreign-content.ts`)
	// V265 : l'élève qui a sa copie d'un carnet assigné non verrouillé la
	// présente, elle, pas le carnet du prof. Lecture seule : sans copie, il voit
	// le carnet du prof (la copie se crée depuis l'éditeur).
	if (profile.role === 'student' && isAssigned && !isReadonly && !isOwner) {
		let copyId: string | null;
		try {
			copyId = await findStudentCopy(locals.supabase, user.id, notebookId);
		} catch (copyError) {
			logger.error('Recherche de la copie de l’élève impossible :', copyError);
			throw error(500, 'Erreur lors du chargement du notebook');
		}
		if (copyId) throw redirect(303, `/python-notebook/${copyId}/present`);
	}

	const foreignStudentNotebook = isForeignStudentNotebook({
		isOwner,
		viewerRole: profile.role,
		authorRole: notebook.profiles?.role
	});

	return {
		notebook,
		isOwner,
		foreignStudentNotebook,
		userRole: profile.role
	};
};
