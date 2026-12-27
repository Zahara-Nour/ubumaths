/**
 * Chapter System Types
 * Clean application types for the class chapters feature.
 *
 * These types use camelCase and are designed for frontend use.
 * Use converter functions to transform between DB (snake_case) and App (camelCase).
 */

import type { Database } from './database';
import type { ChapterSeriesForm } from './database-helpers';
import type { SeriesType } from '#lib/validation/series-type.ts';

// ===========================================================================
// DATABASE ROW TYPES (snake_case, from database.ts)
// ===========================================================================

export type DbClassChapter = Database['public']['Tables']['class_chapters']['Row'];
export type DbChapterDocument = Database['public']['Tables']['chapter_documents']['Row'];
export type DbChapterChecklistItem = Database['public']['Tables']['chapter_checklist_items']['Row'];
export type DbStudentChecklistProgress =
	Database['public']['Tables']['student_checklist_progress']['Row'];
export type DbChapterExercise = Database['public']['Tables']['chapter_exercises']['Row'];
export type DbOrphanedDocument = Database['public']['Tables']['orphaned_documents']['Row'];

// ===========================================================================
// ENUMS & CONSTANTS
// ===========================================================================

/**
 * Document source types
 */
export type DocumentSourceType = 'upload' | 'google_drive';

/**
 * Available chapter icons (Lucide icon names)
 * Tuple type required for Zod enum compatibility
 */
export const CHAPTER_ICONS: readonly [string, ...string[]] = [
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
];

export type ChapterIcon =
	| 'book'
	| 'calculator'
	| 'compass'
	| 'lightbulb'
	| 'target'
	| 'star'
	| 'trophy'
	| 'flag'
	| 'rocket'
	| 'puzzle'
	| 'brain'
	| 'chart-bar'
	| 'chart-line'
	| 'percent'
	| 'sigma'
	| 'pi'
	| 'square-root'
	| 'ruler'
	| 'shapes'
	| 'cube';

/**
 * Available chapter colors (Tailwind-compatible)
 * Tuple type required for Zod enum compatibility
 */
export const CHAPTER_COLORS: readonly [string, ...string[]] = [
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
];

export type ChapterColor =
	| 'slate'
	| 'red'
	| 'orange'
	| 'amber'
	| 'yellow'
	| 'lime'
	| 'green'
	| 'emerald'
	| 'teal'
	| 'cyan'
	| 'sky'
	| 'blue'
	| 'indigo'
	| 'violet'
	| 'purple'
	| 'fuchsia'
	| 'pink'
	| 'rose';

// ===========================================================================
// APPLICATION TYPES (camelCase)
// ===========================================================================

/**
 * Propriétaire d'un élément de contenu (ADR 0029) : un CHAPITRE de classe ou un
 * MODÈLE de chapitre. Les six tables de contenu portent `chapter_id` OU
 * `template_id`, jamais les deux ; l'éditeur partagé désigne ainsi l'un ou l'autre.
 */
export type ContentOwner = { kind: 'chapter' | 'template'; id: string };

/**
 * Class chapter - main container for course content
 */
export interface ClassChapter {
	id: string;
	classId: string;
	title: string;
	description: string | null;
	displayOrder: number;
	isVisible: boolean;
	color: ChapterColor | null;
	icon: ChapterIcon | null;
	createdAt: string;
	updatedAt: string;
}

/**
 * Chapter document - file attached to a chapter
 */
/**
 * Section d'un chapitre — « Préparation », « Le cours »…
 *
 * Propre à son chapitre : renommable, réordonnable, supprimable sans effet sur
 * les autres. Semée par trigger à la création du chapitre.
 */
export interface ChapterSection {
	id: string;
	chapterId: string;
	/** Section du modèle que cette section RELIE (ADR 0029) ; `null` si propre au chapitre. */
	sourceId: string | null;
	/**
	 * Masquée dans ce chapitre (décision du 2026-10-14) : son contenu est masqué
	 * et dépublié avec elle. Toujours faux pour une section de modèle.
	 */
	hidden: boolean;
	title: string;
	displayOrder: number;
	createdAt: string;
	updatedAt: string;
}

