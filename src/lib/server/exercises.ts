/**
 * Server-side functions for Exercise Bank operations
 *
 * @module server/exercises
 */

import type { ExerciseFilterState } from '#lib/exercises/filters.ts';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { Exercise, DistributionMode, InstanceGenerationResult } from '#lib/exercises/types.ts';
import type { Variable } from '#lib/ubumark/index.ts';
import {
	generateExerciseInstance,
	generateStudentSeed,
	generateGroupSeed,
	isParameterized
} from '#lib/exercises/generator/instance-generator.ts';
import { generateExerciseSlug } from '#lib/exercises/slug-generator.ts';
import {
	SearchIndexedRequiresPublicError,
	consistentSearchIndexed
} from '#lib/server/exercise-search-indexed.ts';
import {
	fetchResourceTagNames,
	fetchTagNamesForResources,
	syncResourceTags
} from '#lib/server/resource-tags.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { fetchExerciseLevel, fetchExerciseLevels } from '#lib/server/exercise-levels.ts';
import { fetchExerciseThemeRefs } from '#lib/server/exercise-themes.ts';
import { saveOffProgrammeNote } from '#lib/server/exercise-off-programme.ts';
import {
	createFirstVersion,
	saveExerciseWithVersion,
	splitVersionContent,
	withLatestVersion,
	withLatestVersions,
	withVersionContent,
	type ExerciseVersionContent
} from '#lib/server/exercise-versions.ts';

const logger = createServerLogger('server/exercises');

type _Exercise = Database['public']['Tables']['exercises']['Row'];
// Écriture d'un exercice : sa fiche d'identité (`exercises`) et le contenu de sa version (ADR 0044).
type ExerciseInsert = Database['public']['Tables']['exercises']['Insert'] &
	Partial<ExerciseVersionContent>;
type ExerciseUpdate = Database['public']['Tables']['exercises']['Update'] &
	Partial<ExerciseVersionContent>;

/**
 * Filtres de la banque d'exercices (ADR 0058 point 9) : ceux de l'adresse, lus par
 * `parseExerciseFilters`. Le tri se fait en base (`search_exercise_bank`).
 */
export type ExerciseFilters = Partial<ExerciseFilterState>;

/**
 * Pagination options
 */
export interface PaginationOptions {
	page?: number; // Default: 1
	limit?: number; // Default: 50, max: 100
	sortBy?: 'title' | 'updated_at' | 'created_at'; // Default: 'updated_at'
	sortOrder?: 'asc' | 'desc'; // Default: 'desc' (most recent first)
}

// ============================================================================
// VALIDATION UTILITIES
// ============================================================================

/**
 * Validate distribution mode value
 *
 * @param mode - Value to validate
 * @returns True if valid distribution mode
 */
function isValidDistributionMode(mode: unknown): mode is DistributionMode {
	return mode === 'on_demand' || mode === 'per_student' || mode === 'per_group';
}

/**
 * Validate and serialize variables for database insert
 *
 * @param variables - Variables to validate
 * @returns Validated variables or error
 */
function validateVariables(
	variables: unknown
): { valid: true; variables: Variable[] } | { valid: false; error: string } {
	// If undefined or null, return empty array (static exercise)
	if (variables === undefined || variables === null) {
		return { valid: true, variables: [] };
	}

	// Must be an array
	if (!Array.isArray(variables)) {
		return { valid: false, error: 'Variables must be an array' };
	}

	// Validate each variable has required fields
	for (const variable of variables) {
		if (!variable || typeof variable !== 'object') {
			return { valid: false, error: 'Each variable must be an object' };
		}
		if (!variable.name || typeof variable.name !== 'string') {
			return { valid: false, error: 'Each variable must have a name (string)' };
		}
		if (!variable.expression || typeof variable.expression !== 'string') {
			return { valid: false, error: 'Each variable must have an expression (string)' };
		}
	}

	return { valid: true, variables: variables as Variable[] };
}

// ============================================================================
// QUERY OPERATIONS
// ============================================================================

/** Page de résultats d'une recherche filtrée. */
interface ExerciseSearchPage {
	ids: string[];
	count: number;
}

/**
 * Identifiants de la page et total, triés en base par `search_exercise_bank` (ADR 0058 point 9) :
 * la fonction tourne sous la RLS de l'appelant, elle ne rend que ce qu'il peut lire.
 */
