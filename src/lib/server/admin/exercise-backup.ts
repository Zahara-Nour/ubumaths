/**
 * Admin Exercise Backup/Restore Functions
 *
 * Handles exporting and importing complete exercise backups including:
 * - exercises, with their versions, tags and placement (notions, themes, curriculum points, exam
 *   paper, source type: `exercise-backup-placement.ts`)
 * - exercise_templates
 * - exercise_favorites
 * - exercise_share_tokens
 *
 * @module server/admin/exercise-backup
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import {
	type ExerciseBackup,
	type ExerciseBackupRecord,
	type ExerciseVersionBackupRecord,
	type TemplateBackupRecord,
	type FavoriteBackupRecord,
	type TokenBackupRecord,
	type BackupStats,
	type RestoreOptions,
	type RestoreResult,
	BACKUP_VERSION,
	BACKUP_FORMAT,
	validateBackup,
	validateRestoreOptions
} from '#lib/server/validation/backup.ts';
import { fetchTagNamesForResources, syncResourceTags } from '#lib/server/resource-tags.ts';
import { consistentSearchIndexed } from '#lib/server/exercise-search-indexed.ts';
import { fetchAllPages } from '#lib/server/admin/backup-pages.ts';
import {
	createPlacementRestorer,
	emptyPlacement,
	fetchAllPlacements,
	linksSQL,
	sourceColumnsSQL,
	type PlacementRestorer
} from '#lib/server/admin/exercise-backup-placement.ts';
import { asExerciseFormat } from '#lib/types/exercise-row.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	fetchAllOffProgrammeNotes,
	offProgrammeSQL,
	restoreOffProgramme
} from '#lib/server/exercise-off-programme.ts';

const logger = createServerLogger('server/admin/exercise-backup');

/** Contenu d'un exercice sans version (incohérence de la base) */
const NO_CONTENT = { variations: null, shared: null, generic_functions: null } as const;

/** `.update()` refusé par la RLS : zéro ligne, sans erreur. À compter en échec. */
const NOT_UPDATED = 'Ligne non modifiée par la base';

/** Note de la version créée par la restauration d'une sauvegarde antérieure aux versions */
const RESTORED_NOTE = 'Restaurée depuis une sauvegarde antérieure aux versions';

/**
 * `.single()` traite « zéro ligne » comme une erreur (`PGRST116`). Pendant une
 * restauration, « la ligne n'existe pas encore » est le cas NORMAL : c'est
 * précisément ce qu'on cherche à savoir. Toute autre erreur est une panne, et
 * la faire passer pour une absence conduit à réinsérer par-dessus.
 */
function isFailure<T extends { code?: string }>(error: T | null): error is T {
	return error !== null && error.code !== 'PGRST116';
}

// ============================================================================
// TYPES
// ============================================================================

type SupabaseClientType = SupabaseClient<Database>;

// ============================================================================
// TAG HELPERS (junction <-> portable string[])
// ============================================================================

/**
 * Read the tag names of a backup record, tolerating legacy backups that may have
 * carried them under a differently-typed `tags` field. Always returns string[].
 */
function readBackupRecordTags(record: ExerciseBackupRecord): string[] {
	const raw = (record as { tags?: unknown }).tags;
	if (!Array.isArray(raw)) return [];
	return raw.filter((t): t is string => typeof t === 'string' && t.length > 0);
}

/**
 * Attach a backup record's tags to the exercise_tags junction (resolving names to
 * catalog ids, auto-creating missing tags). Mirrors the create-path in
 * `server/exercises.ts`.
 *
 * On failure we do NOT roll back the already-restored exercise row (restore is
 * best-effort, per-record). Instead we record a non-fatal error so the operator
 * sees the junction inconsistency in the result, matching how the row write path
 * surfaces partial failures.
 */
async function attachBackupTags(
	supabase: SupabaseClientType,
	exerciseId: string,
	tagNames: string[],
	result: RestoreResult,
	recordId: string
): Promise<void> {
	try {
		await syncResourceTags(supabase, 'exercise', exerciseId, tagNames);
	} catch (err) {
		result.errors.push({
			table: 'resource_tags',
			record_id: recordId,
			error: `Impossible de rattacher les étiquettes : ${err instanceof Error ? err.message : String(err)}`
		});
	}
}

// ============================================================================
// EXPORT FUNCTIONS
// ============================================================================

/**
 * Get backup statistics for all exercise tables
 *
 * @param supabase - Client rendu par `requireBackupAdmin` (la RLS cacherait les lignes privées)
 * @returns Record counts for all tables
 */
export async function getBackupStats(supabase: SupabaseClientType): Promise<BackupStats> {
	// Count exercises
	const { count: exercisesCount, error: exercisesError } = await supabase
		.from('exercises')
		.select('*', { count: 'exact', head: true });

	if (exercisesError) {
		throw new Error(`Impossible de compter les exercices : ${exercisesError.message}`);
	}

	// Count templates
	const { count: templatesCount, error: templatesError } = await supabase
		.from('exercise_templates')
		.select('*', { count: 'exact', head: true });

	if (templatesError) {
		throw new Error(`Impossible de compter les modèles : ${templatesError.message}`);
	}

	// Count favorites
	const { count: favoritesCount, error: favoritesError } = await supabase
		.from('exercise_favorites')
		.select('*', { count: 'exact', head: true });

	if (favoritesError) {
		throw new Error(`Impossible de compter les favoris : ${favoritesError.message}`);
	}

	// Count share tokens
	const { count: tokensCount, error: tokensError } = await supabase
		.from('exercise_share_tokens')
		.select('*', { count: 'exact', head: true });

	if (tokensError) {
		throw new Error(`Impossible de compter les liens de partage : ${tokensError.message}`);
	}

	const exercises = exercisesCount ?? 0;
	const exercise_templates = templatesCount ?? 0;
	const exercise_favorites = favoritesCount ?? 0;
	const exercise_share_tokens = tokensCount ?? 0;

	return {
		exercises,
		exercise_templates,
		exercise_favorites,
		exercise_share_tokens,
		total: exercises + exercise_templates + exercise_favorites + exercise_share_tokens
	};
}

