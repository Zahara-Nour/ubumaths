/**
 * L'état de la calculatrice de la page publique, dans le navigateur
 * (décision 25 du chantier calculatrice : rien sur le serveur ; décision 9 :
 * elle rouvre là où l'élève l'a laissée).
 *
 * Un état par préréglage (Collège, Lycée) : son application ouverte, son
 * historique, son `Ans`. L'unité des angles n'est pas gardée : le lycée
 * démarre toujours en radians (décision 23).
 *
 * ⚠️ SÉCURITÉ : ce qui revient du `localStorage` est NON FIABLE. Zod, bornes,
 * et une formule n'est gardée que si elle passe la liste blanche de
 * `safe-latex.ts` (la vue la compose en `{@html}`). Abîmé, refusé ou plein :
 * état neuf ou rien d'écrit, sans message ni exception (K1-L4).
 *
 * @module calculator/storage
 */

import { z } from 'zod';
import { isSafeLatex } from '#lib/atelier/safe-latex.ts';
import { PRESET_APPS, PRESETS, type AppId, type Preset } from './presets';
import { MAX_NAME_LINE_LENGTH, MAX_NAMES } from './names';
import {
	EXPERIMENTS,
	MAX_FIELD_LENGTH,
	MAX_URN_COLORS,
	type Experiment,
	type HasardSettings
} from './hasard';
import { EMPTY_HOLE, MAX_CELL_LENGTH, MAX_ROWS, type StatRow } from './statistiques';
import { MAX_GIVEN_LENGTH, MAX_PAIRS, type PairedSettings } from './deux-variables';
import {
	LAW_KINDS,
	MAX_PROBABILITES_FIELD_LENGTH,
	MAX_TABLE_ROWS,
	type LawKind,
	type ProbabilitesSettings
} from './probabilites';
import { MAX_BOUND_LENGTH, MAX_SOLVE_LINES, type ResoudreSettings } from './resoudre';

// Types

/** Ce que l'écran montre d'une ligne : rien n'est recalculé à la relecture. */
export type StoredOutcome =
	| {
			readonly kind: 'answer';
			readonly exact?: string;
			readonly relation?: '=' | '≈';
			readonly approx?: string;
			readonly text?: string;
			readonly note?: string;
	  }
	| { readonly kind: 'stored'; readonly message: string }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'help'; readonly lines: readonly string[] };

export interface CalculsLine {
	/** La saisie, en LaTeX du champ (« reprendre le calcul » la remet) */
	readonly input: string;
	readonly outcome: StoredOutcome;
}

export interface PresetCalculator {
	/** L'application ouverte ; `null` : l'accueil */
	readonly app: AppId | null;
	/** De la plus ancienne à la plus récente */
	readonly lines: readonly CalculsLine[];
	readonly ans: string | null;
	/** Les réglages de Hasard (K4), tels que tapés ; absents : ceux de départ */
	readonly hasard?: HasardSettings;
	/** Les noms (K7, Q-K7-3), en lignes de texte relues par `restoreNames` ; absents : aucun */
	readonly names?: readonly string[];
	/** La grille de Statistiques (K11a-L1), telle que tapée ; absente : une grille vide */
	readonly statistiques?: readonly StatRow[];
	/** Statistiques à deux variables (K11b-N2, lycée), telles que tapées ; absentes : « Une variable » */
	readonly deuxVariables?: PairedSettings;
	/** Les cases de Probabilités (K12a), telles que tapées ; absentes : des cases vides */
	readonly probabilites?: ProbabilitesSettings;
	/** Résoudre (K9a, lycée) : ses résolutions et ses bornes ; absentes : rien de résolu */
	readonly resoudre?: ResoudreSettings;
}

export interface CalculatorState {
	readonly version: typeof STATE_VERSION;
	/** `null` : la première ouverture, le choix Collège / Lycée */
	readonly preset: Preset | null;
	readonly calculators: Readonly<Record<Preset, PresetCalculator>>;
}

/** Ce que lit et écrit l'état : `localStorage`, ou un double dans les tests. */
export type StateStorage = Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;

// Constantes

export const CALCULATOR_STORAGE_KEY = 'chiphre-calculatrice';
const STATE_VERSION = 1;

/** K1-L3 : 100 lignes, la plus ancienne s'en va. */
export const MAX_LINES = 100;
const MAX_LATEX_LENGTH = 4000;
const MAX_TEXT_LENGTH = 2000;
const MAX_HELP_LINES = 20;
/** Plus gros que ce qu'on écrit : forgé, on ne le lit même pas. */
const MAX_STORED_LENGTH = 2 * MAX_LINES * (3 * MAX_LATEX_LENGTH + 2 * MAX_TEXT_LENGTH);

