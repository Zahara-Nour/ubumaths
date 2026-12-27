/**
 * Une journée du professeur : ses cours et les heures prises dans son agenda — règles pures
 * =======================================================================================
 *
 * Heures de Paris, `HH:MM` ; `24:00` : jusqu'à minuit. Jamais un titre de rendez-vous.
 *
 * @module utils/busy-day
 */

// ============================================================================
// TYPES
// ============================================================================

export interface BusySlot {
	start: string;
	end: string;
}

export interface BusyDayLesson extends BusySlot {
	id: string;
	class_name: string;
}

export interface BusyDay {
	/** Cours particuliers prévus ce jour-là, toutes classes confondues. */
	lessons: BusyDayLesson[];
	/** Heures prises dans les agendas lus. */
	busy: BusySlot[];
	/** Rendez-vous d'une journée entière : signalés à part, sans occuper la journée. */
	allDay: number;
	/** Agendas qui n'ont pas pu être lus : la journée n'est alors jamais dite libre. */
	unavailable: string[];
}

export interface BusyDayLine extends BusySlot {
	label: string;
	/** Chevauche le cours en préparation. */
	clash: boolean;
}

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Deux heures qui se touchent (14 h - 15 h, 15 h - 16 h) ne se chevauchent pas. */
export function overlaps(a: BusySlot, b: BusySlot): boolean {
	return a.start < b.end && b.start < a.end;
}

/** Lignes de la journée, dans l'ordre. `ignoredLessonId` : le cours qu'on déplace. */
export function busyDayLines(
	day: BusyDay,
	planned: BusySlot | null,
	ignoredLessonId: string | null = null
): BusyDayLine[] {
	return [
		...day.busy.map(({ start, end }) => ({ start, end, label: 'Occupé' })),
		...day.lessons
			.filter((lesson) => lesson.id !== ignoredLessonId)
			.map(({ start, end, class_name }) => ({ start, end, label: `Cours ${class_name}` }))
	]
		.sort((a, b) => a.start.localeCompare(b.start) || a.end.localeCompare(b.end))
		.map((line) => ({ ...line, clash: planned !== null && overlaps(line, planned) }));
}
