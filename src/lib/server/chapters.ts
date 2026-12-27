/**
 * Chapter System Server Functions
 * ================================
 *
 * Server-side functions for managing class chapters, documents, checklists,
 * and exercises.
 *
 * Features:
 * - Teacher CRUD operations for chapters and content
 * - Student access to visible chapters with progress tracking
 * - Reordering support for all content types
 *
 * @module server/chapters
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, TablesUpdate } from '#lib/types/database.ts';
import type {
	ClassChapter,
	ChapterDocument,
	ChapterChecklistItem,
	StudentChecklistProgress,
	ChapterExercise,
	ChapterWorksheet,
	ChapterProgress,
	ChapterSummary,
	StudentChapterView
} from '#lib/types/chapters.ts';
import { chapterIdOf } from '#lib/types/chapters.ts';
import type {
	CreateChapterInput,
	UpdateChapterInput,
	CreateDocumentInput,
	CreateChecklistItemInput,
	UpdateChecklistItemInput
} from '#lib/server/validation/chapters.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { ownerColumn, ownerInsert, toOwner, type ContentOwner } from './content-owner';

const logger = createServerLogger('server/chapters');

// ============================================================================
// TYPES
// ============================================================================

type DbClassChapter = Database['public']['Tables']['class_chapters']['Row'];
type DbChapterDocument = Database['public']['Tables']['chapter_documents']['Row'];
type DbChapterChecklistItem = Database['public']['Tables']['chapter_checklist_items']['Row'];
type DbStudentChecklistProgress = Database['public']['Tables']['student_checklist_progress']['Row'];
type DbChapterExercise = Database['public']['Tables']['chapter_exercises']['Row'];
type DbChapterWorksheet = Database['public']['Tables']['chapter_worksheets']['Row'];

/**
 * La section où naît un élément, passée À L'INSERTION. Indispensable pour un
 * élément de MODÈLE : la base crée ses lignes de lien dans les chapitres liés à
 * l'insertion même, avec la section qu'il a alors (ADR 0029) ; le ranger après
 * coup laisserait ces lignes en « Non classé ».
 */
export type SectionPlacement = { sectionId: string; sectionOrder: number };

/**
 * Une ligne de LIEN (élément du modèle, ADR 0029) ne se supprime pas d'un
 * chapitre : elle se masque. Les routes la rendent en 409.
 */
export class LinkedElementError extends Error {
	constructor(message = 'Élément du modèle : masquez-le plutôt que de le supprimer.') {
		super(message);
		this.name = 'LinkedElementError';
	}
}

/** `Omit` qui garde les variantes d'une union (upload / Google Drive). */
type DistributiveOmit<T, K extends PropertyKey> = T extends unknown ? Omit<T, K> : never;

/** Le contenu d'un document, sans son propriétaire (passé à part). */
export type DocumentFields = DistributiveOmit<CreateDocumentInput, 'chapterId'>;

/** Result type for operations */
interface OperationResult<T> {
	data: T | null;
	error: Error | null;
}

/** Result type for list operations */
interface ListResult<T> {
	data: T[];
	error: Error | null;
	count: number;
}

// ============================================================================
// CONVERTER FUNCTIONS (DB -> App)
// Imported from chapters.ts but re-implemented here to avoid circular imports
// ============================================================================

function convertChapter(db: DbClassChapter): ClassChapter {
	return {
		id: db.id,
		classId: db.class_id,
		title: db.title,
		description: db.description,
		displayOrder: db.display_order,
		isVisible: db.is_visible,
		color: db.color as ClassChapter['color'],
		icon: db.icon as ClassChapter['icon'],
		createdAt: db.created_at,
		updatedAt: db.updated_at
	};
}

function convertDocument(db: DbChapterDocument): ChapterDocument {
	return {
		id: db.id,
		chapterId: chapterIdOf(db),
		title: db.title,
		description: db.description,
		sourceType: db.source_type as ChapterDocument['sourceType'],
		storagePath: db.storage_path,
		fileName: db.file_name,
		mimeType: db.mime_type,
		fileSize: db.file_size,
		googleFileId: db.google_file_id,
		googleDriveUrl: db.google_drive_url,
		thumbnailUrl: db.thumbnail_url,
		displayOrder: db.display_order,
		sectionId: db.section_id,
		sectionOrder: db.section_order,
		createdAt: db.created_at,
		updatedAt: db.updated_at,
		publishedAt: db.published_at,
		sourceId: db.source_id,
		hidden: db.hidden
	};
}

function convertChecklistItem(db: DbChapterChecklistItem): ChapterChecklistItem {
	return {
		id: db.id,
		chapterId: chapterIdOf(db),
		content: db.content,
		description: db.description,
		groupName: db.group_name,
		practiceTemplateIds: db.practice_template_ids,
		testTemplateIds: db.test_template_ids,
		displayOrder: db.display_order,
		sectionId: db.section_id,
		sectionOrder: db.section_order,
		createdAt: db.created_at,
		updatedAt: db.updated_at,
		publishedAt: db.published_at,
		sourceId: db.source_id,
		hidden: db.hidden
	};
}

