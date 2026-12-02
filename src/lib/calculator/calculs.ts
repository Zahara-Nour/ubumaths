/**
 * L'application Calculs de la calculatrice, sans noms (K1 du chantier
 * calculatrice, décisions 13, 14, 21 à 24).
 *
 * Une ligne, telle que la rend le champ « Écriture mathématique » de l'Atelier
 * (LaTeX), devient un texte par la même lecture (`calcTextOf`), puis passe par
 * la porte du registre (`executeTyped`) avec un contexte de calcul vide de noms.
 * La calculatrice ne calcule rien elle-même (D1) : elle choisit ce qu'elle
 * accepte (préréglage) et habille la réponse (exacte et approchée).
 *
 * Tout reste dans le navigateur (décision 25) : aucun appel au serveur.
 *
 * @module calculator/calculs
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { CalculationContext } from '#lib/mathAST/cli/core/calculation-context.ts';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { commandCatalog, resolveCommand } from '#lib/atelier/commands.ts';
import {
	calcTextOf,
	commandWords,
	lineKindOf,
	type CommandWord
} from '#lib/atelier/natural-input.ts';
import {
	acceptedCommands,
	commandStatus,
	HELP_COMMAND,
	LYCEE_COMMANDS,
	type Preset
} from './presets';
import { significant } from './significant';

// Types

/** Le registre et le vocabulaire des commandes, faits une fois. */
export interface CalculsEngine {
	readonly registry: WebReplEngine;
	/** Toutes les commandes du catalogue de l'Atelier (pour reconnaître, puis refuser). */
	readonly allWords: readonly CommandWord[];
	/** Celles de chaque préréglage : la complétion du champ ne propose qu'elles. */
	readonly presetWords: Readonly<Record<Preset, readonly CommandWord[]>>;
}

export interface CalculsSettings {
	readonly engine: CalculsEngine;
	readonly preset: Preset;
	readonly angleUnit: AngleUnit;
	/** La dernière réponse (LaTeX), ou `null` */
	readonly ans: string | null;
}

/** Ce que l'écran montre d'une ligne, et ce que devient `Ans`. */
export type CalculsOutcome =
	| {
			readonly kind: 'answer';
			/** La réponse exacte, en LaTeX ; absente quand seule l'approchée a un sens (Q8) */
			readonly exact?: string;
			/** Entre l'exacte et l'approchée, ou devant l'approchée seule */
			readonly relation?: '=' | '≈';
			/** La valeur approchée, 7 chiffres significatifs, en LaTeX */
			readonly approx?: string;
			/** Une réponse sans LaTeX (texte du registre) */
			readonly text?: string;
			/** La phrase du registre à côté de la réponse */
			readonly note?: string;
			/** `Ans` après cette ligne */
			readonly ans: string | null;
	  }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'help'; readonly lines: readonly string[] };

// Constantes

/** Une opération en tête de ligne : pas d'`Ans` implicite (décision 21). Le moins est un nombre. */
const LEADING_OPERATION =
	/^\s*(\+|\\times(?![A-Za-z])|\\cdot(?![A-Za-z])|\\div(?![A-Za-z])|\*|\/|\^|\\frac\{\\placeholder\{\}\})/;

/** `Ans`, tapé lettre à lettre ou fini en mot par le champ. */
const ANS = /\\(?:text|mathrm|operatorname)\{\s*Ans\s*\}|(?<![A-Za-z\\])Ans(?![A-Za-z])/g;

/** Le logarithme décimal n'est dans aucun préréglage (décision 13). */
const DECIMAL_LOG = /\\log(?![A-Za-z])|(?<![A-Za-z\\])log(?![A-Za-z])/;