export async function searchExerciseIds(
	supabase: SupabaseClient<Database>,
	filters: ExerciseFilters,
	options: { onlyMine: boolean; limit: number; offset: number; sortBy: string; ascending: boolean }
): Promise<{ data: ExerciseSearchPage; error: null } | { data: null; error: Error }> {
	const args = {
		p_only_mine: options.onlyMine,
		p_search: filters.search?.trim() || undefined,
		p_category: filters.category ?? undefined,
		p_format: filters.format ?? undefined,
		p_tags: filters.tags?.length ? filters.tags : undefined,
		p_node_ids: filters.nodeIds?.length ? filters.nodeIds : undefined,
		p_theme_ids: filters.themeIds?.length ? filters.themeIds : undefined,
		p_level: filters.level ?? undefined,
		p_new_only: filters.newOnly ?? false,
		p_source_type: filters.sourceType ?? undefined,
		p_year: filters.year ?? undefined,
		p_centre: filters.centre?.trim() || undefined,
		p_correction: filters.correction ?? undefined,
		p_unranked: filters.unranked ?? false,
		p_not_given_to: filters.notGivenTo ?? undefined,
		p_sort: options.sortBy,
		p_ascending: options.ascending
	};
	const { data, error } = await supabase.rpc('search_exercise_bank', {
		...args,
		p_limit: options.limit,
		p_offset: options.offset
	});
	if (error) {
		logger.error('Recherche filtrée des exercices impossible', { message: error.message });
		return { data: null, error: new Error(error.message) };
	}
	const rows = data ?? [];
	if (rows.length > 0 || options.offset === 0) {
		return {
			data: { ids: rows.map((row) => row.exercise_id), count: Number(rows[0]?.total_count ?? 0) },
			error: null
		};
	}
	// Page au-delà de la fin (dernier exercice de la page supprimé, adresse périmée) : le total
	// se relit sur la première ligne, sinon la liste dirait « aucun résultat » et perdrait sa pagination.
	const first = await supabase.rpc('search_exercise_bank', { ...args, p_limit: 1, p_offset: 0 });
	if (first.error) {
		logger.error('Recherche filtrée des exercices impossible', { message: first.error.message });
		return { data: null, error: new Error(first.error.message) };
	}
	return { data: { ids: [], count: Number(first.data?.[0]?.total_count ?? 0) }, error: null };
}

/** Remet les lignes dans l'ordre des identifiants (celui de la recherche). */
function inSearchOrder<T extends { id: string }>(rows: T[], ids: string[]): T[] {
	const byId = new Map(rows.map((row) => [row.id, row]));
	return ids.flatMap((id) => {
		const row = byId.get(id);
		return row ? [row] : [];
	});
}

/**
 * Get exercises with filters and pagination
 *
 * Aucun filtre d'auteur ici : la RLS de `exercises` rend au professeur ses
 * propres exercices et les exercices publics (`is_public`), pas ceux des autres
 * (depuis 20260618093000). Appelée par `GET /api/exercises` (sélecteur
 * d'exercices de l'éditeur de fiche).
 */
export async function getExercises(
	supabase: SupabaseClient<Database>,
	filters: ExerciseFilters = {},
	pagination: PaginationOptions = {}
) {
	const page = Math.max(1, pagination.page || 1);
	const limit = Math.min(100, Math.max(1, pagination.limit || 50));
	const offset = (page - 1) * limit;

	const search = await searchExerciseIds(supabase, filters, {
		onlyMine: false,
		limit,
		offset,
		sortBy: pagination.sortBy || 'created_at',
		ascending: pagination.sortOrder === 'asc'
	});
	if (search.error) {
		return { data: null, error: search.error, count: 0 };
	}
	const { ids, count } = search.data;
	if (ids.length === 0) {
		return { data: [], error: null, count, page, limit, totalPages: Math.ceil(count / limit) };
	}

	// Les tags sont lus séparément, en une requête groupée (voir plus bas).
	// `exercise_tags` n'existe plus, et une jointure PostgREST vers une table
	// supprimée est une CHAÎNE : ni le typecheck ni le compilateur ne peuvent la
	// valider. C'est ce qui a fait passer ce bug jusqu'en production.
	const { data, error } = await supabase.from('exercises').select('*').in('id', ids);

	if (error) {
		logger.error('Error fetching exercises:', error);
		return { data: null, error, count: 0 };
	}

	// Lecture groupée : une requête pour toute la page, pas une par ligne.
	const [tagsByExercise, levels, themes] = await Promise.all([
		fetchTagNamesForResources(supabase, 'exercise', ids),
		// Niveau calculé (ADR 0058) : les badges le lisent.
		fetchExerciseLevels(supabase, ids),
		fetchExerciseThemeRefs(supabase, ids)
	]);

	// Contenu : la DERNIÈRE version de chaque exercice (hors fiche, ADR 0044).
	const withContent = await withLatestVersions(supabase, inSearchOrder(data ?? [], ids));
	const enriched = withContent.map((row) => ({
		...row,
		tags: tagsByExercise.get(row.id) ?? [],
		level: levels.get(row.id) ?? null,
		themes: themes.get(row.id) ?? []
	}));

	return {
		data: enriched,
		error: null,
		count,
		page,
		limit,
		totalPages: Math.ceil(count / limit)
	};
}