const formula = z.string().max(MAX_LATEX_LENGTH).refine(isSafeLatex);
const text = z.string().max(MAX_TEXT_LENGTH);

const outcomeSchema = z.discriminatedUnion('kind', [
	z.strictObject({
		kind: z.literal('answer'),
		exact: formula.optional(),
		relation: z.enum(['=', '≈']).optional(),
		approx: formula.optional(),
		text: text.optional(),
		note: text.optional()
	}),
	z.strictObject({ kind: z.literal('stored'), message: text }),
	z.strictObject({ kind: z.literal('refusal'), message: text }),
	z.strictObject({ kind: z.literal('help'), lines: z.array(text).max(MAX_HELP_LINES) })
]);

const lineSchema = z.strictObject({ input: formula, outcome: outcomeSchema });

/** Les lignes triées une à une : une ligne abîmée tombe, les autres restent. */
const linesSchema = z.array(z.unknown()).transform((lines) =>
	lines
		.slice(-MAX_LINES)
		.map((line) => lineSchema.safeParse(line))
		.flatMap((parsed) => (parsed.success ? [parsed.data as CalculsLine] : []))
);

/** Des textes courts, affichés en texte (jamais en `{@html}`) : bornés, sans plus. */
const field = z.string().max(MAX_FIELD_LENGTH);

const hasardSchema = z.strictObject({
	low: field,
	high: field,
	experiment: z.enum(EXPERIMENTS as [Experiment, ...Experiment[]]),
	repetitions: field,
	urn: z.array(z.strictObject({ name: field, count: field })).max(MAX_URN_COLORS)
});

/**
 * Une case de la grille : rendue en `{@html}`, donc la liste blanche aussi
 * (vide permis). Un trou laissé vide (`\placeholder{}`) n'est pas affiché :
 * il ne fait pas tomber la grille (revue).
 */
const cell = z
	.string()
	.max(MAX_CELL_LENGTH)
	.refine((latex) => {
		const shown = latex.replace(EMPTY_HOLE, '');
		return shown.trim() === '' || isSafeLatex(shown);
	});

/** Une case de Probabilités : rendue en `{@html}`, liste blanche comme la grille (vide permis). */
const lawField = cell.pipe(z.string().max(MAX_PROBABILITES_FIELD_LENGTH));

const statRowSchema = z.strictObject({ value: cell, count: cell });

const statRowsSchema = z.array(statRowSchema).min(1).max(MAX_ROWS);

const pairedSchema = z.strictObject({
	open: z.boolean(),
	rows: z.array(statRowSchema).min(1).max(MAX_PAIRS),
	axis: z.enum(['x', 'y']),
	// Abîmée : la case seule se vide, la grille x | y reste (revue de K11b)
	given: cell.pipe(z.string().max(MAX_GIVEN_LENGTH)).catch('')
});

const probabilitesSchema = z.strictObject({
	law: z.enum(LAW_KINDS as [LawKind, ...LawKind[]]),
	// La grille de la loi d'un tableau (K12b) ; abîmée : une grille vide, les cases restent
	rows: z.array(statRowSchema).min(1).max(MAX_TABLE_ROWS).optional().catch(undefined),
	n: lawField,
	p: lawField,
	question: lawField,
	threshold: lawField
});

/** Une borne de Résoudre : rendue en `{@html}`, liste blanche comme une case (vide permis). */
const bound = cell.pipe(z.string().max(MAX_BOUND_LENGTH)).catch('');

const resoudreSchema = z.strictObject({
	lines: linesSchema.transform((lines) => lines.slice(-MAX_SOLVE_LINES)),
	from: bound,
	to: bound
});

