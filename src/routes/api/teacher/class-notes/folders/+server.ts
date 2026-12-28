/**
 * GET /api/teacher/class-notes/folders              - dossiers partagés, pas encore associés
 * GET /api/teacher/class-notes/folders?folderId=…    - contenu d'un dossier, avant de l'associer
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	driveIdSchema,
	listFolderNotes,
	listSharedNoteFolders,
	notesRobotEmail
} from '#lib/server/class-notes/drive.ts';
import { readOtherClassFolders } from '#lib/server/class-notes/notes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/class-notes/folders/+server');

export const GET: RequestHandler = async ({ locals, url }) => {
	await requireRole(locals, 'teacher');

	const requested = url.searchParams.get('folderId');
	if (requested !== null) {
		const folderId = driveIdSchema.safeParse(requested);
		if (!folderId.success) error(400, 'Dossier invalide');
		try {
			// Même lecture qu'après l'association : un sous-dossier d'une autre classe n'y est pas.
			const others = await readOtherClassFolders(locals.supabase, null);
			return json({ notes: await listFolderNotes(folderId.data, others) });
		} catch (cause) {
			logger.error('Dossier illisible :', cause);
			error(503, 'Google Drive ne répond pas pour l’instant');
		}
	}

	const { data: linked, error: linkedError } = await locals.supabase
		.from('class_note_folders')
		.select('drive_folder_id');
	if (linkedError) {
		logger.error('Associations illisibles :', linkedError);
		error(500, 'Impossible de lire les dossiers déjà associés');
	}
	const taken = new Set(linked.map((row) => row.drive_folder_id));
	try {
		const folders = await listSharedNoteFolders();
		return json({
			robotEmail: notesRobotEmail(),
			folders: folders.filter((folder) => !taken.has(folder.id))
		});
	} catch (cause) {
		logger.error('Dossiers partagés illisibles :', cause);
		error(503, 'Google Drive ne répond pas pour l’instant');
	}
};
