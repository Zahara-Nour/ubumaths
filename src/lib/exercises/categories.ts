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
 * Ancien nom de « technique » (avant l'ADR 0058). Plus jamais en base (lignes renommées) :
 * on ne le rencontre plus que dans les fichiers d'avant (export, sauvegarde) et les anciennes
 * adresses, qui le convertissent à la lecture.
 */
export const FORMER_TECHNIQUE_CATEGORY = 'automatisme';

/** Catégorie lue dans un ancien fichier ou une ancienne adresse : l'ancien nom devient « technique ». */
export function fromFormerCategory(category: string): string {
	return category === FORMER_TECHNIQUE_CATEGORY ? 'technique' : category;
}

/**
 * Libellé d'une catégorie lue en base. Jamais le code brut : une valeur inconnue s'affiche
 * « Non catégorisé » (V291).
 */
export function exerciseCategoryLabel(category: string): string {
	return EXERCISE_CATEGORIES.find((c) => c.value === category)?.label ?? 'Non catégorisé';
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
