/**
 * Déclinaisons d'une fiche : liste, création, nom, suppression, exercices réservés (ADR 0050, 2b-2)
 * ================================================================================================
 *
 * L'éditeur des déclinaisons et ses gestes. La base tient les règles (migrations
 * `20261204063208_declinaisons_fiche_socle`, `20261204110232_declinaisons_fiche_2b1`,
 * `20261204155155_declinaisons_fiche_tete`) ; ce module les traduit en refus lisibles :
 * - la principale ne se renomme ni ne se supprime (VF008) ;
 * - un nom est unique dans la fiche, casse ignorée (B15) ;
 * - une déclinaison utilisée par une affectation ne se supprime pas, le refus les nomme (B11) ;
 * - un exercice reste dans au moins une déclinaison (B12, VF009 et VF010) ;
 * - les exercices réservés d'une version prête ne changent qu'au brouillon (Q19, VF011) ;
 * - la fiche commence par un exercice de la principale (Q26, VF013).
 *
 * Lectures et écritures avec le client de l'appelant (RLS : auteur de la fiche ou admin).
 *
 * @module server/worksheets/worksheet-tracks
 */

import { error } from '@sveltejs/kit';
import { assignmentLabel } from '#lib/server/worksheets/worksheet-versions.ts';
import { TRACKS_PER_WORKSHEET_MAX } from '#lib/server/validation/worksheet-tracks.ts';
import type {
	WorksheetTrackSummary,
	WorksheetTracksView
} from '#lib/worksheets/worksheet-tracks.ts';

export type { WorksheetTrackSummary, WorksheetTracksView };

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

export type TrackRefusal =
	| 'not_found'
	| 'duplicate_name'
	| 'main_track'
	| 'in_use'
	| 'line_without_track'
	| 'version_fixed'
	| 'head_not_main'
	| 'too_many';

export interface TrackRefused {
	ok: false;
	reason: TrackRefusal;
	/** `in_use` : les affectations qui désignent la déclinaison */
	assignments?: string[];
}

export type TrackWriteResult = { ok: true } | TrackRefused;
export type TrackCreateResult = { ok: true; track: WorksheetTrackSummary } | TrackRefused;