function convertChecklistProgress(db: DbStudentChecklistProgress): StudentChecklistProgress {
	return {
		id: db.id,
		studentId: db.student_id,
		checklistItemId: db.checklist_item_id,
		isCompleted: db.is_completed,
		completedAt: db.completed_at,
		createdAt: db.created_at,
		updatedAt: db.updated_at
	};
}

function convertExercise(db: DbChapterExercise): ChapterExercise {
	return {
		id: db.id,
		chapterId: chapterIdOf(db),
		exerciseId: db.exercise_id,
		displayOrder: db.display_order,
		sectionId: db.section_id,
		sectionOrder: db.section_order,
		createdAt: db.created_at,
		publishedAt: db.published_at,
		sourceId: db.source_id,
		hidden: db.hidden
	};
}

function convertWorksheet(db: DbChapterWorksheet): ChapterWorksheet {
	return {
		id: db.id,
		chapterId: chapterIdOf(db),
		worksheetId: db.worksheet_id,
		displayOrder: db.display_order,
		sectionId: db.section_id,
		sectionOrder: db.section_order,
		createdAt: db.created_at,
		publishedAt: db.published_at,
		sourceId: db.source_id,
		hidden: db.hidden
	};
}

/** Les colonnes de rangement d'une insertion, vides sans `placement`. */
export function placementColumns(placement: SectionPlacement | undefined): {
	section_id?: string;
	section_order?: number;
} {
	return placement
		? { section_id: placement.sectionId, section_order: placement.sectionOrder }
		: {};
}

// ============================================================================
// TEACHER FUNCTIONS - CHAPTERS
// ============================================================================

/**
 * Get all chapters for a teacher, optionally filtered by class
 *
 * @param teacherId - Teacher's user ID
 * @param supabase - Supabase client
 * @param classId - Optional class ID filter
 * @returns List of chapters with counts
 */
export async function getTeacherChapters(
	teacherId: string,
	supabase: SupabaseClient<Database>,
	classId?: string
): Promise<ListResult<ChapterSummary>> {
	let query = supabase
		.from('class_chapters')
		.select(
			`
			*,
			documents:chapter_documents(count),
			checklistItems:chapter_checklist_items(count),
			exercises:chapter_exercises(count)
		`
		)
		.order('display_order', { ascending: true })
		// À rang égal, le même départage que le lien du cours
		// (`get_class_course_by_share_token` : `display_order, id`).
		.order('id', { ascending: true });

	if (classId) {
		query = query.eq('class_id', classId);
	}

	const { data, error } = await query;

	if (error) {
		logger.error('[getTeacherChapters] Error:', error);
		return { data: [], error: new Error(error.message), count: 0 };
	}

	const chapters: ChapterSummary[] = (data || []).map((row) => {
		const chapter = convertChapter(row as unknown as DbClassChapter);
		return {
			...chapter,
			documentCount: (row.documents as unknown as { count: number }[])?.[0]?.count || 0,
			checklistItemCount: (row.checklistItems as unknown as { count: number }[])?.[0]?.count || 0,
			exerciseCount: (row.exercises as unknown as { count: number }[])?.[0]?.count || 0
		};
	});

	return { data: chapters, error: null, count: chapters.length };
}

/**
 * Le rang qui place un nouveau chapitre EN DERNIER dans sa classe.
 *
 * Partagé par la création à la main et l'ajout depuis un modèle : ce dernier
 * posait le rang 0, ex aequo avec les autres chapitres, et chaque page les
 * départageait à sa façon.
 *
 * Aucune ligne = premier chapitre, cas légitime. Toute autre panne est
 * rendue : un rang 0 par défaut insérait l'élément EN TÊTE et réordonnait la
 * liste du professeur sans rien dire.
 */
export async function nextChapterDisplayOrder(
	classId: string,
	supabase: SupabaseClient<Database>
): Promise<{ displayOrder: number; error: null } | { displayOrder: null; error: Error }> {
	const { data: maxOrder, error } = await supabase
		.from('class_chapters')
		.select('display_order')
		.eq('class_id', classId)
		.order('display_order', { ascending: false })
		.limit(1)
		.maybeSingle();

	if (error) {
		logger.error('[chapters] Rang suivant illisible (class_chapters) :', error);
		return { displayOrder: null, error: new Error(error.message) };
	}

	return { displayOrder: (maxOrder?.display_order ?? -1) + 1, error: null };
}

/**
 * La liste reçue n'est pas exactement celle des chapitres de la classe (un
 * chapitre ajouté, supprimé ou étranger) : rien n'a été écrit.
 */
export class ChapterListMismatchError extends Error {
	constructor() {
		super('La liste des chapitres a changé : rechargez la page');
		this.name = 'ChapterListMismatchError';
	}
}