/**
 * Get a single exercise by ID.
 *
 * Tags are fetched from `resource_tags` and merged into the returned
 * object as `tags: string[]` (API contract preserved).
 */
export async function getExercise(supabase: SupabaseClient<Database>, id: string) {
	const { data, error } = await supabase.from('exercises').select('*').eq('id', id).single();

	if (error) {
		logger.error('Error fetching exercise:', error);
		return { data: null, error };
	}

	const [tags, level, themes] = await Promise.all([
		fetchResourceTagNames(supabase, 'exercise', id).catch(() => []),
		// Niveau calculé (ADR 0058) : les badges le lisent.
		fetchExerciseLevel(supabase, id),
		fetchExerciseThemeRefs(supabase, [id])
	]);
	// Contenu : la DERNIÈRE version (hors fiche, ADR 0044).
	const withContent = await withLatestVersion(supabase, data);
	return { data: { ...withContent, tags, level, themes: themes.get(id) ?? [] }, error: null };
}

/**
 * L'adresse (slug ou identifiant) désigne-t-elle un exercice privé que ce compte peut lire ?
 *
 * À demander avant `getExerciseBySlug` : l'élève qui n'a l'exercice que par une fiche lit sa ligne,
 * pas sa version, et charger le contenu échouerait.
 */
export async function isPrivateExercise(
	supabase: SupabaseClient<Database>,
	slugOrId: string,
	column: 'slug' | 'id'
): Promise<boolean> {
	const { data, error } = await supabase
		.from('exercises')
		.select('id')
		.eq(column, slugOrId)
		.eq('is_public', false)
		.limit(1);
	if (error) throw new Error(`Exercice illisible : ${error.message}`);
	return data.length > 0;
}

/**
 * Get a single exercise by slug.
 *
 * Tags are fetched from `resource_tags` and merged into the returned
 * object as `tags: string[]` (API contract preserved).
 */
export async function getExerciseBySlug(supabase: SupabaseClient<Database>, slug: string) {
	const { data, error } = await supabase.from('exercises').select('*').eq('slug', slug).single();

	if (error) {
		logger.error('Error fetching exercise by slug:', error);
		return { data: null, error };
	}

	const [tags, level, themes] = await Promise.all([
		fetchResourceTagNames(supabase, 'exercise', data.id).catch(() => []),
		// Niveau calculé (ADR 0058) : les badges le lisent.
		fetchExerciseLevel(supabase, data.id),
		fetchExerciseThemeRefs(supabase, [data.id])
	]);
	// Contenu : la DERNIÈRE version (hors fiche, ADR 0044).
	const withContent = await withLatestVersion(supabase, data);
	return {
		data: { ...withContent, tags, level, themes: themes.get(data.id) ?? [] },
		error: null
	};
}

/**
 * Create a new exercise
 * Only teachers can create exercises
 *
 * Supports both legacy format (statement_md, solution_md, variables) and
 * variations format (variations array with optional shared defaults).
 */
