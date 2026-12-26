/**
 * Le clavier virtuel de la calculatrice (K2 du chantier calculatrice,
 * décisions 27 à 29 et 31 ; maquettes C, C collège, C Outils, Ordinateur (b)).
 *
 * - Le **pavé fixe** (4 × 6) : à la même place dans toutes les applications,
 *   au collège comme au lycée ; seule la touche de l'application change.
 * - Le **bloc de l'application** : 12 touches propres à l'application ouverte,
 *   chacune avec ce qu'on tape au clavier pour l'obtenir (ordinateur).
 * - **« Outils »** : une liste par familles, sans onglets.
 *
 * Aucune touche cachée : ni appui long, ni « 2nde » (décision 29). Le LaTeX
 * inséré suit la syntaxe de `MathfieldElement.insert` : `#0` = le curseur,
 * `#?` = une case vide, `#@` = ce qui précède le curseur.
 *
 * @module calculator/keyboard
 */

import type { AppId, Preset } from './presets';
import type { CalculsLine } from './storage';

// Types

/** Un geste du champ MathLive (`executeCommand`). */
export type FieldCommand =
	'deleteBackward' | 'moveToPreviousChar' | 'moveToNextChar' | 'moveToNextPlaceholder';

export type KeyAction =
	| { readonly kind: 'insert'; readonly latex: string }
	| { readonly kind: 'command'; readonly command: FieldCommand }
	| { readonly kind: 'submit' }
	| { readonly kind: 'tools' }
	/** Une commande en mots : son modèle à trous (`résoudre ▢ = ▢`) */
	| { readonly kind: 'template'; readonly french: string }
	/** Une touche des tableaux (Statistiques, K11a) : case suivante, ligne suivante, effacer la ligne */
	| { readonly kind: 'grid'; readonly move: GridMoveKind };

export type GridMoveKind = 'next-cell' | 'next-row' | 'clear-row';

export interface CalculatorKey {
	/** Ce qui est écrit sur la touche */
	readonly label: string;
	/** Ce que lit un lecteur d'écran */
	readonly name: string;
	readonly action: KeyAction;
	/** Ordinateur : ce qu'on tape au clavier pour l'obtenir (décision 31) */
	readonly shortcut?: string;
	/** Deux colonnes (↵, les touches de la grille) */
	readonly wide?: boolean;
	/** La touche de l'application, marquée d'une couleur */
	readonly accent?: boolean;
}

export interface ToolFamily {
	readonly title: string;
	readonly keys: readonly CalculatorKey[];
}

// Constantes

function insert(label: string, latex: string, name = label, shortcut?: string): CalculatorKey {
	return { label, name, action: { kind: 'insert', latex }, ...(shortcut ? { shortcut } : {}) };
}

/** Une fonction : ses parenthèses, le curseur dedans. */
function fn(label: string, command: string, name: string, shortcut: string): CalculatorKey {
	return insert(label, `\\${command}\\left(#0\\right)`, name, shortcut);
}

const SQUARE = insert('x²', '#@^2', 'Au carré', '^2');
const CUBE = insert('x³', '#@^3', 'Au cube', '^3');
const POWER = insert('▢^▢', '#@^{#?}', 'Puissance', '^');
const SQRT = insert('√▢', '\\sqrt{#0}', 'Racine carrée', 'sqrt');
const PI = insert('π', '\\pi', 'Pi', 'pi');
const TOOLS: CalculatorKey = { label: 'Outils', name: 'Outils', action: { kind: 'tools' } };

const COS = fn('cos', 'cos', 'Cosinus', 'cos');
const SIN = fn('sin', 'sin', 'Sinus', 'sin');
const TAN = fn('tan', 'tan', 'Tangente', 'tan');
const ARCCOS = fn('cos⁻¹', 'arccos', 'Arc cosinus', 'arccos');
const ARCSIN = fn('sin⁻¹', 'arcsin', 'Arc sinus', 'arcsin');
const ARCTAN = fn('tan⁻¹', 'arctan', 'Arc tangente', 'arctan');

/** Le bloc de Calculs (décision 27) : maquettes C (lycée) et C collège. */
const APP_BLOCKS: Readonly<Record<Preset, readonly CalculatorKey[]>> = {
	lycee: [
		SQRT,
		SQUARE,
		POWER,
		insert('|x|', '\\left|#0\\right|', 'Valeur absolue', 'abs'),
		PI,
		insert('e', 'e', 'e, le nombre d’Euler', 'e'),
		SIN,
		COS,
		TAN,
		fn('ln', 'ln', 'Logarithme népérien', 'ln'),
		insert('eˣ', 'e^{#0}', 'Exponentielle', 'e^'),
		TOOLS
	],
	college: [SQRT, SQUARE, CUBE, POWER, PI, TOOLS, COS, SIN, TAN, ARCCOS, ARCSIN, ARCTAN]
};

