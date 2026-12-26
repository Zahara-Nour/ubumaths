/**
 * Travail libre : choisir une notion de son année, lancer dix questions
 * =====================================================================
 *
 * Chantier `travail-libre` (PR 2, décisions de David du 2026-11-30). La page
 * `/automaths` montre la roue des branches du niveau, le nuage des notions
 * d'une branche, puis lance une série tirée au hasard dans la notion choisie :
 *
 * - **10 questions** des modèles publiés de la notion (ou d'une de ses
 *   sous-notions), des plus faciles aux plus difficiles (`level` croissant) ;
 * - un modèle n'est **répété que s'il en manque** : 10 modèles ou plus →
 *   10 modèles différents, une question chacun ;
 * - **3 questions au plus par modèle** : une notion de moins de 4 modèles
 *   donne une série plus courte (2 modèles → 6 questions), la page le dit ;
 * - **tirage neuf à chaque lancement** : aucune graine de série, les questions
 *   elles-mêmes sont tirées par la page de série (`drawSeriesQuestions`).
 *
 * Les anciens liens du catalogue (`/automaths?niveau=…`) gardent leur
 * redirection vers `/automaths/catalogue` (`isCatalogueLink`).
 */

import { buildCatalogue, filterTemplatesByGrade, type CatalogueBranch } from './catalogue.ts';
import type { CatalogueNode } from './catalogue.ts';
import type { QuestionTemplate } from './types.ts';
import type { GradeCode } from '#lib/types/grades.ts';
import type { TestMode } from '#lib/types/test.ts';
import { getAccessibleGrades } from '#lib/utils/grades.ts';
import { shuffled, type RandomSource } from '#lib/utils/random.ts';
import { FROM_FREE_PRACTICE, FROM_PARAM } from '#lib/navigation/return-links.ts';
import { encodeSeriesParam, SERIES_LINK_PARAM, type SeriesItem } from '#lib/validation/series.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Formes proposées au lancement, Saisie par défaut (décision 3) */
export type FreePracticeMode = Extract<TestMode, 'typing' | 'flash' | 'interactive'>;

// ============================================================================
// CONSTANTS
// ============================================================================

/** Questions d'une série de travail libre */
export const FREE_PRACTICE_LENGTH = 10;

/** Questions d'un même modèle dans une série, au plus */
export const MAX_QUESTIONS_PER_TEMPLATE = 3;

export const FREE_PRACTICE_MODES: { mode: FreePracticeMode; label: string }[] = [
	{ mode: 'typing', label: 'Saisie' },
	{ mode: 'flash', label: 'Flash-cards' },
	{ mode: 'interactive', label: 'Contrôle blanc' }
];

/** Réglages de l'adresse du catalogue : un lien qui en porte un vise le catalogue */
const CATALOGUE_PARAMS = ['niveau', 'inferieurs', 'notion', 'q', 'vue', 'chapitre'];

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Lien d'avant la PR 2 (`/automaths?niveau=6&notion=…`) : il ouvre le catalogue */
export function isCatalogueLink(searchParams: URLSearchParams): boolean {
	return CATALOGUE_PARAMS.some((param) => searchParams.has(param));
}

/** Branches → notions → sous-notions des modèles publiés du niveau, seul */
export function practiceBranches(
	templates: readonly QuestionTemplate[],
	nodes: readonly CatalogueNode[],
	grade: GradeCode
): CatalogueBranch[] {
	return buildCatalogue(filterTemplatesByGrade(templates, grade, false), nodes).branches;
}

/** Années d'avant (arbre des prérequis), la plus proche en tête */
export function previousGrades(grade: GradeCode): GradeCode[] {
	// `getAccessibleGrades` range déjà les années de la plus haute à la plus basse
	return getAccessibleGrades(grade).filter((g) => g !== grade);
}

/** Questions d'une série tirée parmi `templateCount` modèles */
export function freePracticeLength(templateCount: number): number {
	return Math.min(FREE_PRACTICE_LENGTH, templateCount * MAX_QUESTIONS_PER_TEMPLATE);
}

/**
 * Lignes d'une série de travail libre : modèles tirés au hasard, répétés
 * seulement s'il en manque (parts égales, le reste au hasard), rangés du plus
 * facile au plus difficile. Aucun modèle → aucune ligne.
 */
export function drawFreePracticeItems(
	templates: readonly QuestionTemplate[],
	random: RandomSource
): SeriesItem[] {
	const total = freePracticeLength(templates.length);
	const chosen = shuffled(templates, random).slice(0, total);
	if (chosen.length === 0) return [];

	// Parts égales ; le reste va aux premiers modèles du tirage (déjà mélangés)
	const base = Math.floor(total / chosen.length);
	const extra = total % chosen.length;
	const lines = chosen.map((template, index) => ({
		template,
		quantity: base + (index < extra ? 1 : 0)
	}));

	// Tri stable : à difficulté égale, l'ordre du tirage reste
	lines.sort((a, b) => (a.template.level ?? 0) - (b.template.level ?? 0));
	return lines.map(({ template, quantity }) => ({ templateId: template.id, quantity, delay: 0 }));
}

/** Adresse de la page de série : forme choisie, lignes tirées, retour au travail libre */
export function freePracticeHref(items: readonly SeriesItem[], mode: FreePracticeMode): string {
	const params = new URLSearchParams({
		mode,
		[SERIES_LINK_PARAM]: encodeSeriesParam(items),
		[FROM_PARAM]: FROM_FREE_PRACTICE
	});
	return `/automaths/test?${params.toString()}`;
}