/**
 * Enregistre l'ordre des chapitres d'une classe : le chapitre `chapterIds[i]`
 * prend le rang `i`.
 *
 * La liste doit être EXACTEMENT celle des chapitres de la classe, vérifié AVANT
 * toute écriture ({@link ChapterListMismatchError}) : un identifiant étranger
 * est refusé, et un onglet périmé (chapitre ajouté ou supprimé ailleurs) ne
 * laisse pas d'ex aequo derrière lui.
 *
 * Séquentiel et non transactionnel, comme `reorderSections` : un ordre
 * partiellement appliqué reste un ordre valide, et le professeur est seul.
 * Chaque mise à jour relit sa ligne : un refus RLS rend zéro ligne sans erreur.
 */
export async function reorderChapters(
	classId: string,
	chapterIds: string[],
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	const { data: owned, error: readError } = await supabase
		.from('class_chapters')
		.select('id')
		.eq('class_id', classId);

	if (readError) {
		logger.error('[reorderChapters] Lecture impossible :', readError);
		return { error: new Error(readError.message) };
	}
	const ownedIds = new Set((owned ?? []).map((c) => c.id));
	const requested = new Set(chapterIds);
	if (ownedIds.size !== requested.size || chapterIds.some((id) => !ownedIds.has(id))) {
		return { error: new ChapterListMismatchError() };
	}

	for (const [index, id] of chapterIds.entries()) {
		const { data, error } = await supabase
			.from('class_chapters')
			.update({ display_order: index })
			.eq('id', id)
			.eq('class_id', classId)
			.select('id');

		if (error) {
			logger.error('[reorderChapters] Erreur :', error);
			return { error: new Error(error.message) };
		}
		if (!data || data.length !== 1) {
			logger.error('[reorderChapters] Aucune ligne mise à jour :', { classId, id });
			return { error: new Error('Chapitre non mis à jour') };
		}
	}

	return { error: null };
}

/**
 * Create a new chapter
 *
 * @param data - Chapter creation data
 * @param supabase - Supabase client
 * @returns Created chapter
 */
