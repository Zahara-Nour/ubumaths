/**
 * Versions d'une fiche (ADR 0050) : laquelle lire.
 *
 * Sections et lignes d'une fiche appartiennent à une version. Trois lectures :
 * - une AFFECTATION lit la version qu'elle désigne (`worksheet_assignments.worksheet_version_id`),
 *   lue avec l'affectation par chaque route qui en part ;
 * - l'ÉDITEUR lit et écrit la version affichée (`?version=<id>` dans l'adresse de l'API), sinon la
 *   dernière (plus grand numéro) : `resolveEditedWorksheetVersion`, `editedWorksheetVersionId` ;
 * - ce qui montre la fiche hors affectation (liens de partage, renvois du cahier de textes,
 *   couverture du programme) lit la dernière version PRÊTE, `latestReadyWorksheetVersionId` (Q7).
 *
 * Lectures soumises à la RLS de l'appelant : un élève ne lit aucune version (la note du prof peut
 * nommer une classe) ; ces fonctions sont pour le prof et l'admin.
 *
 * @module server/worksheets/worksheet-version
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/worksheets/worksheet-version');

type Sb = App.Locals['supabase'];

/** Une version de fiche telle que l'éditeur la manipule */
export interface EditedWorksheetVersion {
	id: string;
	number: number;
	status: 'preparing' | 'ready';
	total_points: number | null;
}

const VERSION_COLUMNS = 'id, number, status, total_points';

const versionParamSchema = z.string().uuid();

/**
 * La version demandée par l'éditeur (`?version=<id>`), ou `null` sans paramètre (la dernière).
 * Paramètre mal formé : 400.
 */
export function requestedWorksheetVersionId(url: URL): string | null {
	const raw = url.searchParams.get('version');
	if (raw === null) return null;
	const parsed = versionParamSchema.safeParse(raw);
	if (!parsed.success) throw error(400, 'Version de fiche invalide');
	return parsed.data;
}

function toEditedVersion(row: {
	id: string;
	number: number;
	status: string;
	total_points: number | null;
}): EditedWorksheetVersion {
	return {
		id: row.id,
		number: row.number,
		status: row.status === 'preparing' ? 'preparing' : 'ready',
		total_points: row.total_points
	};
}

/**
 * La version que l'éditeur montre et modifie : celle demandée, sinon la dernière (ADR 0050).
 * Version d'une autre fiche, ou inconnue : 404 ; lecture en échec : 500.
 */
export async function resolveEditedWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	requested: string | null
): Promise<EditedWorksheetVersion> {
	let query = supabase
		.from('worksheet_versions')
		.select(VERSION_COLUMNS)
		.eq('worksheet_id', worksheetId);
	query = requested
		? query.eq('id', requested)
		: query.order('number', { ascending: false }).limit(1);
	const { data, error: readError } = await query.maybeSingle();
	if (readError) {
		logger.error('[worksheet-version] version illisible:', readError);
		throw error(500, 'Impossible de charger la version de la fiche');
	}
	if (!data) throw error(404, 'Version de fiche introuvable');
	return toEditedVersion(data);
}

/** Une version par son id, si elle est de cette fiche ; `null` sinon. Lecture en échec : 500. */
export async function fetchWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	versionId: string
): Promise<EditedWorksheetVersion | null> {
	const { data, error: readError } = await supabase
		.from('worksheet_versions')
		.select(VERSION_COLUMNS)
		.eq('worksheet_id', worksheetId)
		.eq('id', versionId)
		.maybeSingle();
	if (readError) {
		logger.error('[worksheet-version] version illisible:', readError);
		throw error(500, 'Impossible de charger la version de la fiche');
	}
	return data ? toEditedVersion(data) : null;
}

/**
 * Le contenu d'une version (sections, exercices, points, total) se modifie si la fiche est un
 * brouillon, ou si la version est en préparation : on prépare la v2 d'une fiche publiée pendant
 * que la v1 reste affectable (ADR 0050, Q1).
 */