/**
 * Export all exercise data to JSON backup format
 *
 * @param supabase - Client rendu par `requireBackupAdmin` (la RLS cacherait les lignes privées)
 * @param adminEmail - Email of admin performing the backup (for audit trail)
 * @returns Complete backup object
 */
export async function exportBackupJSON(
	supabase: SupabaseClientType,
	adminEmail: string
): Promise<ExerciseBackup> {
	// Les tags viennent de `resource_tags`, lue en requêtes groupées après
	// celle-ci. Le format de sauvegarde continue d'émettre `tags: string[]` pour
	// rester portable ; seule la source a changé.
	const exercises = await fetchAllPages('Impossible de charger les exercices', (from, to) =>
		supabase
			.from('exercises')
			.select('*, profiles:created_by (email)')
			.order('created_at')
			.order('id')
			.range(from, to)
	);

	// Toutes les versions de tous les exercices (ADR 0044), par numéro croissant
	const versionsByExercise = await fetchAllVersions(supabase);

	// Notions, thèmes et points du programme
	const placements = await fetchAllPlacements(supabase);
	const offProgrammeNotes = await fetchAllOffProgrammeNotes(supabase);

	// Tags depuis `resource_tags`, en requêtes groupées.
	const tagsByExercise = await fetchAllTagNames(
		supabase,
		exercises.map((ex) => ex.id)
	);

	// Fetch all templates with creator emails
	const templates = await fetchAllPages('Impossible de charger les modèles', (from, to) =>
		supabase
			.from('exercise_templates')
			.select('*, profiles:created_by (email)')
			.order('created_at')
			.order('id')
			.range(from, to)
	);

	// Fetch all favorites with user emails
	const favorites = await fetchAllPages('Impossible de charger les favoris', (from, to) =>
		supabase
			.from('exercise_favorites')
			.select('*, profiles:user_id (email)')
			.order('created_at')
			.order('user_id')
			.order('exercise_id')
			.range(from, to)
	);

	// Fetch all share tokens with creator emails
	const tokens = await fetchAllPages('Impossible de charger les liens de partage', (from, to) =>
		supabase
			.from('exercise_share_tokens')
			.select('*, profiles:created_by (email)')
			.order('created_at')
			.order('id')
			.range(from, to)
	);

	// Transform to backup format
	const exerciseRecords: ExerciseBackupRecord[] = exercises.map((ex) => {
		const profile = ex.profiles as { email: string } | null;
		// Contenu de premier niveau = la DERNIÈRE version (lecteurs de l'ancien format) ; toutes
		// les versions suivent dans `versions` (ADR 0044).
		const versions = versionsByExercise.get(ex.id) ?? [];
		// Exercice sans version (incohérence de la base) : sauvegardé quand même, sans contenu,
		// plutôt que d'interrompre toute la sauvegarde
		const latest = versions.at(-1) ?? NO_CONTENT;
		if (versions.length === 0) logger.error(`[export] Exercice ${ex.id} sans version`);
		// Note: statement_md and solution_md are now in variations, but backup format preserves them for compatibility
		// We extract from the first variation if available, or use empty strings
		const variations = latest.variations as Array<{
			statement_md?: string;
			solution_md?: string;
		}> | null;
		const firstVariation = variations?.[0];
		return {
			id: ex.id,
			slug: ex.slug,
			title: ex.title,
			source: ex.source,
			category: ex.category,
			format: asExerciseFormat(ex.format),
			tags: tagsByExercise.get(ex.id) ?? [],
			statement_md: firstVariation?.statement_md || '',
			solution_md: firstVariation?.solution_md || '',
			grades: ex.grades,
			extra_grades: ex.extra_grades,
			off_programme: ex.off_programme,
			off_programme_note: offProgrammeNotes.get(ex.id) ?? null,
			topic: ex.topic,
			is_public: ex.is_public,
			search_indexed: ex.search_indexed,
			distribution_mode: ex.distribution_mode,
			variables: ex.variables,
			variations: latest.variations,
			shared: latest.shared,
			resources: ex.resources,
			generic_functions: latest.generic_functions,
			translations: ex.translations,
			created_at: ex.created_at,
			updated_at: ex.updated_at,
			created_by: ex.created_by,
			_created_by_email: profile?.email,
			versions,
			exam_paper_id: ex.exam_paper_id,
			exam_exercise_number: ex.exam_exercise_number,
			source_type_id: ex.source_type_id,
			...(placements.get(ex.id) ?? emptyPlacement())
		};
	});

	const templateRecords: TemplateBackupRecord[] = templates.map((t) => {
		const profile = t.profiles as { email: string } | null;
		return {
			id: t.id,
			title: t.title,
			description: t.description,
			template_data: t.template_data,
			is_system: t.is_system,
			created_at: t.created_at,
			updated_at: t.updated_at,
			created_by: t.created_by,
			_created_by_email: profile?.email
		};
	});

	const favoriteRecords: FavoriteBackupRecord[] = favorites.map((f) => {
		const profile = f.profiles as { email: string } | null;
		return {
			user_id: f.user_id,
			exercise_id: f.exercise_id,
			created_at: f.created_at,
			_user_email: profile?.email
		};
	});

	const tokenRecords: TokenBackupRecord[] = tokens.map((t) => {
		const profile = t.profiles as { email: string } | null;
		return {
			id: t.id,
			exercise_id: t.exercise_id,
			token: t.token,
			created_by: t.created_by,
			expires_at: t.expires_at,
			is_active: t.is_active,
			access_count: t.access_count,
			last_accessed_at: t.last_accessed_at,
			created_at: t.created_at,
			_created_by_email: profile?.email
		};
	});

	const backup: ExerciseBackup = {
		version: BACKUP_VERSION,
		format: BACKUP_FORMAT,
		created_at: new Date().toISOString(),
		created_by: adminEmail,
		metadata: {
			tables_included: [
				'exercises',
				'exercise_classifications',
				'exercise_theme_links',
				'exercise_curriculum_points',
				'exercise_templates',
				'exercise_favorites',
				'exercise_share_tokens'
			],
			record_counts: {
				exercises: exerciseRecords.length,
				exercise_templates: templateRecords.length,
				exercise_favorites: favoriteRecords.length,
				exercise_share_tokens: tokenRecords.length
			}
		},
		data: {
			exercises: exerciseRecords,
			exercise_templates: templateRecords,
			exercise_favorites: favoriteRecords,
			exercise_share_tokens: tokenRecords
		}
	};

	return backup;
}

