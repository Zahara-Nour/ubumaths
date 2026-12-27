/**
 * Chapter System Validation Schemas
 *
 * Zod schemas for validating chapter-related API requests.
 * All schemas include helpful error messages in French.
 */

import { z } from 'zod';
import { uuidSchema, paginationSchema } from './common';

// ============================================================================
// COMMON SCHEMAS
// ============================================================================

/**
 * Chapter icon values (must match ChapterIcon type in types/chapters.ts)
 */
const CHAPTER_ICON_VALUES = [
	'book',
	'calculator',
	'compass',
	'lightbulb',
	'target',
	'star',
	'trophy',
	'flag',
	'rocket',
	'puzzle',
	'brain',
	'chart-bar',
	'chart-line',
	'percent',
	'sigma',
	'pi',
	'square-root',
	'ruler',
	'shapes',
	'cube'
] as const;

/**
 * Chapter icon validation
 */
export const chapterIconSchema = z.enum(CHAPTER_ICON_VALUES);

/**
 * Chapter color values (must match ChapterColor type in types/chapters.ts)
 */
const CHAPTER_COLOR_VALUES = [
	'slate',
	'red',
	'orange',
	'amber',
	'yellow',
	'lime',
	'green',
	'emerald',
	'teal',
	'cyan',
	'sky',
	'blue',
	'indigo',
	'violet',
	'purple',
	'fuchsia',
	'pink',
	'rose'
] as const;

/**
 * Chapter color validation
 */
export const chapterColorSchema = z.enum(CHAPTER_COLOR_VALUES);

/**
 * Document source type validation
 */
export const documentSourceTypeSchema = z.enum(['upload', 'google_drive']);

/**
 * Display order validation (positive integer, reasonable max)
 */
export const displayOrderSchema = z
	.number()
	.int("L'ordre d'affichage doit être un entier")
	.min(0, "L'ordre d'affichage doit être positif")
	.max(1000, "L'ordre d'affichage est trop élevé (max 1000)");

// ============================================================================
// CHAPTER SCHEMAS
// ============================================================================

/**
 * Schema for creating a new chapter
 */
export const createChapterSchema = z.object({
	classId: uuidSchema.describe('ID de la classe'),
	title: z
		.string()
		.trim()
		.min(1, 'Le titre est requis')
		.max(200, 'Le titre est trop long (max 200 caractères)'),
	description: z
		.string()
		.trim()
		.max(2000, 'La description est trop longue (max 2000 caractères)')
		.optional()
		.nullable(),
	displayOrder: displayOrderSchema.optional(),
	isVisible: z.boolean().default(true),
	color: chapterColorSchema.optional().nullable(),
	icon: chapterIconSchema.optional().nullable()
});

export type CreateChapterInput = z.infer<typeof createChapterSchema>;

/**
 * Schema for updating a chapter
 */
export const updateChapterSchema = z
	.object({
		title: z
			.string()
			.trim()
			.min(1, 'Le titre est requis')
			.max(200, 'Le titre est trop long (max 200 caractères)')
			.optional(),
		description: z
			.string()
			.trim()
			.max(2000, 'La description est trop longue (max 2000 caractères)')
			.optional()
			.nullable(),
		displayOrder: displayOrderSchema.optional(),
		isVisible: z.boolean().optional(),
		color: chapterColorSchema.optional().nullable(),
		icon: chapterIconSchema.optional().nullable()
	})
	.refine((data) => Object.keys(data).length > 0, {
		message: 'Au moins un champ doit être fourni pour la mise à jour'
	});

export type UpdateChapterInput = z.infer<typeof updateChapterSchema>;

/**
 * Ordre des chapitres d'une classe, glissé par le professeur : le chapitre
 * `chapterIds[i]` prend le rang `i`. Sans doublon (un chapitre n'a qu'un rang).
 */
export const reorderChaptersSchema = z.object({
	chapterIds: z
		.array(uuidSchema)
		.min(1, 'Au moins un chapitre requis')
		.max(100, 'Trop de chapitres (max 100)')
		.refine((ids) => new Set(ids).size === ids.length, 'Un chapitre figure deux fois')
});

