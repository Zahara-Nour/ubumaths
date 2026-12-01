/**
 * Type de série
 * =============
 *
 * Ce qu'une série fait vérifier à l'élève dans le bloc « Je vérifie que j'ai
 * compris » d'un chapitre (chantier `bilan-chapitre`). Liste fermée, miroir de
 * la contrainte `series_series_type_check` ; l'ordre du tableau est l'ordre
 * d'affichage dans une notion, le Bilan en dernier.
 *
 * @module validation/series-type
 */

import { z } from 'zod';

// Constantes
export const SERIES_TYPES = [
	'course',
	'methods',
	'proofs',
	'algorithms',
	'applications',
	'problems',
	'review'
] as const;

export type SeriesType = (typeof SERIES_TYPES)[number];

/** Noms montrés au professeur et à l'élève. */
export const SERIES_TYPE_LABELS: Record<SeriesType, string> = {
	course: 'Cours',
	methods: 'Méthodes',
	proofs: 'Démonstrations',
	algorithms: 'Algorithmes',
	applications: 'Applications',
	problems: 'Problèmes',
	review: 'Bilan'
};

export const seriesTypeSchema = z.enum(SERIES_TYPES, { error: 'Type de série inconnu' });

// Functions
export function isSeriesType(value: unknown): value is SeriesType {
	return typeof value === 'string' && (SERIES_TYPES as readonly string[]).includes(value);
}

/** Valeur lue en base → type, `null` si absente ou inconnue. */
export function toSeriesType(value: string | null | undefined): SeriesType | null {
	return isSeriesType(value) ? value : null;
}

/** Rang d'affichage d'un type dans une notion (Cours d'abord, Bilan en dernier). */
export function seriesTypeRank(type: SeriesType): number {
	return SERIES_TYPES.indexOf(type);
}

/**
 * Titre proposé à partir du niveau, de la notion et du type :
 * `1ère Spé · Arbres pondérés · Méthodes`. Les morceaux absents sont sautés ;
 * rien à proposer sans notion ni type.
 */
export function suggestSeriesTitle(
	gradeLabel: string,
	notionName: string | null,
	type: SeriesType | null
): string | null {
	if (!notionName && !type) return null;
	const parts = [gradeLabel, notionName, type ? SERIES_TYPE_LABELS[type] : null];
	return parts.filter((part): part is string => !!part && part.trim().length > 0).join(' · ');
}