/**
 * Export all exercise data to SQL dump format
 *
 * @param supabase - Client rendu par `requireBackupAdmin` (la RLS cacherait les lignes privées)
 * @param adminEmail - Email of admin performing the backup (for audit trail)
 * @returns SQL dump string
 */
export async function exportBackupSQL(
	supabase: SupabaseClientType,
	adminEmail: string
): Promise<string> {
	const backup = await exportBackupJSON(supabase, adminEmail);

	const lines: string[] = [];
	const timestamp = new Date().toISOString();

	lines.push('-- ============================================================================');
	lines.push('-- Chiphre Exercise Backup - SQL Dump');
	lines.push(`-- Generated: ${timestamp}`);
	lines.push('-- Tables: exercises, exercise_templates, exercise_favorites, exercise_share_tokens');
	lines.push('-- ============================================================================');
	lines.push('');
	lines.push('BEGIN;');
	lines.push('');

	// Helper to escape SQL strings
	const escapeSQL = (value: unknown): string => {
		if (value === null || value === undefined) return 'NULL';
		if (typeof value === 'boolean') return value ? 'TRUE' : 'FALSE';
		if (typeof value === 'number') return String(value);
		if (typeof value === 'object') return `'${JSON.stringify(value).replace(/'/g, "''")}'`;
		return `'${String(value).replace(/'/g, "''")}'`;
	};
	// Colonne text[] : un littéral de tableau Postgres, pas du JSON (`'["f"]'` serait refusé)
	const escapeTextArray = (value: string[] | null | undefined): string =>
		value ? `ARRAY[${value.map((item) => escapeSQL(item)).join(', ')}]::text[]` : 'NULL';

	// Exercises
	if (backup.data.exercises.length > 0) {
		lines.push('-- ============================================================================');
		lines.push('-- EXERCISES');
		lines.push('-- ============================================================================');
		lines.push('');

		for (const ex of backup.data.exercises) {
			// Note: statement_md and solution_md are deprecated in DB schema but preserved in backup for compatibility.
			// Tags are NOT written on the exercises row anymore (legacy `tags` column dropped by the
			// tag-normalization migration); they are emitted as exercise_tags junction rows below.
			// Le contenu (variations, shared, generic_functions) ne vit plus sur `exercises` : il part dans
			// les INSERT INTO exercise_versions qui suivent (ADR 0044).
			const sourceColumns = sourceColumnsSQL(ex, escapeSQL);
			lines.push(`INSERT INTO exercises (
  id, slug, title, source, category, format,
  grades, extra_grades, off_programme, topic, is_public, search_indexed, distribution_mode, variables,
  resources, translations, exam_paper_id, exam_exercise_number, source_type_id,
  created_at, updated_at, created_by
) VALUES (
  ${escapeSQL(ex.id)},
  ${escapeSQL(ex.slug)},
  ${escapeSQL(ex.title)},
  ${escapeSQL(ex.source)},
  ${escapeSQL(ex.category)},
  ${escapeSQL(asExerciseFormat(ex.format))},
  ${escapeTextArray(ex.grades)},
  ${escapeTextArray(ex.extra_grades ?? [])},
  FALSE,
  ${escapeSQL(ex.topic)},
  ${ex.is_public},
  ${consistentSearchIndexed(ex.is_public, ex.search_indexed)},
  ${escapeSQL(ex.distribution_mode)},
  ${escapeSQL(ex.variables)},
  ${escapeSQL(ex.resources)},
  ${escapeSQL(ex.translations ?? null)},
  ${sourceColumns.exam_paper_id},
  ${sourceColumns.exam_exercise_number},
  ${sourceColumns.source_type_id},
  ${escapeSQL(ex.created_at)},
  ${escapeSQL(ex.updated_at)},
  ${escapeSQL(ex.created_by)}
) ON CONFLICT (id) DO UPDATE SET
  slug = EXCLUDED.slug,
  title = EXCLUDED.title,
  source = EXCLUDED.source,
  category = EXCLUDED.category,
  format = EXCLUDED.format,
  grades = EXCLUDED.grades,
  extra_grades = EXCLUDED.extra_grades,
  off_programme = EXCLUDED.off_programme,
  topic = EXCLUDED.topic,
  is_public = EXCLUDED.is_public,
  search_indexed = EXCLUDED.search_indexed,
  distribution_mode = EXCLUDED.distribution_mode,
  variables = EXCLUDED.variables,
  resources = EXCLUDED.resources,
  translations = EXCLUDED.translations,
  exam_paper_id = EXCLUDED.exam_paper_id,
  exam_exercise_number = EXCLUDED.exam_exercise_number,
  source_type_id = EXCLUDED.source_type_id,
  updated_at = EXCLUDED.updated_at;`);
			lines.push('');

			// Versions (ADR 0044) : sauvegarde antérieure → son contenu devient la version 1
			for (const v of backupVersions(ex)) {
				lines.push(`INSERT INTO exercise_versions (
  exercise_id, number, note, variations, shared, generic_functions, created_at, updated_at, created_by
) VALUES (
  ${escapeSQL(ex.id)},
  ${v.number},
  ${escapeSQL(v.note)},
  ${escapeSQL(v.variations)},
  ${escapeSQL(v.shared)},
  ${escapeTextArray(v.generic_functions)},
  ${escapeSQL(v.created_at)},
  ${escapeSQL(v.updated_at)},
  ${escapeSQL(ex.created_by)}
) ON CONFLICT (exercise_id, number) DO UPDATE SET
  note = EXCLUDED.note,
  variations = EXCLUDED.variations,
  shared = EXCLUDED.shared,
  generic_functions = EXCLUDED.generic_functions,
  updated_at = EXCLUDED.updated_at;`);
				lines.push('');
			}

			// Notions, points du programme, thèmes
			lines.push(linksSQL(ex, escapeSQL));
			lines.push('');

			// Hors programme : recoché après les points, que la base refuse avec la case
			lines.push(offProgrammeSQL(ex, escapeSQL));
			lines.push('');

			// Tags via the exercise_tags junction (source of truth since the
			// tag-normalization migration). For each tag name we: (1) ensure the
			// catalog row exists, (2) link it to the exercise via a name sub-select.
			// The catalog `tags` table auto-creates missing names, mirroring the
			// syncResourceTags() behaviour used on the create path.
			const exerciseTags = readBackupRecordTags(ex);
			if (exerciseTags.length > 0) {
				for (const tagName of exerciseTags) {
					// `ON CONFLICT (slug)` et non `(name)` : l'unicité du catalogue porte
					// sur la forme canonique. L'ancienne écriture visait une contrainte
					// qui n'a jamais existé et aurait échoué en 42P10.
					lines.push(
						`INSERT INTO tags (name) VALUES (${escapeSQL(tagName)}) ON CONFLICT (slug) DO NOTHING;`
					);
					// La jonction est `resource_tags` depuis 20260908180000, et la
					// correspondance se fait par slug pour retrouver la ligne même si
					// une autre orthographe l'avait déjà créée.
					lines.push(
						`INSERT INTO resource_tags (resource_kind, resource_id, tag_id)\n` +
							`SELECT 'exercise', ${escapeSQL(ex.id)}, id FROM tags\n` +
							`WHERE slug = public.tag_slug(${escapeSQL(tagName)})\n` +
							`ON CONFLICT DO NOTHING;`
					);
				}
				lines.push('');
			}
		}
	}

	// Templates
	if (backup.data.exercise_templates.length > 0) {
		lines.push('-- ============================================================================');
		lines.push('-- EXERCISE TEMPLATES');
		lines.push('-- ============================================================================');
		lines.push('');

		for (const t of backup.data.exercise_templates) {
			lines.push(`INSERT INTO exercise_templates (
  id, title, description, template_data, is_system, created_at, updated_at, created_by
) VALUES (
  ${escapeSQL(t.id)},
  ${escapeSQL(t.title)},
  ${escapeSQL(t.description)},
  ${escapeSQL(t.template_data)},
  ${t.is_system},
  ${escapeSQL(t.created_at)},
  ${escapeSQL(t.updated_at)},
  ${escapeSQL(t.created_by)}
) ON CONFLICT (id) DO UPDATE SET
  title = EXCLUDED.title,
  description = EXCLUDED.description,
  template_data = EXCLUDED.template_data,
  is_system = EXCLUDED.is_system,
  updated_at = EXCLUDED.updated_at;`);
			lines.push('');
		}
	}

	// Favorites
	if (backup.data.exercise_favorites.length > 0) {
		lines.push('-- ============================================================================');
		lines.push('-- EXERCISE FAVORITES');
		lines.push('-- ============================================================================');
		lines.push('');

		for (const f of backup.data.exercise_favorites) {
			lines.push(`INSERT INTO exercise_favorites (user_id, exercise_id, created_at)
VALUES (${escapeSQL(f.user_id)}, ${escapeSQL(f.exercise_id)}, ${escapeSQL(f.created_at)})
ON CONFLICT (user_id, exercise_id) DO NOTHING;`);
			lines.push('');
		}
	}

	// Share Tokens
	if (backup.data.exercise_share_tokens.length > 0) {
		lines.push('-- ============================================================================');
		lines.push('-- EXERCISE SHARE TOKENS');
		lines.push('-- ============================================================================');
		lines.push('');

		for (const t of backup.data.exercise_share_tokens) {
			lines.push(`INSERT INTO exercise_share_tokens (
  id, exercise_id, token, created_by, expires_at, is_active, access_count, last_accessed_at, created_at
) VALUES (
  ${escapeSQL(t.id)},
  ${escapeSQL(t.exercise_id)},
  ${escapeSQL(t.token)},
  ${escapeSQL(t.created_by)},
  ${escapeSQL(t.expires_at)},
  ${t.is_active},
  ${t.access_count},
  ${escapeSQL(t.last_accessed_at)},
  ${escapeSQL(t.created_at)}
) ON CONFLICT (id) DO UPDATE SET
  expires_at = EXCLUDED.expires_at,
  is_active = EXCLUDED.is_active AND exercise_share_tokens.is_active,
  access_count = EXCLUDED.access_count,
  last_accessed_at = EXCLUDED.last_accessed_at;`);
			lines.push('');
		}
	}

	lines.push('COMMIT;');
	lines.push('');
	lines.push('-- End of backup');

	return lines.join('\n');
}

