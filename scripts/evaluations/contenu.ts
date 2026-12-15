/**
 * Contenu écrit en base pour une évaluation (data/evaluations/<nom>/) : partagé par
 * `creer.ts` (création) et `traduire.ts` (traduction d'une évaluation déjà en base), pour
 * qu'une évaluation traduite après coup soit identique à une évaluation créée traduite.
 */

import type { EvaluationExercise, EvaluationPlan, EvaluationSubject } from './plan';

/** La variation unique d'un exercice, avec sa traduction anglaise */
export function variationExercice(e: EvaluationExercise) {
	return {
		label: 'guided',
		statement_md: e.statement,
		solution_md: e.solution,
		hints: [],
		translations: { en: { statement_md: e.statement_en, solution_md: e.solution_en } }
	};
}

export function donneesExercice(plan: EvaluationPlan, e: EvaluationExercise) {
	return {
		title: e.title,
		topic: plan.topic,
		category: e.category,
		grades: plan.grades,
		is_public: false,
		translations: { en: { title: e.title_en } },
		variations: [variationExercice(e)],
		generic_functions: e.generic_functions?.length ? e.generic_functions : null
	};
}

export function traductionFiche(plan: EvaluationPlan, s: EvaluationSubject) {
	return { en: { title: s.title_en, description: plan.description_en } };
}

export function configFiche(plan: EvaluationPlan) {
	return {
		language: 'fr',
		show_points: false,
		calculator: plan.calculator,
		answers_on_sheet: false,
		shuffle_exercises: false
	} as const;
}