const DIGIT = (digit: string) => insert(digit, digit);

/**
 * La touche de l'application en Calculs (décision 27) : x au lycée ; « ÷ reste »
 * au collège, qui apporte `diviser ▢ par ▢` (K6). x reste dans « Outils › Lettres ».
 */
const APP_KEYS: Readonly<Record<Preset, CalculatorKey>> = {
	lycee: { ...insert('x', 'x', 'La lettre x'), accent: true },
	college: {
		label: '÷ reste',
		name: 'Division euclidienne',
		action: { kind: 'template', french: 'diviser' },
		accent: true
	}
};

/** « Case → » : la touche ⇥ du pavé dans les tableaux, et celle du bloc (décision 27). */
const NEXT_CELL: CalculatorKey = {
	label: 'Case →',
	name: 'Case à droite',
	action: { kind: 'grid', move: 'next-cell' },
	shortcut: 'Tab'
};

/** Le bloc de Statistiques (décision 27) : les trois touches de la grille. */
const STATISTICS_BLOCK: readonly CalculatorKey[] = [
	{
		label: 'Ligne suivante',
		name: 'Ligne suivante',
		action: { kind: 'grid', move: 'next-row' },
		shortcut: 'Maj ↵',
		wide: true
	},
	{ ...NEXT_CELL, wide: true },
	{
		label: 'Effacer la ligne',
		name: 'Effacer la ligne',
		action: { kind: 'grid', move: 'clear-row' },
		wide: true
	}
];

/**
 * Le bloc de Résoudre (Q-K9-5, validé le 2026-12-06) : les signes, puis ce
 * qu'on résout au lycée ; sin, tan, |x|, e et ▢^▢ dans « Outils ».
 */
const SOLVE_BLOCK: readonly CalculatorKey[] = [
	insert('=', '=', 'Égal', '='),
	insert('<', '<', 'Inférieur à', '<'),
	insert('>', '>', 'Supérieur à', '>'),
	insert('≤', '\\le', 'Inférieur ou égal à', '<='),
	insert('≥', '\\ge', 'Supérieur ou égal à', '>='),
	SQRT,
	SQUARE,
	fn('ln', 'ln', 'Logarithme népérien', 'ln'),
	insert('eˣ', 'e^{#0}', 'Exponentielle', 'e^'),
	COS,
	PI,
	TOOLS
];

/** Le terme de rang n d'une suite : `u(n)`, comme on l'écrit dans la relation. */
function term(letter: string): CalculatorKey {
	return insert(`${letter}(n)`, `${letter}\\left(n\\right)`, `${letter} de n`);
}

/**
 * Le bloc de Suites (Q-K10-8, validé le 2026-12-06) : les termes, « avec »
 * (le premier terme tapé dans Calculs), puis ce qu'écrit une relation ; n est
 * la touche de l'application, au pavé fixe.
 */
const SEQUENCES_BLOCK: readonly CalculatorKey[] = [
	term('u'),
	term('v'),
	term('w'),
	insert('avec', '\\text{ avec }', 'avec, puis le premier terme', 'avec'),
	SQRT,
	SQUARE,
	POWER,
	fn('ln', 'ln', 'Logarithme népérien', 'ln'),
	insert('eˣ', 'e^{#0}', 'Exponentielle', 'e^'),
	PI,
	insert('<', '<', 'Inférieur à', '<'),
	TOOLS
];

/** La touche de l'application dans Suites : n, le rang (décision 27). */
const RANK_KEY: CalculatorKey = { ...insert('n', 'n', 'La lettre n, le rang'), accent: true };

/** La touche de l'application dans les tableaux : ⇥ (décision 27). */
const TABLE_KEY: CalculatorKey = { ...NEXT_CELL, label: '⇥', accent: true };

/**
 * Les raccourcis que le bloc affiche et que MathLive n'a pas (décision 31) :
 * `abs` → la valeur absolue, le curseur dedans.
 */
export const CALCULATOR_SHORTCUTS: Readonly<Record<string, string>> = {
	abs: '\\left|#?\\right|'
};

// Fonctions

/**
 * Le pavé fixe (décision 27), rangée par rangée : 7 8 9 ( ) ⌫ · 4 5 6 × ÷ ▢/▢ ·
 * 1 2 3 + − x · 0 , ×10ⁿ Ans ↵. La touche de l'application : ⇥ dans
 * Statistiques, n dans Suites, sinon celle de Calculs.
 */
