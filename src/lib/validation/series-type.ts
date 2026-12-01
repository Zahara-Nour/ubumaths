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

/** Longueur maximale d'un nom de groupe ou de partie (miroir des contraintes en base). */
export const PLACEMENT_NAME_MAX = 80;

/**
 * Nom de groupe ou de partie, libre et facultatif : espaces en trop retirés,
 * vide → `null` (effacé), absent → `undefined` (inchangé).
 */
export const placementNameSchema = z
	.string()
	// Borne de la chaîne brute, avant le nettoyage
	.max(1000, `${PLACEMENT_NAME_MAX} caractères au plus`)
	.nullable()
	.optional()
	.transform((value) => (value == null ? value : value.trim().replace(/\s+/g, ' ') || null))
	.pipe(
		z
			.string()
			.max(PLACEMENT_NAME_MAX, `${PLACEMENT_NAME_MAX} caractères au plus`)
			.nullable()
			.optional()
	);

/**
 * Clé de comparaison d'un nom de groupe ou de partie : deux noms identiques à
 * la casse ou aux espaces près vont ensemble (phase 0, L1).
 */
export function placementKey(name: string): string {
	return name.trim().replace(/\s+/g, ' ').toLocaleLowerCase('fr-FR');
}

/** Ce qui sert à proposer un titre ; tout est facultatif. */
export interface TitleParts {
	/** Nom de groupe écrit par le prof */
	groupName?: string | null;
	/** Partie écrite par le prof */
	partName?: string | null;
	/** Notion ou sous-notion de la série */
	notionName?: string | null;
	/** Notion (niveau notion) qui contient celle de la série */
	notionPartName?: string | null;
	type?: SeriesType | null;
}

/**
 * Titre proposé (phase 0, N5) : `niveau · groupe · type`, le groupe étant le
 * nom de groupe, sinon la notion — `1ère Spé · Arbres pondérés · Méthodes` ;
 * un bilan : `niveau · partie · Bilan`, la partie étant la partie écrite,
 * sinon la notion (niveau notion). Les morceaux absents sont sautés ; rien à
 * proposer sans groupe, notion ni type.
 */
export function suggestSeriesTitle(gradeLabel: string, parts: TitleParts): string | null {
	const type = parts.type ?? null;
	const middle =
		type === 'review'
			? clean(parts.partName) || clean(parts.notionPartName)
			: clean(parts.groupName) || clean(parts.notionName);
	if (!middle && !type) return null;
	return [gradeLabel, middle, type ? SERIES_TYPE_LABELS[type] : null]
		.filter((part): part is string => !!part && part.trim().length > 0)
		.join(' · ');
}

function clean(value: string | null | undefined): string {
	return value?.trim() ?? '';
}
