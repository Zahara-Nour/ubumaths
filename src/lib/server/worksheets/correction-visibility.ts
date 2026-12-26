/**
 * Correction Visibility Logic
 * ============================
 *
 * Determines whether corrections should be shown to students for worksheet exercises.
 * Implements a hierarchical override system:
 *
 * 1. Assignment-level global toggle (show_corrections)
 * 2. Per-exercise override at assignment level (worksheet_assignment_exercise_settings)
 * 3. Default visibility from worksheet template (worksheet_exercises.correction_visible)
 * 4. Correction release mode timing checks (via correction-release.ts)
 *
 * SECURITY NOTE:
 * These utility functions do NOT verify user authorization directly.
 * Authorization MUST be verified by the caller before invoking these functions.
 * The API endpoints calling these functions use:
 * - `can_access_assignment()` RPC to verify access
 * - RLS policies as defense-in-depth
 *
 * @module server/worksheets/correction-visibility
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { WorksheetAssignmentRow } from '#lib/types/worksheets.ts';
import { canAccessCorrections, type CorrectionReleaseFields } from './correction-release';
import { fetchStudentTrackLabels } from './track-labels.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/worksheets/correction-visibility');

// ============================================================================
// TYPES
// ============================================================================

export interface CorrectionVisibilityContext {
	assignmentId: string;
	showCorrections: boolean;
	releaseAllowed: boolean;
}

// ============================================================================
// SINGLE EXERCISE VISIBILITY
// ============================================================================

/**
 * Determines if a correction should be shown for a specific exercise.
 *
 * Logic (in order):
 * 1. If show_corrections is false on assignment -> no correction
 * 2. Check correction_release_mode timing (immediate, scheduled, after_due, manual)
 * 3. Check exercise-level override in worksheet_assignment_exercise_settings
 * 4. If no override, use worksheet_exercises.correction_visible default
 *
 * @param supabase - Supabase client
 * @param assignmentId - The assignment ID
 * @param worksheetExerciseId - The worksheet_exercise ID
 * @returns Whether the correction should be visible
 */
export async function isCorrectionVisible(
	supabase: SupabaseClient,
	assignmentId: string,
	worksheetExerciseId: string
): Promise<boolean> {
	// Fetch assignment settings
	const { data: assignment, error: assignmentError } = await supabase
		.from('worksheet_assignments')
		.select('*')
		.eq('id', assignmentId)
		.single();

	if (assignmentError || !assignment) {
		// Cannot determine visibility, default to hidden
		return false;
	}

	// Step 1: Check global toggle
	if (!assignment.show_corrections) {
		return false;
	}

	// Step 2: Check correction release timing
	const releaseAccess = canAccessCorrections(
		assignment as WorksheetAssignmentRow,
		'visibility-check'
	);
	if (!releaseAccess.canAccess) {
		return false;
	}

	// Step 3: Check exercise-level override
	const { data: exerciseSetting, error: exerciseSettingError } = await supabase
		.from('worksheet_assignment_exercise_settings')
		.select('show_correction')
		.eq('assignment_id', assignmentId)
		.eq('worksheet_exercise_id', worksheetExerciseId)
		.maybeSingle();

	// ⚠️ Cette exception est ce qui MASQUE une correction. Une panne la rendait
	// `null`, on retombait sur le défaut `?? true`, et la correction s'affichait
	// alors que le professeur l'avait explicitement masquée. Sur un document
	// noté, le repli sûr est de ne pas montrer.
	if (exerciseSettingError) {
		logger.error('[correction-visibility] Exception illisible :', exerciseSettingError);
		return false;
	}

	if (exerciseSetting !== null) {
		// Override exists - use it
		return exerciseSetting.show_correction;
	}

	// Step 4: Use worksheet exercise default
	const { data: worksheetExercise, error: worksheetExerciseError } = await supabase
		.from('worksheet_exercises')
		.select('correction_visible')
		.eq('id', worksheetExerciseId)
		.single();

	// Même raison : le défaut est « visible », donc une panne ouvrait la
	// correction au lieu de la retenir.
	if (worksheetExerciseError) {
		logger.error('[correction-visibility] Réglage par défaut illisible :', worksheetExerciseError);
		return false;
	}

	// Default to true if no setting found (original behavior)
	return worksheetExercise?.correction_visible ?? true;
}

