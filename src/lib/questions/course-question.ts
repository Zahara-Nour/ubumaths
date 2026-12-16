/**
 * Questions de cours (Q110 b) — filtre de la liste admin
 * ======================================================
 *
 * Une question de cours est un modèle d'intention Cours ou Méthode (ADR 0057,
 * `isCourseQuestion` dans `types.ts`), ou une carte de cours. L'ancien marqueur
 * `options.courseQuestion` compte encore, jusqu'à la migration de remplissage.
 * Lecture et écriture de l'intention : `template-intent.ts`.
 */

/**
 * Filtre PostgREST (`.or(...)`) des questions de cours : carte de cours, ancien
 * marqueur, ou intention Cours / Méthode. Vérifié contre la vraie base
 * (question-de-cours-filtre.test.ts). Seul écart avec `isCourseQuestion` : un
 * modèle qui porterait à la fois l'ancien marqueur et une autre intention
 * (`proof`) passe le filtre ; l'éditeur retire l'ancien marqueur, et la
 * migration de remplissage ne laisse pas ce cas.
 */
export const COURSE_QUESTION_FILTER =
	'type.eq.course_card,options->>courseQuestion.eq.true,options->>intent.eq.course,options->>intent.eq.method';