// ============================================================================
// IMPORT/RESTORE FUNCTIONS
// ============================================================================

/**
 * Restore exercise data from a backup
 *
 * @param supabase - Client rendu par `requireBackupAdmin` (la RLS cacherait les lignes privées)
 * @param backupData - Backup data (will be validated)
 * @param options - Restore options
 * @returns Restore result with statistics
 */
export async function restoreFromBackup(
	supabase: SupabaseClientType,
	backupData: unknown,
	options: unknown
): Promise<RestoreResult> {
	// Validate backup
	const backupValidation = validateBackup(backupData);
	if (!backupValidation.success || !backupValidation.data) {
		return {
			success: false,
			stats: {
				exercises: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_favorites: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_share_tokens: { imported: 0, skipped: 0, replaced: 0, failed: 0 }
			},
			errors: [
				{
					table: 'backup',
					record_id: '',
					error: backupValidation.error ?? 'Une erreur inattendue s’est produite'
				}
			]
		};
	}

	// Validate options
	const optionsValidation = validateRestoreOptions(options);
	if (!optionsValidation.success || !optionsValidation.data) {
		return {
			success: false,
			stats: {
				exercises: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_favorites: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
				exercise_share_tokens: { imported: 0, skipped: 0, replaced: 0, failed: 0 }
			},
			errors: [
				{
					table: 'options',
					record_id: '',
					error: optionsValidation.error ?? 'Une erreur inattendue s’est produite'
				}
			]
		};
	}

	const backup = backupValidation.data;
	const opts = optionsValidation.data;

	const result: RestoreResult = {
		success: true,
		stats: {
			exercises: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
			exercise_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
			exercise_favorites: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
			exercise_share_tokens: { imported: 0, skipped: 0, replaced: 0, failed: 0 }
		},
		errors: []
	};

	// ⚠️ Ces ensembles servent à valider les clés étrangères de chaque
	// enregistrement restauré. Une panne les vidait : TOUS les enregistrements
	// étaient alors jugés invalides, et la restauration s'annonçait réussie avec
	// zéro ligne écrite.
	const existingUsers = await fetchAllPages('Comptes illisibles', (from, to) =>
		supabase
			.from('profiles')
			.select('id')
			// Jamais un élève : l'auteur lit l'exercice et ses corrigés, et peut le partager
			.in('role', ['teacher', 'admin'])
			.order('id')
			.range(from, to)
	);
	const validUserIds = new Set(existingUsers.map((u) => u.id));

	// 1. Restore exercises (no FK dependencies in backup scope)
	const placement = createPlacementRestorer(supabase, result);
	await restoreExercises(supabase, backup.data.exercises, opts, validUserIds, placement, result);

	// Get existing exercise IDs after restore
	const existingExercises = await fetchAllPages('Exercices illisibles', (from, to) =>
		supabase.from('exercises').select('id').order('id').range(from, to)
	);
	const validExerciseIds = new Set(existingExercises.map((e) => e.id));

	// 2. Restore templates
	await restoreTemplates(supabase, backup.data.exercise_templates, opts, validUserIds, result);

	// 3. Restore favorites (depends on exercises and users)
	await restoreFavorites(
		supabase,
		backup.data.exercise_favorites,
		opts,
		validUserIds,
		validExerciseIds,
		result
	);

	// 4. Restore share tokens (depends on exercises and users)
	await restoreTokens(
		supabase,
		backup.data.exercise_share_tokens,
		opts,
		validUserIds,
		validExerciseIds,
		result
	);

	// Set overall success
	result.success = result.errors.length === 0;

	return result;
}

