/**
 * Chapter System Components
 *
 * Export all chapter-related components for easy importing.
 * Student components are exported directly, teacher components
 * are exported from the teacher subdirectory.
 *
 * @example
 * // Student components
 *
 * // Teacher components
 * import { ChapterSectionsEditor } from '#lib/components/cours/teacher/index.ts';
 */

// Student components
export { default as ChapterCard } from './ChapterCard.svelte';
export { default as ChapterEmptyState } from './ChapterEmptyState.svelte';
export { default as ChecklistSection } from './ChecklistSection.svelte';
export { default as DocumentCard } from './DocumentCard.svelte';
export { default as ChapterProgressIndicator } from './ChapterProgressIndicator.svelte';
export { default as ChapterSeriesCard } from './ChapterSeriesCard.svelte';
export { default as ChapterCheckBlock } from './ChapterCheckBlock.svelte';
export { default as ChapterRevisionButton } from './ChapterRevisionButton.svelte';
export { default as ClassNotesSection } from './ClassNotesSection.svelte';
