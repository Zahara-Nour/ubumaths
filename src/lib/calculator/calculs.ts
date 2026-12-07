/**
 * L'application Calculs de la calculatrice (K1 du chantier calculatrice,
 * décisions 13, 14, 21 à 24 ; les noms depuis K7, décision 32).
 *
 * Une ligne, telle que la rend le champ « Écriture mathématique » de l'Atelier
 * (LaTeX), devient un texte par la même lecture (`calcTextOf`), puis passe par
 * la conduite de l'Atelier (`#lib/conduite/line.ts`, phase B1) : la même ligne
 * y reçoit la même réponse que dans l'Atelier et `pnpm math`. La calculatrice
 * refuse AVANT ce qu'elle n'a pas (préréglage, genres qu'elle ne garde pas,
 * 30 noms, « Remplacer f ? ») et habille APRÈS (exacte et approchée, 7 chiffres
 * significatifs). Elle ne calcule rien elle-même (D1) ; elle n'appelle plus le
 * registre en direct pour Calculs.
 *
 * Tout reste dans le navigateur (décision 25) : aucun appel au serveur.
 *
 * @module calculator/calculs
 */

import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { CalculationContext } from '#lib/mathAST/cli/core/calculation-context.ts';
import type { FunctionBindings } from '#lib/mathAST/eval/function-bindings.ts';
import { inAngleUnit, type AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import { readDefinitionLine, type DefinitionLine } from '#lib/mathAST/cli/core/definition-line.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { KNOWN_FUNCTION_NAMES } from '#lib/mathAST/parser/custom/tokenizer.ts';
import { withCallNotation } from '#lib/mathAST/cli/core/session-sequences.ts';
import {
	declaredLawLine,
	FRENCH_LAW_COMMANDS,
	lawDeclarationOf
} from '#lib/mathAST/cli/core/law-lines.ts';
import { calculationContextOf } from '#lib/atelier/engine.ts';
import { commandCatalog } from '#lib/atelier/commands.ts';
import { gridFunctionNameIn, isStatistic } from '#lib/atelier/grid-functions.ts';
import { constructionWordIn } from '#lib/atelier/construction-read.ts';
import { withoutMeasureCalls } from '#lib/atelier/measures-read.ts';
import { looksLikePoint } from '#lib/atelier/geometry.ts';
import { previewInput, runInput, type CalcResult, type LineSession } from '#lib/conduite/line.ts';
import { bareHolderOf } from '#lib/conduite/bare-holder.ts';
import { calcTextOf, commandWords, type CommandWord } from '#lib/atelier/natural-input.ts';
import {
	acceptedCommands,
	commandStatus,
	hasApp,
	HELP_COMMAND,
	PRESET_APPS,
	PRESET_COMMANDS,
	SIMULATE_COMMAND,
	type AppId,
	type Preset
} from './presets';
import { significant } from './significant';
import { dressLawLines } from './quantities';
import {
	intervalRefusal,
	isUnsolved,
	prepareSolveLine,
	searchRefusal,
	searchLineOf,
	SEARCH_NOTE,
	SOLVE_COMMAND,
	solutionsApprox,
	tooManySolutions
} from './resoudre';
import {
	confirmOf,
	keepRefusal,
	POINTS_REFUSAL,
	sequencesRefusal,
	undefinedSequence,
	undoUnready,
	type NameMemory
} from './names';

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

/** Une réponse à habiller : celle du registre, ou d'une ligne de calcul de la conduite. */
export interface Answered {
	/** La réponse exacte, en LaTeX */
	readonly answer?: string;
	/** La valeur à pleine précision, en LaTeX (`0{,}9166…`) */
	readonly fullDecimal?: string;
	readonly fullDecimalExact?: boolean;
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

/** `p(n+2) = …` : un rang décalé à gauche du signe (une récurrence d'ordre 2, ou un essai). */
const SHIFTED_RANK = /^\s*[A-Za-z]\s*(?:\\left)?\(\s*n\s*[+-]\s*\d+\s*(?:\\right)?\)\s*=/;

/**
 * Une opération en tête de ligne : pas d'`Ans` implicite (décision 21). Le plus et le
 * moins sont des signes (`+7` → 7, David, 2026-12-06). Groupe 1 : l'opération.
 */
const LEADING_OPERATION =
	/^\s*(\\times(?![A-Za-z])|\\cdot(?![A-Za-z])|\\div(?![A-Za-z])|\*|\/|\^|\\%|\\frac\{\\placeholder\{\}\})/;

/** Le signe que l'élève voit, pour chaque opération en tête de ligne. */
const OPERATION_SIGNS: Readonly<Record<string, string>> = {
	'\\times': '×',
	'\\cdot': '×',
	'*': '×',
	'\\div': '÷',
	'/': '/',
	'^': '^',
	'\\%': '%'
};

/** Le nombre qui suit l'opération (`\times3` → 3), pour l'exemple du refus. */
const NUMBER_AFTER = /^\s*(\d+(?:\{,\}\d+)?)/;

/** `Ans`, tapé lettre à lettre ou fini en mot par le champ, en toutes casses (`ans`, `ANS`). */
const ANS = /\\(?:text|mathrm|operatorname)\{\s*ans\s*\}|(?<![A-Za-z\\])ans(?![A-Za-z])/gi;

/**
 * Un mot de quatre lettres ou plus (`arrondir`, `reste`, `bonjour`) : le registre le
 * lirait comme un produit de lettres (`b j n o² r u`). Les commandes LaTeX sont ôtées
 * avant (`\\sqrt`, `\\acute`).
 */
const LETTER_RUN = /[A-Za-zÀ-ÿ]{4,}/g;
const LATEX_COMMAND = /\\[A-Za-z]+/g;

/** Le refus du registre pour un nombre collé derrière une lettre (`x5`), qui cite `\\cdot`. */
const NUMBER_AFTER_FACTOR = /^Nombre « ([^»]+) » écrit après un facteur/;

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

/** Une ligne que la conduite rangerait (une courbe, une loi…) : la calculatrice ne la garde pas. */
const NOT_KEPT = 'Cette ligne ne se garde pas dans cette calculatrice.';

/**
 * Les commandes de loi de Probabilités (décision 22) : la conduite RETIENT la loi
 * (`P(X ⩽ 4)` tapé ensuite la relit, K12a), la ligne passe pour de vrai.
 */
const LAW_COMMANDS: ReadonlySet<string> = new Set(['binomiale', 'géométrique', 'loi']);

/** L'usage d'une commande de loi du registre, écrit avec son point (`.binomiale X 10 0,3`). */
const LAW_USAGE = /(?<=: )\.(binomiale|geometrique|loi)(?= )/g;

/** Les mots des commandes de loi de la calculatrice (décision 22) */
const LAW_WORDS: Readonly<Record<string, string>> = {
	binomiale: 'binomiale',
	geometrique: 'géométrique',
	loi: 'loi'
};

/**
 * Une loi écrite comme sur une calculatrice de poche, ses paramètres entre
 * parenthèses : `binomiale(10;0,5;3)`, `.binomiale (10;0,5;3)` quand le champ
 * a fini le mot (V233). Groupe 1 : le mot ; groupe 2 : les paramètres.
 */
const LAW_CALL = /^\s*\.?(binomiale|géométrique|geometrique)\s*\(([^()]*)\)\s*$/;

/** `X ~ B(…)` : le « ~ » d'une loi déclarée, écrit sans `\sim` (texte collé) */
const DECLARED_TILDE = /^(\s*[A-Z]\s*)~/;

/** Les commandes de loi de la calculatrice : `géométrique` avec son accent (décision 22) */
const CALCULATOR_LAW_COMMANDS = { ...FRENCH_LAW_COMMANDS, geometric: 'géométrique' };

/** Le nombre de paramètres de chaque loi : ceux qui suivent sont l'issue k. */
const LAW_ARITY: Readonly<Record<string, number>> = { binomiale: 2, géométrique: 1 };

/**
 * `0^0`, `0^{0}`, `(0)^{0}`, `0,0^0` dans le texte tapé : refusé (V245, David,
 * 2026-12-06). Les calculs internes gardent 0⁰ = 1 (loi binomiale avec p = 0).
 */
const ZERO_POWER_ZERO =
	/(?<![\d,])(?:0(?:,0+)?|\(\s*0(?:,0+)?\s*\))\s*\^\s*(?:\{\s*0(?:,0+)?\s*\}|0(?![\d,]))/;

/**
 * Un nombre écrit avec des espaces de milliers (`1 000 000`, `12 345`) : un à
 * trois chiffres, puis des groupes de trois (V232). Pas derrière une virgule.
 */
const THOUSANDS = /(?<![\d,])(\d{1,3})((?: \d{3})+)(?!\d)/g;

/**
 * `1 000 000/4` tapé au clavier : le champ ne met en fraction que le dernier
 * groupe (`1\,000\,\frac{000}{4}`). Le nombre entier passe au numérateur
 * (V232, vu à l'écran le 2026-12-07). Groupes 1 et 2 : le nombre avant la
 * fraction ; groupe 3 : le numérateur, un groupe de trois chiffres.
 */
const THOUSANDS_BEFORE_FRACTION =
	/(?<![\d,}])(\d{1,3})((?:(?:\\,|\\ |~|\s)+\d{3})*)(?:\\,|\\ |~|\s)+\\frac\{(\d{3})\}/g;

/** « 20 % de 80 » : « de » après un pourcentage se lit × (V231). */
const PERCENT_OF = /\\%\s*de(?![A-Za-zÀ-ÿ])\s*/g;

/**
 * Une ligne faite d'un seul appel d'arccos, arcsin ou arctan (V244) : en degrés
 * au lycée, sa réponse est un angle, écrit avec « ° ».
 */
const INVERSE_TRIG_CALL = /^\s*\\arc(?:cos|sin|tan)\s*\(/;

/** Le refus d'une question sur une variable sans loi : il cite des lois que la calculatrice n'a pas. */
const NO_LAW = /^([A-Z]) n’a pas de loi : définis-la avec une commande de loi/;

/** Un terme de suite cité (`u_3`, `v_{10}`, `u_{n+1}` ; pas `v_{max}`) : refusé sans l'application Suites. */
const SEQUENCE_TERM_CITED =
	/(?<![A-Za-z\\])[uvw]_(?:\d+|n|\{(?:\d+|n(?:[+-]\d+)?)\})(?![A-Za-z\d])/;

/** `C(10 ; 3)` : k parmi n écrit comme sur d'autres calculatrices (n, puis k). */
const COMBINATION_CALL = /^\s*C\s*\(\s*(\d+)\s*;\s*(\d+)\s*\)\s*$/;

/** `A(1 ; 2)` : un point écrit comme au collège, une majuscule devant son couple. */
const POINT_CALL = /^\s*[A-Z](?:_\{?\w+\}?)?\s*\([^()]*;[^()]*\)\s*$/;

/** La sortie d'une erreur du registre, telle que la conduite la recopie. */
const CALCULATION_ERROR = /^Erreur de calcul : /;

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

/** La limite d'une récurrente, refusée par le registre (Q-K10-4 (b)) : la phrase de la calculatrice. */
const RECURRENCE_LIMIT =
	/^« ?([A-Za-z]) ?» est une suite récurrente|^([A-Za-z]) est une suite récurrente : \.limite/;

/** `.seuil u(n) < 0,01`, `.somme u de 0 à 10` cités par un refus du registre (K10b). */
const SEQUENCE_USAGE = /\.(seuil|somme)(?= )/g;

const RECURRENCE_LIMIT_MESSAGE =
	'La limite d’une suite récurrente se conjecture avec le tableau des termes.';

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

/** L'application Suites est-elle là (K10a : lycée, et cochée dans une question) ? */
function sequencesOn(preset: Preset, apps?: readonly AppId[]): boolean {
	return hasApp('suites', preset, apps);
}

/**
 * Le contexte de calcul de la calculatrice : ses noms, pleine précision,
 * l'unité choisie. En degrés, le corps de chaque fonction de l'élève est lu en
 * degrés lui aussi (Q-K7-1 : `h(x) = cos(x)`, `h(60)` → 1/2), par la lecture
 * même du registre (`inAngleUnit`), sa lettre comptée comme un nombre ; le
 * contexte de l'Atelier, lui, ne change pas (il n'a pas d'`angleUnit`).
 */
export function contextOf(memory: NameMemory, angleUnit: AngleUnit): CalculationContext {
	return inCalculatorUnit(calculationContextOf(memory), angleUnit);
}

/** Le contexte `base` lu par la calculatrice : pleine précision, l'unité choisie (`contextOf`). */
function inCalculatorUnit(base: CalculationContext, angleUnit: AngleUnit): CalculationContext {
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
export function helpLines(preset: Preset, apps?: readonly AppId[]): string[] {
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
	// Celles des applications, acceptées seulement si l'application est là (V235)
	const fromApps = acceptedCommands(preset, apps).filter(
		(word) => word !== HELP_COMMAND && !PRESET_COMMANDS[preset].includes(word)
	);
	if (fromApps.length > 0) lines.push(`Avec les applications : ${fromApps.join(', ')}.`);
	return lines;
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
	result: Answered,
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
function nextAns(result: Answered, ans: string | null): string | null {
	const exact = result.answer;
	if (exact !== undefined && !TRIGONOMETRY.test(exact)) return exact;
	return result.fullDecimal ?? ans;
}

/** Le refus d'une opération en tête de ligne, qui cite l'opération tapée (`Ans × 3`). */
function leadingOperationRefusal(operation: string, typed: string): string {
	if (operation.startsWith('\\frac')) {
		return 'Rien avant la fraction : tape Ans devant, ou touche la ligne du dessus pour la reprendre.';
	}
	const sign = OPERATION_SIGNS[operation] ?? operation;
	// % se pose APRÈS un nombre : `Ans %`, rien derrière
	if (sign === '%') {
		return 'Rien avant % : tape Ans %, ou touche la ligne du dessus pour la reprendre.';
	}
	const rest = typed.slice(typed.indexOf(operation) + operation.length);
	const number = NUMBER_AFTER.exec(rest)?.[1]?.replace('{,}', ',') ?? '…';
	return `Rien avant l’opération : tape Ans ${sign} ${number}, ou touche la ligne du dessus pour la reprendre.`;
}

/** Le premier mot de quatre lettres ou plus que la calculatrice ne connaît pas, ou `null`. */
function unknownWordOf(text: string): string | null {
	const letters = text.replace(/^\.\S+/, ' ').replace(LATEX_COMMAND, ' ');
	for (const [run] of letters.matchAll(LETTER_RUN)) {
		// Le nom entier, ou suivi d'une lettre (`sinx`) ; pas `cosinus` ni `maximum` (revue)
		const known = KNOWN_FUNCTION_NAMES.some(
			(name) => name.length > 1 && run.startsWith(name) && run.length - name.length <= 1
		);
		if (!known) return run;
	}
	return null;
}

/** Un refus du registre redit pour un élève : sans LaTeX (`\\cdot`, `\\%`). */
function studentRefusal(message: string): string {
	const number = NUMBER_AFTER_FACTOR.exec(message)?.[1];
	if (number !== undefined) {
		return `« ${number} » est écrit après une lettre : écris-le devant (${number}x) ou mets × entre les deux.`;
	}
	if (message.startsWith('Commande inconnue')) return UNREADABLE;
	return message;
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

	const leading = LEADING_OPERATION.exec(typed);
	if (leading !== null) return refusal(leadingOperationRefusal(leading[1], typed));

	// Ans : la dernière réponse, entre parenthèses
	ANS.lastIndex = 0;
	const citesAns = ANS.test(typed);
	if (citesAns && ans === null)
		return refusal('Ans n’a pas encore de valeur : fais d’abord un calcul.');
	const withAns = citesAns ? typed.replace(ANS, () => `\\left(${ans}\\right)`) : typed;

	const grouped = withAns.replace(
		THOUSANDS_BEFORE_FRACTION,
		(whole: string, head: string, groups: string, numerator: string) =>
			// Un nombre écrit en milliers : deux groupes avant la fraction, ou `000` dessus ;
			// `2 \frac{360}{4}` reste 2 × 360/4 (revue)
			groups !== '' || numerator === '000'
				? `\\frac{${head}${groups.replace(/\D/g, '')}${numerator}}`
				: whole
	);
	// `X ~ B(10 ; 0,5)` collé : le champ lit « ~ » comme une espace, `\sim` est la loi
	const tilde = grouped.replace(DECLARED_TILDE, '$1\\sim ');
	const converted = calcTextOf(tilde, engine.allWords);
	if (!converted.ok) return refusal(converted.message);
	let text = converted.text;
	if (ZERO_POWER_ZERO.test(text)) return refusal('0⁰ n’est pas défini.');
	// `X ~ B(10 ; 0,5)`, `X suit B(10 ; 0,5)` : la commande `binomiale X 10 0,5` (outil 117)
	const declared = lawDeclarationOf(text, (name) => memory.functionNames.includes(name));
	if (declared !== null) {
		if ('refusal' in declared) return refusal(declared.refusal);
		if (commandStatus('binomiale', preset, apps) !== 'accepted') {
			return refusal('Les lois de probabilité ne sont pas dans cette calculatrice.');
		}
		// `Y ~ N(0 ; 1)` : la calculatrice n'a que ses deux lois (décision 22)
		if (declared.family !== 'binomial' && declared.family !== 'geometric') {
			return refusal(
				'Cette calculatrice a les lois binomiale et géométrique : X ~ B(10 ; 0,5) ou X ~ G(0,2).'
			);
		}
		text = declaredLawLine(declared, CALCULATOR_LAW_COMMANDS);
	}
	const lawCall = lawCallRefusal(text, preset, apps);
	if (lawCall !== null) return refusal(lawCall);

	// Une commande en mots : le premier mot décide (décision 24)
	const command = /^\.(\S+)/.exec(text)?.[1];
	if (command === undefined) {
		// Hors commande : `1 000 000` est un nombre, « 20 % de 80 » un produit.
		// Une commande garde ses espaces, qui séparent ses arguments
		text = text
			.replace(THOUSANDS, (_, head: string, groups: string) => head + groups.replaceAll(' ', ''))
			.replace(PERCENT_OF, '\\% \\times ');
	}
	const session = lineSessionOf(engine, memory, angleUnit);

	if (command === undefined) {
		// Une ligne qui définit (K7) : la lecture du registre, celle de la conduite
		// (`u_{n+1} = …`, l'écriture du cours, lue `u(n+1) = …`)
		const written = withCallNotation(text);
		const reading = readDefinitionLine(written, contextOf(memory, angleUnit));
		if (reading?.reads === 'refusal') return refusal(reading.message);
		if (reading?.reads === 'first-term') {
			if (!sequencesOn(preset, apps)) return refusal(sequencesRefusal(preset));
			return firstTermLine(session, text, angleUnit, ans);
		}
		if (reading?.reads === 'definition') {
			return defineLine(session, text, reading.line, settings, replace);
		}
		// `u(0) = 3`, `f(2) = 5` sans u ni f : un premier terme ou une image qu'on
		// pose, pas une comparaison ; f connue, c'est une comparaison jugée
		const named = NAMED_VALUE.exec(written)?.[1];
		// `p(n+2) = …` avec Suites : la conduite dit qu'elle ne lit que l'ordre 1
		const shifted = sequencesOn(preset, apps) && SHIFTED_RANK.test(written);
		if (named !== undefined && !shifted && !memory.functionNames.includes(named)) {
			return refusal(`« ${named} » n’est pas définie : définis-la d’abord, comme f(x) = 2x + 3.`);
		}
	}
	if (command === HELP_COMMAND) return { kind: 'help', lines: helpLines(preset, apps) };
	if (command === SIMULATE_COMMAND && PRESET_APPS[preset].includes('hasard')) {
		return refusal('Les simulations se font dans l’application Hasard.');
	}
	if (command !== undefined && commandStatus(command, preset, apps) !== 'accepted') {
		return refusal(commandRefusal(command, preset, apps));
	}
	// Résoudre (K9a) : ses refus avant le registre, « sur » lu « dans »
	let solveInterval = true;
	if (command === SOLVE_COMMAND) {
		const prepared = prepareSolveLine(text, {
			degrees: angleUnit === 'deg',
			valueNames: [...contextOf(memory, angleUnit).values.keys()],
			functionNames: memory.functionNames
		});
		if (!prepared.ok) return refusal(prepared.message);
		text = prepared.text;
		solveInterval = prepared.interval || prepared.system;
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
		const elsewhere = elsewhereRefusal(text, memory, preset, sequencesOn(preset, apps));
		if (elsewhere !== null) return refusal(elsewhere);
	}

	// Aussi derrière une commande : `simplifier ln(x)` reste refusé au collège (revue)
	const refused = writingRefusal(text, preset);
	if (refused !== null) return refusal(refused);

	// L'aperçu de la conduite d'abord : ce qui rangerait n'est pas dans la calculatrice
	const preview = previewInput(session, text);
	// Une loi : la conduite la retient, comme dans l'Atelier (K12a)
	const law = preview.kind === 'ranger' && command !== undefined && LAW_COMMANDS.has(command);
	if (preview.kind !== 'reponse' && !law) return refusal(NOT_KEPT);
	// Rien à ranger : le vrai passage donne la réponse. L'aperçu ne retient pas la
	// dernière réponse, que relit la ligne suivante (`ans`)
	// `somme` (K10b) se répond comme un calcul : exacte, approchée dessous, et `Ans` la garde
	const asCommand = command !== undefined && command !== 'somme';
	const outcome = outcomeOf(runInput(session, text), asCommand, angleUnit, ans);
	if (command === SOLVE_COMMAND) {
		return solveOutcome({ session, text, interval: solveInterval, angleUnit, ans }, outcome);
	}
	if (
		command === 'limite' &&
		outcome.kind === 'refusal' &&
		RECURRENCE_LIMIT.test(outcome.message)
	) {
		return refusal(RECURRENCE_LIMIT_MESSAGE);
	}
	if (outcome.kind === 'refusal' && (command === 'seuil' || command === 'somme')) {
		// L'usage écrit comme dans la calculatrice : sans point (K10b)
		return refusal(outcome.message.replace(SEQUENCE_USAGE, '$1'));
	}
	// Un mot inconnu (`arrondir 3,14`, `bonjour`) : refusé s'il casse la ligne ou s'il
	// revient en produit de lettres (`b j n o² r u`) ; `3 parmi 10` donne 120 et passe
	const unknown = command === undefined ? unknownWordOf(text) : null;
	if (unknown !== null && wordBroken(outcome, unknown)) {
		return refusal(commandRefusal(unknown, preset, apps));
	}
	if (outcome.kind === 'refusal') {
		return { ...outcome, message: studentRefusal(lawRefusal(outcome.message, preset, apps)) };
	}
	return preset === 'lycee' && angleUnit === 'deg' && isInverseTrigCall(text)
		? inDegrees(outcome)
		: outcome;
}

/**
 * Le refus d'une loi écrite comme sur une calculatrice de poche
 * (`binomiale(10;0,5;3)`, V233) : le chemin en deux lignes, avec les nombres
 * tapés ; `null` pour toute autre ligne.
 */
function lawCallRefusal(text: string, preset: Preset, apps?: readonly AppId[]): string | null {
	const match = LAW_CALL.exec(text);
	if (match === null) return null;
	if (commandStatus('binomiale', preset, apps) !== 'accepted') {
		return 'Les lois de probabilité ne sont pas dans cette calculatrice.';
	}
	const word = match[1] === 'binomiale' ? 'binomiale' : 'géométrique';
	const arity = LAW_ARITY[word];
	// Les espaces de milliers ôtés : « binomiale X 1000 0,5 » se relit (revue)
	const typed = match[2].split(';').map((part) => part.replace(/\s/g, ''));
	const parameters =
		typed.length >= arity && typed.slice(0, arity).every((part) => part !== '')
			? typed.slice(0, arity)
			: word === 'binomiale'
				? ['10', '0,5']
				: ['0,2'];
	const outcome = typed.length > arity && typed[arity] !== '' ? typed[arity] : null;
	const then = outcome === null ? 'une probabilité comme P(X ⩽ 3)' : `P(X = ${outcome})`;
	return `Écris d’abord ${word} X ${parameters.join(' ')}, puis ${then}.`;
}

/** La ligne n'est-elle qu'un appel d'arccos, arcsin ou arctan (`\arccos(0,5)`) ? */
function isInverseTrigCall(text: string): boolean {
	const head = INVERSE_TRIG_CALL.exec(text);
	if (head === null) return false;
	// La parenthèse ouverte se ferme au dernier caractère, et pas avant
	let depth = 0;
	const rest = text.slice(head[0].length - 1).trimEnd();
	for (let index = 0; index < rest.length; index++) {
		if (rest[index] === '(') depth++;
		else if (rest[index] === ')') {
			depth--;
			if (depth === 0) return index === rest.length - 1;
		}
	}
	return false;
}

/** Une réponse d'angle en degrés : « ° » derrière l'exacte et l'approchée (V244). */
function inDegrees(outcome: CalculsOutcome): CalculsOutcome {
	// Une réponse qui n'est pas un nombre (`arctan(x)`) n'est pas un angle écrit (revue)
	if (outcome.kind !== 'answer' || outcome.text !== undefined || outcome.approx === undefined) {
		return outcome;
	}
	const degree = (latex: string | undefined) =>
		latex === undefined ? undefined : `${latex}^{\\circ}`;
	return {
		...outcome,
		...(outcome.exact !== undefined && { exact: degree(outcome.exact) }),
		...(outcome.approx !== undefined && { approx: degree(outcome.approx) })
	};
}

/**
 * Le mot a-t-il cassé la ligne : le refus du registre qui le lit en produit (`Nombre
 * « 5 » écrit après un facteur`), ou ses lettres rendues une à une (`b j n o^2 r u`) ?
 * Un autre refus (`3 parmi 2n`) dit déjà ce qui ne va pas : il reste.
 */
function wordBroken(outcome: CalculsOutcome, word: string): boolean {
	if (outcome.kind === 'refusal') {
		return (
			NUMBER_AFTER_FACTOR.test(outcome.message) || outcome.message.startsWith('Commande inconnue')
		);
	}
	if (outcome.kind !== 'answer' || outcome.exact === undefined) return false;
	// `prix = 5` → « faux » : une comparaison jugée sur des lettres une à une (revue)
	if (/\\text\{(?:vrai|faux)\}/.test(outcome.exact)) return true;
	const exact = outcome.exact.replaceAll('\\exponentialE', 'e').replaceAll('\\imaginaryI', 'i');
	const letters = [...new Set(word.replace(/[^A-Za-z]/g, ''))];
	return (
		letters.length > 0 &&
		letters.every((letter) => new RegExp(`(?<![A-Za-z\\\\])${letter}(?![A-Za-z])`).test(exact))
	);
}

/**
 * La réponse de `résoudre` (K9a) : sans solution exacte ni intervalle, la même
 * ligne entre −10 et 10, et la phrase (Q-K9-2) ; trop de solutions (K9-L3) :
 * un refus.
 */
function solveOutcome(
	line: {
		readonly session: LineSession;
		readonly text: string;
		readonly interval: boolean;
		readonly angleUnit: AngleUnit;
		readonly ans: string | null;
	},
	outcome: CalculsOutcome
): CalculsOutcome {
	const { session, text, interval, angleUnit, ans } = line;
	if (outcome.kind === 'refusal' && !interval && isUnsolved(outcome.message)) {
		const searchLine = searchLineOf(text);
		const searched = outcomeOf(runInput(session, searchLine), true, angleUnit, ans);
		if (searched.kind === 'refusal') return refusal(searchRefusal(searched.message));
		if (searched.kind !== 'answer') return searched;
		return solveOutcome(
			{ ...line, text: searchLine, interval: true },
			{ ...searched, note: SEARCH_NOTE }
		);
	}
	if (outcome.kind === 'refusal' && interval) {
		return refusal(intervalRefusal(outcome.message, text));
	}
	if (outcome.kind !== 'answer' || outcome.exact === undefined) return outcome;
	const tooMany = tooManySolutions(outcome.exact);
	return tooMany === null ? outcome : refusal(tooMany);
}

/**
 * `P(X ⩽ 4)` sans loi : la phrase de la conduite cite `.normale` ; la calculatrice
 * dit ce qu'elle a (K12a). L'usage d'une commande de loi perd son point. Toute
 * autre phrase, telle quelle.
 */
function lawRefusal(message: string, preset: Preset, apps?: readonly AppId[]): string {
	// L'usage d'une commande de loi, écrit comme dans la calculatrice : sans point
	const usage = message.replace(LAW_USAGE, (_, name: string) => LAW_WORDS[name] ?? name);
	const variable = NO_LAW.exec(usage)?.[1];
	if (variable === undefined) return usage;
	// Les applications de la question comptent (revue de K12a) : ne pas conseiller une commande refusée
	if (commandStatus('binomiale', preset, apps) !== 'accepted') {
		return 'Les lois de probabilité ne sont pas dans cette calculatrice.';
	}
	return `${variable} n’a pas de loi : définis-la d’abord, par exemple binomiale ${variable} 10 0,3.`;
}

/**
 * La session de la conduite sur la mémoire de la calculatrice : sans écran,
 * pleine précision (7 chiffres significatifs), l'unité d'angle choisie.
 */
function lineSessionOf(
	engine: CalculsEngine,
	memory: NameMemory,
	angleUnit: AngleUnit
): LineSession {
	return {
		atelier: bareHolderOf(memory),
		engine: engine.registry,
		fullPrecision: true,
		readContext: (context) => inCalculatorUnit(context, angleUnit)
	};
}

/**
 * Une valeur tapée dans une case d'une autre application (k, a, b de Fonctions,
 * une borne de Tableau, une case de Statistiques), lue par la conduite comme une
 * ligne de Calculs, sans rien ranger (B2, Q-B2-1). `text` : le texte calculé,
 * à reposer dans une question au registre.
 */
export type ValueReading =
	| {
			readonly kind: 'value';
			readonly latex: string;
			readonly text: string;
			readonly fullDecimal?: string;
			readonly fullDecimalExact?: boolean;
	  }
	| { readonly kind: 'refused'; readonly message: string }
	| { readonly kind: 'not-a-value' };

/**
 * `text` : une case déjà lue par `calcTextOf`. Un point, une construction, un
 * terme de suite, une définition ou une commande ne sont pas des valeurs : la
 * case le dit avec ses mots (« k doit être un nombre. »).
 */
export function readValue(
	text: string,
	engine: CalculsEngine,
	memory: NameMemory,
	angleUnit: AngleUnit
): ValueReading {
	// Le préréglage ne change que la phrase, que la case ne montre pas
	if (text.trim().startsWith('.') || elsewhereRefusal(text, memory, 'lycee') !== null) {
		return { kind: 'not-a-value' };
	}
	const preview = previewInput(lineSessionOf(engine, memory, angleUnit), text);
	if (preview.kind !== 'reponse') return { kind: 'not-a-value' };
	const result = preview.result;
	if (result.kind === 'refus') return { kind: 'refused', message: result.message };
	if (result.kind !== 'calcul') return { kind: 'not-a-value' };
	if (result.latex === undefined) {
		// Une erreur de lecture (`1+`) ou du registre (`1/0`) que la conduite recopie
		if (result.ast !== undefined) return { kind: 'not-a-value' };
		return { kind: 'refused', message: result.output.replace(CALCULATION_ERROR, '') || UNREADABLE };
	}
	return {
		kind: 'value',
		latex: result.latex,
		text: result.output,
		...(result.fullDecimal !== undefined && { fullDecimal: result.fullDecimal }),
		...(result.fullDecimalExact !== undefined && { fullDecimalExact: result.fullDecimalExact })
	};
}

/**
 * Ce qui se calcule ailleurs, ou que la calculatrice n'a pas, dit par elle
 * avant la conduite (phase 0 de B1, Q-B4), ou `null`.
 */
function elsewhereRefusal(
	text: string,
	memory: NameMemory,
	preset: Preset,
	sequences = false
): string | null {
	// `mediane(L)` : la conduite parle de la grille de l'Atelier, que la calculatrice n'a pas
	const grid = gridFunctionNameIn(text);
	if (grid === 'MEDIANE') return 'La médiane se calcule dans l’application Statistiques.';
	if (grid !== null && isStatistic(grid)) {
		return 'Les statistiques d’une liste se calculent dans l’application Statistiques.';
	}
	if (grid !== null) return `${grid} n’est pas une fonction de cette calculatrice.`;
	// `C(10 ; 3)` : une combinaison écrite comme sur d'autres calculatrices (K12a)
	const combination = COMBINATION_CALL.exec(text);
	if (combination !== null && PRESET_APPS[preset].includes('probabilites')) {
		return `Pour une combinaison, écris ${combination[2]} parmi ${combination[1]}.`;
	}
	// `milieu(A, B)`, `distance(A, B)`, `(1 ; 2)`, `A(1 ; 2)` : la géométrie n'est pas
	// dans la calculatrice (la conduite proposerait de nommer le point)
	if (
		constructionWordIn(text) !== null ||
		withoutMeasureCalls(text, 'text') !== text ||
		looksLikePoint(text) ||
		POINT_CALL.test(text)
	) {
		return POINTS_REFUSAL;
	}
	// `u_3` : un terme de suite, sauf une valeur gardée sous ce nom ; avec Suites,
	// celui d'une suite de la mémoire
	const term = SEQUENCE_TERM_CITED.exec(text)?.[0];
	if (term !== undefined && memory.get(term.replace(/[{}]/g, '')) === undefined) {
		if (!sequences) return sequencesRefusal(preset);
		const letter = term[0];
		if (memory.get(letter)?.kind !== 'sequence') {
			return undefinedSequence(letter);
		}
	}
	return null;
}

/**
 * Une ligne qui définit (K7) : la calculatrice refuse ce qu'elle ne garde pas,
 * demande avant de remplacer une fonction (décision 32, d'après l'aperçu de la
 * conduite), puis la conduite range ; pas prête (Q-K7-4), rien n'est gardé.
 */
function defineLine(
	session: LineSession,
	text: string,
	line: DefinitionLine,
	settings: CalculsSettings,
	replace: boolean
): CalculsOutcome {
	const { memory, preset, angleUnit, ans, apps } = settings;
	const sequences = sequencesOn(preset, apps);
	const refused = keepRefusal(memory, line, preset, sequences);
	if (refused !== null) return refusal(refused);

	const preview = previewInput(session, text);
	// La conduite y répond sans ranger (`f'(x) = 3x` refusé, une égalité jugée)
	if (preview.kind === 'reponse') return outcomeOf(preview.result, false, angleUnit, ans);
	if (preview.kind === 'ranger') return refusal(NOT_KEPT);

	const { plan } = preview;
	// Un genre que `keepRefusal` n'aurait pas vu : rien n'est rangé
	const kept =
		plan.kind === 'value' || plan.kind === 'function' || (sequences && plan.kind === 'sequence');
	if (!kept) return refusal(NOT_KEPT);
	const confirm = confirmOf(memory, plan, replace);
	if (confirm !== null) return confirm;

	const result = runInput(session, text);
	if (result.kind === 'refus') return refusal(result.message);
	if (result.kind !== 'definition') return outcomeOf(result, false, angleUnit, ans);
	const unready = undoUnready(memory, result.name, plan.existing);
	if (unready !== null) return refusal(unready);
	return {
		kind: 'stored',
		message: plan.existing === undefined ? 'Gardé dans la mémoire.' : 'Remplacé dans la mémoire.'
	};
}

/**
 * `u(0) = 5` tapé seul, u récurrente : son premier terme change (K10a), par la
 * conduite ; refusé, la phrase de la conduite.
 */
function firstTermLine(
	session: LineSession,
	text: string,
	angleUnit: AngleUnit,
	ans: string | null
): CalculsOutcome {
	const result = runInput(session, text);
	if (result.kind === 'refus') return refusal(result.message);
	if (result.kind !== 'definition') return outcomeOf(result, false, angleUnit, ans);
	return { kind: 'stored', message: 'Premier terme changé.' };
}

/**
 * Une grandeur (Q-B1) : l'approchée écrit son unité `\\unit{km}`, l'exacte
 * `\\mathrm{km}` ; écrite comme l'exacte, et seule quand elles se confondent
 * (`3 km`, pas « 3 km = 3 km », revue de B1).
 */
function withUnitsWritten(shown: ReturnType<typeof dressed>): ReturnType<typeof dressed> {
	if (shown.approx === undefined || !shown.approx.includes('\\unit{')) return shown;
	const approx = shown.approx.replace(/\\unit\{([^{}]*)\}/g, '\\mathrm{$1}');
	if (shown.relation === '=' && approx === shown.exact) return { exact: shown.exact };
	return { ...shown, approx };
}

/** La réponse de la conduite, habillée par la calculatrice (décision 14). */
function outcomeOf(
	result: CalcResult,
	isCommand: boolean,
	angleUnit: AngleUnit,
	ans: string | null
): CalculsOutcome {
	switch (result.kind) {
		case 'vide':
			return refusal('Tape un calcul.');
		case 'refus':
			return refusal(
				result.note === undefined ? result.message : `${result.message} ${result.note}`
			);
		case 'definition':
			// Une ligne lue autrement par la calculatrice : rien n'est gardé hors de `defineLine`
			return refusal(NOT_KEPT);
		case 'calcul':
		case 'commande':
			break;
	}
	const note = result.note === undefined ? {} : { note: result.note };
	if (result.latex === undefined) {
		// Un calcul sans résultat (ni LaTeX ni arbre) : une erreur de lecture (`2+`) ou du
		// registre (`1/0`) que la conduite recopie ; la phrase, en refus
		if (result.kind === 'calcul' && result.ast === undefined) {
			return refusal(result.output.replace(CALCULATION_ERROR, '') || UNREADABLE);
		}
		// Une loi (`binomiale`, `P(X ⩽ 4)`) : ses valeurs à 7 chiffres (Q-K12-1 (a))
		const quantities = result.kind === 'commande' ? result.quantities : undefined;
		const text =
			quantities === undefined ? result.output : dressLawLines(result.output, quantities);
		return { kind: 'answer', text: text || UNREADABLE, ans, ...note };
	}
	// Une commande : la réponse de la conduite, mot pour mot (D1, Q-B2) ; `Ans` ne change pas.
	// Les solutions de `résoudre` : leur approchée dessous (K9a, Q-K9-4)
	if (isCommand || result.kind === 'commande') {
		const quantities = result.kind === 'commande' ? result.quantities : undefined;
		const approx = solutionsApprox(result.latex, quantities);
		return { kind: 'answer', exact: result.latex, ...approx, ans, ...note };
	}
	// Un terme de récurrence qui n'est pas exact (`≈ 1,96157056080646`, K10-L2) :
	// l'approchée seule, à 7 chiffres
	const approximateOnly = result.latex.startsWith('\\approx');
	const answered: Answered = {
		...(!approximateOnly && { answer: result.latex }),
		...(result.fullDecimal !== undefined && { fullDecimal: result.fullDecimal }),
		...(result.fullDecimalExact !== undefined && { fullDecimalExact: result.fullDecimalExact })
	};
	const shown = withUnitsWritten(dressed(answered, angleUnit));
	if (shown.exact === undefined && shown.approx === undefined) {
		return { kind: 'answer', text: result.output || UNREADABLE, ans, ...note };
	}
	return { kind: 'answer', ...shown, ans: nextAns(answered, ans), ...note };
}
