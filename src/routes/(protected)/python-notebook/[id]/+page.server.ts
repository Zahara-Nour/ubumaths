/**
 * Page Server: /python-notebook/[id]
 * Load single Python notebook with full content
 */

import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { isForeignStudentNotebook } from '#lib/utils/notebook-foreign-content.ts';
import { findStudentCopy, readAssignmentAccess } from '#lib/server/python/notebook-student-copy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/python-notebook/[id]/+page.server');

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user, profile } = locals;

	if (!user || !profile) {
		throw error(401, 'Non autorisé - Authentification requise');
	}

	// Validate notebook ID
	const idValidation = uuidSchema.safeParse(params.id);
	if (!idValidation.success) {
		throw error(400, 'ID de notebook invalide');
	}

	const notebookId = idValidation.data;

	// Fetch notebook with author info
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
			source_notebook_id,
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
		if (queryError.code === 'PGRST116') {
			throw error(404, 'Notebook introuvable');
		}
		logger.error('Error loading notebook:', queryError);
		throw error(500, 'Erreur lors du chargement du notebook');
	}

	if (!notebook) {
		throw error(404, 'Notebook introuvable');
	}

	// Check access permissions
	const isOwner = notebook.author_id === user.id;
	const isPublicAndTeacher = notebook.is_public && profile.role === 'teacher';

	// Check if student has it assigned
	let isAssigned = false;
	let isReadonly = false;
	if (profile.role === 'student') {
		// Contrôle d'accès : rester fermé est le bon repli, mais un refus dû à une
		// panne doit se distinguer d'un refus mérité.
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

	// V265 (décisions de David, 2026-12-18) : assignation non verrouillée →
	// l'élève travaille dans SA copie. Ce `load` ne fait que LIRE : il tourne
	// aussi au préchargement d'un lien survolé (`data-sveltekit-preload-data`).
	// Copie absente : la page la demande par POST (`…/student-copy`).
	let needsStudentCopy = false;
	if (profile.role === 'student' && isAssigned && !isReadonly && !isOwner) {
		let copyId: string | null;
		try {
			copyId = await findStudentCopy(locals.supabase, user.id, notebookId);
		} catch (copyError) {
			logger.error('Recherche de la copie de l’élève impossible :', copyError);
			throw error(500, 'Impossible d’ouvrir ta copie de ce carnet');
		}
		if (copyId) throw redirect(303, `/python-notebook/${copyId}`);
		needsStudentCopy = true;
	}

	// Carnet d'élève lu par un autre : rendu restreint, exécution interdite
	// (décision de David, 2026-10-04 ; cf. `notebook-foreign-content.ts`)
	const foreignStudentNotebook = isForeignStudentNotebook({
		isOwner,
		viewerRole: profile.role,
		authorRole: notebook.profiles?.role
	});

	// Determine access level
	const canEdit = isOwner;
	const readonly = !canEdit || isReadonly;

	// Copie d'élève ouverte par son élève : ses vérifications s'enregistrent
	// sous le carnet d'origine (suivi du prof). Jamais pour un autre lecteur :
	// il verrait les vérifications de tous les élèves sur le carnet d'origine.
	const isStudentCopy = isOwner && notebook.source_notebook_id !== null;
	const checkpointNotebookId = isStudentCopy ? notebook.source_notebook_id : null;

	return {
		notebook,
		canEdit,
		readonly,
		isOwner,
		foreignStudentNotebook,
		userRole: profile.role,
		isStudentCopy,
		checkpointNotebookId,
		needsStudentCopy
	};
};
