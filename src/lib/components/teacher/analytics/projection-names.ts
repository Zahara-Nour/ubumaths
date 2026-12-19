/**
 * Noms du mode projection de l'analytique d'une classe (écart V298).
 *
 * Un même élève porte le même numéro dans tous les blocs de la page : la page
 * tire une seule fois les numéros (décision de David du 2026-12-19, option A)
 * et les passe à chaque bloc. Les numéros sont tirés au hasard à chaque
 * activation de la projection, et chaque bloc range ses lignes par numéro :
 * dans l'ordre alphabétique, la classe devinait qui est qui (David, 2026-12-19).
 */

import { lore } from '#lib/config/lore.ts';

/** Numéro de chaque élève de la page, de 1 à n */
export type ProjectionNumbers = ReadonlyMap<string, number>;

/** Numéros tirés au hasard (mélange de Fisher-Yates) ; `random` remplaçable pour les tests */
export function projectionNumbers(
	studentIds: readonly string[],
	random: () => number = Math.random
): ProjectionNumbers {
	const order = [...studentIds];
	for (let i = order.length - 1; i > 0; i--) {
		const j = Math.floor(random() * (i + 1));
		[order[i], order[j]] = [order[j], order[i]];
	}
	return new Map(order.map((id, i) => [id, i + 1]));
}

/**
 * Copie de `items` rangée par numéro de projection ; élèves sans numéro à la
 * fin, dans leur ordre. Sans numéros : copie dans l'ordre d'origine.
 */
export function sortByProjection<T>(
	items: readonly T[],
	idOf: (item: T) => string,
	numbers: ProjectionNumbers | undefined
): T[] {
	if (!numbers) return [...items];
	const rank = (item: T) => numbers.get(idOf(item)) ?? Number.POSITIVE_INFINITY;
	return [...items].sort((a, b) => rank(a) - rank(b));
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
