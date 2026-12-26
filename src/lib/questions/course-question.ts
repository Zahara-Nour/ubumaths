/**
 * Questions de cours (Q110 b) — filtre de la liste admin
 * ======================================================
 *
 * Une question de cours est un modèle d'intention Cours ou Méthode (ADR 0057,
 * `isCourseQuestion` dans `types.ts`), ou une carte de cours. L'ancien marqueur
 * `options.courseQuestion` ne compte plus (PR 3 du chantier).
 * Lecture et écriture de l'intention : `template-intent.ts`.
 */

/**
 * Filtre PostgREST (`.or(...)`) des questions de cours : carte de cours, ou
 * intention Cours / Méthode. Vérifié contre la vraie base
 * (question-de-cours-filtre.test.ts). Même règle que `isCourseQuestion`.
 */
export const COURSE_QUESTION_FILTER =
	'type.eq.course_card,options->>intent.eq.course,options->>intent.eq.method';
