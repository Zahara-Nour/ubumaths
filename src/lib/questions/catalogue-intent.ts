/**
 * Filtre « Intention » du catalogue Automaths (ADR 0057, point 7)
 * ===============================================================
 *
 * Phase 0 validée par David le 2026-12-16 (journal `intention-modele`, § 6) :
 * Toutes · Cours · Méthode · Démonstration · Algorithme · Application.
 * « Cours » = l'intention `course` seule ; « Application » = sans intention.
 * L'intention se lit par `readIntent` (repli sur l'ancien marqueur de cours).
 * Le choix vit dans l'adresse (`?intention=methode`) ; valeur inconnue :
 * ignorée (« Toutes »).
 *
 * @module questions/catalogue-intent
 */

import type { QuestionTemplate } from '#lib/questions/types.ts';
import {
	APPLICATION_LABEL,
	TEMPLATE_INTENT_LABELS,
	readIntent,
	type TemplateIntent
} from '#lib/questions/template-intent.ts';

// Types
/** Valeur du filtre, telle qu'écrite dans l'adresse (mots français, comme `niveau`) */
export type IntentFilter = 'cours' | 'methode' | 'demonstration' | 'algorithme' | 'application';

// Constantes
/** Intention de chaque valeur du filtre ; `null` = application (sans intention) */
const INTENT_OF_FILTER: Record<IntentFilter, TemplateIntent | null> = {
	cours: 'course',
	methode: 'method',
	demonstration: 'proof',
	algorithme: 'algorithm',
	application: null
};

/** Valeurs du filtre dans l'ordre du menu */
export const INTENT_FILTERS: readonly IntentFilter[] = [
	'cours',
	'methode',
	'demonstration',
	'algorithme',
	'application'
];

// Functions
export function isIntentFilter(value: unknown): value is IntentFilter {
	return typeof value === 'string' && (INTENT_FILTERS as readonly string[]).includes(value);
}

/** Nom montré : « Méthode », « Application »… */
export function intentFilterLabel(filter: IntentFilter): string {
	const intent = INTENT_OF_FILTER[filter];
	return intent ? TEMPLATE_INTENT_LABELS[intent] : APPLICATION_LABEL;
}

/** Le modèle a-t-il l'intention du filtre ? */
export function matchesIntentFilter(template: QuestionTemplate, filter: IntentFilter): boolean {
	return readIntent(template) === INTENT_OF_FILTER[filter];
}

/** Modèles de l'intention choisie ; sans choix (`null`), tous */
export function filterTemplatesByIntent(
	templates: readonly QuestionTemplate[],
	filter: IntentFilter | null
): readonly QuestionTemplate[] {
	if (!filter) return templates;
	return templates.filter((t) => matchesIntentFilter(t, filter));
}