// ============================================================================
// BATCH VISIBILITY (OPTIMIZED)
// ============================================================================

/**
 * Gets correction visibility for multiple exercises at once.
 * Optimized to minimize database queries when checking many exercises.
 *
 * @param supabase - Supabase client
 * @param assignmentId - The assignment ID
 * @param worksheetExerciseIds - Array of worksheet_exercise IDs to check
 * @returns Map of worksheet_exercise_id -> visibility boolean
 */
export async function getCorrectionVisibilityMap(
	supabase: SupabaseClient,
	assignmentId: string,
	worksheetExerciseIds: string[]
): Promise<Map<string, boolean>> {
	const visibilityMap = new Map<string, boolean>();

	// Initialize all to false
	for (const id of worksheetExerciseIds) {
		visibilityMap.set(id, false);
	}

	if (worksheetExerciseIds.length === 0) {
		return visibilityMap;
	}

	// Fetch assignment settings
	const { data: assignment, error: assignmentError } = await supabase
		.from('worksheet_assignments')
		.select('*')
		.eq('id', assignmentId)
		.single();

	if (assignmentError || !assignment) {
		// Cannot determine visibility, all remain false
		return visibilityMap;
	}

	// Step 1: Check global toggle
	if (!assignment.show_corrections) {
		// All corrections hidden
		return visibilityMap;
	}

	// Step 2: Check correction release timing
	const releaseAccess = canAccessCorrections(
		assignment as WorksheetAssignmentRow,
		'visibility-check'
	);
	if (!releaseAccess.canAccess) {
		// Release conditions not met
		return visibilityMap;
	}

	// Step 3: Fetch all exercise-level overrides for this assignment
	const { data: exerciseSettings, error: exerciseSettingsError } = await supabase
		.from('worksheet_assignment_exercise_settings')
		.select('worksheet_exercise_id, show_correction')
		.eq('assignment_id', assignmentId)
		.in('worksheet_exercise_id', worksheetExerciseIds);

	// Sans les exceptions, chaque exercice retombe sur son défaut — souvent
	// « visible ». Une panne dévoilerait donc les corrections masquées : on
	// renvoie une carte entièrement fermée.
	if (exerciseSettingsError) {
		logger.error('[correction-visibility] Exceptions illisibles :', exerciseSettingsError);
		for (const id of worksheetExerciseIds) visibilityMap.set(id, false);
		return visibilityMap;
	}

	// Create a map of overrides
	const overrideMap = new Map<string, boolean>();
	if (exerciseSettings) {
		for (const setting of exerciseSettings) {
			overrideMap.set(setting.worksheet_exercise_id, setting.show_correction);
		}
	}

	// Step 4: Fetch default visibility for all exercises
	const { data: worksheetExercises, error: worksheetExercisesError } = await supabase
		.from('worksheet_exercises')
		.select('id, correction_visible')
		.in('id', worksheetExerciseIds);

	if (worksheetExercisesError) {
		logger.error(
			'[correction-visibility] Réglages par défaut illisibles :',
			worksheetExercisesError
		);
		for (const id of worksheetExerciseIds) visibilityMap.set(id, false);
		return visibilityMap;
	}

	// Create a map of defaults
	const defaultMap = new Map<string, boolean>();
	if (worksheetExercises) {
		for (const exercise of worksheetExercises) {
			defaultMap.set(exercise.id, exercise.correction_visible ?? true);
		}
	}

	// Combine: override takes precedence over default
	for (const id of worksheetExerciseIds) {
		if (overrideMap.has(id)) {
			// Use override
			visibilityMap.set(id, overrideMap.get(id)!);
		} else {
			// Use default (true if not specified)
			visibilityMap.set(id, defaultMap.get(id) ?? true);
		}
	}

	return visibilityMap;
}

