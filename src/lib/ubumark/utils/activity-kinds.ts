/**
 * Types d'activité du cahier de texte
 * ===================================
 *
 * Une séance du cahier s'écrit en texte libre, avec des encadrés d'activité
 * `> [!cours]`, `> [!exercices]`, `> [!évaluation]`, `> [!automatismes]`,
 * `> [!correction]` (chantier cahier-de-texte, décisions de David du
 * 2026-12-08). Ces mots ne valent que dans le cahier : le parser ne les lit
 * qu'avec l'option `activityCallouts` ; ailleurs, la citation reste ordinaire.
 *
 * @module ubumark/utils/activity-kinds
 */

/** Type d'activité, dans l'ordre du menu. */
export type ActivityKind = 'lesson' | 'exercises' | 'assessment' | 'automatisms' | 'correction';

/** Types dans l'ordre où le menu les propose. */
export const ACTIVITY_KINDS: readonly ActivityKind[] = [
	'lesson',
	'exercises',
	'assessment',
	'automatisms',
	'correction'
];

/** Libellés visibles (étiquette de l'encadré). */
export const ACTIVITY_KIND_LABELS: Record<ActivityKind, string> = {
	lesson: 'Cours',
	exercises: 'Exercices',
	assessment: 'Évaluation',
	automatisms: 'Automatismes',
	correction: 'Correction'
};

/** Mot écrit dans le texte, forme canonique (avec accent). */
export const ACTIVITY_KIND_WORDS: Record<ActivityKind, string> = {
	lesson: 'cours',
	exercises: 'exercices',
	assessment: 'évaluation',
	automatisms: 'automatismes',
	correction: 'correction'
};

// Mots d'auteur (sans accent, en minuscules) → type
const AUTHOR_WORDS: Record<string, ActivityKind> = {
	cours: 'lesson',
	exercices: 'exercises',
	evaluation: 'assessment',
	automatismes: 'automatisms',
	correction: 'correction'
};

/** Type d'un encadré `> [!mot]` du cahier, ou `null` si le mot n'en est pas un. */
export function parseActivityKind(raw: string): ActivityKind | null {
	const word = raw.trim().normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
	return AUTHOR_WORDS[word] ?? null;
}

/** Garde de type : une valeur lue (attribut TipTap…) est-elle un type d'activité ? */
export function isActivityKind(value: unknown): value is ActivityKind {
	return typeof value === 'string' && (ACTIVITY_KINDS as readonly string[]).includes(value);
}