export async function createExercise(
	supabase: SupabaseClient<Database>,
	exercise: Omit<ExerciseInsert, 'created_by'>,
	userId: string
) {
	// Validate distribution_mode if provided
	const distributionMode = exercise.distribution_mode || 'on_demand';
	if (!isValidDistributionMode(distributionMode)) {
		return {
			data: null,
			error: new Error(
				`Invalid distribution_mode: ${distributionMode}. Must be one of: on_demand, per_student, per_group`
			)
		};
	}

	// « Afficher sur Google » exige un exercice public (CHECK 23514 en base) :
	// refusé ici avec un message lisible plutôt qu'à l'écriture.
	if (exercise.search_indexed === true && exercise.is_public !== true) {
		return { data: null, error: new SearchIndexedRequiresPublicError() };
	}

	// Validate legacy variables (if provided) - backward compatibility
	// Note: The legacy 'variables' field is separate from variations.variables
	const variablesValidation = validateVariables(exercise.variables);
	if (!variablesValidation.valid) {
		return {
			data: null,
			error: new Error(`Invalid variables: ${variablesValidation.error}`)
		};
	}

	// Generate slug if not provided
	const slug = (exercise as { slug?: string }).slug || generateExerciseSlug(exercise.title);

	// Tags are stored in `resource_tags`, not on the row.
	// Strip them from the row insert; we'll attach them via the junction below.
	const exerciseTags = (exercise as { tags?: unknown }).tags;
	const tagNames: string[] = Array.isArray(exerciseTags) ? (exerciseTags as string[]) : [];
	// La note du prof non plus n'est pas une colonne : elle est écrite à part (ADR 0058).
	const {
		tags: _droppedTags,
		off_programme_note: offProgrammeNote,
		...exerciseWithoutTags
	} = exercise as Omit<ExerciseInsert, 'created_by'> & {
		tags?: string[];
		off_programme_note?: string | null;
	};

	// Le contenu (variations, shared, generic_functions) va dans la version 1 (ADR 0044) ;
	// la ligne d'`exercises` ne garde que la fiche d'identité. Contenu validé par Zod à l'API.
	const { identity, content } = splitVersionContent(exerciseWithoutTags);
	const insertData = {
		...identity,
		slug,
		variables:
			variablesValidation.variables.length > 0
				? (variablesValidation.variables as unknown as Database['public']['Tables']['exercises']['Row']['variables'])
				: undefined,
		distribution_mode: distributionMode,
		created_by: userId,
		// Jamais coché implicitement : seule une demande explicite sur un exercice public.
		search_indexed: consistentSearchIndexed(exercise.is_public, exercise.search_indexed)
	};

	const { data: created, error } = await supabase
		.from('exercises')
		.insert(insertData)
		.select()
		.single();

	if (error) {
		logger.error('Error creating exercise:', error);
		return { data: null, error };
	}

	// Version 1. En cas d'échec, l'exercice sans version est retiré : il ne se lirait pas.
	let data: typeof created & ExerciseVersionContent;
	try {
		const v1 = await createFirstVersion(supabase, created.id, content, userId);
		data = {
			...created,
			variations: v1.variations,
			shared: v1.shared,
			generic_functions: v1.generic_functions
		};
	} catch (e) {
		logger.error('Failed to create version 1 — rolling back:', e);
		await supabase.from('exercises').delete().eq('id', created.id).select('id');
		return {
			data: null,
			error: e instanceof Error ? e : new Error('Failed to create version 1')
		};
	}

	// Attach tags via the junction (auto-creates missing catalog rows).
	// If this fails, rollback by deleting the orphan exercise — otherwise the row
	// stays in the DB without its declared tags, which is silently inconsistent.
	if (tagNames.length > 0 && data) {
		try {
			await syncResourceTags(supabase, 'exercise', data.id, tagNames);
		} catch (e) {
			logger.error('Failed to attach tags to new exercise — rolling back:', e);
			await supabase.from('exercises').delete().eq('id', data.id);
			return {
				data: null,
				error: e instanceof Error ? e : new Error('Failed to attach tags to exercise')
			};
		}
	}

	if (exerciseWithoutTags.off_programme && offProgrammeNote) {
		try {
			await saveOffProgrammeNote(supabase, data.id, offProgrammeNote);
		} catch (e) {
			logger.error('Failed to save the off-programme note — rolling back:', e);
			await supabase.from('exercises').delete().eq('id', data.id).select('id');
			return {
				data: null,
				error: e instanceof Error ? e : new Error('Failed to save the off-programme note')
			};
		}
	}

	return { data: data ? { ...data, tags: tagNames } : data, error: null };
}

/**
 * Update an existing exercise
 * Only the creator can update their own exercise
 *
 * Supports updating both legacy format fields and variations/shared fields.
 */
