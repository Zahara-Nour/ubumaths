/**
 * Student Work Inbox — Types
 * ===========================
 *
 * Unified surface aggregating all work assigned to a student across the four
 * delivery systems (assessments, exercises a l'unite, worksheets, python).
 *
 * The aggregator (`src/lib/server/student-inbox.ts`) is the single source of
 * truth for the structure populated here. The corresponding UI surfaces
 * (page + home widget) consume `StudentWorkInbox` directly.
 */

import type { SeriesRunResult } from './series-assignment.ts';

export type WorkSource =
	| 'assessment'
	| 'exercise'
	| 'worksheet'
	| 'python'
	| 'python_notebook'
	| 'python_file'
	| 'blockly'
	/** Série donnée à cet élève (chantier `donner-serie`). */
	| 'series'
	/** Travail à faire du cahier de texte, coché « Fait » par l'élève (ADR 0053). */
	| 'homework';

export type WorkStatus = 'todo' | 'done';

/**
 * A single piece of work surfaced to the student, normalized across the four
 * source systems. Identity is `(source, itemId)` (used for dedup when the
 * same item is reachable both directly and via a class assignment).
 */
export interface WorkItem {
	source: WorkSource;
	/** Source item id (evaluation.id, exercise.id, worksheet.id, python_exercise.id, python_notebook.id, python_file.id, blockly_exercise.id). */
	itemId: string;
	/** Row id in the corresponding *_assignments table. */
	assignmentId: string;
	title: string;
	/**
	 * Forme d'une évaluation (« Entraînement », « Course aux nombres ») ; absente
	 * pour les autres sources.
	 */
	formLabel?: string;
	/**
	 * Évaluation : meilleure note sur 20 parmi les tentatives envoyées (Q36) ;
	 * absente (ou null) sans note et pour les autres sources.
	 */
	bestGrade?: number | null;
	/**
	 * Évaluation : une tentative est ouverte (commencée, pas envoyée). Le lien
	 * mène alors à sa reprise, même si une tentative précédente est terminée.
	 */
	resumable?: boolean;
	/**
	 * The class this item reaches the student through, when there is one — used
	 * for display. `null` for a purely individual assignment.
	 *
	 * ⚠️ Do NOT infer the distribution path from this field: an assignment can
	 * target the student's class AND name them individually, in which case both
	 * are set. Read {@link WorkItem.via} instead.
	 */
	classId: string | null;
	className: string | null;
	/**
	 * How the item reaches the student. Dedup precedence keys on this — never on
	 * `classId`, which is display-only.
	 */
	via: 'class' | 'direct';
	/** ISO timestamp. null means "no deadline". */
	dueAt: string | null;
	status: WorkStatus;
	/** true when the student has opened the item at least once. Today only tracked for exercises (via `exercise_completions.last_viewed_at`); the 3 other sources hard-code `false`. */
	viewed: boolean;
	/** ISO timestamp of completion. Drives the "Fait recemment" bucket. */
	doneAt: string | null;
	/** Route to the student-facing surface for this item. */
	href: string;
	/** ISO timestamp; used as secondary sort key. */
	assignedAt: string;
	/** Série donnée : la consigne du prof, en texte simple. */
	note?: string | null;
	/** Série donnée et faite : le meilleur de ses passages terminés. */
	seriesResult?: SeriesRunResult | null;
	/**
	 * Travail du cahier de texte seulement : le texte de la ligne, en ubumark,
	 * prêt à lire (pastilles et sujets cachés retirés). La carte le rend au lieu
	 * d'un titre ; `href` est vide (la carte n'est pas un lien, elle porte la
	 * case « Fait »).
	 */
	content?: string;
	/**
	 * Travail du cahier de texte qui cite des fiches (ADR 0053, « Fiche citée »).
	 * Absent pour une ligne sans fiche citée.
	 */
	citedWorksheets?: HomeworkCitedWorksheets;
	/**
	 * Travail du cahier de texte qui cite des exercices Blocs (mon-travail PR 4).
	 * Absent pour une ligne sans exercice Blocs cité.
	 */
	citedBlocks?: HomeworkCitedBlocks;
	/**
	 * Travail du cahier de texte qui cite des contrôles (mon-travail PR 6).
	 * Absent pour une ligne sans contrôle cité.
	 */
	citedAssessments?: HomeworkCitedAssessments;
	/**
	 * Travail du cahier de texte qui cite des exercices (mon-travail PR 8).
	 * Absent pour une ligne sans exercice cité.
	 */
	citedExercises?: HomeworkCitedExercises;
	/**
	 * Travail du cahier de texte qui cite des exercices Python (mon-travail PR 9).
	 * Absent pour une ligne sans exercice Python cité.
	 */
	citedPython?: HomeworkCitedPython;
	/**
	 * Travail du cahier de texte qui cite des séries (mon-travail PR 10).
	 * Absent pour une ligne sans série citée.
	 */
	citedSeries?: HomeworkCitedSeries;
	/**
	 * Travail du cahier de texte qui cite des constructions (mon-travail PR 11).
	 * Absent pour une ligne sans construction citée.
	 */
	citedConstructions?: HomeworkCitedConstructions;
	/**
	 * Travail du cahier de texte qui ne fait que citer (fiches, Blocs, contrôles) : « fait »
	 * automatique, pas de case à cocher, même si l'état des contenus cités est illisible.
	 */
	homeworkAutomatic?: boolean;
}