export interface AssignmentRow {
	worksheet_track_id: string;
	worksheet_assignment_classes: { classes: { name: string } | null }[] | null;
	worksheet_assignment_students: { id: string }[] | null;
	/** Groupes de la distribution (ADR 0054) : chacun sa déclinaison ; lus par le prof seul (RLS) */
	worksheet_assignment_groups: { worksheet_track_id: string; name: string }[] | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const UNIQUE_VIOLATION = '23505';
const FOREIGN_KEY_VIOLATION = '23503';
/** Codes levés par les déclencheurs des migrations 2a, 2b-1 et 2b-2 */
const MAIN_TRACK_FIXED = 'VF008';
const LINE_IN_NO_TRACK = 'VF009';
const TRACK_LEAVES_LINE_ALONE = 'VF010';
const EXCLUSIONS_FIXED = 'VF011';
export const HEAD_NOT_MAIN = 'VF013';

/** Message du refus VF013, partagé par toutes les routes qui déplacent ou retirent */
export const HEAD_NOT_MAIN_MESSAGE =
	'La fiche doit commencer par un exercice de la Principale : sinon une déclinaison commencerait par « + », sans numéro.';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Le refus d'une écriture, d'après le code de la base ; `null` : erreur inattendue */
function refusalOf(code: string | undefined): TrackRefusal | null {
	switch (code) {
		case UNIQUE_VIOLATION:
			return 'duplicate_name';
		case MAIN_TRACK_FIXED:
			return 'main_track';
		case LINE_IN_NO_TRACK:
		case TRACK_LEAVES_LINE_ALONE:
			return 'line_without_track';
		case EXCLUSIONS_FIXED:
			return 'version_fixed';
		case HEAD_NOT_MAIN:
			return 'head_not_main';
		default:
			return null;
	}
}

/** L'erreur d'une écriture refusée parce qu'elle mettrait un « + » en tête (VF013) */
export function isHeadNotMainError(err: { code?: string } | null | undefined): boolean {
	return err?.code === HEAD_NOT_MAIN;
}

/** Les affectations d'une fiche, nommées, par déclinaison désignée */
async function readAssignmentsByTrack(
	supabase: Sb,
	worksheetId: string
): Promise<Map<string, string[]>> {
	const { data, error: readError } = await supabase
		.from('worksheet_assignments')
		.select(
			'worksheet_track_id, worksheet_assignment_classes(classes(name)), worksheet_assignment_students(id), worksheet_assignment_groups(worksheet_track_id, name)'
		)
		.eq('worksheet_id', worksheetId)
		.order('created_at');
	if (readError) throw new Error(`Affectations illisibles : ${readError.message}`);
	return assignmentsByTrackFrom((data ?? []) as AssignmentRow[]);
}

/**
 * Les distributions nommées, par déclinaison employée : celle de la distribution (le reste de la
 * classe), et celles de ses groupes (ADR 0054), « 4eA (groupe Soutien) ».
 */
export function assignmentsByTrackFrom(rows: readonly AssignmentRow[]): Map<string, string[]> {
	const byTrack = new Map<string, string[]>();
	const add = (trackId: string, label: string): void => {
		byTrack.set(trackId, [...(byTrack.get(trackId) ?? []), label]);
	};
	for (const row of rows) {
		const classNames = (row.worksheet_assignment_classes ?? [])
			.map((c) => c.classes?.name)
			.filter((name): name is string => typeof name === 'string')
			.sort((a, b) => a.localeCompare(b, 'fr'));
		const label = assignmentLabel(classNames, (row.worksheet_assignment_students ?? []).length);
		add(row.worksheet_track_id, label);
		// Les groupes sur une autre déclinaison que le reste : la distribution y figure aussi
		const groupsByTrack = new Map<string, string[]>();
		for (const group of row.worksheet_assignment_groups ?? []) {
			if (group.worksheet_track_id === row.worksheet_track_id) continue;
			groupsByTrack.set(group.worksheet_track_id, [
				...(groupsByTrack.get(group.worksheet_track_id) ?? []),
				group.name
			]);
		}
		for (const [trackId, names] of groupsByTrack) {
			add(trackId, `${label} (${names.length > 1 ? 'groupes' : 'groupe'} ${names.join(', ')})`);
		}
	}
	return byTrack;
}

/**
 * Les déclinaisons d'une fiche (principale d'abord, puis par position), chacune avec les
 * affectations qui la désignent, et les exclusions des lignes d'une version.
 */
export async function listWorksheetTracks(
	supabase: Sb,
	worksheetId: string,
	versionId: string
): Promise<WorksheetTracksView> {
	const [tracksResult, assignmentsByTrack, exclusionsResult] = await Promise.all([
		supabase
			.from('worksheet_tracks')
			.select('id, name, is_main, position, created_at')
			.eq('worksheet_id', worksheetId)
			.order('is_main', { ascending: false })
			.order('position')
			.order('created_at'),
		readAssignmentsByTrack(supabase, worksheetId),
		supabase
			.from('worksheet_exercise_track_exclusions')
			.select(
				'worksheet_exercise_id, track_id, line:worksheet_exercises!inner(worksheet_version_id)'
			)
			.eq('worksheet_id', worksheetId)
			.eq('line.worksheet_version_id', versionId)
	]);
	if (tracksResult.error) {
		throw new Error(`Déclinaisons illisibles : ${tracksResult.error.message}`);
	}
	if (exclusionsResult.error) {
		throw new Error(`Exclusions illisibles : ${exclusionsResult.error.message}`);
	}

	const exclusions: Record<string, string[]> = {};
	for (const row of exclusionsResult.data ?? []) {
		(exclusions[row.worksheet_exercise_id] ??= []).push(row.track_id);
	}

	// Les numéros de chaque déclinaison, calculés par la base (Q27) : une lecture par déclinaison
	// (deux ou trois en pratique)
	const tracks = tracksResult.data ?? [];
	const labelRows = await Promise.all(
		tracks.map((track) =>
			supabase.rpc('worksheet_track_line_labels', {
				p_version_id: versionId,
				p_track_id: track.id
			})
		)
	);
	const labels: Record<string, Record<string, string>> = {};
	tracks.forEach((track, i) => {
		const result = labelRows[i];
		if (result.error) throw new Error(`Numéros illisibles : ${result.error.message}`);
		labels[track.id] = Object.fromEntries(
			(result.data ?? []).map((row) => [row.worksheet_exercise_id, row.label])
		);
	});

	return {
		tracks: tracks.map((track) => ({
			id: track.id,
			name: track.name,
			is_main: track.is_main,
			assignments: assignmentsByTrack.get(track.id) ?? []
		})),
		exclusions,
		labels
	};
}

/** Ajoute une déclinaison nommée, après les autres ; elle contient tous les exercices (B2, B3) */
export async function createWorksheetTrack(
	supabase: Sb,
	worksheetId: string,
	name: string
): Promise<TrackCreateResult> {
	const { data: existing, error: readError } = await supabase
		.from('worksheet_tracks')
		.select('position')
		.eq('worksheet_id', worksheetId);
	if (readError) throw new Error(`Déclinaisons illisibles : ${readError.message}`);
	// Plafond : au-delà, les cases d'un exercice ne tiendraient plus dans la requête
	if ((existing ?? []).length >= TRACKS_PER_WORKSHEET_MAX) return { ok: false, reason: 'too_many' };
	const lastPosition = Math.max(0, ...(existing ?? []).map((t) => t.position));

	const { data, error: insertError } = await supabase
		.from('worksheet_tracks')
		.insert({ worksheet_id: worksheetId, name, position: lastPosition + 1 })
		.select('id, name, is_main')
		.maybeSingle();
	const refusal = refusalOf(insertError?.code);
	if (refusal) return { ok: false, reason: refusal };
	if (insertError) throw new Error(`Déclinaison non créée : ${insertError.message}`);
	// La RLS échoue en silence : aucune ligne rendue = refus
	if (!data) return { ok: false, reason: 'not_found' };
	return { ok: true, track: { ...data, assignments: [] } };
}

/** Renomme une déclinaison nommée (à tout moment : rien ne change pour un élève, Q20) */
export async function renameWorksheetTrack(
	supabase: Sb,
	worksheetId: string,
	trackId: string,
	name: string
): Promise<TrackWriteResult> {
	const { data, error: updateError } = await supabase
		.from('worksheet_tracks')
		.update({ name })
		.eq('id', trackId)
		.eq('worksheet_id', worksheetId)
		// La principale n'a pas de nom (contrainte en base) : la viser rend « introuvable »
		.eq('is_main', false)
		.select('id');
	const refusal = refusalOf(updateError?.code);
	if (refusal) return { ok: false, reason: refusal };
	if (updateError) throw new Error(`Déclinaison non renommée : ${updateError.message}`);
	if (!data || data.length !== 1) return { ok: false, reason: 'not_found' };
	return { ok: true };
}

/**
 * Supprime une déclinaison nommée ; ses exclusions partent avec elle. Refusée si une affectation
 * la désigne (le refus les nomme, B11) ou si un exercice n'appartient qu'à elle (VF010).
 */
export async function deleteWorksheetTrack(
	supabase: Sb,
	worksheetId: string,
	trackId: string
): Promise<TrackWriteResult> {
	const { data, error: deleteError } = await supabase
		.from('worksheet_tracks')
		.delete()
		.eq('id', trackId)
		.eq('worksheet_id', worksheetId)
		.select('id');
	if (deleteError?.code === FOREIGN_KEY_VIOLATION) {
		const byTrack = await readAssignmentsByTrack(supabase, worksheetId);
		return { ok: false, reason: 'in_use', assignments: byTrack.get(trackId) ?? [] };
	}
	const refusal = refusalOf(deleteError?.code);
	if (refusal) return { ok: false, reason: refusal };
	if (deleteError) throw new Error(`Déclinaison non supprimée : ${deleteError.message}`);
	if (!data || data.length !== 1) return { ok: false, reason: 'not_found' };
	return { ok: true };
}

/**
 * Les déclinaisons qui contiennent un exercice de la fiche (cases cochées, Q25) : les autres
 * l'excluent. Les exclusions retirées d'abord, puis les nouvelles : un refus en cours de route
 * (VF009, VF011, VF013) laisse l'exercice dans PLUS de déclinaisons qu'avant, jamais moins, et
 * l'éditeur relit l'état.
 */
export async function setLineTracks(
	supabase: Sb,
	worksheetId: string,
	lineId: string,
	trackIds: readonly string[]
): Promise<TrackWriteResult> {
	const [tracksResult, currentResult] = await Promise.all([
		supabase.from('worksheet_tracks').select('id').eq('worksheet_id', worksheetId),
		supabase
			.from('worksheet_exercise_track_exclusions')
			.select('track_id')
			.eq('worksheet_exercise_id', lineId)
			.eq('worksheet_id', worksheetId)
	]);
	if (tracksResult.error) {
		throw new Error(`Déclinaisons illisibles : ${tracksResult.error.message}`);
	}
	if (currentResult.error) {
		throw new Error(`Exclusions illisibles : ${currentResult.error.message}`);
	}
	const allTracks = new Set((tracksResult.data ?? []).map((t) => t.id));
	const kept = new Set(trackIds);
	// Une déclinaison d'une autre fiche, ou inconnue : rien n'est écrit
	if ([...kept].some((id) => !allTracks.has(id))) return { ok: false, reason: 'not_found' };

	const excluded = new Set((currentResult.data ?? []).map((x) => x.track_id));
	const toInclude = [...excluded].filter((id) => kept.has(id));
	const toExclude = [...allTracks].filter((id) => !kept.has(id) && !excluded.has(id));

	if (toInclude.length > 0) {
		const { data, error: deleteError } = await supabase
			.from('worksheet_exercise_track_exclusions')
			.delete()
			.eq('worksheet_exercise_id', lineId)
			.eq('worksheet_id', worksheetId)
			.in('track_id', toInclude)
			.select('track_id');
		const refusal = refusalOf(deleteError?.code);
		if (refusal) return { ok: false, reason: refusal };
		if (deleteError) throw new Error(`Exclusions non retirées : ${deleteError.message}`);
		if ((data ?? []).length !== toInclude.length) return { ok: false, reason: 'not_found' };
	}
	if (toExclude.length > 0) {
		const { data, error: insertError } = await supabase
			.from('worksheet_exercise_track_exclusions')
			.insert(
				toExclude.map((trackId) => ({
					worksheet_exercise_id: lineId,
					worksheet_id: worksheetId,
					track_id: trackId
				}))
			)
			.select('track_id');
		const refusal = refusalOf(insertError?.code);
		if (refusal) return { ok: false, reason: refusal };
		if (insertError) throw new Error(`Exclusions non posées : ${insertError.message}`);
		if ((data ?? []).length !== toExclude.length) return { ok: false, reason: 'not_found' };
	}
	return { ok: true };
}

/** Le message d'un refus, pour l'éditeur */
export function trackRefusalMessage(reason: TrackRefusal, assignments: string[] = []): string {
	switch (reason) {
		case 'not_found':
			return 'Déclinaison ou exercice introuvable dans cette fiche';
		case 'duplicate_name':
			return 'Une déclinaison de cette fiche porte déjà ce nom';
		case 'main_track':
			return 'La Principale ne se renomme ni ne se supprime';
		case 'in_use':
			return assignments.length > 0
				? `Cette déclinaison est utilisée par : ${assignments.join(' ; ')}`
				: 'Cette déclinaison est utilisée par une affectation';
		case 'line_without_track':
			return 'Un exercice doit être dans au moins une déclinaison ; retirez-le de la fiche';
		case 'version_fixed':
			return 'Cette version est distribuée : ses exercices réservés ne changent plus. Préparez une nouvelle version.';
		case 'head_not_main':
			return HEAD_NOT_MAIN_MESSAGE;
		case 'too_many':
			return `${TRACKS_PER_WORKSHEET_MAX} déclinaisons au plus par fiche`;
	}
}

/** Une fiche archivée ne change pas (comme l'écran : la carte y est désactivée) : 409 */
export function assertNotArchived(worksheetStatus: string): void {
	if (worksheetStatus === 'archived') {
		throw error(409, 'Une fiche archivée ne se modifie pas : restaurez-la d’abord.');
	}
}