export async function updateExercise(
	supabase: SupabaseClient<Database>,
	id: string,
	updates: Omit<ExerciseUpdate, 'id' | 'created_by' | 'created_at'>,
	userId: string,
	/** Version à modifier (une version de CET exercice) ; la dernière par défaut */
	versionId?: string
) {
	// First check if exercise exists and user owns it
	const { data: existing, error: fetchError } = await getExercise(supabase, id);

	if (fetchError || !existing) {
		return { data: null, error: new Error('Exercise not found') };
	}

	if (existing.created_by !== userId) {
		return { data: null, error: new Error('Unauthorized') };
	}

	// « Afficher sur Google » exige un exercice public (CHECK 23514 en base).
	// Visibilité finale = celle demandée, sinon celle déjà enregistrée.
	const willBePublic = updates.is_public ?? existing.is_public;
	if (!willBePublic) {
		if (updates.search_indexed === true) {
			return { data: null, error: new SearchIndexedRequiresPublicError() };
		}
		// Dépublier décoche Google dans la MÊME écriture, sinon la base refuse
		// la mise à jour dès que la case était cochée.
		updates = { ...updates, search_indexed: false };
	}

	// Validate distribution_mode if provided
	if (updates.distribution_mode !== undefined) {
		if (!isValidDistributionMode(updates.distribution_mode)) {
			return {
				data: null,
				error: new Error(
					`Invalid distribution_mode: ${updates.distribution_mode}. Must be one of: on_demand, per_student, per_group`
				)
			};
		}
	}

	// Validate legacy variables if provided
	if (updates.variables !== undefined) {
		const variablesValidation = validateVariables(updates.variables);
		if (!variablesValidation.valid) {
			return {
				data: null,
				error: new Error(`Invalid variables: ${variablesValidation.error}`)
			};
		}
		// Replace with validated variables
		updates = {
			...updates,
			variables:
				variablesValidation.variables.length > 0
					? (variablesValidation.variables as unknown as Database['public']['Tables']['exercises']['Row']['variables'])
					: undefined
		};
	}

	// Tags are stored in the junction table; strip them from the row update.
	const tagsUpdate: string[] | undefined = Array.isArray((updates as { tags?: unknown }).tags)
		? ((updates as { tags: string[] }).tags ?? undefined)
		: undefined;
	// La note du prof vit dans sa table ; décocher « Hors programme » la retire (ADR 0058).
	const {
		tags: _droppedTags,
		off_programme_note: noteUpdate,
		...updatesWithoutTags
	} = updates as Omit<ExerciseUpdate, 'id' | 'created_by' | 'created_at'> & {
		tags?: string[];
		off_programme_note?: string | null;
	};
	const offProgrammeNote = updatesWithoutTags.off_programme === false ? null : noteUpdate;

	// Le contenu (validé par Zod à l'API) va dans la version demandée, la DERNIÈRE par défaut,
	// modifiée sur place (ADR 0044 point 3) ; la fiche d'identité reste sur `exercises`. Les deux
	// sont écrites ensemble par la base : tout ou rien.
	const { identity, content } = splitVersionContent(updatesWithoutTags);

	let data: Awaited<ReturnType<typeof getExercise>>['data'];
	try {
		const version = await saveExerciseWithVersion(supabase, id, identity, content, versionId);
		const { data: row, error: rowError } = await supabase
			.from('exercises')
			.select('*')
			.eq('id', id)
			.single();
		if (rowError) throw rowError;
		// « Possible aussi en… » peut avoir changé : niveau relu (ADR 0058)
		const level = await fetchExerciseLevel(supabase, id);
		data = {
			...withVersionContent(row, version),
			tags: existing.tags ?? [],
			level,
			themes: existing.themes
		};
	} catch (e) {
		logger.error('Error updating exercise:', e);
		// Erreur PostgREST : un objet, pas une `Error` ; son `code` est gardé (23514, P0002…)
		const err =
			e instanceof Error
				? e
				: Object.assign(new Error(String((e as { message?: unknown }).message ?? e)), e);
		return { data: null, error: err as Error & { code?: string } };
	}

	if (offProgrammeNote !== undefined && data) {
		try {
			// Pas de note sur un exercice au programme
			await saveOffProgrammeNote(supabase, id, data.off_programme ? offProgrammeNote : null);
		} catch (e) {
			logger.error('Failed to save the off-programme note:', e);
			return {
				data: null,
				error: e instanceof Error ? e : new Error('Failed to save the off-programme note')
			};
		}
	}

	// Sync tags via the junction if the caller supplied any.
	// On failure we cannot rollback the row update cleanly, so we surface the
	// error to the caller and let them retry — better than silently storing the
	// row with stale junction state.
	if (tagsUpdate !== undefined && data) {
		try {
			await syncResourceTags(supabase, 'exercise', data.id, tagsUpdate);
		} catch (e) {
			logger.error('Failed to sync tags on update:', e);
			return {
				data: null,
				error: e instanceof Error ? e : new Error('Failed to sync tags for exercise')
			};
		}
	}

	return { data: data ? { ...data, tags: tagsUpdate ?? existing.tags ?? [] } : data, error: null };
}