/** Ce que la carte d'un travail à faire sait des exercices Blocs qu'il cite. */
export interface HomeworkCitedBlocks {
	/** La ligne ne fait que citer (fiches, Blocs) : « fait » automatique, pas de case. */
	automatic: boolean;
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas encore ouvert. */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas encore ouvert à l'élève (point 9). */
	notOpen: boolean;
	/** Exercices réussis / exercices cités. */
	solved: number;
	total: number;
}

/** Ce que la carte d'un travail à faire sait des contrôles qu'il cite. */
export interface HomeworkCitedAssessments {
	/** La ligne ne fait que citer (fiches, Blocs, contrôles) : « fait » automatique, pas de case. */
	automatic: boolean;
	/** Où mène chaque contrôle cité (id d'évaluation en minuscules) ; `null` : pas encore donné. */
	links: Record<string, string | null>;
	/** Un contrôle cité au moins n'est pas encore donné à l'élève. */
	notGiven: boolean;
	/** Contrôles terminés (au moins une tentative envoyée) / contrôles cités. */
	done: number;
	total: number;
}

/** Ce que la carte d'un travail à faire sait des exercices qu'il cite. */
export interface HomeworkCitedExercises {
	/** La ligne ne fait que citer (fiches, Blocs, contrôles, exercices) : « fait » automatique. */
	automatic: boolean;
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas encore ouvert. */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas encore ouvert à l'élève. */
	notOpen: boolean;
	/** Exercices marqués « complétés » / exercices cités. */
	done: number;
	total: number;
}

/** Ce que la carte d'un travail à faire sait des exercices Python qu'il cite (mon-travail PR 9). */
export interface HomeworkCitedPython {
	/** La ligne ne fait que citer des contenus suivis : « fait » automatique, pas de case. */
	automatic: boolean;
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas ouvert à l'élève (Q40). */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas ouvert à l'élève. */
	notOpen: boolean;
	/** Exercices réussis (un essai juste, Q39) / exercices cités. */
	solved: number;
	total: number;
}

/** Ce que la carte d'un travail à faire sait des séries qu'il cite (mon-travail PR 10). */
export interface HomeworkCitedSeries {
	/** « Fait » automatique, pas de case (faux quand une série citée est introuvable). */
	automatic: boolean;
	/** Une série citée au moins est introuvable : l'élève coche lui-même. */
	missing: boolean;
	/** Modèles réussis depuis la séance (Q43) / modèles des séries citées. */
	mastered: number;
	total: number;
}

/**
 * Ce que la carte d'un travail à faire sait des constructions qu'il cite (mon-travail PR 11).
 * Aucun suivi : la ligne garde la coche de l'élève.
 */
export interface HomeworkCitedConstructions {
	/** Où mène chaque construction citée (id en minuscules) ; `null` : pas publiée. */
	links: Record<string, string | null>;
	/** Une construction citée au moins n'est pas disponible (brouillon ou effacée). */
	notOpen: boolean;
}

/** Ce que la carte d'un travail à faire sait des fiches qu'il cite. */
export interface HomeworkCitedWorksheets {
	/**
	 * La ligne ne fait que citer des fiches : « fait » automatique, pas de case
	 * à cocher (point 4). Sinon : l'élève coche, la carte montre l'avancement.
	 */
	automatic: boolean;
	/** Où mène chaque fiche citée (id en minuscules) ; `null` : pas encore ouverte. */
	links: Record<string, string | null>;
	/** Une fiche citée au moins n'est pas encore ouverte à l'élève (point 10). */
	notOpen: boolean;
	/** Exercices positionnés / demandés, fiches ouvertes réunies. */
	progress: { done: number; total: number };
}

/**
 * Inbox grouped into the five sections defined in the spec. Each section is
 * sorted asc by `dueAt`, then desc by `assignedAt` as a tiebreaker.
 */
export interface StudentWorkInbox {
	late: WorkItem[];
	thisWeek: WorkItem[];
	later: WorkItem[];
	noDeadline: WorkItem[];
	doneRecently: WorkItem[];
}
