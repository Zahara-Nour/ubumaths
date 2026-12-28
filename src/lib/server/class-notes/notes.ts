/**
 * Notes de cours d'une classe : qui lit quoi
 * ==========================================
 *
 * L'élève n'a aucun droit sur les tables (migration 20261228112949). Le serveur lit donc
 * l'association avec le client service, TOUJOURS après avoir vérifié, avec les droits de
 * la personne, qu'elle est inscrite ACTIVE dans la classe.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ClassNote, ClassNotesResult, TeacherClassNote } from '#lib/types/class-notes.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { listFolderNotes } from './drive.ts';

const logger = createServerLogger('server/class-notes');

type Client = SupabaseClient<Database>;

/** Classes de la liste qui ont un dossier : `classId → identifiant du dossier`. */
async function readFolders(client: Client, classIds: string[]): Promise<Map<string, string>> {
	if (classIds.length === 0) return new Map();
	const { data, error } = await client
		.from('class_note_folders')
		.select('class_id, drive_folder_id')
		.in('class_id', classIds);
	if (error) throw new Error(`Dossiers de notes illisibles : ${error.message}`);
	return new Map(data.map((row) => [row.class_id, row.drive_folder_id]));
}

async function readHiddenIds(client: Client, classId: string): Promise<Set<string>> {
	const { data, error } = await client
		.from('class_note_hidden_files')
		.select('drive_file_id')
		.eq('class_id', classId);
	// Une panne ici ne doit JAMAIS montrer une note masquée : on échoue.
	if (error) throw new Error(`Notes masquées illisibles : ${error.message}`);
	return new Set(data.map((row) => row.drive_file_id));
}

/** Dossiers associés à d'autres classes que celle-ci (toutes, si `classId` est `null`). */
export async function readOtherClassFolders(
	client: Client,
	classId: string | null
): Promise<Set<string>> {
	const { data, error } = await client
		.from('class_note_folders')
		.select('class_id, drive_folder_id');
	// Une panne ici ne doit JAMAIS montrer les notes d'une autre classe : on échoue.
	if (error) throw new Error(`Dossiers des autres classes illisibles : ${error.message}`);
	return new Set(data.filter((row) => row.class_id !== classId).map((row) => row.drive_folder_id));
}

async function notesWithHidden(
	client: Client,
	classId: string,
	folderId: string
): Promise<TeacherClassNote[]> {
	const [notes, hidden] = await Promise.all([
		readOtherClassFolders(client, classId).then((others) => listFolderNotes(folderId, others)),
		readHiddenIds(client, classId)
	]);
	return notes.map((note) => ({ ...note, hidden: hidden.has(note.id) }));
}

function withoutHidden(notes: TeacherClassNote[]): ClassNote[] {
	return notes.filter((note) => !note.hidden).map(({ hidden: _hidden, ...note }) => note);
}

/** Ne rejette jamais : la page reste lisible quand Google ne répond pas. */
async function orUnavailable<T extends ClassNote>(
	classId: string,
	read: () => Promise<T[]>
): Promise<ClassNotesResult<T>> {
	try {
		return { status: 'ok', notes: await read() };
	} catch (cause) {
		logger.error('Notes de cours indisponibles :', classId, cause);
		return { status: 'unavailable' };
	}
}

async function isActiveMember(client: Client, classId: string, studentId: string) {
	const { data, error } = await client
		.from('class_members')
		.select('id')
		.eq('class_id', classId)
		.eq('student_id', studentId)
		.eq('status', 'active')
		.maybeSingle();
	if (error) throw new Error(`Inscription illisible : ${error.message}`);
	return data !== null;
}

/**
 * Rubriques de l'élève, une par classe qui a un dossier. Les notes sont une promesse :
 * la page s'affiche sans attendre Google.
 *
 * @param activeClassIds classes ACTIVES de l'élève, lues avec SES droits par l'appelant
 */
export async function studentNoteRubrics(
	activeClassIds: string[]
): Promise<{ classId: string; notes: Promise<ClassNotesResult> }[]> {
	try {
		const service = createServiceRoleClient();
		const folders = await readFolders(service, activeClassIds);
		return [...folders].map(([classId, folderId]) => ({
			classId,
			notes: orUnavailable(classId, async () =>
				withoutHidden(await notesWithHidden(service, classId, folderId))
			)
		}));
	} catch (cause) {
		logger.error('Rubriques de notes illisibles :', cause);
		return [];
	}
}

/** Notes d'une classe pour le professeur, masquées comprises, avec SES droits. */
export function teacherClassNotes(
	client: Client,
	classId: string,
	folderId: string
): Promise<ClassNotesResult<TeacherClassNote>> {
	return orUnavailable(classId, () => notesWithHidden(client, classId, folderId));
}

/**
 * La note demandée, si la personne a le droit de l'ouvrir ; `null` sinon.
 *
 * Le dossier est RELU à chaque ouverture : un fichier sorti du dossier, masqué, ou qui n'y
 * a jamais été n'est pas servi, même avec un identifiant exact.
 */
export async function findReadableNote(params: {
	client: Client;
	profile: { id: string; role: string | null };
	classId: string;
	fileId: string;
}): Promise<ClassNote | null> {
	const { client, profile, classId, fileId } = params;
	const isStaff = profile.role === 'teacher' || profile.role === 'admin';
	if (!isStaff) {
		if (profile.role !== 'student') return null;
		if (!(await isActiveMember(client, classId, profile.id))) return null;
	}

	const service = createServiceRoleClient();
	const folderId = (await readFolders(service, [classId])).get(classId);
	if (!folderId) return null;

	const notes = await notesWithHidden(service, classId, folderId);
	return notes.find((note) => note.id === fileId && (isStaff || !note.hidden)) ?? null;
}
