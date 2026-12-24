/**
 * Server-side Exercise Import/Export Functions
 *
 * Handles exporting and importing exercises in various formats (JSON, Markdown).
 * Includes validation and duplicate detection.
 *
 * @module server/exercise-import-export
 */

import {
	saveExerciseWithVersion,
	splitVersionContent,
	withLatestVersions
} from '#lib/server/exercise-versions.ts';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type {
	Exercise,
	ExerciseExport,
	ExerciseExportV1,
	ExerciseExportV2,
	ImportResult,
	ImportOptions
} from '#lib/exercises/types.ts';
import { getExerciseContentSafe } from '#lib/exercises/types.ts';
import {
	validateExerciseExport,
	sanitizeExerciseForInsert,
	type ValidatedExerciseExport
} from '#lib/exercises/validation.ts';
import {
	serializeToMarkdown,
	parseMarkdownWithFrontmatter
} from '#lib/exercises/markdown-frontmatter.ts';
import { createExercise } from './exercises';
import { syncResourceTags } from './resource-tags';
import { createHash } from 'crypto';
import { createServerLogger } from '#lib/utils/logger.ts';
import { offProgrammeWriteRefusal } from '#lib/server/exercise-off-programme.ts';

const logger = createServerLogger('server/exercise-import-export');

// ============================================================================
// EXPORT FUNCTIONS
// ============================================================================

/**
 * Convert an Exercise database record to clean export format (legacy v1.0)
 *
 * @deprecated Use exerciseToExportV2 for new exports with variations support
 * @param exercise - Exercise from database
 * @returns Clean export format without id, timestamps, created_by (v1.0 format)
 */
export function exerciseToExport(exercise: Exercise): ExerciseExportV1 {
	// Get content from variations (single source of truth)
	const content = getExerciseContentSafe(exercise);
	return {
		version: '1.0',
		title: exercise.title,
		source: exercise.source,
		category: exercise.category,
		tags: exercise.tags,
		statement_md: content.statement_md,
		solution_md: content.solution_md,
		grades: exercise.grades,
		topic: exercise.topic
	};
}

/**
 * Convert an Exercise database record to v2.0 export format with variations
 *
 * @param exercise - Exercise from database
 * @returns Export format v2.0 with variations and shared defaults
 */
export function exerciseToExportV2(exercise: Exercise): ExerciseExportV2 {
	// Cast variations and shared from database JSONB to TypeScript types
	const variations = exercise.variations as Exercise['variations'];
	const shared = exercise.shared as Exercise['shared'];

	// Get content from variations (single source of truth) for legacy fields
	const content = getExerciseContentSafe(exercise);

	return {
		version: '2.0',
		title: exercise.title,
		source: exercise.source,
		category: exercise.category,
		format: exercise.format,
		tags: exercise.tags,
		// Legacy fields populated from variations for backward compatibility
		statement_md: content.statement_md,
		solution_md: content.solution_md,
		grades: exercise.grades,
		extra_grades: exercise.extra_grades,
		off_programme: exercise.off_programme,
		topic: exercise.topic,
		variations: variations,
		shared: shared,
		// Réglages relus par l'import ; le slug n'est pas exporté (il doit rester unique).
		generic_functions: exercise.generic_functions,
		resources: exercise.resources,
		distribution_mode: exercise.distribution_mode
	};
}

/**
 * Export exercise to JSON string (v2.0 format with variations)
 *
 * @param exercise - Exercise to export
 * @param prettyPrint - Whether to pretty-print JSON
 * @returns JSON string in v2.0 format
 */
export function exportExerciseToJSON(exercise: Exercise, prettyPrint = true): string {
	const exportData = exerciseToExportV2(exercise);
	return prettyPrint ? JSON.stringify(exportData, null, 2) : JSON.stringify(exportData);
}

/**
 * Export multiple exercises to JSON string (v2.0 format with variations)
 *
 * @param exercises - Exercises to export
 * @param prettyPrint - Whether to pretty-print JSON
 * @returns JSON string with array of exercises in v2.0 format
 */
export function exportExercisesToJSON(exercises: Exercise[], prettyPrint = true): string {
	const exportData = exercises.map(exerciseToExportV2);
	return prettyPrint ? JSON.stringify(exportData, null, 2) : JSON.stringify(exportData);
}

/**
 * Export exercise to Markdown with frontmatter (v2.0 format with variations)
 *
 * @param exercise - Exercise to export
 * @returns Markdown string with YAML frontmatter in v2.0 format
 */
export function exportExerciseToMarkdown(exercise: Exercise): string {
	const exportData = exerciseToExportV2(exercise);
	return serializeToMarkdown(exportData);
}

