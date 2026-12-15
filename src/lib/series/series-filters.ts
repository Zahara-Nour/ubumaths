/**
 * Filtres des pages « Mes séries » (recherche dans le titre, niveau) et
 * « Mes contrôles » (`?serie=<id>` : les contrôles d'une série). Chantier
 * `series-tuiles`.
 */

import { z } from 'zod';
import { normalizeSearch } from '#lib/questions/template-review.ts';
import { GRADE_CODES, GRADES, type GradeCode } from '#lib/types/grades.ts';

// Types

export interface SeriesFilter {
	/** Texte cherché dans le titre (sans casse ni accents) */
	query: string;
	/** Code de niveau, ou `ALL_GRADES` */
	grade: string;
}

// Constantes

/** Valeur du menu de niveau : pas de filtre */
export const ALL_GRADES = 'all';
/** Paramètre de « Mes contrôles » : l'identifiant de la série dont on veut les contrôles */
export const SERIES_FILTER_PARAM = 'serie';

const seriesIdSchema = z.string().uuid();

// Functions

/** Les séries qui passent les deux filtres, dans leur ordre */
export function filterSeries<S extends { title: string; grade: string }>(
	list: readonly S[],
	filter: SeriesFilter
): S[] {
	const query = normalizeSearch(filter.query);
	return list.filter(
		(series) =>
			(filter.grade === ALL_GRADES || series.grade === filter.grade) &&
			(query === '' || normalizeSearch(series.title).includes(query))
	);
}

function isGradeCode(grade: string): grade is GradeCode {
	return (GRADE_CODES as readonly string[]).includes(grade);
}

/** Niveau abrégé du badge d'une tuile (« 1ère Spé ») ; un code inconnu reste tel quel */
export function gradeShortLabel(grade: string): string {
	return isGradeCode(grade) ? GRADES[grade].shortName : grade;
}

/**
 * Menu des niveaux : « Tous les niveaux », puis les niveaux des séries, dans
 * l'ordre scolaire ; un code inconnu reste proposé, à la fin, tel quel.
 */
export function seriesGradeOptions(
	list: readonly { grade: string }[]
): { value: string; label: string }[] {
	const present = new Set(list.map((series) => series.grade));
	const known = GRADE_CODES.filter((code) => present.has(code));
	const unknown = [...present].filter((grade) => !isGradeCode(grade)).sort();
	return [
		{ value: ALL_GRADES, label: 'Tous les niveaux' },
		...known.map((code) => ({ value: code, label: GRADES[code].displayName })),
		...unknown.map((grade) => ({ value: grade, label: grade }))
	];
}

/**
 * Les contrôles d'une série (`?serie=<id>`) et la série retenue ; un
 * paramètre absent, invalide ou sans contrôle n'en retient aucune : tout.
 */
export function evaluationsOfSeries<E extends { series: { id: string; title: string } }>(
	evaluations: readonly E[],
	param: string | null
): { series: { id: string; title: string } | null; evaluations: readonly E[] } {
	const parsed = seriesIdSchema.safeParse(param);
	if (!parsed.success) return { series: null, evaluations };
	const matching = evaluations.filter((evaluation) => evaluation.series.id === parsed.data);
	const first = matching[0];
	if (!first) return { series: null, evaluations };
	return { series: { id: first.series.id, title: first.series.title }, evaluations: matching };
}