/** Ce que le collège n'a pas (décision 13) : exp, ln, e, valeur absolue, racine n-ième. */
const COLLEGE_ONLY_NOT: readonly { readonly pattern: RegExp; readonly name: string }[] = [
	{ pattern: /\\ln(?![A-Za-z])|(?<![A-Za-z\\])ln(?![A-Za-z])/, name: 'ln' },
	{ pattern: /\\exp(?![A-Za-z])|(?<![A-Za-z\\])exp(?![A-Za-z])/, name: 'exp' },
	{ pattern: /\\exponentialE(?![A-Za-z])|(?<![A-Za-z\\])e(?![A-Za-z])/, name: 'e' },
	{ pattern: /\\sqrt\[/, name: 'la racine n-ième' },
	{ pattern: /\||\\vert(?![A-Za-z])|\\lvert|\\rvert/, name: 'la valeur absolue' }
];

/** Une réponse qui garde une fonction trigonométrique (`\cos`, `\arccos`…). */
const TRIGONOMETRY = /\\(?:arc)?(?:cos|sin|tan|cot|sec|csc)(?![A-Za-z])/;

/** Un nombre décimal écrit seul (`5`, `-4`, `0{,}000025`, `1099511627776`). */
const PLAIN_DECIMAL = /^-?\d+(?:\{,\}\d+)?$/;

const UNREADABLE = 'Cette ligne ne se lit pas.';

// Fonctions

/** Le registre et le vocabulaire, faits une fois par calculatrice. */
export function createCalculsEngine(): CalculsEngine {
	const registry = new WebReplEngine();
	// Les commandes avancées aussi (`latex`, `arbre`) : reconnues pour être refusées
	const catalog = commandCatalog(registry).map((command) => ({ ...command, advanced: false }));
	const allWords = commandWords(catalog);
	const wordsOf = (preset: Preset) => {
		const accepted = acceptedCommands(preset);
		return allWords.filter((word) => accepted.includes(word.french));
	};
	return {
		registry,
		allWords,
		presetWords: { college: wordsOf('college'), lycee: wordsOf('lycee') }
	};
}

function refusal(message: string): CalculsOutcome {
	return { kind: 'refusal', message };
}

/** Le contexte de calcul de la calculatrice : aucun nom (K7), pleine précision, l'unité choisie. */
function contextOf(angleUnit: AngleUnit): CalculationContext {
	return {
		values: new Map(),
		functions: {},
		names: new Map(),
		angleUnit,
		fullPrecision: true
	};
}

/** L'aide de la calculatrice : ce qu'elle fait dans ce préréglage. */
export function helpLines(preset: Preset): string[] {
	const lines = [
		'Tape un calcul puis Entrée : 3/4 + 1/6, sqrt(34), 2^40.',
		'Ans : la dernière réponse (Ans + 1).',
		'↑ et ↓ : reprendre une ligne déjà tapée.'
	];
	if (preset === 'college') {
		lines.push('Les angles sont en degrés : cos(60).');
		return lines;
	}
	lines.push(
		'DEG / RAD : l’unité des angles ; 60° est toujours en degrés.',
		`Commandes : ${LYCEE_COMMANDS.join(', ')} (exemple : factoriser x^2 − 1).`
	);
	return lines;
}

/** Le refus d'une commande qui n'est pas dans ce préréglage, qui dit ce qui existe. */
function commandRefusal(french: string, preset: Preset): string {
	const status = commandStatus(french, preset);
	if (status === 'app-missing') return `« ${french} » n’est pas dans cette calculatrice.`;
	const existing = acceptedCommands(preset).filter((word) => word !== HELP_COMMAND);
	return existing.length === 0
		? `« ${french} » n’est pas dans cette calculatrice. Tape aide pour voir ce qu’elle fait.`
		: `« ${french} » n’est pas dans cette calculatrice. Commandes : ${existing.join(', ')}.`;
}

/** Le refus d'une écriture que le préréglage n'a pas (décision 13), ou `null`. */
function writingRefusal(text: string, preset: Preset): string | null {
	if (DECIMAL_LOG.test(text)) {
		return preset === 'lycee'
			? 'log n’est pas dans cette calculatrice : pour le logarithme népérien, tape ln.'
			: 'log n’est pas dans la calculatrice du collège.';
	}
	if (preset === 'lycee') return null;
	const missing = COLLEGE_ONLY_NOT.find(({ pattern }) => pattern.test(text));
	return missing === undefined
		? null
		: `${missing.name === 'e' ? 'Le nombre e' : missing.name.charAt(0).toUpperCase() + missing.name.slice(1)} n’est pas dans la calculatrice du collège.`;
}

/**
 * L'habillage d'une réponse de calcul (décision 14) : exacte et approchée, ou
 * une seule quand elles se confondent. En degrés, une réponse qui garde une
 * fonction trigonométrique ne montre que l'approchée (Q8).
 */
function dressed(
	result: ReplExecutionResult,
	angleUnit: AngleUnit
): { exact?: string; relation?: '=' | '≈'; approx?: string } {
	const exact = result.answer;
	const approx =
		result.fullDecimal === undefined
			? null
			: significant(result.fullDecimal, result.fullDecimalExact === true);
	if (approx === null) return exact === undefined ? {} : { exact };
	const relation = approx.exact ? '=' : '≈';
	if (exact === undefined) return { relation, approx: approx.latex };
	if (angleUnit === 'deg' && TRIGONOMETRY.test(exact)) return { relation, approx: approx.latex };
	if (PLAIN_DECIMAL.test(exact)) {
		// Un décimal déjà écrit : lui seul, sauf s'il sort des bornes de la notation scientifique
		if (approx.exact) return { relation: '=', approx: approx.latex };
		if (!/\\times 10/.test(approx.latex)) return { exact };
	}
	if (approx.exact && approx.latex === exact) return { exact };
	return { exact, relation, approx: approx.latex };
}

/**
 * Ce que devient `Ans` après une ligne de calcul : la réponse exacte, ou la
 * pleine précision quand l'exacte ne se relit pas telle quelle (en degrés,
 * `\cos\left(\dfrac{37\pi}{180}\right)` serait relu en degrés une seconde fois).
 */
function nextAns(
	result: ReplExecutionResult,
	angleUnit: AngleUnit,
	ans: string | null
): string | null {
	const exact = result.answer;
	const full = result.fullDecimal;
	if (exact !== undefined && !(angleUnit === 'deg' && TRIGONOMETRY.test(exact))) return exact;
	return full ?? ans;
}

/**
 * Une ligne de Calculs : sa réponse, son refus ou l'aide. `latex` : ce que
 * rend le champ MathLive.
 */
export function runCalculsLine(latex: string, settings: CalculsSettings): CalculsOutcome {
	const { engine, preset, angleUnit, ans } = settings;
	const typed = latex.trim();
	if (typed === '') return refusal('Tape un calcul.');

	if (LEADING_OPERATION.test(typed)) {
		return refusal(
			'Rien avant l’opération : tape Ans + 3, ou touche la ligne du dessus pour la reprendre.'
		);
	}

	// Ans : la dernière réponse, entre parenthèses
	ANS.lastIndex = 0;
	const citesAns = ANS.test(typed);
	if (citesAns && ans === null)
		return refusal('Ans n’a pas encore de valeur : fais d’abord un calcul.');
	const withAns = citesAns ? typed.replace(ANS, () => `\\left(${ans}\\right)`) : typed;

	const kind = lineKindOf(withAns, engine.allWords);
	if (kind === 'function-definition' || kind === 'value-definition') {
		return refusal(
			preset === 'college'
				? 'Pas de variables au collège : la calculatrice calcule avec des nombres.'
				: 'Les variables et les fonctions ne sont pas encore dans cette calculatrice.'
		);
	}

	const converted = calcTextOf(withAns, engine.allWords);
	if (!converted.ok) return refusal(converted.message);
	const text = converted.text;

	// Une commande en mots : le premier mot décide (décision 24)
	const command = /^\.(\S+)/.exec(text)?.[1];
	if (command === HELP_COMMAND) return { kind: 'help', lines: helpLines(preset) };
	if (command !== undefined && commandStatus(command, preset) !== 'accepted') {
		return refusal(commandRefusal(command, preset));
	}
	// Un mot de commande que le champ a laissé en lettres (`latex x^2`)
	if (command === undefined) {
		const head = text.split(' ')[0];
		const word = engine.allWords.find((w) => w.forms.includes(head.toLowerCase()));
		if (word !== undefined) return refusal(commandRefusal(word.french, preset));
	}

	if (command === undefined) {
		const refused = writingRefusal(text, preset);
		if (refused !== null) return refusal(refused);
	}

	const line = command === undefined ? text : resolveCommand(text);
	const result = engine.registry.executeTyped(line, contextOf(angleUnit));
	if (!result.success || result.definition !== undefined) {
		return refusal(result.error?.message || result.output || UNREADABLE);
	}
	const note = result.note === undefined ? {} : { note: result.note };

	if (command !== undefined) {
		// Une commande : la réponse du registre, mot pour mot (D1) ; `Ans` ne change pas
		return result.answer === undefined
			? { kind: 'answer', text: result.output, ans, ...note }
			: { kind: 'answer', exact: result.answer, ans, ...note };
	}
	const shown = dressed(result, angleUnit);
	if (shown.exact === undefined && shown.approx === undefined) {
		return { kind: 'answer', text: result.output || UNREADABLE, ans, ...note };
	}
	return { kind: 'answer', ...shown, ans: nextAns(result, angleUnit, ans), ...note };
}