// ============================================================================
// IMPORT FUNCTIONS
// ============================================================================

/**
 * Migrate legacy v1.0 format (without variations) to v2.0 format
 *
 * Converts a legacy exercise export to the new variations format by:
 * - Creating a single variation with label "Default"
 * - Moving statement_md and solution_md into the variation
 * - Preserving all other fields
 *
 * @param legacyData - Exercise in v1.0 or v2.0 format
 * @returns Exercise in v2.0 format with variations
 */
function migrateLegacyToVariations(legacyData: ExerciseExport): ExerciseExportV2 {
	// If already v2.0 with variations, return as-is
	if (legacyData.version === '2.0') {
		return legacyData;
	}

	// Create v2.0 format with single "Default" variation
	return {
		...legacyData,
		version: '2.0',
		variations: [
			{
				label: 'Default',
				statement_md: legacyData.statement_md,
				solution_md: legacyData.solution_md
			}
		],
		shared: undefined // No shared defaults for migrated exercises
	};
}

/**
 * Compute hash of exercise content for duplicate detection
 *
 * @param statement - Exercise statement
 * @param title - Exercise title (optional)
 * @returns SHA-256 hash
 */
function computeExerciseHash(statement: string, title?: string): string {
	const content = title ? `${title}:${statement}` : statement;
	return createHash('sha256').update(content.trim()).digest('hex');
}

/** Taille d'une page de lecture des exercices de l'auteur (détection des doublons). */
export const DUPLICATE_SCAN_PAGE_SIZE = 1000;

/**
 * Check if exercise already exists (duplicate detection)
 *
 * @param supabase - Supabase client
 * @param exercise - Exercise data to check (can be v1.0 or v2.0 format)
 * @param userId - User ID performing the check
 * @returns Exercise ID if duplicate exists, null otherwise
 */
async function findDuplicateExercise(
	supabase: SupabaseClient<Database>,
	exercise: ValidatedExerciseExport,
	userId: string
): Promise<string | null> {
	const hash = computeExerciseHash(exercise.statement_md, exercise.title);

	// TOUS les exercices de l'auteur, page par page, dans un ordre stable : un
	// `.limit(100)` sans ordre laissait passer les doublons au-delà des 100
	// premiers, et PostgREST plafonne de toute façon une lecture non bornée.
	for (let from = 0; ; from += DUPLICATE_SCAN_PAGE_SIZE) {
		const { data, error } = await supabase
			.from('exercises')
			.select('id, title')
			.eq('created_by', userId)
			.order('id', { ascending: true })
			.range(from, from + DUPLICATE_SCAN_PAGE_SIZE - 1);

		// Cette lecture sert à détecter un doublon. Une panne rendait « aucun
		// doublon trouvé », et l'import créait une seconde copie de l'exercice.
		if (error) {
			logger.error('[import] Exercices existants illisibles :', error);
			throw new Error(error.message);
		}

		// Contenu comparé : la DERNIÈRE version de chaque exercice (ADR 0044)
		const rows = await withLatestVersions(supabase, data ?? []);
		for (const existing of rows) {
			// Get content from variations (single source of truth)
			const existingContent = getExerciseContentSafe(existing as unknown as Exercise);
			const existingHash = computeExerciseHash(
				existingContent.statement_md,
				existing.title ?? undefined
			);
			if (existingHash === hash) {
				return existing.id;
			}
		}

		if (rows.length < DUPLICATE_SCAN_PAGE_SIZE) return null;
	}
}

/**
 * `statement_md` / `solution_md` du format d'échange ne sont pas des colonnes d'`exercises` :
 * l'énoncé et la correction vivent dans `variations` (version de l'exercice). Les envoyer à la
 * création faisait refuser l'insertion par PostgREST (« Could not find the 'solution_md' column »),
 * ce que les tests unitaires, qui simulent la base, ne voyaient pas.
 */
function withoutLegacyStatement<T extends { statement_md?: unknown; solution_md?: unknown }>(
	data: T
): Omit<T, 'statement_md' | 'solution_md'> {
	const { statement_md: _statement, solution_md: _solution, ...rest } = data;
	return rest;
}

/**
 * Generate a unique title with " (copie)" suffix for creating copies
 *
 * @param supabase - Supabase client
 * @param baseTitle - Base title to append suffix to
 * @param userId - User ID (to check for existing titles)
 * @returns Unique title with suffix
 */
