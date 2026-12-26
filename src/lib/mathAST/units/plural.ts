/**
 * Pluriel des unités écrites en toutes lettres à l'affichage (outil 110, David, 2026-12-01).
 *
 * L'unité s'affiche telle que l'auteur l'a écrite ; quand c'est un nom écrit en entier,
 * il s'accorde avec le nombre qui le précède :
 * - « s » dès 2 (règle française : « 1,5 an », « 2,5 ans ») : semaine, an, et jour, heure,
 *   minute, seconde quand l'auteur les écrit en entier (« année » ne s'écrit pas en unité :
 *   les parseurs n'acceptent pas les lettres accentuées) ;
 * - jamais aux symboles (j, h, min, s) ; « mois » est invariable ;
 * - un pluriel écrit devant 1 est remis au singulier (« 1 semaine ») ;
 * - valeur qui n'est pas un nombre écrit seul (`x[an]`, `5/2[an]`, `2*3[an]`) : l'écriture
 *   de l'auteur, telle quelle.
 *
 * Chaque écriture rendue se relit (`UNIT_ALIASES`).
 *
 * @module mathAST/units/plural
 */

import type { MathNode } from '../types';

// =============================================================================
// Constantes
// =============================================================================

/** Noms écrits en entier : singulier → pluriel */
const PLURALS: ReadonlyMap<string, string> = new Map([
	['semaine', 'semaines'],
	['an', 'ans'],
	['jour', 'jours'],
	['heure', 'heures'],
	['minute', 'minutes'],
	['seconde', 'secondes']
]);

/** Pluriel → singulier */
const SINGULARS: ReadonlyMap<string, string> = new Map(
	[...PLURALS].map(([singular, plural]) => [plural, singular])
);

// =============================================================================
// Fonctions
// =============================================================================

/** La valeur absolue d'un nombre écrit seul, ou null */
function plainNumberValue(expression: MathNode): number | null {
	// `-3[an]`, `+3[an]` : le signe peut être dans la grandeur
	if (expression.type === 'opposite' || expression.type === 'positive') {
		return plainNumberValue(expression.operand);
	}
	if (expression.type !== 'number') return null;
	const value = Number(expression.value.replace(',', '.'));
	return Number.isFinite(value) ? Math.abs(value) : null;
}

/**
 * L'écriture d'unité accordée au nombre qui la précède.
 *
 * @example
 * agreeUnitWriting('semaine', number('6')) // 'semaines'
 * agreeUnitWriting('ans', number('1'))     // 'an'
 * agreeUnitWriting('j', number('3'))       // 'j'
 */
export function agreeUnitWriting(writing: string, expression: MathNode): string {
	const singular = SINGULARS.get(writing) ?? (PLURALS.has(writing) ? writing : null);
	if (singular === null) return writing;
	const value = plainNumberValue(expression);
	if (value === null) return writing;
	return value >= 2 ? (PLURALS.get(singular) ?? writing) : singular;
}