function calculatorSchema(preset: Preset) {
	return z.object({
		app: z
			.enum(PRESET_APPS[preset] as [AppId, ...AppId[]])
			.nullable()
			.catch(null),
		lines: linesSchema,
		ans: formula.nullable().catch(null),
		// Abîmés : ceux de départ, le reste de l'état est gardé
		hasard: hasardSchema.optional().catch(undefined),
		// Relus par le geste de la mémoire (`restoreNames`) : une ligne refusée y tombe
		names: z.array(z.string().max(MAX_NAME_LINE_LENGTH)).max(MAX_NAMES).optional().catch(undefined),
		// Abîmée : une grille vide, le reste de l'état est gardé
		statistiques: statRowsSchema.optional().catch(undefined),
		// Deux variables (lycée seulement, décision 11) ; abîmées : « Une variable », grille vide
		deuxVariables:
			preset === 'lycee'
				? pairedSchema.optional().catch(undefined)
				: z.undefined().catch(undefined),
		// Abîmées : des cases vides, le reste de l'état est gardé
		probabilites: probabilitesSchema.optional().catch(undefined),
		// Résoudre (lycée seulement, décision 11) ; abîmé : rien de résolu
		resoudre:
			preset === 'lycee'
				? resoudreSchema.optional().catch(undefined)
				: z.undefined().catch(undefined)
	});
}

const stateSchema = z.object({
	version: z.literal(STATE_VERSION),
	preset: z.enum(PRESETS as [Preset, ...Preset[]]).nullable(),
	calculators: z.object({ college: calculatorSchema('college'), lycee: calculatorSchema('lycee') })
});

// Fonctions

export function emptyState(): CalculatorState {
	const empty: PresetCalculator = { app: null, lines: [], ans: null };
	return { version: STATE_VERSION, preset: null, calculators: { college: empty, lycee: empty } };
}

/** Relire l'état rangé. Abîmé, illisible, refusé : état neuf, jamais d'exception. */
export function loadState(storage: StateStorage | null): CalculatorState {
	try {
		const raw = storage?.getItem(CALCULATOR_STORAGE_KEY) ?? null;
		if (raw === null || raw.length > MAX_STORED_LENGTH) return emptyState();
		const parsed = stateSchema.safeParse(JSON.parse(raw));
		return parsed.success ? (parsed.data as CalculatorState) : emptyState();
	} catch {
		return emptyState();
	}
}

/** Ranger l'état. Refusé ou plein : rien d'écrit, en silence (K1-L4). */
export function saveState(state: CalculatorState, storage: StateStorage | null): void {
	try {
		storage?.setItem(CALCULATOR_STORAGE_KEY, JSON.stringify(state));
	} catch {
		// Navigation privée, stockage plein : la calculatrice marche sans rouvrir son état
	}
}

function withCalculator(
	state: CalculatorState,
	preset: Preset,
	change: (calculator: PresetCalculator) => PresetCalculator
): CalculatorState {
	return {
		...state,
		calculators: { ...state.calculators, [preset]: change(state.calculators[preset]) }
	};
}

/** Une ligne de plus (la plus ancienne s'en va au-delà de 100), et `Ans` après elle. */
export function addLine(
	state: CalculatorState,
	preset: Preset,
	line: CalculsLine,
	ans: string | null
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({
		...calculator,
		lines: [...calculator.lines, line].slice(-MAX_LINES),
		ans
	}));
}

/** « Tout effacer » : l'historique et `Ans`. */
export function clearLines(state: CalculatorState, preset: Preset): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, lines: [], ans: null }));
}

/** L'application ouverte (`null` : l'accueil). */
export function openApp(
	state: CalculatorState,
	preset: Preset,
	app: AppId | null
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, app }));
}

/** Les réglages de Hasard (K4), à rouvrir tels quels. */
export function setHasard(
	state: CalculatorState,
	preset: Preset,
	hasard: HasardSettings
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, hasard }));
}

/** La grille de Statistiques (K11a-L1), après chaque case tapée. */
export function setStatistiques(
	state: CalculatorState,
	preset: Preset,
	statistiques: readonly StatRow[]
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, statistiques }));
}

/** Statistiques à deux variables (K11b-N2), après chaque case tapée ou bascule. */
export function setDeuxVariables(
	state: CalculatorState,
	preset: Preset,
	deuxVariables: PairedSettings
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, deuxVariables }));
}

/** Les cases de Probabilités (K12a), après chaque case tapée. */
export function setProbabilites(
	state: CalculatorState,
	preset: Preset,
	probabilites: ProbabilitesSettings
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, probabilites }));
}

/** Résoudre (K9a), après chaque résolution ou borne tapée. */
export function setResoudre(
	state: CalculatorState,
	preset: Preset,
	resoudre: ResoudreSettings
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, resoudre }));
}

/** Les noms (K7), après chaque geste de la mémoire. */
export function setNames(
	state: CalculatorState,
	preset: Preset,
	names: readonly string[]
): CalculatorState {
	return withCalculator(state, preset, (calculator) => ({ ...calculator, names }));
}