/** Une affectation de la liste de l'élève, telle que lue en base */
export interface ListedAssignment {
	id: string;
	show_corrections: boolean | null;
	correction_release_mode: string | null;
	correction_release_at: string | null;
	status: string | null;
}

/** Une ligne de la version que l'élève lit, avec le réglage par défaut de la fiche */
export interface ListedLine {
	id: string;
	correction_visible: boolean | null;
}

/**
 * Parmi les affectations de l'élève connecté, celles dont il peut lire au moins une correction :
 * le badge « Corrections disponibles » de sa liste de fiches (L239). Même règle que
 * {@link getCorrectionVisibilityMap}, en une seule lecture des réglages pour toute la liste.
 *
 * La déclinaison n'est lue que pour une fiche aux corrections en partie masquées : si toutes ses
 * lignes sont visibles, ou aucune, la réponse n'en dépend pas.
 *
 * Une lecture en panne retire le badge et ne ferme pas la liste.
 *
 * @param linesOf - Les lignes de la version que l'élève lit par cette affectation
 */
export async function fetchAssignmentsWithCorrections(
	supabase: App.Locals['supabase'],
	assignments: readonly ListedAssignment[],
	linesOf: (assignmentId: string) => readonly ListedLine[]
): Promise<ReadonlySet<string>> {
	const released = assignments.filter(
		(assignment) =>
			assignment.show_corrections &&
			canAccessCorrections(assignment as CorrectionReleaseFields, 'list-check').canAccess
	);
	if (released.length === 0) return new Set();

	const { data: settings, error: settingsError } = await supabase
		.from('worksheet_assignment_exercise_settings')
		.select('assignment_id, worksheet_exercise_id, show_correction')
		.in(
			'assignment_id',
			released.map((assignment) => assignment.id)
		);

	if (settingsError) {
		logger.error('[correction-visibility] Exceptions de la liste illisibles :', settingsError);
		return new Set();
	}

	const overrides = new Map<string, Map<string, boolean>>();
	for (const setting of settings ?? []) {
		const ofAssignment = overrides.get(setting.assignment_id) ?? new Map<string, boolean>();
		ofAssignment.set(setting.worksheet_exercise_id, setting.show_correction);
		overrides.set(setting.assignment_id, ofAssignment);
	}

	const checked = await Promise.all(
		released.map(async ({ id }) => {
			const lines = linesOf(id);
			const visible = lines.filter(
				(line) => overrides.get(id)?.get(line.id) ?? line.correction_visible ?? true
			);
			if (visible.length === 0) return null;
			if (visible.length === lines.length) return id;
			try {
				const labels = await fetchStudentTrackLabels(supabase, id);
				return visible.some((line) => labels.has(line.id)) ? id : null;
			} catch {
				// Panne déjà journalisée par `fetchStudentTrackLabels`
				return null;
			}
		})
	);
	return new Set(checked.filter((id) => id !== null));
}

/**
 * Checks if corrections are globally enabled for an assignment.
 * This is a quick check without per-exercise resolution.
 *
 * @param supabase - Supabase client
 * @param assignmentId - The assignment ID
 * @returns Context with global settings and release status
 */
export async function getCorrectionContext(
	supabase: SupabaseClient,
	assignmentId: string
): Promise<CorrectionVisibilityContext | null> {
	const { data: assignment, error: assignmentError } = await supabase
		.from('worksheet_assignments')
		.select('*')
		.eq('id', assignmentId)
		.single();

	if (assignmentError || !assignment) {
		return null;
	}

	const releaseAccess = canAccessCorrections(assignment as WorksheetAssignmentRow, 'context-check');

	return {
		assignmentId,
		showCorrections: assignment.show_corrections ?? false,
		releaseAllowed: releaseAccess.canAccess
	};
}