/** Identifiants par lecture des étiquettes : ils partent dans l'adresse, dont la taille est bornée */
const TAGS_BATCH_SIZE = 50;

/** Les étiquettes de tous les exercices, par lots d'identifiants. */
async function fetchAllTagNames(
	supabase: SupabaseClientType,
	exerciseIds: string[]
): Promise<Map<string, string[]>> {
	const byExercise = new Map<string, string[]>();
	for (let start = 0; start < exerciseIds.length; start += TAGS_BATCH_SIZE) {
		const batch = exerciseIds.slice(start, start + TAGS_BATCH_SIZE);
		const names = await fetchTagNamesForResources(supabase, 'exercise', batch);
		for (const [id, tags] of names) byExercise.set(id, tags);
	}
	return byExercise;
}

/** Toutes les versions de tous les exercices, rangées par exercice, numéro croissant. */
async function fetchAllVersions(
	supabase: SupabaseClientType
): Promise<Map<string, ExerciseVersionBackupRecord[]>> {
	const rows = await fetchAllPages('Impossible de charger les versions', (from, to) =>
		supabase
			.from('exercise_versions')
			.select(
				'exercise_id, number, note, variations, shared, generic_functions, created_at, updated_at'
			)
			.order('exercise_id')
			.order('number')
			.range(from, to)
	);
	const byExercise = new Map<string, ExerciseVersionBackupRecord[]>();
	for (const { exercise_id, ...version } of rows) {
		const list = byExercise.get(exercise_id) ?? [];
		list.push(version);
		byExercise.set(exercise_id, list);
	}
	return byExercise;
}

/**
 * Les versions d'un enregistrement : les siennes, ou, pour une sauvegarde antérieure aux
 * versions, son contenu comme version 1 (ADR 0044).
 */
function backupVersions(record: ExerciseBackupRecord): ExerciseVersionBackupRecord[] {
	if (record.versions && record.versions.length > 0) return record.versions;
	return [
		{
			number: 1,
			note: null,
			variations: record.variations,
			shared: record.shared,
			generic_functions: record.generic_functions,
			created_at: record.created_at,
			updated_at: record.updated_at
		}
	];
}

