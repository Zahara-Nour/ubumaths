/**
 * Atelier — sortir d'un exposant fini, au clavier de l'ordinateur
 *
 * Commun à la console, à la calculatrice (`NaturalField`, V357) et aux cartes
 * (`DefinitionField`, V359). Le champ doit avoir `smartSuperscript` coupé :
 * MathLive sortait dès le premier chiffre (`2^20` → « 2²0 »).
 *
 * @module atelier/leave-exponent
 */

import type { MathfieldElement } from 'mathlive';
import { exponentOf, leavesExponent } from './natural-input';

/**
 * La touche écrit-elle un caractère ? AltGr de Windows = Ctrl + Alt : `]`, `|`,
 * `}` sont des caractères, pas des raccourcis.
 */
export function typesCharacter(event: KeyboardEvent): boolean {
	const shortcut = event.metaKey || (event.ctrlKey && !event.altKey);
	return event.key.length === 1 && !shortcut;
}

/**
 * `2^20+1` tapé d'une traite : le curseur est au bout d'un exposant fait d'un
 * nombre, et `typed` ne le continue pas → on redescend. À appeler AVANT que
 * MathLive ne reçoive la frappe.
 */
export function leaveNumberExponent(field: MathfieldElement, typed: string): void {
	if (!field.selectionIsCollapsed) return;
	const here = field.getElementInfo(field.position);
	const next = field.getElementInfo(field.position + 1);
	if (!here?.depth || next?.depth !== here.depth - 1) return;
	const exponent = exponentOf(next.latex ?? '');
	if (exponent !== null && leavesExponent(exponent, typed)) field.position = field.position + 1;
}