async function generateUniqueCopyTitle(
	supabase: SupabaseClient<Database>,
	baseTitle: string,
	userId: string
): Promise<string> {
	// Start with " (copie)" suffix
	let suffix = ' (copie)';
	let copyNumber = 2;
	let candidateTitle = baseTitle + suffix;

	// Query user's existing exercise titles
	const { data: exercises, error: exercisesError } = await supabase
		.from('exercises')
		.select('title')
		.eq('created_by', userId);

	// Même piège : la liste des titres existants sert à éviter une collision.
	if (exercisesError) {
		logger.error('[import] Titres existants illisibles :', exercisesError);
		throw new Error(exercisesError.message);
	}

	const existingTitles = new Set(
		(exercises || []).map((ex) => ex.title).filter((title): title is string => title !== null)
	);

	// Keep incrementing until we find a unique title
	while (existingTitles.has(candidateTitle)) {
		suffix = ` (copie ${copyNumber})`;
		candidateTitle = baseTitle + suffix;
		copyNumber++;
	}

	return candidateTitle;
}

/** Message d'une écriture refusée ; en français pour les refus liés au hors programme. */
function writeErrorMessage(err: unknown): string {
	const { code, message } = err as { code?: string; message?: string };
	return offProgrammeWriteRefusal({ code, message }) ?? message ?? 'Failed to save exercise';
}

/**
 * Import a single exercise from JSON data
 *
 * Supports both v1.0 (legacy) and v2.0 (with variations) formats.
 * Legacy exercises are automatically migrated to variations format.
 *
 * @param supabase - Supabase client
 * @param data - Exercise data (unknown type, will be validated)
 * @param userId - User ID performing the import
 * @param options - Import options
 * @returns Import result with success status and exercise ID
 */
export async function importExerciseFromJSON(
	supabase: SupabaseClient<Database>,
	data: unknown,
	userId: string,
	options: ImportOptions = { onDuplicate: 'skip', validate: true }
): Promise<{ success: boolean; exerciseId?: string; error?: string; skipped?: boolean }> {
	// Validate data
	if (options.validate !== false) {
		const validation = validateExerciseExport(data);
		if (!validation.success) {
			return { success: false, error: validation.error };
		}
		data = validation.data;
	}

	let exerciseData = data as ValidatedExerciseExport;

	// Detect version and migrate if legacy format
	const version = exerciseData.version || '1.0';
	if (version === '1.0') {
		// Migrate legacy format to v2.0 with variations
		// The migrateLegacyToVariations function handles the conversion
		const v1Data = exerciseData as ExerciseExportV1;
		const v2Data = migrateLegacyToVariations(v1Data);
		exerciseData = v2Data as ValidatedExerciseExport;
	}

	// Check for duplicates
	const duplicateId = await findDuplicateExercise(supabase, exerciseData, userId);

	if (duplicateId) {
		if (options.onDuplicate === 'skip') {
			return { success: true, skipped: true, exerciseId: duplicateId };
		} else if (options.onDuplicate === 'replace') {
			// Replace existing exercise with new data
			const cleanData = sanitizeExerciseForInsert(exerciseData);
			const { data: existing, error: fetchError } = await supabase
				.from('exercises')
				.select('created_by')
				.eq('id', duplicateId)
				.single();

			if (fetchError || !existing) {
				return { success: false, error: 'Duplicate exercise not found' };
			}

			// Only allow replacing if user owns the exercise (or bypass for admins if needed)
			if (existing.created_by !== userId) {
				return { success: false, error: 'Cannot replace exercise owned by another user' };
			}

			// Tags live in the exercise_tags junction, not on the row. Strip them from
			// the row update and re-sync the junction afterwards (same model as
			// createExercise / updateExercise in server/exercises.ts).
			// statement_md/solution_md live in `variations`, not on the exercise row — drop them too.
			const {
				tags: replaceTags,
				statement_md: _statementMd,
				solution_md: _solutionMd,
				...rowUpdate
			} = cleanData;

			// Ni `is_public` ni `search_indexed` ici : le format d'échange ne les porte
			// pas (Zod les retire), donc remplacer garde la visibilité et la case
			// « Afficher sur Google » de l'exercice existant — jamais de « privé +
			// Google » (CHECK 23514), jamais de Google coché par un fichier.
			// Le contenu remplace celui de la DERNIÈRE version (ADR 0044) ; la fiche d'identité
			// reste sur la ligne d'`exercises`. Les deux sont écrites ensemble : tout ou rien.
			const { identity, content } = splitVersionContent(rowUpdate);
			try {
				await saveExerciseWithVersion(supabase, duplicateId, identity, content);
			} catch (e) {
				logger.error('Failed to replace the imported exercise:', e);
				return {
					success: false,
					error: writeErrorMessage(e)
				};
			}

			// Re-sync tags through the junction. On failure, surface the error so the
			// caller knows the tags weren't applied (the row update itself succeeded).
			try {
				await syncResourceTags(supabase, 'exercise', duplicateId, replaceTags ?? []);
			} catch (e) {
				logger.error('Failed to sync tags while replacing imported exercise:', e);
				return {
					success: false,
					error: e instanceof Error ? e.message : 'Failed to sync tags for exercise'
				};
			}

			return { success: true, exerciseId: duplicateId };
		} else if (options.onDuplicate === 'create-copy') {
			// Create a new exercise with modified title
			const cleanData = sanitizeExerciseForInsert(exerciseData);

			// Generate unique title with " (copie)" suffix
			const newTitle = await generateUniqueCopyTitle(
				supabase,
				exerciseData.title || 'Exercice',
				userId
			);

			// Create new exercise with the unique title
			const result = await createExercise(
				supabase,
				{
					...withoutLegacyStatement(cleanData),
					title: newTitle
				},
				userId
			);

			if (result.error) {
				return { success: false, error: writeErrorMessage(result.error) };
			}

			return { success: true, exerciseId: result.data!.id };
		}
	}

	// Sanitize and create exercise
	const cleanData = sanitizeExerciseForInsert(exerciseData);
	const result = await createExercise(supabase, withoutLegacyStatement(cleanData), userId);

	if (result.error) {
		return { success: false, error: writeErrorMessage(result.error) };
	}

	return { success: true, exerciseId: result.data!.id };
}

