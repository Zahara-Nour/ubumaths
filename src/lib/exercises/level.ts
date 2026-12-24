/**
 * Niveau calculé d'un exercice (ADR 0058, PR 4).
 *
 * Calculé en base, à la lecture (vue `exercise_levels`) : un niveau est possible si
 * l'exercice a un point du programme de ce niveau et aucun d'un niveau qui vient
 * après ; sans point, d'après ses nœuds. Une liste quand plusieurs niveaux
 * parallèles conviennent (« Tle spé · Tle complémentaires »). « Possible aussi en… » (`extra_grades`) s'y ajoute
 * à la main.
 *
 * Les badges lisent `displayedGrades` : le niveau calculé et l'exception, à défaut
 * les niveaux cochés à la main (`exercises.grades`, jusqu'à la PR 7 qui pose les
 * points des exercices existants).
 */
import { GRADE_CODES, isGradeCode, type GradeCode } from '#lib/types/grades.ts';

// ============================================================================
// Types
// ============================================================================

/** D'où vient le niveau : les points du programme, à défaut les nœuds. */
export type ExerciseLevelBasis = 'points' | 'nodes';

export interface ExerciseLevel {
	/** `null` : ni point ni nœud. */
	basis: ExerciseLevelBasis | null;
	/** Niveaux possibles les plus tôt ; vide = pas de niveau calculé. */
	computed: GradeCode[];
	/** « Possible aussi en… », à la main. */
	extra: GradeCode[];
	/** Nœuds de l'exercice qu'aucun point ne pointe (« hors programme ou pas encore relié »). */
	unlinkedNodeIds: string[];
	/** Hors programme : aucun niveau calculé, seulement ceux de `extra`. */
	offProgramme?: boolean;
}

/** Ce que la page d'édition signale quand il n'y a pas de niveau calculé. */
export type ExerciseLevelProblem = 'unlinked' | 'no_common' | 'no_basis';

/** Ligne de la vue `exercise_levels` (colonnes nullables côté PostgREST). */
export interface ExerciseLevelRow {
	basis: string | null;
	computed_grades: string[] | null;
	extra_grades: string[] | null;
	unlinked_node_ids: string[] | null;
	off_programme: boolean | null;
}

// ============================================================================
// Functions
// ============================================================================

function knownGrades(grades: readonly string[] | null | undefined): GradeCode[] {
	return (grades ?? []).filter(isGradeCode);
}

function inGradeOrder(grades: Iterable<GradeCode>): GradeCode[] {
	const set = new Set(grades);
	return GRADE_CODES.filter((code) => set.has(code));
}

export function levelFromRow(row: ExerciseLevelRow): ExerciseLevel {
	return {
		basis: row.basis === 'points' || row.basis === 'nodes' ? row.basis : null,
		computed: knownGrades(row.computed_grades),
		extra: knownGrades(row.extra_grades),
		unlinkedNodeIds: row.unlinked_node_ids ?? [],
		offProgramme: row.off_programme === true
	};
}

/**
 * Les niveaux à afficher sur un badge : le niveau calculé (à défaut, les niveaux
 * cochés à la main) et « possible aussi en… », dans l'ordre des niveaux, sans doublon.
 * L'exception s'AJOUTE au repli : elle ne cache jamais les niveaux cochés. Hors programme : les
 * niveaux de « possible aussi en… », seuls (même règle que `search_exercise_bank`).
 */
export function displayedGrades(
	level: ExerciseLevel | null | undefined,
	fallback: readonly string[] | null | undefined
): GradeCode[] {
	if (level?.offProgramme) return inGradeOrder(level.extra);
	const base = level && level.computed.length > 0 ? level.computed : knownGrades(fallback);
	return inGradeOrder([...base, ...(level?.extra ?? [])]);
}

/** Pourquoi il n'y a pas de niveau calculé ; `null` s'il y en a un, ou hors programme. */
export function levelProblem(level: ExerciseLevel): ExerciseLevelProblem | null {
	if (level.offProgramme || level.computed.length > 0) return null;
	if (level.unlinkedNodeIds.length > 0) return 'unlinked';
	if (level.basis === null) return 'no_basis';
	return 'no_common';
}