/** Message d'erreur de `deleteExercise` quand la base n'a supprimé aucune ligne. */
export const EXERCISE_NOT_DELETED = 'Exercise not deleted';

/**
 * Refus de `deleteExercise` : une version prête d'une fiche publiée cite
 * l'exercice (L144, VF014). `worksheetTitles` : les fiches de l'auteur de
 * l'exercice que l'appelant peut lire (vide si aucune).
 */
export class ExerciseInWorksheetError extends Error {
	constructor(readonly worksheetTitles: string[]) {
		super('Exercise cited by a ready worksheet version');
	}
}

/**
 * Message du refus `ExerciseInWorksheetError`, pour le professeur. La version
 * prête peut être celle d'une fiche archivée ou jamais distribuée : le message
 * ne parle pas des copies des élèves.
 */
export function exerciseInWorksheetMessage(titles: string[]): string {
	const where =
		titles.length === 0
			? 'd’une version prête d’une fiche'
			: titles.length === 1
				? `d’une version prête de la fiche « ${titles[0]} »`
				: `de versions prêtes des fiches ${titles.map((t) => `« ${t} »`).join(', ')}`;
	return `Cet exercice fait partie ${where} : il ne peut plus être supprimé.`;
}

/** Refus de la base : exercice cité par une version prête (L144) */
const CITED_BY_READY_VERSION = 'VF014';

const UUID_PATTERN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Titres des fiches dont la base a rendu les identifiants (détail du refus VF014) */
async function citingWorksheetTitles(
	supabase: SupabaseClient<Database>,
	details: string | undefined
): Promise<string[]> {
	const ids = (details ?? '')
		.split(',')
		.map((id) => id.trim())
		.filter((id) => UUID_PATTERN.test(id))
		.slice(0, 20);
	if (ids.length === 0) return [];
	const { data, error } = await supabase
		.from('worksheets')
		.select('title')
		.in('id', ids)
		.order('title');
	if (error) {
		logger.error('Fiches citant l’exercice illisibles :', error);
		return [];
	}
	return (data ?? []).map((w) => w.title);
}

/** Fiches qui perdront l'exercice supprimé (L198), par titre */
export interface WorksheetsLosingExercise {
	/** Fiches au brouillon */
	drafts: string[];
	/** Fiches publiées dont une version en préparation contient l'exercice */
	preparing: string[];
}

/**
 * Fiches de l'appelant (RLS) qui perdront l'exercice s'il est supprimé : la base laisse
 * passer la cascade pour une fiche au brouillon ou une version en préparation (VF014 ne
 * refuse que la version prête d'une fiche publiée, et son refus nomme déjà la fiche).
 */
