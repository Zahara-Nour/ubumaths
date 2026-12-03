/**
 * Versions d'une fiche : liste, création, note et état, suppression (ADR 0050, PR 1b)
 * ==================================================================================
 *
 * Le menu des versions de l'éditeur et ses boutons. La base tient les règles (migration
 * `20261203221052_versions_fiche_editeur`) ; ce module les traduit en refus lisibles :
 * - « Nouvelle version » recopie la dernière, refusée tant qu'elle est en préparation (Q10) ;
 * - une version prête ne redevient « en préparation » que sans affectation (Q11) ;
 * - une version utilisée par une affectation, la seule, ou citée par un signalement ne se
 *   supprime pas (A11).
 *
 * Lectures et écritures avec le client de l'appelant (RLS : auteur de la fiche ou admin).
 *
 * @module server/worksheets/worksheet-versions
 */

import { error } from '@sveltejs/kit';
import { uuidSchema } from '#lib/server/validation/common.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Une affectation qui utilise une version, telle que le bandeau la nomme */
export interface WorksheetVersionAssignment {
	id: string;
	status: string;
	created_at: string;
	/** « 2de 3 », « 2de 3, 2de 4 », « 3 élèves » */
	label: string;
}

export interface WorksheetVersionWithUsage {
	id: string;
	number: number;
	note: string | null;
	status: 'preparing' | 'ready';
	created_at: string;
	assignments: WorksheetVersionAssignment[];
	/** Signalements d'élèves sur ses lignes : la version ne se supprime pas */
	reports: number;
}

export type CreateVersionResult =
	| { created: true; version: { id: string; number: number } }
	| { created: false; reason: 'preparing'; number: number }
	| { created: false; reason: 'not_found' };

export type UpdateVersionResult =
	| { updated: true }
	| { updated: false; reason: 'not_found' }
	| { updated: false; reason: 'other_preparing' }
	| { updated: false; reason: 'in_use'; assignments: string[] };

export type DeleteVersionResult =
	| { deleted: true }
	| { deleted: false; reason: 'not_found' | 'only_version' | 'reported' }
	| { deleted: false; reason: 'in_use'; assignments: string[] };

