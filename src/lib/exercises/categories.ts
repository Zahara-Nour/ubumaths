/**
 * Catégorie et format d'un exercice (ADR 0058).
 *
 * Module feuille, sans import : les schémas de validation et le serveur le lisent sans
 * entraîner `types.ts`, qui réexporte une valeur d'`ubumark` (et donc tout le rendu).
 */

/**
 * Catégorie d'un exercice : le genre de tâche (ADR 0058, définitions dans `CONTEXT.md`).
 * - technique : savoir-faire isolé, sans contexte (l'ancien « automatisme ») ;
 * - application : une notion en situation guidée, un seul domaine ;
 * - synthese : plusieurs chapitres, guidé ;
 * - recherche : chemin à trouver.
 */
export type ExerciseCategory = 'technique' | 'application' | 'synthese' | 'recherche';

export const EXERCISE_CATEGORY_VALUES = [
	'technique',
	'application',
	'synthese',
	'recherche'
] as const;

export const EXERCISE_CATEGORIES: { value: ExerciseCategory; label: string }[] = [
	{ value: 'technique', label: 'Technique' },
	{ value: 'application', label: 'Application' },
	{ value: 'synthese', label: 'Synthèse' },
	{ value: 'recherche', label: 'Recherche' }
];

/**
 * Ancienne valeur encore en base jusqu'au renommage des lignes (après le `deploy:prod` de la
 * PR qui écrit `technique`). À retirer avec ce renommage.
 */
export const LEGACY_TECHNIQUE_CATEGORY = 'automatisme';

/** Valeurs de `exercises.category` que cherche le filtre d'une catégorie. */
export function categoryDbValues(category: ExerciseCategory): string[] {
	return category === 'technique' ? ['technique', LEGACY_TECHNIQUE_CATEGORY] : [category];
}

/**
 * Libellé d'une catégorie lue en base (ancienne valeur comprise). Jamais le code brut : une
 * valeur inconnue s'affiche « Non catégorisé » (V291).
 */
export function exerciseCategoryLabel(category: string): string {
	const value = category === LEGACY_TECHNIQUE_CATEGORY ? 'technique' : category;
	return EXERCISE_CATEGORIES.find((c) => c.value === value)?.label ?? 'Non catégorisé';
}

/**
 * Format d'un exercice : la forme de l'énoncé qui demande un entraînement à part (ADR 0058).
 * Posé exprès, jamais déduit d'un bloc `choix`.
 */
export type ExerciseFormat = 'classic' | 'mcq' | 'true_false';

export const EXERCISE_FORMAT_VALUES = ['classic', 'mcq', 'true_false'] as const;

export const EXERCISE_FORMATS: { value: ExerciseFormat; label: string }[] = [
	{ value: 'classic', label: 'Classique' },
	{ value: 'mcq', label: 'QCM' },
	{ value: 'true_false', label: 'Vrai ou faux' }
];

export function exerciseFormatLabel(format: string): string {
	return EXERCISE_FORMATS.find((f) => f.value === format)?.label ?? format;
}