/**
 * Écrit les versions d'un exercice restauré.
 * - Sauvegarde avec versions : par numéro (une version déjà en base au même numéro est remplacée ;
 *   une version plus récente que la sauvegarde reste).
 * - Sauvegarde antérieure aux versions : son contenu devient la version 1 d'un exercice qui n'en a
 *   pas ; un exercice qui en a déjà reçoit une NOUVELLE version (jamais la v1 qu'une fiche pointe
 *   peut-être), sauf si son contenu est déjà celui de la dernière.
 * `.select()` : un refus RLS rend zéro ligne, sans erreur.
 */
async function restoreVersions(
	supabase: SupabaseClientType,
	record: ExerciseBackupRecord,
	createdBy: string,
	result: RestoreResult
): Promise<void> {
	const fail = (error: string) =>
		result.errors.push({ table: 'exercise_versions', record_id: record.id, error });

	// `versions` absent : sauvegarde antérieure aux versions. `[]` : exercice exporté sans version
	// (incohérence de la base) — rien à restaurer s'il en a, sinon une v1 de son contenu.
	const legacy = record.versions === undefined;
	if (!record.versions || record.versions.length === 0) {
		const { data: existing, error: readError } = await supabase
			.from('exercise_versions')
			.select('number, variations, shared, generic_functions')
			.eq('exercise_id', record.id)
			.order('number', { ascending: false })
			.limit(1);
		if (readError) return void fail(readError.message);
		const latest = existing?.[0];
		if (latest) {
			if (!legacy || sameContent(latest, record)) return;
			const { data, error } = await supabase
				.from('exercise_versions')
				.insert({
					exercise_id: record.id,
					number: latest.number + 1,
					note: RESTORED_NOTE,
					variations: (record.variations ?? null) as Json | null,
					shared: (record.shared ?? null) as Json | null,
					generic_functions: record.generic_functions,
					created_by: createdBy
				})
				.select('id');
			if (error || (data ?? []).length !== 1) fail(error?.message ?? 'version non écrite');
			return;
		}
	}

	const rows = backupVersions(record).map((v) => ({
		exercise_id: record.id,
		number: v.number,
		note: v.note,
		variations: (v.variations ?? null) as Json | null,
		shared: (v.shared ?? null) as Json | null,
		generic_functions: v.generic_functions,
		created_at: v.created_at,
		updated_at: v.updated_at,
		created_by: createdBy
	}));
	const { data, error } = await supabase
		.from('exercise_versions')
		.upsert(rows, { onConflict: 'exercise_id,number' })
		.select('id');
	if (error || (data ?? []).length !== rows.length) {
		fail(error?.message ?? `${(data ?? []).length} version(s) écrite(s) sur ${rows.length}`);
	}
}

/** Même contenu (comparaison JSON : jsonb rend les clés dans son propre ordre, on les trie) */
function sameContent(
	a: { variations: unknown; shared: unknown; generic_functions: string[] | null },
	b: { variations?: unknown; shared?: unknown; generic_functions: string[] | null }
): boolean {
	return (
		stableJson(a.variations) === stableJson(b.variations ?? null) &&
		stableJson(a.shared) === stableJson(b.shared ?? null) &&
		stableJson(a.generic_functions) === stableJson(b.generic_functions)
	);
}

function stableJson(value: unknown): string {
	return JSON.stringify(value, (_key, v: unknown) =>
		v && typeof v === 'object' && !Array.isArray(v)
			? Object.fromEntries(Object.entries(v).sort(([x], [y]) => x.localeCompare(y)))
			: v
	);
}

/**
 * Restore exercises table
 */
