/**
 * L'application Calculs de la calculatrice (K1 du chantier calculatrice,
 * décisions 13, 14, 21 à 24 ; les noms depuis K7, décision 32).
 *
 * Une ligne, telle que la rend le champ « Écriture mathématique » de l'Atelier
 * (LaTeX), devient un texte par la même lecture (`calcTextOf`). Une ligne qui
 * définit (`a = 5`, `f(x) = …`) va à la mémoire des noms (`names.ts`) ; les
 * autres passent par la porte du registre (`executeTyped`) avec le contexte de
 * calcul de cette mémoire.
 * La calculatrice ne calcule rien elle-même (D1) : elle choisit ce qu'elle
 * accepte (préréglage) et habille la réponse (exacte et approchée).
 *
 * Tout reste dans le navigateur (décision 25) : aucun appel au serveur.
 *
 * @module calculator/calculs
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { CalculationContext } from '#lib/mathAST/cli/core/calculation-context.ts';
import type { FunctionBindings } from '#lib/mathAST/eval/function-bindings.ts';
import { inAngleUnit, type AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import { readDefinitionLine } from '#lib/mathAST/cli/core/definition-line.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { withCallNotation } from '#lib/mathAST/cli/core/session-sequences.ts';
import { calculationContextOf } from '#lib/atelier/engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { commandCatalog, resolveCommand } from '#lib/atelier/commands.ts';
import { calcTextOf, commandWords, type CommandWord } from '#lib/atelier/natural-input.ts';
import {
	acceptedCommands,
	commandStatus,
	HELP_COMMAND,
	PRESET_APPS,
	PRESET_COMMANDS,
	SIMULATE_COMMAND,
	type AppId,
	type Preset
} from './presets';
import { significant } from './significant';
import { defineName, sequencesRefusal, type Definition, type NameMemory } from './names';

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
	/** Les noms de cette calculatrice (K7) */
	readonly memory: NameMemory;
	readonly angleUnit: AngleUnit;
	/** La dernière réponse (LaTeX), ou `null` */
	readonly ans: string | null;
	/** « Remplacer f » choisi : la ligne rejouée remplace f (décision 32) */
	readonly replace?: boolean;
	/** Les applications que l'élève voit (une question) ; absentes : toutes celles du préréglage */
	readonly apps?: readonly AppId[];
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
	/** Un nom gardé (K7) : la ligne reste telle quelle, `Ans` ne change pas */
	| { readonly kind: 'stored'; readonly message: string }
	/** Décision 32 : f existe déjà ; l'écran demande, rien n'est gardé dans l'historique */
	| { readonly kind: 'confirm'; readonly name: string; readonly current: string }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'help'; readonly lines: readonly string[] };

// Constantes

/**
 * Une lettre seule (indice permis) suivie d'une parenthèse, puis `=` : `u(0) = 3`,
 * `f(2) = 5`. Une fonction connue s'écrit en plusieurs lettres (`cos(0) = 1` reste
 * une comparaison). Ni `e` ni `i` : des nombres (`e(1) = e` est le produit e × 1, revue).
 * Groupe 1 : la lettre.
 */