export function fixedPad(preset: Preset, app: AppId = 'calculs'): CalculatorKey[] {
	return [
		...['7', '8', '9'].map(DIGIT),
		insert('(', '(', 'Parenthèse ouvrante'),
		insert(')', ')', 'Parenthèse fermante'),
		{ label: '⌫', name: 'Effacer', action: { kind: 'command', command: 'deleteBackward' } },
		...['4', '5', '6'].map(DIGIT),
		insert('×', '\\times', 'Fois'),
		insert('÷', '\\div', 'Divisé par'),
		insert('▢/▢', '\\frac{#@}{#?}', 'Fraction'),
		...['1', '2', '3'].map(DIGIT),
		insert('+', '+', 'Plus'),
		// Une seule touche « − » : le moins se lit d'après sa place (décision 12)
		insert('−', '-', 'Moins'),
		app === 'statistiques' ? TABLE_KEY : app === 'suites' ? RANK_KEY : APP_KEYS[preset],
		DIGIT('0'),
		insert(',', '{,}', 'Virgule'),
		insert('×10ⁿ', '\\times10^{#0}', 'Fois dix puissance'),
		insert('Ans', '\\mathrm{Ans}', 'Ans, la dernière réponse'),
		{ label: '↵', name: 'Calculer', action: { kind: 'submit' }, wide: true }
	];
}

/**
 * Les touches du bloc de l'application : celles de Calculs (12, selon le
 * préréglage), de Statistiques, de Résoudre ou de Suites.
 */
export function appBlock(preset: Preset, app: AppId = 'calculs'): readonly CalculatorKey[] {
	if (app === 'statistiques') return STATISTICS_BLOCK;
	if (app === 'resoudre') return SOLVE_BLOCK;
	if (app === 'suites') return SEQUENCES_BLOCK;
	return APP_BLOCKS[preset];
}

/**
 * « Outils » (décision 29) : ce qui n'a pas sa place dans le bloc, écrit en
 * clair. `commands` : les commandes acceptées dans ce préréglage, dans leur
 * ordre (`acceptedCommands`).
 */
export function toolFamilies(
	preset: Preset,
	commands: readonly string[],
	app: AppId = 'calculs'
): ToolFamily[] {
	const trigonometry = preset === 'lycee' ? [ARCSIN, ARCCOS, ARCTAN] : ([] as CalculatorKey[]);
	// Résoudre : ce que son bloc n'a pas (Q-K9-5)
	const solving: ToolFamily[] =
		app === 'resoudre'
			? [
					{
						title: 'Résoudre',
						keys: [
							SIN,
							TAN,
							insert('|x|', '\\left|#0\\right|', 'Valeur absolue', 'abs'),
							insert('e', 'e', 'e, le nombre d’Euler', 'e'),
							POWER
						]
					}
				]
			: [];
	const powers = [
		...(preset === 'lycee' ? [CUBE] : []),
		insert('x⁻¹', '#@^{-1}', 'Inverse'),
		// Racine n-ième : refusée au collège (décision 13)
		...(preset === 'lycee' ? [insert('ⁿ√▢', '\\sqrt[#?]{#?}', 'Racine n-ième')] : [])
	];
	return [
		...solving,
		{
			title: 'Commandes',
			keys: commands.map((french) => ({
				label: french,
				name: french,
				action: { kind: 'template', french }
			}))
		},
		{
			title: 'Comparer',
			keys: [
				insert('=', '=', 'Égal'),
				insert('≠', '\\ne', 'Différent de'),
				insert('<', '<', 'Inférieur à'),
				insert('≤', '\\le', 'Inférieur ou égal à'),
				insert('>', '>', 'Supérieur à'),
				insert('≥', '\\ge', 'Supérieur ou égal à')
			]
		},
		{ title: 'Trigonométrie', keys: [...trigonometry, insert('°', '\\degree', 'Degré')] },
		{ title: 'Puissances et racines', keys: powers },
		// n! et k parmi n (décision 19) : au lycée, rangées ici pour Calculs (Q-K12-3 (a))
		...(preset === 'lycee'
			? [
					{
						title: 'Probabilités',
						keys: [
							insert('n!', '!', 'Factorielle'),
							insert('k parmi n', '\\binom{#?}{#?}', 'k parmi n'),
							// X ~ B(10 ; 0,5) : déclarer une loi (outil 117), avec les lois
							...(commands.includes('binomiale') ? [insert('~', '\\sim', 'Suit la loi')] : [])
						]
					}
				]
			: []),
		{
			title: 'Lettres',
			keys: ['x', 'y', 'a', 'b', 'k', 'n', 't'].map((letter) =>
				insert(letter, letter, `La lettre ${letter}`)
			)
		}
	];
}

/**
 * La ligne refusée est déjà la dernière de l'historique : Entrée répétée ne
 * la remet pas (revue de Q11 ; la saisie refusée reste dans le champ).
 */
export function isRepeatedRefusal(lines: readonly CalculsLine[], line: CalculsLine): boolean {
	const last = lines.at(-1);
	return (
		line.outcome.kind === 'refusal' &&
		last !== undefined &&
		last.input === line.input &&
		last.outcome.kind === 'refusal'
	);
}
