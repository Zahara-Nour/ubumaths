/**
 * Numéros affichés d'une déclinaison (ADR 0050 point 10, Q27)
 * ===========================================================
 *
 * Les exercices de la déclinaison principale gardent leur numéro partout (trous chez une
 * déclinaison qui en retire) ; un exercice en plus s'écrit « 3+ », « 3++ » d'après le dernier
 * exercice principal qui le précède, compté parmi les exercices en plus de SA déclinaison. Le calcul
 * vit en base (`worksheet_track_line_labels`) : l'élève ne lit pas les exclusions, il reçoit les
 * numéros de sa copie par `student_worksheet_line_labels`.
 *
 * Les deux lectures rendent aussi l'appartenance : une ligne absente de la carte n'est pas dans la
 * déclinaison. Un chemin qui montre une affectation garde les seules lignes de la carte
 * (`keepTrackLines`), puis pose leur numéro (`display_label`) si l'ordre n'est pas mélangé (Q18 :
 * fiche mélangée, numérotation continue de la copie).
 *
 * @module server/worksheets/track-labels
 */

import { error } from '@sveltejs/kit';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/worksheets/track-labels');

type Sb = App.Locals['supabase'];

/** Numéro affiché par ligne (`worksheet_exercises.id`) ; une ligne absente n'est pas dans la déclinaison */
export type TrackLabels = ReadonlyMap<string, string>;

/** Une affectation : la version et la déclinaison qu'elle désigne */
export interface AssignmentTrack {
	worksheet_version_id: string;
	worksheet_track_id: string;
}

function toLabels(rows: { worksheet_exercise_id: string; label: string }[] | null): TrackLabels {
	return new Map((rows ?? []).map((row) => [row.worksheet_exercise_id, row.label]));
}

/**
 * Prof ou admin : les numéros des lignes d'une version dans une déclinaison (RLS de l'appelant).
 * Lecture en échec : 500 (mieux vaut une erreur qu'une copie aux mauvais exercices).
 */
export async function fetchTrackLabels(supabase: Sb, track: AssignmentTrack): Promise<TrackLabels> {
	const { data, error: readError } = await supabase.rpc('worksheet_track_line_labels', {
		p_version_id: track.worksheet_version_id,
		p_track_id: track.worksheet_track_id
	});
	if (readError) {
		logger.error('[track-labels] numéros de la déclinaison illisibles:', readError);
		throw error(500, 'Impossible de charger les exercices de la fiche');
	}
	return toLabels(data);
}

/**
 * Élève : les numéros des lignes de SA copie pour cette affectation (vide si elle ne lui est pas
 * atteinte). Lecture en échec : 500.
 */
export async function fetchStudentTrackLabels(
	supabase: Sb,
	assignmentId: string
): Promise<TrackLabels> {
	const { data, error: readError } = await supabase.rpc('student_worksheet_line_labels', {
		p_assignment_id: assignmentId
	});
	if (readError) {
		logger.error('[track-labels] numéros de la copie illisibles:', readError);
		throw error(500, 'Impossible de charger les exercices de la fiche');
	}
	return toLabels(data);
}

/** Les seules lignes de la déclinaison, dans l'ordre reçu */
export function keepTrackLines<L extends { id: string }>(
	lines: readonly L[],
	labels: TrackLabels
): L[] {
	return lines.filter((line) => labels.has(line.id));
}

/**
 * Les lignes de la déclinaison, chacune avec son numéro affiché ; ordre mélangé (`shuffled`) :
 * sans numéro, la copie se numérote en continu (Q18).
 */
export function withTrackLabels<L extends { id: string }>(
	lines: readonly L[],
	labels: TrackLabels,
	shuffled: boolean
): (L & { display_label: string | null })[] {
	return keepTrackLines(lines, labels).map((line) => ({
		...line,
		display_label: shuffled ? null : (labels.get(line.id) ?? null)
	}));
}

/**
 * Les lignes de plusieurs déclinaisons d'une même version, sans doublon (distribution par groupes,
 * ADR 0054) : l'ordre de la première (le reste de la classe) ; une ligne des suivantes qui n'y est
 * pas s'insère juste après la ligne qui la précède dans SA déclinaison (en tête sans voisine). Une
 * ligne déjà vue garde son premier numéro.
 */
export function mergeTrackLabels(tracks: readonly TrackLabels[]): TrackLabels {
	const order: string[] = [];
	const labelOf = new Map<string, string>();
	for (const track of tracks) {
		let previous: string | null = null;
		for (const [id, label] of track) {
			if (!labelOf.has(id)) {
				const at = previous === null ? 0 : order.indexOf(previous) + 1;
				order.splice(at, 0, id);
				labelOf.set(id, label);
			}
			previous = id;
		}
	}
	return new Map(order.map((id) => [id, labelOf.get(id)!]));
}

/**
 * Prof ou admin : les numéros de chaque déclinaison qu'une distribution emploie, celle du reste de la
 * classe d'abord, puis celles des groupes (ADR 0054). Une déclinaison partagée n'est lue qu'une fois.
 * Lecture en échec : 500.
 */
export async function fetchDistributionTrackLabels(
	supabase: Sb,
	assignment: AssignmentTrack,
	groups: readonly { worksheet_track_id: string }[]
): Promise<Map<string, TrackLabels>> {
	const trackIds = [
		...new Set([assignment.worksheet_track_id, ...groups.map((g) => g.worksheet_track_id)])
	];
	const labels = await Promise.all(
		trackIds.map((worksheet_track_id) =>
			fetchTrackLabels(supabase, {
				worksheet_version_id: assignment.worksheet_version_id,
				worksheet_track_id
			})
		)
	);
	return new Map(trackIds.map((id, i) => [id, labels[i]]));
}
