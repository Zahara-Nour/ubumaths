/**
 * `.tabulate` (`.tabuler`) au registre — étape C de `registre-reference`, PR C8c.
 *
 * Le tableau de valeurs d'une fonction ou d'une suite de l'appelant : la lecture
 * de la commande, ses valeurs par défaut, ses refus. Le calcul des lignes est au
 * moteur (`WebReplEngine`), par la même fonction qu'une ligne tapée (`f(0.5)`).
 * L'Atelier lui demande la lecture et garde son geste (formules dans la grille).
 *
 * Phase 0 validée par David le 2026-12-05 : sans pas, le pas vaut 1 (Q-C8c-2) ;
 * une suite sans bornes va de son premier rang aux dix suivants, pas entier
 * (Q-C8c-3) ; bornes et pas comptent ce qui a une valeur (Q-C8c-4) ; `f'` se
 * tabule, `f⁻¹` dit pourquoi elle ne se tabule pas.
 *
 * Tout ici est en langue interne (point décimal) ; la porte écrit à la française.
 *
 * @module cli/core/tabulation
 */

import type { Domain } from '../../domain/types';
import { toCustom } from '../../custom-generator';

// =============================================================================
// Types
// =============================================================================

/** La commande lue : un nom (`f`, `f'`, `f^-1`, `u`) et ses bornes tapées. */
export interface TabulationArgument {
	readonly name: string;
	/** Absentes toutes les trois : `.tabuler f` seul (valeurs par défaut). */
	readonly from: string | null;
	readonly to: string | null;
	/** Absent : `.tabuler f de 0 à 2`, le pas vaut 1 (Q-C8c-2). */
	readonly step: string | null;
}

export type TabulationReading =
	| { readonly ok: true; readonly argument: TabulationArgument }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/** Le plus long tableau : celui de la grille de l'Atelier. */
export const TABULATION_MAX_ROWS = 200;

/** Au-delà, le nombre de lignes d'un refus n'a plus de sens (`1e-320`) : « plus de ». */
const ROWS_SAID_MAX = 10_000;

/** Une suite sans bornes : son premier rang et les dix suivants (Q-C8c-3). */
const SEQUENCE_DEFAULT_COUNT = 10;

const DEFAULTS = { from: '-5', to: '5', step: '1' } as const;

/** Au-delà de cette largeur, un intervalle fermé se tabule en 10 pas. */
const UNIT_STEP_MAX_WIDTH = 20;