async function restoreExercises(
	supabase: SupabaseClientType,
	records: ExerciseBackupRecord[],
	options: RestoreOptions,
	validUserIds: Set<string>,
	placement: PlacementRestorer,
	result: RestoreResult
): Promise<void> {
	for (const record of records) {
		try {
			// Check if created_by exists
			let createdBy = record.created_by;
			if (!validUserIds.has(createdBy)) {
				if (options.reassign_orphans_to_admin && options.admin_id) {
					createdBy = options.admin_id;
				} else {
					result.stats.exercises.skipped++;
					result.errors.push({
						table: 'exercises',
						record_id: record.id,
						error: `L’utilisateur ${createdBy} n’existe pas, ou n’est ni prof ni admin`
					});
					continue;
				}
			}

			// Check if exercise exists
			const { data: existing, error: existingError } = await supabase
				.from('exercises')
				.select('id')
				.eq('id', record.id)
				.single();

			// « La ligne n’existe pas encore » est le cas normal ici. Une PANNE
			// prenait le même visage, et l’enregistrement partait en insertion
			// par-dessus une ligne qu’on n’avait simplement pas su lire.
			if (isFailure(existingError)) {
				logger.error('[restore] Lecture impossible (exercises) :', existingError);
				throw new Error(existingError.message);
			}

			// Tags live in the exercise_tags junction, never on the row. Read them
			// from the backup record (tolerating legacy backups that carried them
			// at row level) and attach via the junction after the row write.
			const recordTags = readBackupRecordTags(record);

			if (existing) {
				if (options.conflict_strategy === 'skip') {
					result.stats.exercises.skipped++;
					continue;
				}

				const sourceColumns = await placement.sourceColumns(record);

				// Replace - Note: statement_md and solution_md are no longer in DB schema.
				// Tags are NOT written here; they go through the junction below.
				const { data: updated, error } = await supabase
					.from('exercises')
					.update({
						slug: record.slug,
						title: record.title,
						source: record.source,
						category: record.category,
						// Sauvegarde antérieure à la colonne : le format en place reste
						...(record.format !== undefined && { format: record.format }),
						grades: record.grades,
						// Sauvegarde antérieure à la colonne : l'exception en place reste
						...(record.extra_grades !== undefined && { extra_grades: record.extra_grades }),
						// Décochée ici, avant les points ; recochée après eux (`restoreOffProgramme`)
						...(record.off_programme === false && { off_programme: false }),
						topic: record.topic,
						is_public: record.is_public,
						// Même écriture que is_public : la base refuse « privé + Google »,
						// et une sauvegarde ne coche jamais Google implicitement.
						search_indexed: consistentSearchIndexed(record.is_public, record.search_indexed),
						distribution_mode: record.distribution_mode,
						variables: record.variables as NonNullable<Json>,
						resources: record.resources as Json | null,
						// Sauvegarde antérieure à la colonne : le titre anglais en place reste
						...(record.translations !== undefined && {
							translations: record.translations as Json | null
						}),
						...sourceColumns,
						updated_at: new Date().toISOString()
					})
					.eq('id', record.id)
					.select('id');

				if (error || updated.length !== 1) {
					result.stats.exercises.failed++;
					result.errors.push({
						table: 'exercises',
						record_id: record.id,
						error: error?.message ?? NOT_UPDATED
					});
				} else {
					await restoreVersions(supabase, record, createdBy, result);
					await attachBackupTags(supabase, record.id, recordTags, result, record.id);
					await placement.restoreLinks(record);
					await restoreOffProgramme(supabase, record, result);
					result.stats.exercises.replaced++;
				}
			} else {
				// Insert new - use type assertion for id since backup restore needs explicit id.
				// Note: statement_md and solution_md are no longer in DB schema; tags go
				// through the junction below, not the row.
				const insertData = {
					id: record.id,
					slug: record.slug,
					title: record.title,
					source: record.source,
					category: record.category,
					...(record.format !== undefined && { format: record.format }),
					grades: record.grades,
					...(record.extra_grades !== undefined && { extra_grades: record.extra_grades }),
					topic: record.topic,
					is_public: record.is_public,
					search_indexed: consistentSearchIndexed(record.is_public, record.search_indexed),
					distribution_mode: record.distribution_mode,
					variables: record.variables as Json,
					resources: record.resources as Json | null,
					translations: (record.translations ?? null) as Json | null,
					...(await placement.sourceColumns(record)),
					created_at: record.created_at,
					updated_at: record.updated_at,
					created_by: createdBy
				} as Database['public']['Tables']['exercises']['Insert'] & { id: string };
				const { error } = await supabase.from('exercises').insert(insertData);

				if (error) {
					result.stats.exercises.failed++;
					result.errors.push({ table: 'exercises', record_id: record.id, error: error.message });
				} else {
					await restoreVersions(supabase, record, createdBy, result);
					await attachBackupTags(supabase, record.id, recordTags, result, record.id);
					await placement.restoreLinks(record);
					await restoreOffProgramme(supabase, record, result);
					result.stats.exercises.imported++;
				}
			}
		} catch (err) {
			result.stats.exercises.failed++;
			result.errors.push({ table: 'exercises', record_id: record.id, error: String(err) });
		}
	}
}

/**
 * Restore exercise_templates table
 */
async function restoreTemplates(
	supabase: SupabaseClientType,
	records: TemplateBackupRecord[],
	options: RestoreOptions,
	validUserIds: Set<string>,
	result: RestoreResult
): Promise<void> {
	for (const record of records) {
		try {
			// Check if created_by exists (can be null for system templates)
			let createdBy = record.created_by;
			if (createdBy && !validUserIds.has(createdBy)) {
				if (options.reassign_orphans_to_admin && options.admin_id) {
					createdBy = options.admin_id;
				} else {
					result.stats.exercise_templates.skipped++;
					result.errors.push({
						table: 'exercise_templates',
						record_id: record.id,
						error: `L’utilisateur ${createdBy} n’existe pas, ou n’est ni prof ni admin`
					});
					continue;
				}
			}

			// Check if template exists
			const { data: existing, error: existingError } = await supabase
				.from('exercise_templates')
				.select('id')
				.eq('id', record.id)
				.single();

			// « La ligne n’existe pas encore » est le cas normal ici. Une PANNE
			// prenait le même visage, et l’enregistrement partait en insertion
			// par-dessus une ligne qu’on n’avait simplement pas su lire.
			if (isFailure(existingError)) {
				logger.error('[restore] Lecture impossible (exercise_templates) :', existingError);
				throw new Error(existingError.message);
			}

			if (existing) {
				if (options.conflict_strategy === 'skip') {
					result.stats.exercise_templates.skipped++;
					continue;
				}

				// Replace
				const { data: updated, error } = await supabase
					.from('exercise_templates')
					.update({
						title: record.title,
						description: record.description,
						template_data: record.template_data as NonNullable<Json>,
						is_system: record.is_system,
						updated_at: new Date().toISOString()
					})
					.eq('id', record.id)
					.select('id');

				if (error || updated.length !== 1) {
					result.stats.exercise_templates.failed++;
					result.errors.push({
						table: 'exercise_templates',
						record_id: record.id,
						error: error?.message ?? NOT_UPDATED
					});
				} else {
					result.stats.exercise_templates.replaced++;
				}
			} else {
				// Insert new - use type assertion for id since backup restore needs explicit id
				const insertData = {
					id: record.id,
					title: record.title,
					description: record.description,
					template_data: record.template_data as Json,
					is_system: record.is_system,
					created_at: record.created_at,
					updated_at: record.updated_at,
					created_by: createdBy
				} as Database['public']['Tables']['exercise_templates']['Insert'] & { id: string };
				const { error } = await supabase.from('exercise_templates').insert(insertData);

				if (error) {
					result.stats.exercise_templates.failed++;
					result.errors.push({
						table: 'exercise_templates',
						record_id: record.id,
						error: error.message
					});
				} else {
					result.stats.exercise_templates.imported++;
				}
			}
		} catch (err) {
			result.stats.exercise_templates.failed++;
			result.errors.push({ table: 'exercise_templates', record_id: record.id, error: String(err) });
		}
	}
}