export interface ChapterDocument {
	id: string;
	chapterId: string;
	title: string;
	description: string | null;
	sourceType: DocumentSourceType;
	/** Storage path for uploaded files */
	storagePath: string | null;
	/** Original file name */
	fileName: string | null;
	/** MIME type (e.g., 'application/pdf') */
	mimeType: string | null;
	/** File size in bytes */
	fileSize: number | null;
	/** Google Drive file ID for linked files */
	googleFileId: string | null;
	/** Google Drive URL for direct access */
	googleDriveUrl: string | null;
	/** Thumbnail URL for preview */
	thumbnailUrl: string | null;
	displayOrder: number;
	/**
	 * Section du chapitre qui range ce contenu. `null` = « Non classé »,
	 * affiché en fin de chapitre.
	 */
	sectionId: string | null;
	/**
	 * Ordre À L'INTÉRIEUR de la section — distinct de `displayOrder`, qui reste
	 * l'ordre par TYPE. Les cinq types vivent dans cinq tables : seul
	 * `sectionOrder` les range ensemble.
	 */
	sectionOrder: number;
	createdAt: string;
	updatedAt: string;
	/**
	 * Mise à disposition des élèves. `null` = préparé, invisible.
	 *
	 * Sens DISTINCT de `worksheets.status` (la fiche est terminée) et de
	 * `chapter_templates.status` (le modèle est diffusable).
	 */
	publishedAt: string | null;
	/**
	 * Élément du modèle que cette ligne RELIE (ADR 0029) ; `null` pour un élément
	 * propre au chapitre. Une ligne de lien ne se retouche ni ne se supprime dans
	 * le chapitre : elle se masque.
	 */
	sourceId: string | null;
	/** Masqué dans ce chapitre (« pas cette année ») : jamais publié, revient d'un clic. */
	hidden: boolean;
}

/**
 * Les cinq contenus d'un chapitre qui portent une date de mise à disposition.
 *
 * Ce type traverse la frontière serveur/client (le composant de publication le
 * reçoit en prop) : il vit donc ici, d'où un composant peut importer — jamais
 * dans `#lib/server/**`, que SvelteKit interdit au code client.
 *
 * Ce ne sont PAS des noms de tables : la correspondance est tenue côté serveur,
 * dans une table fermée, pour qu'un formulaire ne puisse jamais désigner la
 * table à écrire.
 */
export type ChapterContentType =
	'document' | 'exercise' | 'checklist' | 'worksheet' | 'series' | 'blockly';

/**
 * Chapter checklist item - an item students can check off
 */
export interface ChapterChecklistItem {
	id: string;
	chapterId: string;
	content: string;
	description: string | null;
	/** Titre sous lequel l'objectif se range (« Formes »…) ; `null` = sans groupe. */
	groupName: string | null;
	/** « M'entraîner » : modèles de questions, dans l'ordre (brouillons et disparus compris). */
	practiceTemplateIds: string[];
	/** « Me tester » : modèles à réussir ; aucun publié = l'élève coche lui-même. */
	testTemplateIds: string[];
	displayOrder: number;
	/**
	 * Section du chapitre qui range ce contenu. `null` = « Non classé »,
	 * affiché en fin de chapitre.
	 */
	sectionId: string | null;
	/**
	 * Ordre À L'INTÉRIEUR de la section — distinct de `displayOrder`, qui reste
	 * l'ordre par TYPE. Les cinq types vivent dans cinq tables : seul
	 * `sectionOrder` les range ensemble.
	 */
	sectionOrder: number;
	createdAt: string;
	updatedAt: string;
	/**
	 * Mise à disposition des élèves. `null` = préparé, invisible.
	 *
	 * Sens DISTINCT de `worksheets.status` (la fiche est terminée) et de
	 * `chapter_templates.status` (le modèle est diffusable).
	 */
	publishedAt: string | null;
	/**
	 * Élément du modèle que cette ligne RELIE (ADR 0029) ; `null` pour un élément
	 * propre au chapitre. Une ligne de lien ne se retouche ni ne se supprime dans
	 * le chapitre : elle se masque.
	 */
	sourceId: string | null;
	/** Masqué dans ce chapitre (« pas cette année ») : jamais publié, revient d'un clic. */
	hidden: boolean;
}

/**
 * Student checklist progress - tracks completion of checklist items
 */
