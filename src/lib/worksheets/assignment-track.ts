/**
 * Déclinaison d'une affectation, vue par le prof (ADR 0050, point 11 ; Q31, Q32, Q33)
 * ====================================================================================
 *
 * Ce que l'écran des affectations dit de la déclinaison :
 * - le menu « Déclinaison » du formulaire, sous la version, n'apparaît que si la fiche a une
 *   déclinaison nommée ; la Principale d'abord, choisie par défaut (Q31) ;
 * - le badge de la carte : « v2 · Soutien », rien de plus pour la Principale (Q32) ;
 * - un changement de version ou de déclinaison se confirme une seule fois (Q31) ;
 * - un élève nommé qui reçoit déjà la fiche par sa classe est signalé, sans rien refuser (Q33).
 *
 * Module pur, sans appel réseau.
 *
 * @module worksheets/assignment-track
 */

import type { AssignmentStatus } from '#lib/types/worksheets.ts';
import { trackDisplayName, type WorksheetTrackSummary } from '#lib/worksheets/worksheet-tracks.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Ce que l'écran lit d'une déclinaison */
export type AssignmentTrack = Pick<WorksheetTrackSummary, 'id' | 'name' | 'is_main'>;

export interface TrackItem {
	value: string;
	label: string;
}

/** Une autre affectation de la même fiche, vue par ses classes */
export interface ServingAssignment {
	classes?: { id: string; name: string }[];
	status: AssignmentStatus;
}

export interface ClassStudent {
	id: string;
	firstname: string;
	lastname?: string | null;
}

/** Un élève nommé que sa classe sert déjà */
export interface AlreadyServedStudent {
	studentId: string;
	name: string;
	className: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Seule une affectation active s'affiche dans la liste de l'élève (`api/student/worksheets`) */
const SERVING_STATUSES: readonly AssignmentStatus[] = ['active'];

// ============================================================================
// FONCTIONS
// ============================================================================

/** Choix du menu « Déclinaison » : vide (pas de menu) sans déclinaison nommée */
export function assignableTrackItems(tracks: readonly AssignmentTrack[]): TrackItem[] {
	if (!tracks.some((track) => !track.is_main)) return [];
	const ordered = [
		...tracks.filter((track) => track.is_main),
		...tracks.filter((track) => !track.is_main)
	];
	return ordered.map((track) => ({ value: track.id, label: trackDisplayName(track) }));
}

/** Nom de la déclinaison d'une affectation ; `null` pour la Principale (rien à dire, Q32) */
export function assignmentTrackName(
	tracks: readonly AssignmentTrack[],
	trackId: string
): string | null {
	const track = tracks.find((t) => t.id === trackId);
	if (!track || track.is_main) return null;
	return trackDisplayName(track);
}

/** Badge de la carte : « v2 · Soutien », « v2 », « Soutien » ; `null` : pas de badge */
export function assignmentBadgeLabel(
	versionNumber: number | null,
	trackName: string | null
): string | null {
	const parts = [versionNumber === null ? null : `v${versionNumber}`, trackName].filter(
		(part): part is string => part !== null
	);
	return parts.length > 0 ? parts.join(' · ') : null;
}

/** Titre de l'unique confirmation, selon ce qui change */
export function switchAssignmentTitle(versionChanged: boolean, trackChanged: boolean): string {
	if (versionChanged && trackChanged) return 'Changer la version et la déclinaison ?';
	if (trackChanged) return 'Changer la déclinaison ?';
	return 'Changer la version de la fiche ?';
}

function studentName(student: ClassStudent): string {
	return [student.firstname, student.lastname?.trim()].filter(Boolean).join(' ');
}

/**
 * Les élèves nommés qu'une AUTRE affectation de la fiche sert déjà par leur classe (Q33). Les
 * classes dont les élèves ne sont pas (encore) lus ne signalent rien.
 */
export function alreadyServedStudents(
	selectedStudentIds: readonly string[],
	otherAssignments: readonly ServingAssignment[],
	classStudents: Readonly<Record<string, readonly ClassStudent[]>>
): AlreadyServedStudent[] {
	const pending = new Set(selectedStudentIds);
	const served: AlreadyServedStudent[] = [];
	for (const assignment of otherAssignments) {
		if (!SERVING_STATUSES.includes(assignment.status)) continue;
		for (const cls of assignment.classes ?? []) {
			for (const student of classStudents[cls.id] ?? []) {
				if (!pending.has(student.id)) continue;
				pending.delete(student.id);
				served.push({ studentId: student.id, name: studentName(student), className: cls.name });
			}
		}
	}
	return served;
}

/** L'avertissement du formulaire ; `null` : rien à signaler */
export function alreadyServedMessage(served: readonly AlreadyServedStudent[]): string | null {
	if (served.length === 0) return null;
	if (served.length === 1) {
		const [one] = served;
		return `${one.name} reçoit déjà cette fiche par sa classe (${one.className}) : les deux affectations s’afficheront sur son tableau de bord.`;
	}
	const list = served.map((s) => `${s.name} (${s.className})`).join(', ');
	return `${served.length} élèves reçoivent déjà cette fiche par leur classe : ${list}. Les deux affectations s’afficheront sur leur tableau de bord.`;
}
