/**
 * Déclinaisons d'une fiche, côté éditeur (ADR 0050, PR 2b-2)
 * ==========================================================
 *
 * Ce que l'éditeur montre d'une déclinaison : son nom (« Principale » pour celle qui n'en a pas),
 * la pastille d'un exercice (« Toutes » / « Réservé à : … », Q25), les déclinaisons cochées d'un
 * exercice, et les lignes d'une déclinaison avec leur numéro (onglet PDF, B6). Les numéros viennent
 * de la base (`worksheet_track_line_labels`, Q27) : rien n'est recalculé ici.
 *
 * Module pur, partagé par le serveur (types) et les composants.
 *
 * @module worksheets/worksheet-tracks
 */

// ============================================================================
// TYPES
// ============================================================================

/** Une déclinaison, telle que l'éditeur la montre */
export interface WorksheetTrackSummary {
	id: string;
	/** `null` : la principale (« Principale » à l'écran) */
	name: string | null;
	is_main: boolean;
	/** Les affectations qui la désignent, nommées (« 2de 3 », « 3 élèves ») */
	assignments: string[];
}

/** Les déclinaisons d'une fiche, et ce qu'elles contiennent dans une version */
export interface WorksheetTracksView {
	tracks: WorksheetTrackSummary[];
	/** Ligne (`worksheet_exercises.id`) → déclinaisons d'où elle est exclue */
	exclusions: Record<string, string[]>;
	/** Déclinaison → ligne → numéro affiché ; une ligne absente n'est pas dans la déclinaison */
	labels: Record<string, Record<string, string>>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const MAIN_TRACK_NAME = 'Principale';

// ============================================================================
// FONCTIONS
// ============================================================================

export function trackDisplayName(track: Pick<WorksheetTrackSummary, 'name'>): string {
	return track.name ?? MAIN_TRACK_NAME;
}

/** Une déclinaison nommée existe : la carte, les pastilles et le menu du PDF se montrent (Q24) */
export function hasNamedTracks(view: Pick<WorksheetTracksView, 'tracks'> | null): boolean {
	return (view?.tracks ?? []).some((track) => !track.is_main);
}

/** Les déclinaisons qui contiennent une ligne (toutes, sauf celles d'où elle est exclue) */
export function lineTrackIds(
	view: Pick<WorksheetTracksView, 'tracks' | 'exclusions'>,
	lineId: string
): string[] {
	const excluded = new Set(view.exclusions[lineId] ?? []);
	return view.tracks.filter((track) => !excluded.has(track.id)).map((track) => track.id);
}

/** La pastille d'un exercice : « Toutes », ou « Réservé à : Autonomes, Soutien » (Q25) */
export function lineTrackBadge(
	view: Pick<WorksheetTracksView, 'tracks' | 'exclusions'>,
	lineId: string
): string {
	const kept = new Set(lineTrackIds(view, lineId));
	if (kept.size === view.tracks.length) return 'Toutes';
	const names = view.tracks.filter((track) => kept.has(track.id)).map(trackDisplayName);
	return `Réservé à : ${names.join(', ')}`;
}

/**
 * Le numéro d'un exercice dans la liste de l'éditeur, qui montre toute la fiche (Q24) : celui de
 * la principale (Q21), sinon celui de la première déclinaison qui le contient (« 2+ »). `null` :
 * aucun numéro connu (la liste garde alors son numéro continu).
 */
export function editorLineLabel(
	view: Pick<WorksheetTracksView, 'tracks' | 'labels'>,
	lineId: string
): string | null {
	for (const track of view.tracks) {
		const label = view.labels[track.id]?.[lineId];
		if (label !== undefined) return label;
	}
	return null;
}

/**
 * Les lignes d'une déclinaison, dans l'ordre reçu, chacune avec son numéro (« 3+ ») ; fiche
 * mélangée : sans numéro, la copie se numérote en continu (Q18).
 */
export function linesOfTrack<L extends { id: string }>(
	lines: readonly L[],
	labels: Readonly<Record<string, string>>,
	shuffled: boolean
): (L & { display_label: string | null })[] {
	return lines
		.filter((line) => Object.hasOwn(labels, line.id))
		.map((line) => ({ ...line, display_label: shuffled ? null : labels[line.id] }));
}

/**
 * Les sections d'une déclinaison : une section dont tous les exercices sont réservés à d'autres
 * déclinaisons disparaît ; une section vide reste (Q17, comme pour l'élève).
 */
export function sectionsOfTrack<S extends { id: string }>(
	sections: readonly S[],
	lines: readonly { id: string; section_id: string | null }[],
	labels: Readonly<Record<string, string>>
): S[] {
	return sections.filter((section) => {
		const own = lines.filter((line) => line.section_id === section.id);
		return own.length === 0 || own.some((line) => Object.hasOwn(labels, line.id));
	});
}