export interface StudentChecklistProgress {
	id: string;
	studentId: string;
	checklistItemId: string;
	isCompleted: boolean;
	completedAt: string | null;
	createdAt: string;
	updatedAt: string;
}

/**
 * Chapter exercise - links an exercise to a chapter
 */
export interface ChapterExercise {
	id: string;
	chapterId: string;
	exerciseId: string;
	displayOrder: number;
	/**
	 * Section du chapitre qui range ce contenu. `null` = « Non classé »,
	 * affiché en fin de chapitre.
	 */
	sectionId: string | null;
	/**
	 * Ordre À L'INTÉRIEUR de la section — distinct de `displayOrder`, qui reste
	 * l'ordre par TYPE. Les cinq types vivent dans cinq tables : seul
	 * `sectionOrder` les range ensemble.
	 */
	sectionOrder: number;
	createdAt: string;
	/**
	 * Mise à disposition des élèves. `null` = préparé, invisible.
	 *
	 * Sens DISTINCT de `worksheets.status` (la fiche est terminée) et de
	 * `chapter_templates.status` (le modèle est diffusable).
	 */
	publishedAt: string | null;
	/**
	 * Élément du modèle que cette ligne RELIE (ADR 0029) ; `null` pour un élément
	 * propre au chapitre. Une ligne de lien ne se retouche ni ne se supprime dans
	 * le chapitre : elle se masque.
	 */
	sourceId: string | null;
	/** Masqué dans ce chapitre (« pas cette année ») : jamais publié, revient d'un clic. */
	hidden: boolean;
}

/**
 * Fiche rattachée à un chapitre.
 *
 * Le rattachement ne distribue pas : une fiche préparée à l'avance reste
 * invisible à l'élève jusqu'à son affectation. La policy s'en charge.
 */
export interface ChapterWorksheet {
	id: string;
	chapterId: string;
	worksheetId: string;
	displayOrder: number;
	/**
	 * Section du chapitre qui range ce contenu. `null` = « Non classé »,
	 * affiché en fin de chapitre.
	 */
	sectionId: string | null;
	/**
	 * Ordre À L'INTÉRIEUR de la section — distinct de `displayOrder`, qui reste
	 * l'ordre par TYPE. Les cinq types vivent dans cinq tables : seul
	 * `sectionOrder` les range ensemble.
	 */
	sectionOrder: number;
	createdAt: string;
	/**
	 * Mise à disposition des élèves. `null` = préparé, invisible.
	 *
	 * Sens DISTINCT de `worksheets.status` (la fiche est terminée) et de
	 * `chapter_templates.status` (le modèle est diffusable).
	 */
	publishedAt: string | null;
	/**
	 * Élément du modèle que cette ligne RELIE (ADR 0029) ; `null` pour un élément
	 * propre au chapitre. Une ligne de lien ne se retouche ni ne se supprime dans
	 * le chapitre : elle se masque.
	 */
	sourceId: string | null;
	/** Masqué dans ce chapitre (« pas cette année ») : jamais publié, revient d'un clic. */
	hidden: boolean;
}

/**
 * Série rattachée à un chapitre (`chapter_series`).
 *
 * Le lien SUIT la série (Q125) : titre et composition sont relus à chaque
 * chargement, une modification de la série est donc visible dans le chapitre.
 * `form` est choisie au rattachement (Q124 a) : flash-cards par défaut,
 * Contrôle blanc ou Saisie — jamais une évaluation, donc sans note.
 *
 * `seriesType`, `notion`, `groupName` et `partName` viennent de la série
 * (chantier `bilan-chapitre`) : une série typée va dans le bloc « Je vérifie
 * que j'ai compris », rangée par partie puis par groupe.
 */
