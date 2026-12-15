/**
 * Class Journal Types
 * ===================
 *
 * Types for the class journal (cahier de texte) feature.
 * Teachers create daily entries documenting what was taught and assigning homework.
 * Students can view published entries up to the current date.
 *
 * @module types/journal
 */

import type { Database } from './database';

// ============================================================================
// DATABASE TYPES
// ============================================================================

/**
 * Class journal entry from database
 */
export type DbClassJournalEntry = Database['public']['Tables']['class_journal_entries']['Row'];

/**
 * Insert type for creating journal entries
 */
export type DbClassJournalEntryInsert =
	Database['public']['Tables']['class_journal_entries']['Insert'];

/**
 * Update type for modifying journal entries
 */
export type DbClassJournalEntryUpdate =
	Database['public']['Tables']['class_journal_entries']['Update'];

// ============================================================================
// APPLICATION TYPES
// ============================================================================

/**
 * Class journal entry (application format)
 *
 * A journal entry represents what happened in a class on a specific date:
 * - lesson_content: What was covered during the session (Ubumark format)
 * - is_published: Whether students can see this entry (they also need entry_date <= today)
 *
 * Le travail à faire ne vit PAS ici : une séance en porte plusieurs, chacun avec
 * son échéance, dans `journal_entry_homework` (voir `JournalHomeworkItem`).
 */
export interface ClassJournalEntry {
	id: string;
	classId: string;
	entryDate: string; // DATE format YYYY-MM-DD
	lessonContent: string | null;
	isPublished: boolean;
	createdAt: string;
	updatedAt: string;
}

/**
 * One piece of work to do, attached to a session.
 *
 * A session carries a list of these: an exercise for the next lesson and a
 * longer assignment for the week after are two entries, two deadlines — not one
 * block of text under a single date.
 *
 * `dueDate` is null when the server had no next lesson to resolve an absent
 * deadline to: a class whose timetable was never entered — the common case —
 * or a session written so late in the year that none is left before it ends.
 */
/** Une distribution d'une fiche à la classe, telle que l'éditeur du cahier la propose (ADR 0053). */
export interface ClassDistribution {
	id: string;
	title: string | null;
	/** Ouverture (ISO) ; à défaut, date de création. */
	openedAt: string;
}

export interface JournalHomeworkItem {
	id: string;
	content: string;
	dueDate: string | null; // DATE format YYYY-MM-DD
	/**
	 * Distribution retenue par la ligne pour chaque fiche citée (id de fiche → id de
	 * distribution) ; une fiche pas encore ouverte à la classe n'y est pas (ADR 0053).
	 */
	worksheetChoices: Record<string, string>;
}

/**
 * Journal entry with additional class information (for teacher views)
 */
export interface JournalEntryWithClass extends ClassJournalEntry {
	className: string;
	classGrade: string | null;
}

/**
 * Upcoming homework item (for student view)
 */
export interface UpcomingHomework {
	/**
	 * Id du TRAVAIL, pas de la séance.
	 *
	 * Une séance en porte plusieurs : garder l'id de séance ferait deux clés
	 * identiques dans une liste `{#each}`, et Svelte ne rendrait qu'une carte.
	 */
	id: string;
	/** Séance qui porte ce travail — c'est vers elle que la carte navigue. */
	entryId: string;
	/**
	 * Séance publiée : la carte mène à la séance. Non publiée (ADR 0053) : le
	 * travail est montré, la séance reste illisible, la carte n'est pas un lien.
	 */
	entryPublished: boolean;
	classId: string;
	className: string;
	classGrade: string | null;
	entryDate: string; // When it was assigned
	homeworkContent: string;
	homeworkDueDate: string; // When it's due
	daysUntilDue: number;
}

// ============================================================================
// WEEK VIEW TYPES
// ============================================================================

/**
 * Represents one day in the week view
 */
export interface JournalWeekDay {
	/** Date object for this day */
	date: Date;
	/** Day of week (0 = Sunday, 6 = Saturday) */
	dayOfWeek: number;
	/** Is this today? */
	isToday: boolean;
	/** Is this a weekend day? */
	isWeekend: boolean;
	/** The journal entry for this day (if it exists) */
	entry?: ClassJournalEntry;
	/** Does this class have a scheduled session on this day? (from class_schedules) */
	hasScheduledClass?: boolean;
	/**
	 * Combien de travaux à faire cette séance porte.
	 *
	 * Un compte et non un booléen : la grille dit « 2 devoirs », ce qu'un
	 * l'ancienne colonne unique ne pouvait pas exprimer.
	 */
	homeworkCount?: number;
}

/**
 * Week view for a specific class
 * Used by teachers to see/edit entries for the current week
 */
export interface JournalWeekView {
	/** Start of the week (Monday) */
	weekStart: Date;
	/** End of the week (Sunday) */
	weekEnd: Date;
	/** Days of the week with entries */
	days: JournalWeekDay[];
	/** Class information */
	classId: string;
	className: string;
	classGrade: string | null;
}

// ============================================================================
// STATISTICS TYPES
// ============================================================================

/**
 * Simplified day view with basic entry info (for student views)
 */
export interface JournalDayView {
	/** Date object for this day */
	date: Date;
	/** Day of week short name (lun, mar, etc.) */
	dayOfWeek: string;
	/** Is this today? */
	isToday: boolean;
	/** Entry summaries for this day (can be from multiple classes) */
	entries: JournalDayEntry[];
}

/**
 * Entry summary for day view
 */
export interface JournalDayEntry {
	id: string;
	hasLesson: boolean;
	hasHomework: boolean;
	homeworkDueDate: string | null;
	isPublished: boolean;
	className: string;
	classId: string;
}

// ============================================================================
// STATISTICS TYPES
// ============================================================================

/**
 * Statistics for journal entries (teacher dashboard)
 */
export interface JournalStatistics {
	/** Total number of entries for this class */
	totalEntries: number;
	/** Number of published entries */
	publishedEntries: number;
	/** Number of entries with homework */
	entriesWithHomework: number;
	/** Last entry date */
	lastEntryDate: string | null;
	/** Number of entries this month */
	entriesThisMonth: number;
	/** Number of entries this week */
	entriesThisWeek: number;
}

/**
 * État pour une classe d'un exercice Blocs cité par un travail à faire (mon-travail PR 4) :
 * donné à la classe (`open`), pas encore (`closed`), archivé et pas donné (`archived`), ou
 * illisible pour le prof (`unknown` : supprimé, ou privé d'un autre).
 */
export type ClassBlocklyState = 'open' | 'closed' | 'archived' | 'unknown';

/**
 * État pour une classe d'un contrôle cité par un travail à faire (mon-travail PR 6) : donné à
 * la classe (`given`), publié et pas encore donné (`not_given`), archivé et pas donné
 * (`archived`), brouillon (`draft`), ou illisible pour le prof (`unknown` : supprimé, ou d'un
 * autre professeur).
 */
export type ClassAssessmentState = 'given' | 'not_given' | 'archived' | 'draft' | 'unknown';

/**
 * État pour une classe d'un exercice cité par un travail à faire (mon-travail PR 8) : son
 * exercice donné à la classe (`open`), pas encore (`closed`), exercice public d'un autre, ouvert
 * à tous (`public`), ou illisible pour le prof (`unknown` : supprimé, ou privé d'un autre).
 */
export type ClassExerciseState = 'open' | 'closed' | 'public' | 'unknown';