export async function worksheetsLosingExercise(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<{ data: WorksheetsLosingExercise | null; error: Error | null }> {
	const { data, error } = await supabase
		.from('worksheet_exercises')
		.select(
			'worksheets!worksheet_exercises_worksheet_id_fkey(title, status), worksheet_versions!worksheet_exercises_version_fkey(status)'
		)
		.eq('exercise_id', exerciseId)
		.limit(500);
	if (error) {
		logger.error('Fiches contenant l’exercice illisibles :', error);
		return { data: null, error };
	}
	const drafts = new Set<string>();
	const preparing = new Set<string>();
	for (const row of data ?? []) {
		const worksheet = row.worksheets;
		if (!worksheet) continue;
		if (worksheet.status === 'draft') drafts.add(worksheet.title);
		else if (row.worksheet_versions?.status === 'preparing') preparing.add(worksheet.title);
	}
	const sorted = (titles: Set<string>) => [...titles].sort((a, b) => a.localeCompare(b, 'fr'));
	return { data: { drafts: sorted(drafts), preparing: sorted(preparing) }, error: null };
}

/**
 * Phrase de la confirmation de suppression (L198) : les fiches qui perdront l'exercice.
 * Vide si aucune.
 */
export function worksheetsLosingExerciseMessage({
	drafts,
	preparing
}: WorksheetsLosingExercise): string {
	const quote = (titles: string[]) => titles.map((t) => `« ${t} »`).join(', ');
	const parts: string[] = [];
	if (drafts.length === 1) parts.push(`de la fiche au brouillon ${quote(drafts)}`);
	else if (drafts.length > 1) parts.push(`des fiches au brouillon ${quote(drafts)}`);
	if (preparing.length === 1)
		parts.push(`de la version en préparation de la fiche ${quote(preparing)}`);
	else if (preparing.length > 1)
		parts.push(`des versions en préparation des fiches ${quote(preparing)}`);
	if (parts.length === 0) return '';
	return `Elle sera aussi retirée ${parts.join(' et ')}.`;
}

/**
 * Delete an exercise
 * Only the creator can delete their own exercise
 */
export async function deleteExercise(
	supabase: SupabaseClient<Database>,
	id: string,
	userId: string
) {
	// First check if exercise exists and user owns it
	const { data: existing, error: fetchError } = await getExercise(supabase, id);

	if (fetchError || !existing) {
		return { error: new Error('Exercise not found') };
	}

	if (existing.created_by !== userId) {
		return { error: new Error('Unauthorized') };
	}

	// Suppression, avec `.select()` : un refus RLS ne rend pas d'erreur mais
	// zéro ligne (docs/pratiques/rls-echecs-silencieux.md).
	const { data: deleted, error } = await supabase
		.from('exercises')
		.delete()
		.eq('id', id)
		.eq('created_by', userId)
		.select('id');

	if (error?.code === CITED_BY_READY_VERSION) {
		return {
			error: new ExerciseInWorksheetError(await citingWorksheetTitles(supabase, error.details))
		};
	}

	if (error) {
		logger.error('Error deleting exercise:', error);
		return { error };
	}

	if (!deleted || deleted.length === 0) {
		logger.error('Exercise not deleted (0 row):', id);
		return { error: new Error(EXERCISE_NOT_DELETED) };
	}

	return { error: null };
}

/**
 * Get exercises created by a specific teacher
 */
export async function getTeacherExercises(
	supabase: SupabaseClient<Database>,
	teacherId: string,
	filters: ExerciseFilters = {},
	pagination: PaginationOptions = {}
) {
	const page = Math.max(1, pagination.page || 1);
	const limit = Math.min(100, Math.max(1, pagination.limit || 50));
	const offset = (page - 1) * limit;
	const sortBy = pagination.sortBy || 'updated_at';
	const sortOrder = pagination.sortOrder || 'desc';

	// « Les miens » : la fonction lit `auth.uid()`, qui est `teacherId` (session du prof).
	const search = await searchExerciseIds(supabase, filters, {
		onlyMine: true,
		limit,
		offset,
		sortBy,
		ascending: sortOrder === 'asc'
	});
	if (search.error) {
		return { data: null, error: search.error, count: 0 };
	}
	const { ids, count } = search.data;
	const totalPages = Math.ceil(count / limit);
	if (ids.length === 0) {
		return { data: [], error: null, count, page, limit, totalPages, sortBy, sortOrder };
	}

	// Rangements lus avec la ligne : la liste marque les exercices non rangés (D41).
	const { data, error } = await supabase
		.from('exercises')
		.select('*, exercise_classifications(node_id)')
		.eq('created_by', teacherId)
		.in('id', ids);

	if (error) {
		logger.error('Error fetching teacher exercises:', error);
		return { data: null, error, count: 0 };
	}

	// Lecture groupée : une requête pour toute la page, pas une par ligne.
	const [tagsByExercise, levels, themes] = await Promise.all([
		fetchTagNamesForResources(supabase, 'exercise', ids),
		// Niveau calculé (ADR 0058) : les badges le lisent.
		fetchExerciseLevels(supabase, ids),
		fetchExerciseThemeRefs(supabase, ids)
	]);

	// `ranked` remplace la liste des rangements, que l'écran n'a pas à recevoir.
	const rows = (data ?? []).map(({ exercise_classifications: placements, ...row }) => ({
		...row,
		ranked: placements.length > 0
	}));
	// Contenu : la DERNIÈRE version de chaque exercice (hors fiche, ADR 0044).
	const withContent = await withLatestVersions(supabase, inSearchOrder(rows, ids));
	const enriched = withContent.map((row) => ({
		...row,
		tags: tagsByExercise.get(row.id) ?? [],
		level: levels.get(row.id) ?? null,
		themes: themes.get(row.id) ?? []
	}));

	return {
		data: enriched,
		error: null,
		count,
		page,
		limit,
		totalPages,
		sortBy,
		sortOrder
	};
}

// ============================================================================
// INSTANCE GENERATION
// ============================================================================

/**
 * Generate an exercise instance on the server
 *
 * Creates an instance of a parameterized exercise with resolved variables.
 * Handles different distribution modes:
 * - `on_demand`: Random seed (or use provided seed)
 * - `per_student`: Deterministic seed based on student ID
 * - `per_group`: Deterministic seed based on group ID (requires groupId in options)
 *
 * @param supabase - Supabase client
 * @param exerciseId - Exercise to generate instance for
 * @param userId - User requesting the instance (for per-student seeding)
 * @param options - Generation options
 * @returns Instance generation result
 *
 * @example On-demand mode (random)
 * ```typescript
 * const result = await generateExerciseInstanceServer(
 *   supabase,
 *   'ex-123',
 *   'user-456'
 * );
 * if (result.success) {
 *   console.log(result.instance.statement_md);
 * }
 * ```
 *
 * @example Per-student mode (deterministic)
 * ```typescript
 * const result = await generateExerciseInstanceServer(
 *   supabase,
 *   'ex-123',
 *   'student-456'
 * );
 * // Same student always gets same values
 * ```
 *
 * @example Per-group mode
 * ```typescript
 * const result = await generateExerciseInstanceServer(
 *   supabase,
 *   'ex-123',
 *   'user-456',
 *   { groupId: 'assignment-789' }
 * );
 * // All students in this assignment get same values
 * ```
 *
 * @example With specific variation
 * ```typescript
 * const result = await generateExerciseInstanceServer(
 *   supabase,
 *   'ex-123',
 *   'user-456',
 *   { variationIndex: 1 } // Select variation at index 1
 * );
 * ```
 */
export async function generateExerciseInstanceServer(
	supabase: SupabaseClient<Database>,
	exerciseId: string,
	userId: string,
	options?: {
		groupId?: string; // For per-group distribution
		seed?: number; // Override seed
		parseAST?: boolean; // Parse markdown to AST
		variationIndex?: number; // Select specific variation (for exercises with variations)
	}
): Promise<InstanceGenerationResult> {
	// Fetch the exercise
	const { data: exercise, error: fetchError } = await getExercise(supabase, exerciseId);

	if (fetchError || !exercise) {
		return {
			success: false,
			errors: ['Exercise not found']
		};
	}

	// Cast to Exercise type (database row matches Exercise interface)
	const exerciseTemplate = exercise as unknown as Exercise;

	// Determine seed based on distribution mode
	let seed: number;

	if (options?.seed !== undefined) {
		// Use provided seed (override)
		seed = options.seed;
	} else {
		// Generate seed based on distribution mode
		switch (exerciseTemplate.distribution_mode) {
			case 'on_demand':
				// Random seed for each request
				seed = Math.floor(Math.random() * 1000000);
				break;

			case 'per_student':
				// Deterministic seed based on exercise + student
				seed = generateStudentSeed(exerciseId, userId);
				break;

			case 'per_group':
				// Deterministic seed based on exercise + group
				if (!options?.groupId) {
					return {
						success: false,
						errors: [
							'Group ID required for per-group distribution mode. Please provide groupId in options.'
						]
					};
				}
				seed = generateGroupSeed(exerciseId, options.groupId);
				break;

			default:
				// Fallback to random
				seed = Math.floor(Math.random() * 1000000);
		}
	}

	// Generate instance using the generator
	// The variationIndex option is passed to the generator which handles variation selection
	return generateExerciseInstance(exerciseTemplate, {
		seed,
		parseAST: options?.parseAST ?? false,
		variationIndex: options?.variationIndex
	});
}

/**
 * Check if an exercise has variables (is parameterized)
 *
 * Uses the database helper function `is_exercise_parameterized` to check
 * if an exercise has variables defined.
 *
 * @param supabase - Supabase client
 * @param exerciseId - Exercise to check
 * @returns True if exercise has variables
 *
 * @example
 * ```typescript
 * const hasVariables = await isExerciseParameterized(supabase, 'ex-123');
 * if (hasVariables) {
 *   console.log('Exercise is parameterized');
 * }
 * ```
 */
export async function isExerciseParameterizedServer(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<boolean> {
	// Use the client-side utility function with fetched exercise
	const { data: exercise, error } = await getExercise(supabase, exerciseId);

	if (error || !exercise) {
		return false;
	}

	// Cast to Exercise type and use utility
	const exerciseTemplate = exercise as unknown as Exercise;
	return isParameterized(exerciseTemplate);
}
