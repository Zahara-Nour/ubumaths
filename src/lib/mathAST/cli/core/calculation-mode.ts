/**
 * Le mode exact / décimal, lu et dit par le registre (registre-reference, PR C9a).
 *
 * Le mode est un réglage du contexte de calcul (ADR 0048), tenu par la mémoire des
 * objets de l'appelant. `.mode décimal`, `.exact`, `.décimal` : le registre lit la
 * ligne et répond, l'appelant range le mode (`ReplExecutionResult.mode`). Les
 * phrases sont celles de l'Atelier (décision de David, 2026-10-09).
 *
 * @module mathAST/cli/core/calculation-mode
 */

import type { EvalMode } from './eval-state';

/** Ce que répond `.mode`, en français. */
export const MODE_MESSAGES: Readonly<Record<EvalMode, string>> = {
	exact: 'Mode exact : les résultats restent exacts (fractions, racines).',
	decimal: 'Mode décimal : les résultats sont donnés en valeur approchée.'
};

/** Un mode que le registre ne connaît pas (`.mode bidule`). */
export const MODE_USAGE = 'Écris « .mode exact » ou « .mode décimal ».';

/** Les noms (internes) des commandes qui règlent le mode. */
export const MODE_COMMANDS: ReadonlySet<string> = new Set(['mode', 'm', 'exact', 'decimal']);

/** Ce que dit `.mode` tapé seul. */
export function currentModeMessage(mode: EvalMode): string {
	const other = mode === 'exact' ? '.mode décimal' : '.mode exact';
	return `Mode actuel : ${mode === 'exact' ? 'exact' : 'décimal'}. ${MODE_MESSAGES[mode]} Pour changer : ${other}.`;
}

/**
 * Le mode demandé par une commande de mode : `exact`, `decimal`, `''` pour
 * `.mode` seul, ou `null` pour un mode inconnu. `décimal` se lit avec ou sans accent.
 */
export function requestedMode(command: string, args: string): EvalMode | '' | null {
	if (command === 'exact' || command === 'decimal') return command;
	const wanted = args.normalize('NFD').replace(/\p{M}/gu, '').trim().toLowerCase();
	if (wanted === '') return '';
	return wanted === 'exact' || wanted === 'decimal' ? wanted : null;
}