export type ReorderChaptersInput = z.infer<typeof reorderChaptersSchema>;

// ============================================================================
// DOCUMENT SCHEMAS
// ============================================================================

/**
 * Schema for creating a document (upload)
 */
export const createUploadDocumentSchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	title: z
		.string()
		.trim()
		.min(1, 'Le titre est requis')
		.max(200, 'Le titre est trop long (max 200 caractères)'),
	description: z
		.string()
		.trim()
		.max(1000, 'La description est trop longue (max 1000 caractères)')
		.optional()
		.nullable(),
	storagePath: z.string().min(1, 'Le chemin de stockage est requis'),
	fileName: z
		.string()
		.min(1, 'Le nom du fichier est requis')
		.max(500, 'Le nom du fichier est trop long'),
	mimeType: z.string().min(1, 'Le type MIME est requis').max(100, 'Le type MIME est trop long'),
	fileSize: z
		.number()
		.int('La taille doit être un entier')
		.min(1, 'Le fichier ne peut pas être vide')
		.max(100 * 1024 * 1024, 'Le fichier est trop volumineux (max 100 Mo)'),
	displayOrder: displayOrderSchema.optional()
});

export type CreateUploadDocumentInput = z.infer<typeof createUploadDocumentSchema>;

/**
 * Schema for creating a document (Google Drive link)
 */
export const createGoogleDriveDocumentSchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	title: z
		.string()
		.trim()
		.min(1, 'Le titre est requis')
		.max(200, 'Le titre est trop long (max 200 caractères)'),
	description: z
		.string()
		.trim()
		.max(1000, 'La description est trop longue (max 1000 caractères)')
		.optional()
		.nullable(),
	googleFileId: z.string().min(1, "L'ID du fichier Google est requis"),
	googleDriveUrl: z.string().url('URL Google Drive invalide'),
	fileName: z.string().max(500, 'Le nom du fichier est trop long').optional().nullable(),
	mimeType: z.string().max(100, 'Le type MIME est trop long').optional().nullable(),
	thumbnailUrl: z.string().url('URL de miniature invalide').optional().nullable(),
	displayOrder: displayOrderSchema.optional()
});

export type CreateGoogleDriveDocumentInput = z.infer<typeof createGoogleDriveDocumentSchema>;

/**
 * Combined schema for creating any document type
 */
export const createDocumentSchema = z.discriminatedUnion('sourceType', [
	createUploadDocumentSchema.extend({ sourceType: z.literal('upload') }),
	createGoogleDriveDocumentSchema.extend({ sourceType: z.literal('google_drive') })
]);

export type CreateDocumentInput = z.infer<typeof createDocumentSchema>;

// ============================================================================
// CHECKLIST SCHEMAS
// ============================================================================

/** Bornes de la base (migration 20261227124450). */
const OBJECTIVE_GROUP_MAX = 100;
const OBJECTIVE_TEMPLATES_MAX = 50;

/** Modèles d'une liste d'un objectif, dans l'ordre ; un doublon garde sa première place. */
const objectiveTemplateIdsSchema = z
	.array(uuidSchema, 'Liste de modèles illisible')
	.max(OBJECTIVE_TEMPLATES_MAX, `Trop de modèles (max ${OBJECTIVE_TEMPLATES_MAX})`)
	.transform((ids) => [...new Set(ids)]);

/** Groupe et listes de modèles d'un objectif ; absent = inchangé, groupe vide = sans groupe. */
const objectiveFieldSchemas = {
	groupName: z
		.string()
		.trim()
		.max(OBJECTIVE_GROUP_MAX, `Le groupe est trop long (max ${OBJECTIVE_GROUP_MAX} caractères)`)
		.transform((name) => name || null)
		.nullable()
		.optional(),
	practiceTemplateIds: objectiveTemplateIdsSchema.optional(),
	testTemplateIds: objectiveTemplateIdsSchema.optional()
};

