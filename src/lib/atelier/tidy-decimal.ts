/**
 * La virgule décimale réécrite pendant la frappe, commune à la console
 * (`NaturalField`, V236) et aux cartes (`DefinitionField`, V360).
 *
 * @module atelier/tidy-decimal
 */

import type { MathfieldElement } from 'mathlive';
import { withDecimalCommas } from './mathfield';

/**
 * `0,5` tapé au clavier de l'ordinateur : MathLive garde une virgule NUE, que
 * le LaTeX affiche « 0, 5 » (ponctuation), et `/` ne prend que ce qui la suit
 * (`1,5/2` → `1,\frac52`, mesuré). Entre deux chiffres, elle devient celle du
 * pavé (`{,}`), comme à la lecture (`withDecimalCommas`) ; ailleurs elle ne
 * change pas. `{,}` compte deux positions de plus que `,` (mesuré) : le curseur
 * se décale d'autant par virgule réécrite à sa gauche, comptée sur la ligne
 * entière (`1,|5` : le chiffre qui suit la virgule est APRÈS le curseur, revue).
 * Curseur dans une fraction, un exposant… (sa gauche n'est pas un début de la
 * ligne) : rien n'est réécrit, la lecture le fera.
 *
 * ⚠️ Écrire `value` peut relancer `input` : l'appelant ignore cet écho.
 */
export function tidyDecimalCommas(field: MathfieldElement): void {
	const value = field.value;
	const tidy = withDecimalCommas(value);
	if (tidy === value) return;
	const before = field.getValue(0, field.position, 'latex');
	if (!value.startsWith(before)) return;
	const rewritten = [...value.matchAll(/\d,(?=\d)/g)].filter(
		(match) => match.index + 1 < before.length
	).length;
	const position = field.position + 2 * rewritten;
	field.value = tidy;
	field.position = Math.min(position, field.lastOffset);
}