export interface ChapterSeries {
	id: string;
	chapterId: string;
	seriesId: string;
	form: ChapterSeriesForm;
	displayOrder: number;
	/** Section du chapitre qui range ce contenu. `null` = « Non classé ». */
	sectionId: string | null;
	/** Ordre À L'INTÉRIEUR de la section, partagé avec les autres types. */
	sectionOrder: number;
	createdAt: string;
	/** Mise à disposition des élèves. `null` = préparé, invisible. */
	publishedAt: string | null;
	/**
	 * Élément du modèle que cette ligne RELIE (ADR 0029) ; `null` pour un élément
	 * propre au chapitre. Une ligne de lien ne se retouche ni ne se supprime dans
	 * le chapitre : elle se masque.
	 */
	sourceId: string | null;
	/** Masqué dans ce chapitre (« pas cette année ») : jamais publié, revient d'un clic. */
	hidden: boolean;
	/** Titre de la série, `null` si elle n'a pas pu être relue. */
	title: string | null;
	/** Nombre total de questions de la série. */
	questionCount: number;
	/** Lien de lancement dans la forme choisie, `null` si la composition est illisible. */
	launchHref: string | null;
	/** Type de la série, `null` = hors du bloc « Je vérifie que j'ai compris ». */
	seriesType: SeriesType | null;
	/** Notion (ou sous-notion) de la série, `null` si aucune ou illisible. */
	notion: { id: string; name: string } | null;
	/**
	 * Notion (niveau notion de l'arbre) qui contient `notion` : elle-même si
	 * c'en est une, sa notion parente pour une sous-notion, `null` sinon.
	 */
	notionPart: { id: string; name: string } | null;
	/** Nom de groupe écrit par le prof, `null` = sous le nom de la notion. */
	groupName: string | null;
	/** Partie écrite par le prof, `null` = la notion (`notionPart`). */
	partName: string | null;
	/** Modèles de la série, chacun une fois, dans l'ordre de la composition (vide si illisible). */
	templateIds: string[];
}

/**
 * Maîtrise d'une série par un élève (bloc « Je vérifie que j'ai compris ») :
 * modèles réussis sur ses modèles, et s'il a déjà répondu à l'un d'eux.
 */
export type SeriesMastery = {
	mastered: number;
	total: number;
	started: boolean;
};

/** Ce que l'élève peut faire d'un objectif, et où il en est (`server/objective-mastery`). */
export type ObjectiveStudy = {
	/** « M'entraîner » ; `null` = aucun modèle publié, pas de bouton. */
	practiceHref: string | null;
	/** « Me tester » ; `null` = aucun modèle publié, pas de bouton. */
	testHref: string | null;
	/** État calculé ; `null` = l'objectif se coche ; `'unavailable'` = illisible. */
	mastery: SeriesMastery | 'unavailable' | null;
};

/** Ce que la boîte « Modifier l'objectif » reprend d'un objectif. */
export type EditableObjective = Pick<
	ChapterChecklistItem,
	'id' | 'content' | 'description' | 'groupName' | 'practiceTemplateIds' | 'testTemplateIds'
>;

/** État calculé des objectifs d'un chapitre, élève par élève (tableau du prof). */
export type ObjectiveMastery = {
	/** Objectifs dont l'état se calcule ; les autres se cochent. */
	computedIds: string[];
	/** Élève → objectif calculé → modèles « me tester » réussis. */
	byStudent: Record<string, Record<string, SeriesMastery>>;
	/** Réponses ou modèles illisibles : « Progression indisponible ». */
	unavailable: boolean;
};

/**
 * Ce que le bloc « Je vérifie que j'ai compris » lit d'une série : de quoi la
 * ranger et de quoi dessiner sa carte. Le chapitre de l'élève y met une
 * `ChapterSeries` entière ; le lien de consultation sans compte, seulement ces
 * champs (`server/course-share-tokens`).
 */
export type CheckSeries = Pick<
	ChapterSeries,
	| 'id'
	| 'title'
	| 'form'
	| 'questionCount'
	| 'launchHref'
	| 'seriesType'
	| 'notion'
	| 'notionPart'
	| 'groupName'
	| 'partName'
>;

/**
 * Ce que le rangement du bloc lit d'une série (`utils/chapter-check-block`) :
 * l'éditeur du plan n'a ni lien de lancement ni nombre de questions.
 */
export type CheckPlacement = Pick<
	ChapterSeries,
	'seriesType' | 'notion' | 'notionPart' | 'groupName' | 'partName'
>;

/**
 * Un groupe du bloc « Je vérifie que j'ai compris » : un nom de groupe ou une
 * notion, « Plusieurs notions », un bilan (`utils/chapter-check-block`).
 */
export type CheckGroup<S extends CheckPlacement = ChapterSeries> = {
	/** Clé stable dans le bloc */
	key: string;
	title: string;
	series: S[];
};