interface AssignmentRow {
	id: string;
	status: string;
	created_at: string;
	worksheet_version_id: string;
	worksheet_assignment_classes: { classes: { name: string } | null }[] | null;
	worksheet_assignment_students: { id: string }[] | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const FOREIGN_KEY_VIOLATION = '23503';
/** Codes levés par les déclencheurs et la fonction de la migration 1b */
const LAST_VERSION_PREPARING = 'VF001';
const ONLY_VERSION = 'VF002';
const VERSION_REPORTED = 'VF003';
const VERSION_IN_USE = 'VF004';

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * La fiche existe et l'appelant peut gérer ses versions : son auteur, ou l'admin de son école
 * (mêmes règles que l'éditeur). Rend l'id tel que la base l'écrit.
 */
export async function requireWorksheetVersionsAccess(
	supabase: Sb,
	worksheetId: string,
	userId: string,
	role: string,
	schoolId: string | null
): Promise<{ id: string; status: string }> {
	if (!uuidSchema.safeParse(worksheetId).success) {
		throw error(400, 'Identifiant de fiche invalide');
	}
	const { data: worksheet, error: readError } = await supabase
		.from('worksheets')
		.select('id, created_by, school_id, status')
		.eq('id', worksheetId)
		.maybeSingle();
	if (readError) throw error(500, 'Impossible de charger la fiche');
	if (!worksheet) throw error(404, 'Fiche introuvable');
	if (role === 'teacher' && worksheet.created_by !== userId) {
		throw error(403, 'Accès réservé à l’auteur de la fiche');
	}
	if (role === 'admin' && schoolId && worksheet.school_id !== schoolId) {
		throw error(403, 'Cette fiche appartient à une autre école');
	}
	return { id: worksheet.id, status: worksheet.status };
}

/** « 2de 3, 2de 4 », « 3 élèves », « 2de 3 et 1 élève » */
export function assignmentLabel(classNames: string[], studentCount: number): string {
	const parts: string[] = [];
	if (classNames.length > 0) parts.push(classNames.join(', '));
	if (studentCount > 0) parts.push(`${studentCount} élève${studentCount > 1 ? 's' : ''}`);
	return parts.length > 0 ? parts.join(' et ') : 'aucun élève';
}

function toAssignment(row: AssignmentRow): WorksheetVersionAssignment {
	const classNames = (row.worksheet_assignment_classes ?? [])
		.map((c) => c.classes?.name)
		.filter((name): name is string => typeof name === 'string')
		.sort((a, b) => a.localeCompare(b, 'fr'));
	return {
		id: row.id,
		status: row.status,
		created_at: row.created_at,
		label: assignmentLabel(classNames, (row.worksheet_assignment_students ?? []).length)
	};
}

/**
 * Les versions d'une fiche, par numéro croissant, chacune avec ses affectations et son nombre de
 * signalements (menu, bandeau, refus de suppression).
 */
export async function listWorksheetVersions(
	supabase: Sb,
	worksheetId: string
): Promise<WorksheetVersionWithUsage[]> {
	const [versionsResult, assignmentsResult, reportsResult] = await Promise.all([
		supabase
			.from('worksheet_versions')
			.select('id, number, note, status, created_at')
			.eq('worksheet_id', worksheetId)
			.order('number'),
		supabase
			.from('worksheet_assignments')
			.select(
				'id, status, created_at, worksheet_version_id, worksheet_assignment_classes(classes(name)), worksheet_assignment_students(id)'
			)
			.eq('worksheet_id', worksheetId)
			.order('created_at'),
		supabase
			.from('worksheet_error_reports')
			.select('id, line:worksheet_exercises!inner(worksheet_version_id, worksheet_id)')
			.eq('line.worksheet_id', worksheetId)
	]);
	if (versionsResult.error) {
		throw new Error(`Versions illisibles : ${versionsResult.error.message}`);
	}
	if (assignmentsResult.error) {
		throw new Error(`Affectations illisibles : ${assignmentsResult.error.message}`);
	}
	if (reportsResult.error) {
		throw new Error(`Signalements illisibles : ${reportsResult.error.message}`);
	}

	const assignmentsByVersion = new Map<string, WorksheetVersionAssignment[]>();
	for (const row of (assignmentsResult.data ?? []) as AssignmentRow[]) {
		const list = assignmentsByVersion.get(row.worksheet_version_id) ?? [];
		list.push(toAssignment(row));
		assignmentsByVersion.set(row.worksheet_version_id, list);
	}
	const reportsByVersion = new Map<string, number>();
	for (const report of reportsResult.data ?? []) {
		const versionId = report.line.worksheet_version_id;
		reportsByVersion.set(versionId, (reportsByVersion.get(versionId) ?? 0) + 1);
	}

	return (versionsResult.data ?? []).map((version) => ({
		id: version.id,
		number: version.number,
		note: version.note,
		status: version.status === 'preparing' ? 'preparing' : 'ready',
		created_at: version.created_at,
		assignments: assignmentsByVersion.get(version.id) ?? [],
		reports: reportsByVersion.get(version.id) ?? 0
	}));
}

/** « Nouvelle version » : recopie de la dernière, en préparation (ADR 0050, A2) */
export async function createWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	note: string | null
): Promise<CreateVersionResult> {
	// Une ligne rendue (fonction non `setof`) : pas de `.single()`
	const { data, error: rpcError } = await supabase.rpc('create_worksheet_version', {
		p_worksheet_id: worksheetId,
		...(note ? { p_note: note } : {})
	});
	if (rpcError?.code === LAST_VERSION_PREPARING) {
		const versions = await listWorksheetVersions(supabase, worksheetId);
		return {
			created: false,
			reason: 'preparing',
			number: versions.at(-1)?.number ?? 0
		};
	}
	if (rpcError?.code === 'P0002') return { created: false, reason: 'not_found' };
	if (rpcError || !data) {
		throw new Error(`Version non créée : ${rpcError?.message ?? 'aucune ligne rendue'}`);
	}
	return { created: true, version: { id: data.id, number: data.number } };
}

/**
 * Change la note (vide = pas de note) et/ou l'état d'une version. Retour « en préparation »
 * d'une version utilisée : refusé, avec les affectations (Q11) ; ou quand une autre version est
 * déjà en préparation (Q10). `.select()` : un refus RLS rend
 * 0 ligne.
 */
export async function updateWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	versionId: string,
	changes: { note?: string | null; status?: 'preparing' | 'ready' }
): Promise<UpdateVersionResult> {
	const update: { note?: string | null; status?: 'preparing' | 'ready' } = {};
	if (changes.note !== undefined) update.note = changes.note?.trim() ? changes.note.trim() : null;
	if (changes.status !== undefined) update.status = changes.status;

	const { data, error: updateError } = await supabase
		.from('worksheet_versions')
		.update(update)
		.eq('id', versionId)
		.eq('worksheet_id', worksheetId)
		.select('id');
	if (updateError?.code === VERSION_IN_USE) {
		return {
			updated: false,
			reason: 'in_use',
			assignments: await usedBy(supabase, worksheetId, versionId)
		};
	}
	if (updateError?.code === LAST_VERSION_PREPARING)
		return { updated: false, reason: 'other_preparing' };
	if (updateError) throw new Error(`Version non modifiée : ${updateError.message}`);
	if (!data || data.length !== 1) return { updated: false, reason: 'not_found' };
	return { updated: true };
}

/** Supprime une version et ses lignes ; les refus nomment les affectations qui l'utilisent */
export async function deleteWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	versionId: string
): Promise<DeleteVersionResult> {
	const { data, error: deleteError } = await supabase
		.from('worksheet_versions')
		.delete()
		.eq('id', versionId)
		.eq('worksheet_id', worksheetId)
		.select('id');
	if (deleteError?.code === FOREIGN_KEY_VIOLATION) {
		return {
			deleted: false,
			reason: 'in_use',
			assignments: await usedBy(supabase, worksheetId, versionId)
		};
	}
	if (deleteError?.code === ONLY_VERSION) return { deleted: false, reason: 'only_version' };
	if (deleteError?.code === VERSION_REPORTED) return { deleted: false, reason: 'reported' };
	if (deleteError) throw new Error(`Version non supprimée : ${deleteError.message}`);
	if (!data || data.length !== 1) return { deleted: false, reason: 'not_found' };
	return { deleted: true };
}

/** Les affectations qui utilisent une version, nommées (« 2de 3 », « 3 élèves ») */
async function usedBy(supabase: Sb, worksheetId: string, versionId: string): Promise<string[]> {
	const versions = await listWorksheetVersions(supabase, worksheetId);
	return (versions.find((v) => v.id === versionId)?.assignments ?? []).map((a) => a.label);
}