/** Liste postée en JSON. Illisible : rendue telle quelle, le schéma la refuse (jamais « vide »). */
function jsonField(value: FormDataEntryValue): unknown {
	if (typeof value !== 'string') return value;
	try {
		return JSON.parse(value) as unknown;
	} catch {
		return value;
	}
}

/**
 * Les champs de la boîte de l'objectif, à valider ensuite. Un champ absent du
 * formulaire n'est pas dans l'objet rendu : il reste inchangé.
 */
export function objectiveFormFields(formData: FormData): Record<string, unknown> {
	const fields: Record<string, unknown> = {};
	for (const name of ['content', 'description', 'groupName']) {
		const value = formData.get(name);
		if (value !== null) fields[name] = value;
	}
	// Une précision vidée n'est pas une précision vide
	if (fields.description === '') fields.description = null;
	for (const name of ['practiceTemplateIds', 'testTemplateIds']) {
		const value = formData.get(name);
		if (value !== null) fields[name] = jsonField(value);
	}
	return fields;
}

/**
 * Schema for creating a checklist item
 */
export const createChecklistItemSchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	content: z
		.string()
		.trim()
		.min(1, 'Le contenu est requis')
		.max(500, 'Le contenu est trop long (max 500 caractères)'),
	description: z
		.string()
		.trim()
		.max(1000, 'La description est trop longue (max 1000 caractères)')
		.optional()
		.nullable(),
	displayOrder: displayOrderSchema.optional(),
	...objectiveFieldSchemas
});

export type CreateChecklistItemInput = z.infer<typeof createChecklistItemSchema>;

/**
 * Schema for updating a checklist item
 */
export const updateChecklistItemSchema = z
	.object({
		content: z
			.string()
			.trim()
			.min(1, 'Le contenu est requis')
			.max(500, 'Le contenu est trop long (max 500 caractères)')
			.optional(),
		description: z
			.string()
			.trim()
			.max(1000, 'La description est trop longue (max 1000 caractères)')
			.optional()
			.nullable(),
		displayOrder: displayOrderSchema.optional(),
		...objectiveFieldSchemas
	})
	.refine((data) => Object.keys(data).length > 0, {
		message: 'Au moins un champ doit être fourni pour la mise à jour'
	});

export type UpdateChecklistItemInput = z.infer<typeof updateChecklistItemSchema>;

/**
 * Schema for toggling a checklist item (student action)
 */
export const toggleChecklistSchema = z.object({
	checklistItemId: uuidSchema.describe("ID de l'élément de la checklist"),
	isCompleted: z.boolean()
});

export type ToggleChecklistInput = z.infer<typeof toggleChecklistSchema>;

/**
 * Schema for bulk toggling checklist items
 */
export const bulkToggleChecklistSchema = z.object({
	items: z
		.array(
			z.object({
				checklistItemId: uuidSchema,
				isCompleted: z.boolean()
			})
		)
		.min(1, 'Au moins un élément requis')
		.max(50, "Trop d'éléments (max 50)")
});

export type BulkToggleChecklistInput = z.infer<typeof bulkToggleChecklistSchema>;

// ============================================================================
// EXERCISE SCHEMAS
// ============================================================================

/**
 * Schema for linking an exercise to a chapter
 */
export const linkExerciseSchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	exerciseId: uuidSchema.describe("ID de l'exercice"),
	displayOrder: displayOrderSchema.optional()
});

export type LinkExerciseInput = z.infer<typeof linkExerciseSchema>;

/**
 * Schema for linking multiple exercises
 */
export const linkBulkExercisesSchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	exercises: z
		.array(
			z.object({
				exerciseId: uuidSchema,
				displayOrder: displayOrderSchema.optional()
			})
		)
		.min(1, 'Au moins un exercice requis')
		.max(50, "Trop d'exercices (max 50)")
});

export type LinkBulkExercisesInput = z.infer<typeof linkBulkExercisesSchema>;