/** Un nom d'objet seul : `f`, `f_1`, `f'`, `f''`, `f^-1`. */
const OBJECT_NAME = /^[A-Za-z](?:_\d+)?(?:'*|\^-1)$/;

/** `f de -2 à 3 pas 0.5`, le pas facultatif. */
const COMMAND = /^(\S+)\s+de\s+(\S+)\s+à\s+(\S+)(?:\s+pas\s+(\S+))?$/;

/** Les noms proposés pour nommer une expression (`.tabuler x^2`). */
const SUGGESTED_NAMES = ['f', 'g', 'h', 'k', 'm', 'p', 'q', 'r', 's', 'w'];

export const TABULATION_USAGE = 'Écris par exemple .tabuler f de -2 à 3 pas 0,5 (ou .tabuler f).';

/** La variable qu'on écrit dans l'exemple d'une définition (`k(x) = x^2`). */
const EXAMPLE_LETTER = 'x';

// =============================================================================
// Fonctions
// =============================================================================

/** `f⁻¹`, `f^{-1}`, `f^(-1)` : le nom rangé de la réciproque, `f^-1`. */
function reciprocalWritten(text: string): string {
	return text.replaceAll('⁻¹', '^-1').replaceAll('^{-1}', '^-1').replaceAll('^(-1)', '^-1');
}

/**
 * Ce que dit `.tabuler …` : le nom et les bornes, ou le refus de l'écriture.
 *
 * @param taken - Les noms pris chez l'appelant (pour proposer un nom libre)
 * @example
 * readTabulation('f de 0 à 2 pas 0.5', []) // { ok: true, argument: { name: 'f', from: '0', … } }
 * readTabulation('x^2 de 0 à 3', ['f'])     // { ok: false, message: 'On tabule une fonction nommée…' }
 */
export function readTabulation(argument: string, taken: readonly string[]): TabulationReading {
	const text = reciprocalWritten(argument.trim());
	if (text === '') return { ok: false, message: TABULATION_USAGE };
	const full = COMMAND.exec(text);
	const name = full === null ? text.split(/\s+/)[0] : full[1];
	if (!OBJECT_NAME.test(name)) {
		// Une expression (`.tabuler x^2 de 0 à 5`) : le tableau cite une fonction nommée
		const expression = text.split(/\s+de\s+/)[0];
		const bounds = /\s+de\s+(\S+)\s+à\s+(\S+)(?:\s+pas\s+(\S+))?/.exec(text);
		const free = SUGGESTED_NAMES.find((candidate) => !taken.includes(candidate)) ?? 'f';
		const range =
			bounds === null
				? ''
				: ` de ${bounds[1]} à ${bounds[2]}${bounds[3] === undefined ? '' : ` pas ${bounds[3]}`}`;
		return {
			ok: false,
			message: `On tabule une fonction nommée : définis-la d’abord, par exemple ${free}(${EXAMPLE_LETTER}) = ${expression}, puis .tabuler ${free}${range}.`
		};
	}
	if (full === null) {
		// `.tabuler f de 0` : l'usage
		if (text !== name) return { ok: false, message: TABULATION_USAGE };
		return { ok: true, argument: { name, from: null, to: null, step: null } };
	}
	return {
		ok: true,
		argument: { name, from: full[2], to: full[3], step: full[4] ?? null }
	};
}

/**
 * Les bornes d'une fonction tabulée sans bornes (Q-L3-3) : de −5 à 5, pas 1 ;
 * sur un intervalle FERMÉ et borné `[a ; b]`, de a à b, pas 1 si b − a ⩽ 20,
 * sinon un pas entier proche de (b − a)/10. En langue interne.
 */
export function tabulationDefaults(domain: Domain | null | undefined): {
	from: string;
	to: string;
	step: string;
} {
	if (domain?.kind !== 'interval_set' || domain.intervals.length !== 1) return { ...DEFAULTS };
	const [interval] = domain.intervals;
	if (interval.lower.type !== 'closed' || interval.upper.type !== 'closed') return { ...DEFAULTS };
	const from = toCustom(interval.lower.value);
	const to = toCustom(interval.upper.value);
	const a = plainNumber(from);
	const b = plainNumber(to);
	if (a === null || b === null || b <= a) return { ...DEFAULTS };
	const width = b - a;
	// Un entier, jamais `2.966666666666667` (bornes `[1/3 ; 30]`) : un pas flottant
	// tronqué n'arrivait plus à la fin en calcul exact
	const step = width <= UNIT_STEP_MAX_WIDTH ? '1' : String(Math.ceil(width / 10));
	return { from, to, step };
}

/** Une suite tabulée sans bornes : son premier rang et les dix suivants (Q-C8c-3). */
export function sequenceDefaults(firstRank: number): { from: string; to: string; step: string } {
	return {
		from: String(firstRank),
		to: String(firstRank + SEQUENCE_DEFAULT_COUNT),
		step: '1'
	};
}

/** Un nombre écrit (`-2`, `1.5`, `1/3`), ou `null`. */
function plainNumber(text: string): number | null {
	const fraction = /^(-?\d+)\/(\d+)$/.exec(text);
	if (fraction !== null)
		return Number(fraction[2]) === 0 ? null : Number(fraction[1]) / Number(fraction[2]);
	return /^-?\d+(?:\.\d+)?$/.test(text) ? Number(text) : null;
}

/** Le nombre de lignes, de `from` à `to` par `step` ; la marge absorbe les flottants. */
export function tabulationRowCount(from: number, to: number, step: number): number {
	return Math.floor((to - from) / step + 1e-9) + 1;
}

/** La dernière abscisse tombe-t-elle sur la fin tapée ? */
export function tabulationFits(from: number, to: number, step: number, rows: number): boolean {
	const last = from + (rows - 1) * step;
	return Math.abs(last - to) <= 1e-9 * Math.max(1, Math.abs(to));
}

/** Trop de lignes : la phrase du registre (l'Atelier dit « la grille en a 200 »). */
export function tooManyRowsMessage(rows: number): string {
	if (!Number.isFinite(rows) || rows > ROWS_SAID_MAX) {
		return `Ce tableau aurait plus de 10 000 lignes, au plus ${TABULATION_MAX_ROWS} : agrandis le pas.`;
	}
	return `Ce tableau aurait ${rows} lignes, au plus ${TABULATION_MAX_ROWS} : agrandis le pas.`;
}

/** La même phrase, dite par la grille de l'Atelier. */
export function gridRowsMessage(message: string): string {
	return message.replace(
		`au plus ${TABULATION_MAX_ROWS} :`,
		`la grille en a ${TABULATION_MAX_ROWS} :`
	);
}

/** `f'` → `f′`, `f^-1` → `f⁻¹` : le nom tel qu'on le lit. */
export function tabulatedName(name: string): string {
	return name.replaceAll("'", '′').replace(/\^-1$/, '⁻¹');
}

export function unknownTabulationMessage(name: string): string {
	return `« ${name} » n’existe pas dans l’atelier : définis-la d’abord, par exemple ${name}(${EXAMPLE_LETTER}) = x^2.`;
}

export function notAFunctionMessage(name: string): string {
	return `On tabule une fonction : « ${name} » n’en est pas une.`;
}

/**
 * La réciproque ne se tabule pas (la grille ne sait pas appeler `f⁻¹(…)`), qu'elle
 * existe ou non : dire quoi faire à la place.
 */
export function reciprocalTabulationMessage(base: string): string {
	return `La réciproque ${base}⁻¹ ne se tabule pas encore : tabule ${base}, et lis son tableau à l’envers.`;
}

/** Une borne : une lettre seule sans valeur, ou autre chose qu'un nombre. */
export function boundRefusal(text: string): string {
	return /^[A-Za-z](?:_\d+)?$/.test(text)
		? `« ${text} » n’a pas de valeur.`
		: `« ${text} » n’est pas un nombre.`;
}

/** Une suite se tabule de rang en rang : un début et un pas entiers. */
export function sequenceStepMessage(): string {
	return 'Le rang avance d’un nombre entier : écris par exemple pas 1.';
}

export function sequenceStartMessage(name: string, firstRank: number): string {
	return `${name} commence au rang ${firstRank} : le tableau part de ${firstRank} au plus tôt.`;
}

export function sequenceIntegerStartMessage(): string {
	return 'Un rang est un nombre entier : écris par exemple de 0 à 10.';
}

/** Une ligne sans image : « pas de valeur », et la raison en minuscules, sans point. */
export function missingImageText(reason: string): string {
	const said = reason.trim().replace(/\.$/, '');
	return `pas de valeur (${said.charAt(0).toLowerCase()}${said.slice(1)})`;
}