/**
 * Restore exercise_favorites table
 */
async function restoreFavorites(
	supabase: SupabaseClientType,
	records: FavoriteBackupRecord[],
	options: RestoreOptions,
	validUserIds: Set<string>,
	validExerciseIds: Set<string>,
	result: RestoreResult
): Promise<void> {
	for (const record of records) {
		const recordId = `${record.user_id}:${record.exercise_id}`;

		try {
			// Validate FK references
			if (!validUserIds.has(record.user_id)) {
				result.stats.exercise_favorites.skipped++;
				result.errors.push({
					table: 'exercise_favorites',
					record_id: recordId,
					error: `L’utilisateur ${record.user_id} n’existe pas, ou n’est ni prof ni admin`
				});
				continue;
			}

			if (!validExerciseIds.has(record.exercise_id)) {
				result.stats.exercise_favorites.skipped++;
				result.errors.push({
					table: 'exercise_favorites',
					record_id: recordId,
					error: `L’exercice ${record.exercise_id} n’existe pas`
				});
				continue;
			}

			// Check if favorite exists
			const { data: existing, error: existingError } = await supabase
				.from('exercise_favorites')
				.select('user_id')
				.eq('user_id', record.user_id)
				.eq('exercise_id', record.exercise_id)
				.single();

			// « La ligne n’existe pas encore » est le cas normal ici. Une PANNE
			// prenait le même visage, et l’enregistrement partait en insertion
			// par-dessus une ligne qu’on n’avait simplement pas su lire.
			if (isFailure(existingError)) {
				logger.error('[restore] Lecture impossible (exercise_favorites) :', existingError);
				throw new Error(existingError.message);
			}

			if (existing) {
				// Favorites can't be replaced - just skip
				result.stats.exercise_favorites.skipped++;
				continue;
			}

			// Insert new
			const { error } = await supabase.from('exercise_favorites').insert({
				user_id: record.user_id,
				exercise_id: record.exercise_id,
				created_at: record.created_at
			});

			if (error) {
				result.stats.exercise_favorites.failed++;
				result.errors.push({
					table: 'exercise_favorites',
					record_id: recordId,
					error: error.message
				});
			} else {
				result.stats.exercise_favorites.imported++;
			}
		} catch (err) {
			result.stats.exercise_favorites.failed++;
			result.errors.push({ table: 'exercise_favorites', record_id: recordId, error: String(err) });
		}
	}
}

/**
 * Restore exercise_share_tokens table
 */
async function restoreTokens(
	supabase: SupabaseClientType,
	records: TokenBackupRecord[],
	options: RestoreOptions,
	validUserIds: Set<string>,
	validExerciseIds: Set<string>,
	result: RestoreResult
): Promise<void> {
	for (const record of records) {
		try {
			// Validate FK references
			let createdBy = record.created_by;
			if (!validUserIds.has(createdBy)) {
				if (options.reassign_orphans_to_admin && options.admin_id) {
					createdBy = options.admin_id;
				} else {
					result.stats.exercise_share_tokens.skipped++;
					result.errors.push({
						table: 'exercise_share_tokens',
						record_id: record.id,
						error: `L’utilisateur ${createdBy} n’existe pas, ou n’est ni prof ni admin`
					});
					continue;
				}
			}

			if (!validExerciseIds.has(record.exercise_id)) {
				result.stats.exercise_share_tokens.skipped++;
				result.errors.push({
					table: 'exercise_share_tokens',
					record_id: record.id,
					error: `L’exercice ${record.exercise_id} n’existe pas`
				});
				continue;
			}

			// Check if token exists
			const { data: existing, error: existingError } = await supabase
				.from('exercise_share_tokens')
				.select('id, is_active')
				.eq('id', record.id)
				.single();

			// « La ligne n’existe pas encore » est le cas normal ici. Une PANNE
			// prenait le même visage, et l’enregistrement partait en insertion
			// par-dessus une ligne qu’on n’avait simplement pas su lire.
			if (isFailure(existingError)) {
				logger.error('[restore] Lecture impossible (exercise_share_tokens) :', existingError);
				throw new Error(existingError.message);
			}

			if (existing) {
				if (options.conflict_strategy === 'skip') {
					result.stats.exercise_share_tokens.skipped++;
					continue;
				}

				// Replace
				const { data: updated, error } = await supabase
					.from('exercise_share_tokens')
					.update({
						expires_at: record.expires_at,
						// Un lien révoqué depuis la sauvegarde le reste
						is_active: record.is_active && existing.is_active,
						access_count: record.access_count,
						last_accessed_at: record.last_accessed_at
					})
					.eq('id', record.id)
					.select('id');

				if (error || updated.length !== 1) {
					result.stats.exercise_share_tokens.failed++;
					result.errors.push({
						table: 'exercise_share_tokens',
						record_id: record.id,
						error: error?.message ?? NOT_UPDATED
					});
				} else {
					result.stats.exercise_share_tokens.replaced++;
				}
			} else {
				// Insert new
				const { error } = await supabase.from('exercise_share_tokens').insert({
					id: record.id,
					exercise_id: record.exercise_id,
					token: record.token,
					created_by: createdBy,
					expires_at: record.expires_at,
					is_active: record.is_active,
					access_count: record.access_count,
					last_accessed_at: record.last_accessed_at,
					created_at: record.created_at
				});

				if (error) {
					result.stats.exercise_share_tokens.failed++;
					result.errors.push({
						table: 'exercise_share_tokens',
						record_id: record.id,
						error: error.message
					});
				} else {
					result.stats.exercise_share_tokens.imported++;
				}
			}
		} catch (err) {
			result.stats.exercise_share_tokens.failed++;
			result.errors.push({
				table: 'exercise_share_tokens',
				record_id: record.id,
				error: String(err)
			});
		}
	}
}