const NAMED_VALUE = /^\s*(?![ei]\s*[_(])([A-Za-z])(?:_\{?\w+\}?)?\s*\([^()=]*\)\s*=/;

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

/**
 * Les commandes d'analyse : le registre y lit sin / cos / tan en radians. En
 * DEG, une expression qui les écrit directement est refusée (revue de K8 :
 * `intégrer sin(x) de 0 à 90` répondait 1 − cos(90 rad)) ; à travers une
 * fonction nommée, le contexte la relit en degrés (`contextOf`).
 */
const ANALYSIS_COMMANDS: ReadonlySet<string> = new Set([
	'intégrer',
	'évaluer',
	'tabuler',
	'dériver',
	'limite'
]);

/** sin, cos, tan (et leurs réciproques) écrits dans une ligne en texte. */
const TRIGONOMETRY_TEXT = /(?<![A-Za-z])(?:arc)?(?:sin|cos|tan)(?![A-Za-z])/;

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

/**
 * Le contexte de calcul de la calculatrice : ses noms, pleine précision,
 * l'unité choisie. En degrés, le corps de chaque fonction de l'élève est lu en
 * degrés lui aussi (Q-K7-1 : `h(x) = cos(x)`, `h(60)` → 1/2), par la lecture
 * même du registre (`inAngleUnit`), sa lettre comptée comme un nombre ; le
 * contexte de l'Atelier, lui, ne change pas (il n'a pas d'`angleUnit`).
 */
export function contextOf(memory: NameMemory, angleUnit: AngleUnit): CalculationContext {
	const base = calculationContextOf(memory);
	if (angleUnit === 'rad') return { ...base, angleUnit, fullPrecision: true };
	const valueNames = [...base.values.keys()];
	// Une valeur nommée aussi : `a = sin(30)` puis `a` → 1/2, pas sin(30 rad)
	const values = new Map(
		[...base.values].map(([name, value]) => [name, inAngleUnit(value, 'deg', new Set(valueNames))])
	);
	const functions: FunctionBindings = {};
	for (const [name, binding] of Object.entries(base.functions)) {
		const known = new Set([...valueNames, ...binding.parameters]);
		functions[name] = { ...binding, expression: inAngleUnit(binding.expression, 'deg', known) };
	}
	return { ...base, values, functions, angleUnit, fullPrecision: true };
}

/** L'aide de la calculatrice : ce qu'elle fait dans ce préréglage. */
export function helpLines(preset: Preset): string[] {
	const lines = [
		'Tape un calcul puis Entrée : 3/4 + 1/6, sqrt(34), 2^40.',
		'Ans : la dernière réponse (Ans + 1).',
		'↑ et ↓ : reprendre une ligne déjà tapée.'
	];
	lines.push(
		preset === 'college'
			? 'Les angles sont en degrés : cos(60).'
			: 'DEG / RAD : l’unité des angles ; 60° est toujours en degrés.',
		`Commandes : ${PRESET_COMMANDS[preset].join(', ')} (exemple : factoriser x^2 − 1).`
	);
	return lines;
}

/** Ce que l'écran montre d'une ligne qui définit. */
function definitionOutcome(definition: Definition): CalculsOutcome {
	if (definition.kind === 'refusal') return refusal(definition.message);
	if (definition.kind === 'confirm') return definition;
	return {
		kind: 'stored',
		message: definition.replaced ? 'Remplacé dans la mémoire.' : 'Gardé dans la mémoire.'
	};
}

/** Le refus d'une commande qui n'est pas dans ce préréglage, qui dit ce qui existe. */
function commandRefusal(french: string, preset: Preset, apps?: readonly AppId[]): string {
	const existing = acceptedCommands(preset, apps).filter((word) => word !== HELP_COMMAND);
	return `« ${french} » n’est pas dans cette calculatrice. Commandes : ${existing.join(', ')}.`;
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
		: `${missing.name === 'e' ? 'Le nombre e' : missing.name} n’est pas dans la calculatrice du collège.`;
}

/**
 * L'habillage d'une réponse de calcul (décision 14) : exacte et approchée, ou
 * une seule quand elles se confondent. En degrés, une réponse qui garde une
 * fonction trigonométrique ne montre que l'approchée (Q8).
 */
export function dressed(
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
 * pleine précision quand l'exacte garde une fonction trigonométrique. Elle
 * serait relue dans l'unité du MOMENT : `\cos\left(\dfrac{37\pi}{180}\right)`
 * relu en degrés une seconde fois, ou `\sin(1)` calculé en RAD puis relu en
 * DEG après la bascule (revue de K1).
 */
function nextAns(result: ReplExecutionResult, ans: string | null): string | null {
	const exact = result.answer;
	if (exact !== undefined && !TRIGONOMETRY.test(exact)) return exact;
	return result.fullDecimal ?? ans;
}

/**
 * Une ligne de Calculs : sa réponse, son refus ou l'aide. `latex` : ce que
 * rend le champ MathLive.
 */
export function runCalculsLine(latex: string, settings: CalculsSettings): CalculsOutcome {
	try {
		return runLine(latex, settings);
	} catch (cause) {
		// Une ligne trop imbriquée (130 termes) : le parseur refuse en levant
		if (cause instanceof SecurityError) return refusal(UNREADABLE);
		throw cause;
	}
}

function runLine(latex: string, settings: CalculsSettings): CalculsOutcome {
	const { engine, preset, memory, angleUnit, ans, replace = false, apps } = settings;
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

	const converted = calcTextOf(withAns, engine.allWords);
	if (!converted.ok) return refusal(converted.message);
	const text = converted.text;

	// Une commande en mots : le premier mot décide (décision 24)
	const command = /^\.(\S+)/.exec(text)?.[1];
	const context = contextOf(memory, angleUnit);

	if (command === undefined) {
		// Une ligne qui définit (K7) : la lecture du registre, comme `pnpm math`
		// (`u_{n+1} = …`, l'écriture du cours, lue `u(n+1) = …`)
		const written = withCallNotation(text);
		const reading = readDefinitionLine(written, context);
		if (reading?.reads === 'refusal') return refusal(reading.message);
		if (reading?.reads === 'first-term') return refusal(sequencesRefusal(preset));
		if (reading?.reads === 'definition') {
			return definitionOutcome(defineName(memory, reading.line, preset, replace));
		}
		// `u(0) = 3`, `f(2) = 5` sans u ni f : un premier terme ou une image qu'on
		// pose, pas une comparaison ; f connue, c'est une comparaison jugée
		const named = NAMED_VALUE.exec(written)?.[1];
		if (named !== undefined && !memory.functionNames.includes(named)) {
			return refusal(`« ${named} » n’est pas définie : définis-la d’abord, comme f(x) = 2x + 3.`);
		}
	}
	if (command === HELP_COMMAND) return { kind: 'help', lines: helpLines(preset) };
	if (command === SIMULATE_COMMAND && PRESET_APPS[preset].includes('hasard')) {
		return refusal('Les simulations se font dans l’application Hasard.');
	}
	if (command !== undefined && commandStatus(command, preset, apps) !== 'accepted') {
		return refusal(commandRefusal(command, preset, apps));
	}
	if (
		command !== undefined &&
		angleUnit === 'deg' &&
		ANALYSIS_COMMANDS.has(command) &&
		TRIGONOMETRY_TEXT.test(text)
	) {
		return refusal(
			'En degrés, définis d’abord la fonction (f(x) = sin(x)), puis tape la commande avec f.'
		);
	}
	// Un mot de commande que le champ a laissé en lettres (`latex x^2`)
	if (command === undefined) {
		const head = text.split(' ')[0];
		const word = engine.allWords.find((w) => w.forms.includes(head.toLowerCase()));
		if (word !== undefined) return refusal(commandRefusal(word.french, preset, apps));
	}

	// Aussi derrière une commande : `simplifier ln(x)` reste refusé au collège (revue)
	const refused = writingRefusal(text, preset);
	if (refused !== null) return refusal(refused);

	const line = command === undefined ? text : resolveCommand(text);
	const result = engine.registry.executeTyped(line, context);
	if (!result.success) return refusal(result.error?.message || result.output || UNREADABLE);
	// Une définition que le registre reconnaîtrait encore (suite par récurrence, C5) :
	// la phrase, pas l'écho de la ligne
	if (result.definition !== undefined) return refusal(sequencesRefusal(preset));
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
	return { kind: 'answer', ...shown, ans: nextAns(result, ans), ...note };
}