/**
 * Une partie du bloc « Je vérifie que j'ai compris ». `title` est `null` quand
 * il ne s'affiche pas : moins de deux parties, ou les séries sans partie.
 */
export type CheckPart<S extends CheckPlacement = ChapterSeries> = {
	/** Clé stable dans le bloc */
	key: string;
	title: string | null;
	groups: CheckGroup<S>[];
};

/**
 * Orphaned document - document from a deleted chapter
 */
export interface OrphanedDocument {
	id: string;
	teacherId: string;
	originalDocumentId: string;
	originalChapterId: string;
	originalClassId: string;
	originalCreatedAt: string | null;
	title: string;
	fileName: string;
	orphanedStoragePath: string;
	mimeType: string | null;
	fileSize: number | null;
	orphanedAt: string;
}

// ===========================================================================
// ENRICHED TYPES (with nested content)
// ===========================================================================

/**
 * Chapter with all its content loaded
 */
export interface ChapterWithContent extends ClassChapter {
	documents: ChapterDocument[];
	checklistItems: ChapterChecklistItem[];
	exercises: ChapterExercise[];
}

/**
 * Chapter progress statistics for a student
 */
export interface ChapterProgress {
	chapterId: string;
	studentId: string;
	/** Total checklist items in chapter */
	totalChecklistItems: number;
	/** Completed checklist items */
	completedChecklistItems: number;
	/** Checklist completion percentage (0-100) */
	checklistProgress: number;
	/** Last activity timestamp */
	lastActivityAt: string | null;
}

/**
 * Chapter summary for list views
 */
export interface ChapterSummary extends ClassChapter {
	/** Number of documents */
	documentCount: number;
	/** Number of checklist items */
	checklistItemCount: number;
	/** Number of exercises */
	exerciseCount: number;
}

/**
 * Student view of a chapter with their progress
 */
export interface StudentChapterView extends ChapterWithContent {
	progress: ChapterProgress;
	/** Checklist items with completion status */
	checklistItemsWithProgress: (ChapterChecklistItem & {
		isCompleted: boolean;
		completedAt: string | null;
	})[];
}

// ===========================================================================
// CONVERTER FUNCTIONS (DB -> App)
// ===========================================================================

/**
 * Convert database chapter to app type
 */
export function dbChapterToApp(db: DbClassChapter): ClassChapter {
	return {
		id: db.id,
		classId: db.class_id,
		title: db.title,
		description: db.description,
		displayOrder: db.display_order,
		isVisible: db.is_visible,
		color: db.color as ChapterColor | null,
		icon: db.icon as ChapterIcon | null,
		createdAt: db.created_at,
		updatedAt: db.updated_at
	};
}

/**
 * Le chapitre d'une ligne de CHAPITRE. Depuis l'ADR 0029, une ligne de ces tables
 * peut appartenir à un modèle (`chapter_id` vide) : lue par une requête de
 * chapitre, c'est une erreur de requête, qui doit se voir.
 */
export function chapterIdOf(row: { id: string; chapter_id: string | null }): string {
	if (row.chapter_id === null) {
		throw new Error(`Ligne ${row.id} : élément de modèle lu comme un élément de chapitre`);
	}
	return row.chapter_id;
}

/**
 * Convert database document to app type
 */