/**
 * Import a single exercise from Markdown content
 *
 * @param supabase - Supabase client
 * @param content - Markdown content with frontmatter
 * @param userId - User ID performing the import
 * @param options - Import options
 * @returns Import result with success status and exercise ID
 */
export async function importExerciseFromMarkdown(
	supabase: SupabaseClient<Database>,
	content: string,
	userId: string,
	options: ImportOptions = { onDuplicate: 'skip', validate: true }
): Promise<{ success: boolean; exerciseId?: string; error?: string; skipped?: boolean }> {
	// Parse markdown
	const parseResult = parseMarkdownWithFrontmatter(content);
	if (!parseResult.success) {
		return { success: false, error: parseResult.error };
	}

	// Import parsed data
	return importExerciseFromJSON(supabase, parseResult.data, userId, options);
}

/**
 * Import multiple exercises from JSON array
 *
 * @param supabase - Supabase client
 * @param data - Array of exercise data (unknown type, will be validated)
 * @param userId - User ID performing the import
 * @param options - Import options
 * @returns Import result with statistics
 */
export async function importExercisesFromJSON(
	supabase: SupabaseClient<Database>,
	data: unknown,
	userId: string,
	options: ImportOptions = { onDuplicate: 'skip', validate: true }
): Promise<ImportResult> {
	const result: ImportResult = {
		success: true,
		imported: 0,
		skipped: 0,
		failed: 0,
		importedIds: [],
		errors: []
	};

	// Validate that data is an array
	if (!Array.isArray(data)) {
		result.success = false;
		result.failed = 1;
		result.errors.push({ index: 0, error: 'Data must be an array of exercises' });
		return result;
	}

	// Import each exercise
	for (let i = 0; i < data.length; i++) {
		const exerciseData = data[i];
		const importResult = await importExerciseFromJSON(supabase, exerciseData, userId, options);

		if (!importResult.success) {
			result.failed++;
			result.errors.push({
				index: i,
				title: (exerciseData as ExerciseExport | undefined)?.title,
				error: importResult.error || 'Unknown error'
			});
		} else if (importResult.skipped) {
			result.skipped++;
		} else {
			result.imported++;
			if (importResult.exerciseId) {
				result.importedIds.push(importResult.exerciseId);
			}
		}
	}

	// Set overall success status
	result.success = result.failed === 0;

	return result;
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Generate filename for exercise export
 *
 * @param exercise - Exercise to generate filename for
 * @param format - Export format (json or md)
 * @returns Sanitized filename
 */
export function generateExportFilename(exercise: Exercise, format: 'json' | 'md'): string {
	const title = exercise.title || `exercise-${exercise.id.substring(0, 8)}`;
	const sanitized = title
		.toLowerCase()
		.replace(/[àáâäã]/g, 'a')
		.replace(/[èéêë]/g, 'e')
		.replace(/[ìíîï]/g, 'i')
		.replace(/[òóôöõ]/g, 'o')
		.replace(/[ùúûü]/g, 'u')
		.replace(/[ç]/g, 'c')
		.replace(/[^a-z0-9]+/g, '-')
		.replace(/^-+|-+$/g, '')
		.substring(0, 50);

	return `${sanitized}.${format}`;
}