// ============================================================================
// QUERY SCHEMAS
// ============================================================================

/**
 * Schema for listing chapters
 */
export const listChaptersQuerySchema = paginationSchema.extend({
	classId: uuidSchema.describe('ID de la classe'),
	visibleOnly: z
		.string()
		.optional()
		.transform((val) => val === 'true')
});

export type ListChaptersQuery = z.infer<typeof listChaptersQuerySchema>;

/**
 * Schema for getting chapter progress
 */
export const chapterProgressQuerySchema = z.object({
	chapterId: uuidSchema.describe('ID du chapitre'),
	studentId: uuidSchema.describe("ID de l'élève").optional()
});

export type ChapterProgressQuery = z.infer<typeof chapterProgressQuerySchema>;

// ============================================================================
// VALIDATION HELPER FUNCTIONS
// ============================================================================

/**
 * Validate create chapter request
 */
export function validateCreateChapter(data: unknown) {
	return createChapterSchema.safeParse(data);
}

/**
 * Validate update chapter request
 */
export function validateUpdateChapter(data: unknown) {
	return updateChapterSchema.safeParse(data);
}

/**
 * Validate create document request
 */
export function validateCreateDocument(data: unknown) {
	return createDocumentSchema.safeParse(data);
}

/**
 * Validate create checklist item request
 */
export function validateCreateChecklistItem(data: unknown) {
	return createChecklistItemSchema.safeParse(data);
}

/**
 * Validate toggle checklist request
 */
export function validateToggleChecklist(data: unknown) {
	return toggleChecklistSchema.safeParse(data);
}

/**
 * Validate link exercise request
 */
export function validateLinkExercise(data: unknown) {
	return linkExerciseSchema.safeParse(data);
}

/**
 * Validate list chapters query
 */
export function validateListChaptersQuery(params: URLSearchParams) {
	return listChaptersQuerySchema.safeParse(Object.fromEntries(params));
}

/**
 * Validate chapter progress query
 */
export function validateChapterProgressQuery(params: URLSearchParams) {
	return chapterProgressQuerySchema.safeParse(Object.fromEntries(params));
}

// ============================================================================
// RESPONSE SCHEMAS
// ============================================================================

/**
 * Chapter response schema
 */
export const chapterResponseSchema = z.object({
	id: uuidSchema,
	classId: uuidSchema,
	teacherId: uuidSchema,
	title: z.string(),
	description: z.string().nullable(),
	displayOrder: z.number().int(),
	isVisible: z.boolean(),
	color: chapterColorSchema.nullable(),
	icon: chapterIconSchema.nullable(),
	createdAt: z.string(),
	updatedAt: z.string()
});

/**
 * Document response schema
 */
export const documentResponseSchema = z.object({
	id: uuidSchema,
	chapterId: uuidSchema,
	title: z.string(),
	description: z.string().nullable(),
	sourceType: documentSourceTypeSchema,
	storagePath: z.string().nullable(),
	fileName: z.string().nullable(),
	mimeType: z.string().nullable(),
	fileSize: z.number().nullable(),
	googleFileId: z.string().nullable(),
	googleDriveUrl: z.string().nullable(),
	thumbnailUrl: z.string().nullable(),
	displayOrder: z.number().int(),
	createdAt: z.string(),
	updatedAt: z.string()
});

/**
 * Chapter progress response schema
 */
export const chapterProgressResponseSchema = z.object({
	chapterId: uuidSchema,
	studentId: uuidSchema,
	totalChecklistItems: z.number().int().nonnegative(),
	completedChecklistItems: z.number().int().nonnegative(),
	checklistProgress: z.number().min(0).max(100),
	totalPointsEarned: z.number().int().nonnegative(),
	maxPossiblePoints: z.number().int().nonnegative(),
	lastActivityAt: z.string().nullable()
});

/**
 * Chapter list response schema
 */
export const chapterListResponseSchema = z.object({
	chapters: z.array(chapterResponseSchema),
	total: z.number().int().nonnegative()
});
