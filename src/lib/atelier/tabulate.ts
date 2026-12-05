/**
 * Atelier — tabuler une fonction dans la grille (tableur intégré, lot 3).
 *
 * Phase 0 `docs/archive/wip/atelier-tableur-lot3-phase0.md` : le tableau de valeurs est
 * écrit EN FORMULES — `-2`, `=A1+0,5`, `=A2+0,5`… et `=f(A1)`, `=f(A2)`… —
 * pour rester vivant : redéfinir f, bouger un curseur, changer la première case
 * recalcule tout. Le registre lit la commande, dit ses refus et calcule les
 * lignes (PR C8c de `registre-reference`) ; ce module en fait des formules, que
 * l'`Atelier` écrit en un seul geste (`Atelier.tabulate`).
 *
 * @module atelier/tabulate
 */

import type { AtelierObject } from './types';
import type { Atelier } from './atelier.svelte';
import type { CellEdit } from './grid';
import type { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import type { AnswerTabulation } from '#lib/mathAST/cli/web/types.ts';
import { cellName, columnLetter } from './grid';
import { displayName } from './names';
import { intervalDomainOf } from './interval';
import { calculationContextOf } from './engine';
import { readListValue } from '#lib/statistics/read-value.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { decimalCommaText } from '#lib/mathAST/cli/core/decimal-comma.ts';
import {
	gridRowsMessage,
	notAFunctionMessage,
	reciprocalTabulationMessage,
	tabulationDefaults as registryDefaults
} from '#lib/mathAST/cli/core/tabulation.ts';

// =============================================================================
// Types
// =============================================================================

/**
 * Ce que l'élève a tapé dans la fenêtre « Tabuler » d'une carte : début, fin, pas,
 * en texte (`-2`, `3`, `0,5`, `1/2`, `a`, `π/4`). Un pas vide vaut 1 (Q-C8c-2).
 */
export interface TabulationRequest {
	readonly name: string;
	readonly from: string;
	readonly to: string;
	readonly step: string;
}

export interface TabulationPlan {
	readonly ok: true;
	readonly edits: readonly CellEdit[];
	readonly titles: readonly [string, string];
	readonly rows: number;
	/**
	 * Le pas ne tombe pas juste sur la fin : la fin écrite (`3`), pour la note que
	 * l'`Atelier` écrit avec la dernière abscisse telle que la case la montre.
	 */
	readonly shortOf: string | null;
}

export type Refusal = { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/** Le registre, pour la lecture et les lignes du tableau (un seul par page). */
let registry: WebReplEngine | null = null;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les bornes pré-remplies de la fenêtre « Tabuler » : celles du registre (−5 à 5,
 * ou l'intervalle fermé de la fonction), écrites à la française.
 */
export function tabulationDefaults(object: AtelierObject | undefined): {
	from: string;
	to: string;
	step: string;
} {
	const bounds = registryDefaults(intervalDomainOf(object));
	return {
		from: decimalCommaText(bounds.from),
		to: decimalCommaText(bounds.to),
		step: decimalCommaText(bounds.step)
	};
}

/** Un nombre tapé, écrit à la française pour une cellule (`−1.5` → `-1,5`). */
function written(text: string): string {
	return text.trim().replaceAll('−', '-').replaceAll('.', ',');
}

/** La ligne `.tabulate` d'une fenêtre « Tabuler » remplie, ou le refus d'un champ vide. */
function requestLine(request: TabulationRequest): string | Refusal {
	// `−1.5` tapé dans un champ : le moins et la virgule de la langue de saisie
	const from = written(request.from);
	const to = written(request.to);
	if (from === '') return { ok: false, message: 'Écris le début du tableau.' };
	if (to === '') return { ok: false, message: 'Écris la fin du tableau.' };
	const step = written(request.step);
	return `${request.name} de ${from} à ${to}${step === '' ? '' : ` pas ${step}`}`;
}

/**
 * Le tableau demandé au registre, avec le contexte de l'atelier (PR C8c) : ses
 * bornes et ses lignes, ou le refus. Une suite se tabule au registre, pas dans la
 * grille (Q-C8-4).
 */
export function askTabulation(
	memory: ObjectMemory,
	request: TabulationRequest | string
): AnswerTabulation | Refusal {
	const argument = typeof request === 'string' ? request : requestLine(request);
	if (typeof argument !== 'string') return argument;
	registry ??= new WebReplEngine();
	const result = registry.executeTyped(`.tabulate ${argument}`, calculationContextOf(memory));
	if (!result.success || result.tabulation === undefined) {
		const message = result.error?.message ?? result.output;
		return {
			ok: false,
			message: result.error?.code === 'TOO_MANY_ROWS' ? gridRowsMessage(message) : message
		};
	}
	if (result.tabulation.kind === 'sequence') {
		return { ok: false, message: notAFunctionMessage(result.tabulation.name) };
	}
	return result.tabulation;
}

/**
 * Le tableau en formules, dans les colonnes `x` (abscisses) et `image` : la
 * première abscisse tapée (`=a`, `=π/4` quand elle n'est pas un nombre écrit), puis
 * `=C1+0,5`, et `=f(C1)`. Tout ou rien : un refus n'écrit rien.
 */
export function planTabulation(
	tabulation: AnswerTabulation,
	letter: string,
	columns: { readonly x: number; readonly image: number }
): TabulationPlan {
	const plain = (text: string) => readListValue(written(text)) !== null;
	const first = plain(tabulation.from) ? written(tabulation.from) : `=${tabulation.from}`;
	const step = plain(tabulation.step) ? written(tabulation.step) : `(${tabulation.step})`;
	const rows = tabulation.rows.length;
	const edits: CellEdit[] = [];
	for (let row = 1; row <= rows; row++) {
		edits.push({
			column: columns.x,
			row,
			text: row === 1 ? first : `=${cellName(columns.x, row - 1)}+${step}`
		});
		edits.push({
			column: columns.image,
			row,
			text: `=${tabulation.name}(${cellName(columns.x, row)})`
		});
	}
	return {
		ok: true,
		edits,
		titles: [letter, `${displayName(tabulation.name)}(${letter})`],
		rows,
		shortOf: tabulation.shortOf
	};
}

/**
 * Ce que la grille ne sait pas encore tabuler : une réciproque (`f^-1(…)` ne
 * s'appelle pas dans une formule). Aussi la raison du bouton « Tabuler » de sa carte.
 */
export function tabulationNotYet(name: string): string | null {
	const base = /^(.+)\^-1$/.exec(name)?.[1];
	return base === undefined ? null : reciprocalTabulationMessage(base);
}

/** La phrase qui dit où le tableau a été écrit (Calcul et carte). */
export function tabulationReport(
	name: string,
	done: {
		readonly columns: readonly [number, number];
		readonly rows: number;
		readonly note: string | null;
	}
): string {
	const [x, image] = done.columns.map(columnLetter);
	const said = `Tableau de ${displayName(name)} écrit dans la grille, colonnes ${x} et ${image} (${done.rows} lignes).`;
	return done.note === null ? said : `${said} ${done.note}`;
}

export function isRefusal(value: object): value is Refusal {
	return 'ok' in value && value.ok === false;
}

/** `.tabuler f de -2 à 3 pas 0,5` : le tableau dans la grille, et la ligne qui dit où. */
export function tabulateCommand(
	atelier: Atelier,
	argument: string
): { ok: true; text: string } | Refusal {
	const done = atelier.tabulate(argument);
	if (!done.ok) return done;
	return { ok: true, text: tabulationReport(done.name, done) };
}