export function isWorksheetVersionEditable(
	worksheetStatus: string,
	version: Pick<EditedWorksheetVersion, 'status'>
): boolean {
	return worksheetStatus === 'draft' || version.status === 'preparing';
}

/** 400 si le contenu de la version ne se modifie pas ; `action` : « modifier les sections »… */
export function assertWorksheetVersionEditable(
	worksheetStatus: string,
	version: Pick<EditedWorksheetVersion, 'status'>,
	action: string
): void {
	if (isWorksheetVersionEditable(worksheetStatus, version)) return;
	throw error(
		400,
		`Impossible de ${action} de cette fiche (statut « ${worksheetStatus} ») : seul un brouillon, ou une version en préparation, peut être modifié.`
	);
}

/**
 * La version qu'une affectation désigne, choisie par le prof (ADR 0050, A4, Q13) : une version
 * PRÊTE de cette fiche. Autre fiche, inconnue ou en préparation : 400 (la base refuse aussi,
 * VF006). Lecture en échec : 500.
 */
export async function assertAssignableWorksheetVersion(
	supabase: Sb,
	worksheetId: string,
	versionId: string
): Promise<EditedWorksheetVersion> {
	const version = await fetchWorksheetVersion(supabase, worksheetId, versionId);
	if (!version) throw error(400, 'Cette version n’est pas une version de la fiche');
	if (version.status !== 'ready') {
		throw error(
			400,
			`La v${version.number} est en préparation : marquez-la prête avant de la distribuer`
		);
	}
	return version;
}

/**
 * La version que l'éditeur montre et modifie : la dernière (ADR 0050). `null` : fiche illisible
 * pour l'appelant, ou lecture en échec (journalisée).
 */
export async function editedWorksheetVersionId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.order('number', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error('[worksheet-version] version éditée illisible:', error);
		return null;
	}
	return data?.id ?? null;
}

/**
 * La dernière version prête (Q7), qui DISTINGUE les deux silences : `null` = la fiche n'a aucune
 * version prête (ou n'est pas lisible) ; lecture en échec = exception. Pour qui doit dire « pas de
 * version prête » sans le confondre avec une panne.
 */
export async function readLatestReadyWorksheetVersionId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error: readError } = await supabase
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.eq('status', 'ready')
		.order('number', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (readError) {
		throw new Error(`Dernière version prête illisible : ${readError.message}`);
	}
	return data?.id ?? null;
}

/**
 * La dernière version prête (Q7) : celle que montrent la fiche hors affectation et une affectation
 * neuve par défaut. `null` : aucune lisible.
 */
export async function latestReadyWorksheetVersionId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('worksheet_versions')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.eq('status', 'ready')
		.order('number', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error('[worksheet-version] dernière version prête illisible:', error);
		return null;
	}
	return data?.id ?? null;
}

/**
 * Le total de points fixé à la main d'une version (ADR 0050, Q6) : `null` = total calculé.
 * Le prof et l'admin lisent la version ; l'élève, qui ne lit aucune version, le reçoit par
 * `student_worksheet_version_total_points` (celle de SON affectation seulement, Q9).
 * Lecture en échec : 500 (un total faux s'imprimerait sans le dire).
 */
export async function worksheetVersionTotalPoints(
	supabase: Sb,
	versionId: string,
	reader: 'teacher' | 'student'
): Promise<number | null> {
	if (reader === 'student') {
		const { data, error: rpcError } = await supabase.rpc('student_worksheet_version_total_points', {
			p_version_id: versionId
		});
		if (rpcError) {
			logger.error('[worksheet-version] total illisible (élève):', rpcError);
			throw error(500, 'Impossible de charger le total de points de la fiche');
		}
		return data ?? null;
	}
	const { data, error: readError } = await supabase
		.from('worksheet_versions')
		.select('total_points')
		.eq('id', versionId)
		.maybeSingle();
	if (readError || !data) {
		logger.error('[worksheet-version] total illisible:', readError ?? 'version introuvable');
		throw error(500, 'Impossible de charger le total de points de la fiche');
	}
	return data.total_points;
}