export async function createChapter(
	data: CreateChapterInput,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<ClassChapter>> {
	// Verify the class exists (chapter ownership is role-based via RLS now;
	// class_chapters.teacher_id was dropped in the mono-teacher refactor).
	const { data: classData, error: classError } = await supabase
		.from('classes')
		.select('id')
		.eq('id', data.classId)
		.single();

	if (classError || !classData) {
		logger.error('[createChapter] Error fetching class:', classError);
		return { data: null, error: new Error(classError?.message || 'Class not found') };
	}

	// Rang suivant si l'appelant n'en donne pas : le nouveau chapitre va à la fin.
	let displayOrder = data.displayOrder;
	if (displayOrder === undefined) {
		const next = await nextChapterDisplayOrder(data.classId, supabase);
		if (next.error) return { data: null, error: next.error };
		displayOrder = next.displayOrder;
	}

	const { data: chapter, error } = await supabase
		.from('class_chapters')
		.insert({
			class_id: data.classId,
			title: data.title,
			description: data.description ?? null,
			display_order: displayOrder,
			is_visible: data.isVisible ?? false,
			color: data.color ?? null,
			icon: data.icon ?? null
		})
		.select()
		.single();

	if (error) {
		logger.error('[createChapter] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: convertChapter(chapter), error: null };
}

/**
 * Update an existing chapter
 *
 * @param chapterId - Chapter ID
 * @param data - Update data
 * @param supabase - Supabase client
 * @returns Updated chapter
 */
export async function updateChapter(
	chapterId: string,
	data: UpdateChapterInput,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<ClassChapter>> {
	const updateData: TablesUpdate<'class_chapters'> = {};

	if (data.title !== undefined) updateData.title = data.title;
	if (data.description !== undefined) updateData.description = data.description;
	if (data.displayOrder !== undefined) updateData.display_order = data.displayOrder;
	if (data.isVisible !== undefined) updateData.is_visible = data.isVisible;
	if (data.color !== undefined) updateData.color = data.color;
	if (data.icon !== undefined) updateData.icon = data.icon;

	const { data: chapter, error } = await supabase
		.from('class_chapters')
		.update(updateData)
		.eq('id', chapterId)
		.select()
		.single();

	if (error) {
		logger.error('[updateChapter] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: convertChapter(chapter), error: null };
}

/**
 * Delete a chapter (documents are moved to orphans by trigger)
 *
 * @param chapterId - Chapter ID
 * @param supabase - Supabase client
 * @returns Success status
 */
export async function deleteChapter(
	chapterId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	// The orphan_chapter_documents trigger handles moving uploaded documents
	const { error } = await supabase.from('class_chapters').delete().eq('id', chapterId);

	if (error) {
		logger.error('[deleteChapter] Error:', error);
		return { error: new Error(error.message) };
	}

	return { error: null };
}

// ============================================================================
// TEACHER FUNCTIONS - DOCUMENTS
// ============================================================================

/**
 * Insère l’élément chez son propriétaire, chapitre OU modèle, et rend la ligne brute.
 *
 * Add a document to a chapter
 *
 * @param owner - Propriétaire : chapitre ou modèle (ADR 0029)
 * @param data - Document data
 * @param supabase - Supabase client
 * @returns Created document
 */
export async function insertDocument(
	owner: ContentOwner,
	data: DocumentFields,
	supabase: SupabaseClient<Database>,
	placement?: SectionPlacement
): Promise<OperationResult<DbChapterDocument>> {
	const proprietaire = toOwner(owner);
	// Get max display order if not provided
	let displayOrder = data.displayOrder;
	if (displayOrder === undefined) {
		const { data: maxOrder, error: maxOrderError } = await supabase
			.from('chapter_documents')
			.select('display_order')
			.eq(ownerColumn(proprietaire), proprietaire.id)
			.order('display_order', { ascending: false })
			.limit(1)
			.maybeSingle();

		// Aucune ligne = premier élément, cas légitime. Toute autre panne laissait
		// le rang à 0, ce qui insérait l'élément EN TÊTE et réordonnait la liste
		// du professeur sans rien dire.
		if (maxOrderError) {
			logger.error('[chapters] Rang suivant illisible (chapter_documents) :', maxOrderError);
			return { data: null, error: new Error(maxOrderError.message) };
		}

		displayOrder = (maxOrder?.display_order ?? -1) + 1;
	}

	// Build insert data based on source type
	type DocumentInsert = Database['public']['Tables']['chapter_documents']['Insert'];

	let insertData: DocumentInsert;

	if (data.sourceType === 'upload') {
		insertData = {
			...ownerInsert(proprietaire),
			title: data.title,
			description: data.description ?? null,
			source_type: 'upload',
			display_order: displayOrder,
			storage_path: data.storagePath,
			file_name: data.fileName,
			mime_type: data.mimeType,
			file_size: data.fileSize
		};
	} else {
		insertData = {
			...ownerInsert(proprietaire),
			title: data.title,
			description: data.description ?? null,
			source_type: 'google_drive',
			display_order: displayOrder,
			google_drive_url: data.googleDriveUrl,
			google_file_id: data.googleFileId,
			file_name: data.fileName ?? null,
			mime_type: data.mimeType ?? null,
			thumbnail_url: data.thumbnailUrl ?? null
		};
	}

	if (placement) {
		insertData.section_id = placement.sectionId;
		insertData.section_order = placement.sectionOrder;
	}

	const { data: document, error } = await supabase
		.from('chapter_documents')
		.insert(insertData)
		.select()
		.single();

	if (error) {
		logger.error('[addChapterDocument] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: document, error: null };
}

/**
 * Variante CHAPITRE de `insertDocument` : rend la ligne convertie en type d'application.
 */
export async function addChapterDocument(
	chapterId: string,
	data: CreateDocumentInput,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<ChapterDocument>> {
	const { data: row, error } = await insertDocument(
		{ kind: 'chapter', id: chapterId },
		data,
		supabase
	);
	if (error || !row) {
		return { data: null, error: error ?? new Error('Création impossible') };
	}
	return { data: convertDocument(row), error: null };
}

/**
 * Delete a document
 *
 * @param documentId - Document ID
 * @param supabase - Supabase client
 * @returns Success status
 */
export async function deleteChapterDocument(
	documentId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	// Note: Storage file deletion should be handled separately
	const { data, error } = await supabase
		.from('chapter_documents')
		.delete()
		.eq('id', documentId)
		.select('id');

	if (error) {
		logger.error('[deleteChapterDocument] Error:', error);
		return { error: new Error(error.message) };
	}

	// La RLS échoue en silence : une suppression refusée rend zéro ligne, sans
	// erreur. Sans ce contrôle, l'appelant supprimait ensuite le FICHIER d'un
	// document resté en place.
	if (!data || data.length !== 1) {
		logger.error(`[deleteChapterDocument] Aucune ligne supprimée pour ${documentId}`);
		return { error: new Error('Document introuvable') };
	}

	return { error: null };
}

// ============================================================================
// TEACHER FUNCTIONS - CHECKLIST
// ============================================================================

/**
 * Insère l’élément chez son propriétaire, chapitre OU modèle, et rend la ligne brute.
 *
 * Add a checklist item to a chapter
 *
 * @param owner - Propriétaire : chapitre ou modèle (ADR 0029)
 * @param data - Checklist item data
 * @param supabase - Supabase client
 * @returns Created checklist item
 */
export async function insertChecklistItem(
	owner: ContentOwner,
	data: Omit<CreateChecklistItemInput, 'chapterId'>,
	supabase: SupabaseClient<Database>,
	placement?: SectionPlacement
): Promise<OperationResult<DbChapterChecklistItem>> {
	const proprietaire = toOwner(owner);
	// Get max display order if not provided
	let displayOrder = data.displayOrder;
	if (displayOrder === undefined) {
		const { data: maxOrder, error: maxOrderError } = await supabase
			.from('chapter_checklist_items')
			.select('display_order')
			.eq(ownerColumn(proprietaire), proprietaire.id)
			.order('display_order', { ascending: false })
			.limit(1)
			.maybeSingle();

		// Aucune ligne = premier élément, cas légitime. Toute autre panne laissait
		// le rang à 0, ce qui insérait l'élément EN TÊTE et réordonnait la liste
		// du professeur sans rien dire.
		if (maxOrderError) {
			logger.error('[chapters] Rang suivant illisible (chapter_checklist_items) :', maxOrderError);
			return { data: null, error: new Error(maxOrderError.message) };
		}

		displayOrder = (maxOrder?.display_order ?? -1) + 1;
	}

	const { data: item, error } = await supabase
		.from('chapter_checklist_items')
		.insert({
			...ownerInsert(proprietaire),
			content: data.content,
			description: data.description ?? null,
			group_name: data.groupName ?? null,
			practice_template_ids: data.practiceTemplateIds ?? [],
			test_template_ids: data.testTemplateIds ?? [],
			display_order: displayOrder,
			...placementColumns(placement)
		})
		.select()
		.single();

	if (error) {
		logger.error('[addChecklistItem] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: item, error: null };
}

/**
 * Variante CHAPITRE de `insertChecklistItem` : rend la ligne convertie en type d'application.
 */
export async function addChecklistItem(
	chapterId: string,
	data: CreateChecklistItemInput,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<ChapterChecklistItem>> {
	const { data: row, error } = await insertChecklistItem(
		{ kind: 'chapter', id: chapterId },
		data,
		supabase
	);
	if (error || !row) {
		return { data: null, error: error ?? new Error('Création impossible') };
	}
	return { data: convertChecklistItem(row), error: null };
}

/**
 * Update a checklist item
 *
 * @param itemId - Checklist item ID
 * @param data - Update data
 * @param supabase - Supabase client
 * @returns Updated checklist item
 */
export async function updateChecklistItem(
	itemId: string,
	data: UpdateChecklistItemInput,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<ChapterChecklistItem>> {
	const updateData: TablesUpdate<'chapter_checklist_items'> = {};

	if (data.content !== undefined) updateData.content = data.content;
	if (data.description !== undefined) updateData.description = data.description;
	if (data.displayOrder !== undefined) updateData.display_order = data.displayOrder;
	if (data.groupName !== undefined) updateData.group_name = data.groupName;
	if (data.practiceTemplateIds !== undefined) {
		updateData.practice_template_ids = data.practiceTemplateIds;
	}
	if (data.testTemplateIds !== undefined) updateData.test_template_ids = data.testTemplateIds;

	const { data: item, error } = await supabase
		.from('chapter_checklist_items')
		.update(updateData)
		.eq('id', itemId)
		.select()
		.single();

	if (error) {
		logger.error('[updateChecklistItem] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: convertChecklistItem(item), error: null };
}

/**
 * Delete a checklist item
 *
 * @param itemId - Checklist item ID
 * @param supabase - Supabase client
 * @returns Success status
 */
export async function deleteChecklistItem(
	itemId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	return deleteOwnRow('chapter_checklist_items', itemId, 'deleteChecklistItem', supabase);
}

// ============================================================================
// TEACHER FUNCTIONS - EXERCISES
// ============================================================================

/**
 * Insère l’élément chez son propriétaire, chapitre OU modèle, et rend la ligne brute.
 *
 * Link an exercise to a chapter
 *
 * @param owner - Propriétaire : chapitre ou modèle (ADR 0029)
 * @param exerciseId - Exercise ID
 * @param supabase - Supabase client
 * @param displayOrder - Optional display order
 * @returns Created chapter exercise link
 */
export async function insertExercise(
	owner: ContentOwner,
	exerciseId: string,
	supabase: SupabaseClient<Database>,
	displayOrder?: number,
	placement?: SectionPlacement
): Promise<OperationResult<DbChapterExercise>> {
	const proprietaire = toOwner(owner);
	// Get max display order if not provided
	let order = displayOrder;
	if (order === undefined) {
		const { data: maxOrder, error: maxOrderError } = await supabase
			.from('chapter_exercises')
			.select('display_order')
			.eq(ownerColumn(proprietaire), proprietaire.id)
			.order('display_order', { ascending: false })
			.limit(1)
			.maybeSingle();

		// Aucune ligne = premier élément, cas légitime. Toute autre panne laissait
		// le rang à 0, ce qui insérait l'élément EN TÊTE et réordonnait la liste
		// du professeur sans rien dire.
		if (maxOrderError) {
			logger.error('[chapters] Rang suivant illisible (chapter_exercises) :', maxOrderError);
			return { data: null, error: new Error(maxOrderError.message) };
		}

		order = (maxOrder?.display_order ?? -1) + 1;
	}

	const { data: exercise, error } = await supabase
		.from('chapter_exercises')
		.insert({
			...ownerInsert(proprietaire),
			exercise_id: exerciseId,
			display_order: order,
			...placementColumns(placement)
		})
		.select()
		.single();

	if (error) {
		logger.error('[linkExercise] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: exercise, error: null };
}

/**
 * Variante CHAPITRE de `insertExercise` : rend la ligne convertie en type d'application.
 */
export async function linkExercise(
	chapterId: string,
	exerciseId: string,
	supabase: SupabaseClient<Database>,
	displayOrder?: number
): Promise<OperationResult<ChapterExercise>> {
	const { data: row, error } = await insertExercise(
		{ kind: 'chapter', id: chapterId },
		exerciseId,
		supabase,
		displayOrder
	);
	if (error || !row) {
		return { data: null, error: error ?? new Error('Création impossible') };
	}
	return { data: convertExercise(row), error: null };
}

/**
 * Unlink an exercise from a chapter
 *
 * @param chapterExerciseId - Chapter exercise link ID
 * @param supabase - Supabase client
 * @returns Success status
 */
export async function unlinkExercise(
	chapterExerciseId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	return deleteOwnRow('chapter_exercises', chapterExerciseId, 'unlinkExercise', supabase);
}

/**
 * Insère l’élément chez son propriétaire, chapitre OU modèle, et rend la ligne brute.
 *
 * Rattache une fiche à un chapitre.
 *
 * Rattacher ne DISTRIBUE pas : la policy de l'élève sur `chapter_worksheets`
 * exige `student_has_worksheet_access`, donc une fiche préparée à l'avance
 * reste invisible jusqu'à son affectation. C'est tout l'intérêt du geste.
 *
 * @param owner - Propriétaire : chapitre ou modèle (ADR 0029)
 * @param worksheetId - ID de la fiche
 * @param supabase - Client Supabase
 * @param displayOrder - Rang, sinon à la suite
 */
export async function insertWorksheet(
	owner: ContentOwner,
	worksheetId: string,
	supabase: SupabaseClient<Database>,
	displayOrder?: number,
	placement?: SectionPlacement
): Promise<OperationResult<DbChapterWorksheet>> {
	const proprietaire = toOwner(owner);
	let order = displayOrder;
	if (order === undefined) {
		const { data: maxOrder, error: maxOrderError } = await supabase
			.from('chapter_worksheets')
			.select('display_order')
			.eq(ownerColumn(proprietaire), proprietaire.id)
			.order('display_order', { ascending: false })
			.limit(1)
			.maybeSingle();

		// Aucune ligne = première fiche, cas légitime. Toute autre panne laissait
		// le rang à 0, ce qui insérait la fiche EN TÊTE et réordonnait la liste du
		// professeur sans rien dire.
		if (maxOrderError) {
			logger.error('[chapters] Rang suivant illisible (chapter_worksheets) :', maxOrderError);
			return { data: null, error: new Error(maxOrderError.message) };
		}

		order = (maxOrder?.display_order ?? -1) + 1;
	}

	const { data: worksheet, error } = await supabase
		.from('chapter_worksheets')
		.insert({
			...ownerInsert(proprietaire),
			worksheet_id: worksheetId,
			display_order: order,
			...placementColumns(placement)
		})
		.select()
		.single();

	if (error) {
		logger.error('[linkWorksheet] Error:', error);
		return { data: null, error: new Error(error.message) };
	}

	return { data: worksheet, error: null };
}

/**
 * Variante CHAPITRE de `insertWorksheet` : rend la ligne convertie en type d'application.
 */
export async function linkWorksheet(
	chapterId: string,
	worksheetId: string,
	supabase: SupabaseClient<Database>,
	displayOrder?: number
): Promise<OperationResult<ChapterWorksheet>> {
	const { data: row, error } = await insertWorksheet(
		{ kind: 'chapter', id: chapterId },
		worksheetId,
		supabase,
		displayOrder
	);
	if (error || !row) {
		return { data: null, error: error ?? new Error('Création impossible') };
	}
	return { data: convertWorksheet(row), error: null };
}

/**
 * Détache une fiche d'un chapitre.
 *
 * La fiche elle-même n'est pas touchée, ni son affectation : l'élève à qui elle
 * a été distribuée continue de l'avoir dans « Mon travail ». Seul le
 * rangement dans le chapitre disparaît.
 *
 * @param chapterWorksheetId - ID du lien
 * @param supabase - Client Supabase
 */
export async function unlinkWorksheet(
	chapterWorksheetId: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	return deleteOwnRow('chapter_worksheets', chapterWorksheetId, 'unlinkWorksheet', supabase);
}

// ============================================================================
// TEACHER FUNCTIONS - PROGRESS TRACKING
// ============================================================================

/**
 * Get student checklist progress for a chapter
 *
 * @param chapterId - Chapter ID
 * @param supabase - Supabase client
 * @param studentId - Optional specific student ID
 * @returns Progress data
 */
export async function getStudentChecklistProgress(
	chapterId: string,
	supabase: SupabaseClient<Database>,
	studentId?: string
): Promise<
	ListResult<{
		studentId: string;
		items: (ChapterChecklistItem & { isCompleted: boolean; completedAt: string | null })[];
	}>
> {
	// Get checklist items for the chapter
	const { data: checklistItems, error: itemsError } = await supabase
		.from('chapter_checklist_items')
		.select('*')
		.eq('chapter_id', chapterId)
		.order('display_order', { ascending: true });

	if (itemsError) {
		logger.error('[getStudentChecklistProgress] Error fetching items:', itemsError);
		return { data: [], error: new Error(itemsError.message), count: 0 };
	}

	// Get progress records
	let progressQuery = supabase
		.from('student_checklist_progress')
		.select('*')
		.in(
			'checklist_item_id',
			(checklistItems || []).map((i) => i.id)
		);

	if (studentId) {
		progressQuery = progressQuery.eq('student_id', studentId);
	}

	const { data: progressData, error: progressError } = await progressQuery;

	if (progressError) {
		logger.error('[getStudentChecklistProgress] Error fetching progress:', progressError);
		return { data: [], error: new Error(progressError.message), count: 0 };
	}

	// Group by student
	const progressByStudent = new Map<
		string,
		Map<string, { isCompleted: boolean; completedAt: string | null }>
	>();

	for (const progress of progressData || []) {
		if (!progressByStudent.has(progress.student_id)) {
			progressByStudent.set(progress.student_id, new Map());
		}
		progressByStudent.get(progress.student_id)!.set(progress.checklist_item_id, {
			isCompleted: progress.is_completed,
			completedAt: progress.completed_at
		});
	}

	// Build result
	const result: {
		studentId: string;
		items: (ChapterChecklistItem & { isCompleted: boolean; completedAt: string | null })[];
	}[] = [];

	for (const [sid, itemProgress] of progressByStudent) {
		result.push({
			studentId: sid,
			items: (checklistItems || []).map((item) => {
				const progress = itemProgress.get(item.id);
				return {
					...convertChecklistItem(item),
					isCompleted: progress?.isCompleted ?? false,
					completedAt: progress?.completedAt ?? null
				};
			})
		});
	}

	return { data: result, error: null, count: result.length };
}

// ============================================================================
// STUDENT FUNCTIONS - VIEW
// ============================================================================

/**
 * Get chapter with full content and student progress
 *
 * @param chapterId - Chapter ID
 * @param studentId - Student's user ID
 * @param supabase - Supabase client
 * @returns Chapter with content and progress
 */
export async function getChapterWithContent(
	chapterId: string,
	studentId: string,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<StudentChapterView>> {
	// Get chapter (RLS handles visibility)
	const { data: chapter, error: chapterError } = await supabase
		.from('class_chapters')
		.select('*')
		.eq('id', chapterId)
		.single();

	if (chapterError) {
		logger.error('[getChapterWithContent] Error fetching chapter:', chapterError);
		return { data: null, error: new Error(chapterError.message) };
	}

	// Les trois sections du chapitre. Une panne sur l'une d'elles rendait la
	// section vide à l'élève, sans distinction avec « le professeur n'a rien
	// déposé » : un cours amputé passait donc pour un cours terminé.
	const [documentsRes, checklistItemsRes, exercisesRes] = await Promise.all([
		supabase
			.from('chapter_documents')
			.select('*')
			.eq('chapter_id', chapterId)
			.order('display_order', { ascending: true }),
		supabase
			.from('chapter_checklist_items')
			.select('*')
			.eq('chapter_id', chapterId)
			.order('display_order', { ascending: true }),
		supabase
			.from('chapter_exercises')
			.select('*')
			.eq('chapter_id', chapterId)
			.order('display_order', { ascending: true })
	]);

	const sectionEnEchec = [documentsRes, checklistItemsRes, exercisesRes].find((r) => r.error);
	if (sectionEnEchec?.error) {
		logger.error('[getChapterWithContent] Section illisible :', sectionEnEchec.error);
		return { data: null, error: new Error(sectionEnEchec.error.message) };
	}

	const documents = documentsRes.data;
	const checklistItems = checklistItemsRes.data;
	const exercises = exercisesRes.data;

	// Get student's checklist progress
	const { data: checklistProgress, error: checklistProgressError } = await supabase
		.from('student_checklist_progress')
		.select('*')
		.eq('student_id', studentId)
		.in(
			'checklist_item_id',
			(checklistItems || []).map((i) => i.id)
		);

	// L'avancement de l'élève, lui, n'empêche pas d'afficher le cours : une
	// panne ici le montre « non commencé » plutôt que de fermer la page. Mais
	// elle laisse une trace, au lieu de se confondre avec un vrai zéro.
	if (checklistProgressError) {
		logger.error('[getChapterWithContent] Avancement illisible :', checklistProgressError);
	}

	// Build progress map for checklist
	const progressMap = new Map<string, DbStudentChecklistProgress>();
	for (const p of checklistProgress || []) {
		progressMap.set(p.checklist_item_id, p);
	}

	// Build enriched checklist items
	const checklistItemsWithProgress = (checklistItems || []).map((item) => {
		const progress = progressMap.get(item.id);
		return {
			...convertChecklistItem(item),
			isCompleted: progress?.is_completed ?? false,
			completedAt: progress?.completed_at ?? null
		};
	});

	// Calculate progress
	const completedChecklistItems = checklistItemsWithProgress.filter((i) => i.isCompleted).length;
	const totalChecklistItems = checklistItemsWithProgress.length;
	// Find last activity
	const lastChecklistActivity = checklistItemsWithProgress
		.filter((i) => i.completedAt)
		.sort((a, b) => (b.completedAt! > a.completedAt! ? 1 : -1))[0]?.completedAt;

	const lastActivityAt = lastChecklistActivity ?? null;

	const progress: ChapterProgress = {
		chapterId,
		studentId,
		totalChecklistItems,
		completedChecklistItems,
		checklistProgress:
			totalChecklistItems > 0
				? Math.round((completedChecklistItems / totalChecklistItems) * 100)
				: 0,
		lastActivityAt
	};

	const result: StudentChapterView = {
		...convertChapter(chapter),
		documents: (documents || []).map(convertDocument),
		checklistItems: (checklistItems || []).map(convertChecklistItem),
		exercises: (exercises || []).map(convertExercise),
		progress,
		checklistItemsWithProgress
	};

	return { data: result, error: null };
}

// ============================================================================
// STUDENT FUNCTIONS - CHECKLIST
// ============================================================================

/**
 * Toggle a checklist item completion status
 *
 * @param studentId - Student's user ID
 * @param checklistItemId - Checklist item ID
 * @param isCompleted - New completion status
 * @param supabase - Supabase client
 * @returns Updated progress
 */
export async function toggleChecklistItem(
	studentId: string,
	checklistItemId: string,
	isCompleted: boolean,
	supabase: SupabaseClient<Database>
): Promise<OperationResult<StudentChecklistProgress>> {
	// Check if progress record exists
	const { data: existing, error: existingError } = await supabase
		.from('student_checklist_progress')
		.select('*')
		.eq('student_id', studentId)
		.eq('checklist_item_id', checklistItemId)
		.maybeSingle();

	// `maybeSingle` rend `null` quand la ligne n'existe pas — cas normal, on la
	// crée. Mais une PANNE rendait aussi `null` : on partait alors créer une
	// seconde ligne d'avancement pour le même élève et le même item.
	if (existingError) {
		logger.error('[toggleChecklistItem] Avancement existant illisible :', existingError);
		return { data: null, error: new Error(existingError.message) };
	}

	if (existing) {
		// Update existing
		const { data: updated, error } = await supabase
			.from('student_checklist_progress')
			.update({ is_completed: isCompleted })
			.eq('id', existing.id)
			.select()
			.single();

		if (error) {
			logger.error('[toggleChecklistItem] Error updating:', error);
			return { data: null, error: new Error(error.message) };
		}

		return { data: convertChecklistProgress(updated), error: null };
	} else {
		// Create new
		const { data: created, error } = await supabase
			.from('student_checklist_progress')
			.insert({
				student_id: studentId,
				checklist_item_id: checklistItemId,
				is_completed: isCompleted
			})
			.select()
			.single();

		if (error) {
			logger.error('[toggleChecklistItem] Error creating:', error);
			return { data: null, error: new Error(error.message) };
		}

		return { data: convertChecklistProgress(created), error: null };
	}
}

/**
 * Supprime un élément PROPRE au chapitre. Une ligne de lien (`source_id` non
 * vide) est hors d'atteinte : `LinkedElementError`. La RLS échoue en silence :
 * zéro ligne supprimée n'est pas un succès.
 */
async function deleteOwnRow(
	table: 'chapter_checklist_items' | 'chapter_exercises' | 'chapter_worksheets',
	id: string,
	label: string,
	supabase: SupabaseClient<Database>
): Promise<{ error: Error | null }> {
	const { data, error } = await supabase
		.from(table)
		.delete()
		.eq('id', id)
		.is('source_id', null)
		.select('id');

	if (error) {
		logger.error(`[${label}] Error:`, error);
		return { error: new Error(error.message) };
	}
	if (data && data.length === 1) return { error: null };

	// Zéro ligne : élément du modèle, ou introuvable / refusé.
	const { data: ligne, error: readError } = await supabase
		.from(table)
		.select('source_id')
		.eq('id', id)
		.maybeSingle();
	if (readError) {
		logger.error(`[${label}] Relecture impossible :`, readError);
	}
	if (ligne && ligne.source_id !== null) return { error: new LinkedElementError() };

	logger.error(`[${label}] Aucune ligne supprimée pour ${id}`);
	return { error: new Error('Élément introuvable') };
}
