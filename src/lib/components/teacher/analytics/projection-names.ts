/**
 * Noms du mode projection de l'analytique d'une classe (écart V298).
 *
 * Un même élève porte le même numéro dans tous les blocs de la page : la page
 * numérote une seule fois sa liste d'élèves (membres actifs triés par nom) et
 * passe ces numéros à chaque bloc (décision de David du 2026-12-19, option A).
 */

import { lore } from '#lib/config/lore.ts';

/** Numéro de chaque élève, à partir de 1, dans l'ordre de la liste de la page */
export type ProjectionNumbers = ReadonlyMap<string, number>;

export function projectionNumbers(studentIds: readonly string[]): ProjectionNumbers {
	return new Map(studentIds.map((id, i) => [id, i + 1]));
}

/**
 * Nom affiché d'un élève en projection, jamais son vrai nom.
 * - numéros de la page fournis : son numéro ; élève absent de la liste (arrivé
 *   depuis le chargement de la page) : « Galopin ? », sans numéro qui doublonne ;
 * - sans numéros (bloc monté seul) : sa place dans le bloc.
 */
export function projectionName(
	numbers: ProjectionNumbers | undefined,
	studentId: string,
	idx: number
): string {
	if (!numbers) return `${lore.entities.student} ${idx + 1}`;
	const n = numbers.get(studentId);
	return n === undefined ? `${lore.entities.student} ?` : `${lore.entities.student} ${n}`;
}