export function dbDocumentToApp(db: DbChapterDocument): ChapterDocument {
	return {
		id: db.id,
		chapterId: chapterIdOf(db),
		title: db.title,
		description: db.description,
		sourceType: db.source_type as DocumentSourceType,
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

/**
 * Convert database checklist item to app type
 */
export function dbChecklistItemToApp(db: DbChapterChecklistItem): ChapterChecklistItem {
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

/**
 * Convert database checklist progress to app type
 */
export function dbChecklistProgressToApp(db: DbStudentChecklistProgress): StudentChecklistProgress {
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

/**
 * Convert database chapter exercise to app type
 */
export function dbExerciseToApp(db: DbChapterExercise): ChapterExercise {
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

/**
 * Convert database orphaned document to app type
 */
export function dbOrphanedDocumentToApp(db: DbOrphanedDocument): OrphanedDocument {
	return {
		id: db.id,
		teacherId: db.teacher_id,
		originalDocumentId: db.original_document_id,
		originalChapterId: db.original_chapter_id,
		originalClassId: db.original_class_id,
		originalCreatedAt: db.original_created_at,
		title: db.title,
		fileName: db.file_name,
		orphanedStoragePath: db.orphaned_storage_path,
		mimeType: db.mime_type,
		fileSize: db.file_size,
		orphanedAt: db.orphaned_at
	};
}

// ===========================================================================
// HELPER FUNCTIONS
// ===========================================================================

/**
 * Calculate progress percentage
 */
export function calculateProgressPercentage(completed: number, total: number): number {
	if (total === 0) return 0;
	return Math.round((completed / total) * 100);
}

/**
 * Get progress color based on percentage
 */
export function getProgressColor(percentage: number): string {
	if (percentage >= 80) return 'text-green-600 dark:text-green-400';
	if (percentage >= 50) return 'text-yellow-600 dark:text-yellow-400';
	if (percentage >= 20) return 'text-orange-600 dark:text-orange-400';
	return 'text-red-600 dark:text-red-400';
}

/**
 * Get chapter color classes for styling
 */
export function getChapterColorClasses(color: ChapterColor | null): {
	bg: string;
	border: string;
	text: string;
} {
	if (!color) {
		return {
			bg: 'bg-slate-100 dark:bg-slate-800',
			border: 'border-slate-200 dark:border-slate-700',
			text: 'text-slate-700 dark:text-slate-300'
		};
	}

	return {
		bg: `bg-${color}-100 dark:bg-${color}-900/30`,
		border: `border-${color}-200 dark:border-${color}-800`,
		text: `text-${color}-700 dark:text-${color}-300`
	};
}

/**
 * Format file size for display
 */
export function formatFileSize(bytes: number | null): string {
	if (bytes === null || bytes === 0) return '0 B';

	const units = ['B', 'KB', 'MB', 'GB'];
	const k = 1024;
	const i = Math.floor(Math.log(bytes) / Math.log(k));

	return `${parseFloat((bytes / Math.pow(k, i)).toFixed(1))} ${units[i]}`;
}

/**
 * Get file type label from MIME type
 */
export function getFileTypeLabel(mimeType: string | null): string {
	if (!mimeType) return 'Fichier';

	const mimeToLabel: Record<string, string> = {
		'application/pdf': 'PDF',
		'image/png': 'Image PNG',
		'image/jpeg': 'Image JPEG',
		'image/gif': 'Image GIF',
		'image/webp': 'Image WebP',
		'video/mp4': 'Video MP4',
		'video/webm': 'Video WebM',
		'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'Word',
		'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': 'Excel',
		'application/vnd.openxmlformats-officedocument.presentationml.presentation': 'PowerPoint',
		'application/vnd.google-apps.document': 'Google Docs',
		'application/vnd.google-apps.spreadsheet': 'Google Sheets',
		'application/vnd.google-apps.presentation': 'Google Slides'
	};

	return mimeToLabel[mimeType] || 'Fichier';
}

/** Une colonne du tableau du prof : une série publiée du bloc (chantier `bilan-chapitre`, PR 4). */
export type CheckTableColumn = {
	/** Rattachement (`ChapterSeries.id`) */
	id: string;
	title: string | null;
	seriesType: SeriesType;
};

/** Un groupe de colonnes, dans l'ordre du bloc de l'élève. */
export type CheckTableGroup = {
	key: string;
	/** Partie affichée au-dessus, `null` si le bloc n'en montre pas. */
	partTitle: string | null;
	title: string;
	columns: CheckTableColumn[];
};

/** Une ligne du tableau : un élève, sa maîtrise par colonne. */
export type CheckTableRow = {
	studentId: string;
	name: string;
	/** Par colonne (`CheckTableColumn.id`) ; `null` si les réponses ne se lisent pas. */
	cells: Record<string, SeriesMastery> | null;
};

/** Le tableau élèves × séries du bloc « Je vérifie que j'ai compris », côté prof. */
export type CheckTable = {
	groups: CheckTableGroup[];
	rows: CheckTableRow[];
	/** Réponses illisibles : cases sans couleur, « Progression indisponible ». */
	unavailable: boolean;
};
