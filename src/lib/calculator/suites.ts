/**
 * L'application Suites de la calculatrice (K10a du chantier calculatrice,
 * décision 18 ; phase 0 de K10 validée par David le 2026-12-06).
 *
 * Les suites sont celles de la mémoire des noms (Q-K10-2 (a)) : u tapée dans
 * Calculs (`u(n+1) = 0,5u(n) + 3 avec u(0) = 3`) est dans Suites, et une
 * suite définie ici sert à `u(5)` dans Calculs. Une suite se range par la
 * ligne même de Calculs (`runCalculsLine`) : mêmes refus, même « Remplacer u ? »
 * (décision 32, K10-N5), premier terme obligatoire (Q-K10-3).
 *
 * Rien n'est calculé ici (D1) : le tableau des termes est celui de `.tabulate`
 * du registre (`tableau.ts`), et le nuage reprend ses cases (n ; u(n)), sans
 * second calcul. Pas de limite ni de sens de variation automatiques
 * (décision 18 : ce serait l'exercice).
 *
 * @module calculator/suites
 */

import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import { fieldLatexOf } from '#lib/atelier/mathfield.ts';
import { runCalculsLine, type CalculsEngine, type CalculsOutcome } from './calculs';
import { MAX_SEQUENCES, nameChipsOf, type NameMemory } from './names';
import { runTable, type TableOutcome } from './tableau';
import { questionContext } from './fonctions';
import type { AppId, Preset } from './presets';
import type { Viewport } from '#lib/grapheur/types.ts';

// Types

export type SequenceMode = 'explicit' | 'recurrence';

/** Une suite de la mémoire, telle que la liste la montre. */
export interface SequenceEntry {
	readonly name: string;
	/** `u\left(n+1\right) = … ;\ u\left(0\right) = 3`, comme la bande « Mémoire » */
	readonly latex: string;
	readonly mode: SequenceMode;
	/** Le rang du premier terme (u₀ ou u₁) */
	readonly firstIndex: number;
}

/** Ce que l'élève remplit pour définir une suite (Q-K10-7 (a)). Les cases : du LaTeX. */
export interface SequenceDraft {
	readonly name: string;
	readonly mode: SequenceMode;
	readonly firstIndex: 0 | 1;
	/** `2n+1` (formule) ou `0{,}5u\left(n\right)+3` (récurrence) */
	readonly formula: string;
	/** Le premier terme d'une récurrence (ignoré pour une formule) */
	readonly firstTerm: string;
}

export interface SequenceSettings {
	readonly engine: CalculsEngine;
	readonly memory: NameMemory;
	readonly angleUnit: AngleUnit;
	readonly preset: Preset;
	readonly apps?: readonly AppId[];
	/** « Remplacer u » choisi (décision 32) */
	readonly replace?: boolean;
}

export type SequenceDefinition =
	| { readonly kind: 'stored' }
	| { readonly kind: 'confirm'; readonly name: string; readonly current: string }
	| { readonly kind: 'refusal'; readonly message: string };

/** Les cases Début / Fin du tableau des termes (pas 1) : le LaTeX tapé, `''` = défaut. */
export interface RankBounds {
	readonly from: string;
	readonly to: string;
}

/**
 * La réponse d'une case Seuil ou Somme (K10b) : rien tant qu'elle est vide, la
 * réponse de la ligne de Calculs, ou son refus.
 */
export type SequenceToolOutcome =
	| { readonly kind: 'none' }
	| Extract<CalculsOutcome, { kind: 'answer' }>
	| { readonly kind: 'refusal'; readonly message: string };

/** La case Somme : la suite, et ses rangs De / À (LaTeX, `''` = défaut). */
export interface SumRequest {
	readonly name: string;
	readonly bounds: RankBounds;
}

/** Les points d'une suite dans le nuage : (n ; u(n)) des cases qui ont une valeur. */
export interface SequenceCloud {
	readonly name: string;
	readonly points: readonly { readonly n: number; readonly value: number }[];
}

// Constantes

/** Les lettres que propose « + Suite » (décision 18 : u, v, w). */
export const SEQUENCE_LETTERS = ['u', 'v', 'w'] as const;

/** Sans Fin tapée : dix rangs après le début, comme le registre (`sequenceDefaults`). */
const DEFAULT_SPAN = 10;

/** Un rang tapé : un entier positif ou nul, écrit en chiffres. */
const RANK = /^\d{1,4}$/;

/**
 * « avec » dans la relation (touche du pavé ou tapé en lettres, entre espaces
 * fines `\,avec\,` au clavier), puis le premier terme : `2v(n)\text{ avec }v(0)=2`
 * (V230). Groupe 1 : la relation ; groupe 2 :
 * la lettre ; groupe 3 : le rang ; groupe 4 : le premier terme.
 */
const RELATION_WITH_FIRST_TERM =
	/^(.*?)(?:\s|\\[,;: ])*(?:\\text\{\s*avec\s*\}|(?<![A-Za-z])avec)(?:\s|\\[,;: ])*([uvw])\s*(?:\\left)?\(\s*([01])\s*(?:\\right)?\)\s*=\s*(.+)$/;

/** `v(n+1) =` tapé devant la relation, que la saisie écrit déjà. */
const RELATION_HEAD = /^\s*([uvw])\s*(?:\\left)?\(\s*n\s*\+\s*1\s*(?:\\right)?\)\s*=\s*/;

// Fonctions

/** Les suites de la mémoire, dans l'ordre où elles ont été créées. */
export function sequencesOf(memory: NameMemory): SequenceEntry[] {
	const chips = new Map(nameChipsOf(memory).map((chip) => [chip.name, chip.latex]));
	const entries: SequenceEntry[] = [];
	for (const object of memory.objects) {
		if (object.kind !== 'sequence') continue;
		const latex = chips.get(object.name);
		// Pas prête (elle ne l'est jamais longtemps, Q-K7-4) : pas dans la liste
		if (latex === undefined) continue;
		entries.push({
			name: object.name,
			latex,
			mode: object.mode,
			firstIndex: object.firstIndex
		});
	}
	return entries;
}

/** La lettre de « + Suite » : u, v ou w libre, ou `null` (trois suites, ou lettres prises). */
export function nextSequenceName(memory: NameMemory): string | null {
	if (sequencesOf(memory).length >= MAX_SEQUENCES) return null;
	return SEQUENCE_LETTERS.find((letter) => memory.get(letter) === undefined) ?? null;
}

/** Une suite à modifier : ses cases, remplies d'après la mémoire ; `null` si `name` n'en est pas une. */
export function draftOf(memory: NameMemory, name: string): SequenceDraft | null {
	const object = memory.get(name);
	if (object === undefined || object.kind !== 'sequence') return null;
	return {
		name,
		mode: object.mode,
		firstIndex: object.firstIndex === 1 ? 1 : 0,
		formula: fieldLatexOf(object, memory.functionNames),
		firstTerm:
			object.mode === 'recurrence'
				? fieldLatexOf({ ...object, definition: object.firstTerm }, memory.functionNames)
				: ''
	};
}

/** Une suite neuve : récurrence de premier terme u₀, cases vides. */
export function emptyDraft(name: string): SequenceDraft {
	return { name, mode: 'recurrence', firstIndex: 0, formula: '', firstTerm: '' };
}

/**
 * La ligne de Calculs qui définit la suite : `u\left(n\right)=…`, ou
 * `u\left(n+1\right)=…\text{ avec }u\left(0\right)=…`.
 */
export function definitionLatex(draft: SequenceDraft): string {
	const { name, formula } = draft;
	if (draft.mode === 'explicit') return `${name}\\left(n\\right)=${formula}`;
	return `${name}\\left(n+1\\right)=${formula}\\text{ avec }${name}\\left(${draft.firstIndex}\\right)=${draft.firstTerm}`;
}

/**
 * Une relation tapée avec son premier terme, `2v(n) avec v(0) = 2` (V230, Q-S-1
 * (a)) : le brouillon complet, rangé sans redemander le premier terme ; `null`
 * pour une relation seule, ou dont le « avec » cite une autre suite.
 */
export function withFirstTerm(draft: SequenceDraft, typed: string): SequenceDraft | null {
	if (draft.mode !== 'recurrence') return null;
	const match = RELATION_WITH_FIRST_TERM.exec(typed.trim());
	if (match === null || match[2] !== draft.name) return null;
	const head = RELATION_HEAD.exec(match[1]);
	if (head !== null && head[1] !== draft.name) return null;
	const formula = head === null ? match[1] : match[1].slice(head[0].length);
	return { ...draft, formula, firstIndex: match[3] === '1' ? 1 : 0, firstTerm: match[4].trim() };
}

/** Ranger la suite par la ligne de Calculs ; ce que l'écran en dit. */
export function defineSequence(
	draft: SequenceDraft,
	settings: SequenceSettings
): SequenceDefinition {
	if (draft.formula.trim() === '') {
		return {
			kind: 'refusal',
			message:
				draft.mode === 'explicit'
					? `Tape la formule de ${draft.name}(n).`
					: `Tape la relation de ${draft.name}(n+1).`
		};
	}
	if (draft.mode === 'recurrence' && draft.firstTerm.trim() === '') {
		return {
			kind: 'refusal',
			message: `Tape le premier terme ${draft.name}(${draft.firstIndex}).`
		};
	}
	const outcome = runCalculsLine(definitionLatex(draft), {
		engine: settings.engine,
		preset: settings.preset,
		memory: settings.memory,
		angleUnit: settings.angleUnit,
		ans: null,
		...(settings.apps !== undefined && { apps: settings.apps }),
		...(settings.replace === true && { replace: true })
	});
	if (outcome.kind === 'stored') return { kind: 'stored' };
	if (outcome.kind === 'confirm') return outcome;
	if (outcome.kind === 'refusal') return outcome;
	// Une réponse au lieu d'une définition (une égalité jugée) : la ligne ne définit pas
	return { kind: 'refusal', message: `Cette ligne ne définit pas la suite ${draft.name}.` };
}

/** Une case Début / Fin lue : un entier tapé, ou le refus. */
function rankOf(latex: string, label: string): number | { refused: string } {
	const typed = latex.replace(/\s/g, '');
	if (!RANK.test(typed)) return { refused: `${label} : un rang entier, comme 0 ou 10.` };
	return Number(typed);
}

/**
 * Le premier rang que le registre tabule pour `name` (`u(n) = 1/n` part de 1),
 * ou `null` s'il refuse : sa phrase viendra avec le tableau.
 */
function firstRankOf(
	name: string,
	settings: Pick<SequenceSettings, 'engine' | 'memory' | 'angleUnit'>
): number | null {
	const context = questionContext(settings.memory, settings.angleUnit);
	const defaults = settings.engine.registry.executeTyped(`.tabulate ${name}`, context);
	const from = Number(defaults.tabulation?.from);
	return defaults.success && Number.isInteger(from) ? from : null;
}

/**
 * Le tableau des termes des suites `names` (celles dont l'œil est ouvert), de
 * Début à Fin, pas 1 (Q-K10-7 (a)). Début vide : le plus grand des premiers
 * rangs que le registre tabule ; Fin vide : Début + 10.
 */
export function runSequenceTable(
	names: readonly string[],
	bounds: RankBounds,
	settings: Pick<SequenceSettings, 'engine' | 'memory' | 'angleUnit'>
): TableOutcome {
	if (names.length === 0) return { kind: 'empty' };
	const firstRanks = names.map((name) => firstRankOf(name, settings) ?? 0);
	let from = Math.max(0, ...firstRanks);
	if (bounds.from.trim() !== '') {
		const read = rankOf(bounds.from, 'Début');
		if (typeof read !== 'number') return { kind: 'refusal', message: read.refused };
		from = read;
	}
	let to = from + DEFAULT_SPAN;
	if (bounds.to.trim() !== '') {
		const read = rankOf(bounds.to, 'Fin');
		if (typeof read !== 'number') return { kind: 'refusal', message: read.refused };
		to = read;
	}
	return runTable(names, { from: String(from), to: String(to), step: '' }, settings);
}

/** La ligne de Calculs, et sa réponse ramenée à ce que montre une case de Suites. */
function toolOutcome(line: string, settings: SequenceSettings): SequenceToolOutcome {
	const outcome = runCalculsLine(line, {
		engine: settings.engine,
		preset: settings.preset,
		memory: settings.memory,
		angleUnit: settings.angleUnit,
		ans: null,
		...(settings.apps !== undefined && { apps: settings.apps })
	});
	if (outcome.kind === 'answer' || outcome.kind === 'refusal') return outcome;
	return { kind: 'refusal', message: 'Cette ligne ne se calcule pas ici.' };
}

/**
 * La case Seuil (K10b, Q-K10-5 (a)) : `u(n) < 0,01` tapée, le premier rang n où
 * elle est vraie, par la ligne `seuil …` de Calculs (mêmes refus).
 */
export function runThreshold(condition: string, settings: SequenceSettings): SequenceToolOutcome {
	if (condition.trim() === '') return { kind: 'none' };
	return toolOutcome(`seuil ${condition}`, settings);
}

/** Les rangs De / À d'une somme sans rien tapé : le premier rang de la suite, dix de plus. */
export function sumDefaults(
	name: string,
	settings: Pick<SequenceSettings, 'engine' | 'memory' | 'angleUnit'>
): RankBounds {
	const from = firstRankOf(name, settings) ?? 0;
	return { from: String(from), to: String(from + DEFAULT_SPAN) };
}

/**
 * Les rangs De / À que montre la case Somme, lus comme `runSum` les lit : À vide
 * suit De (dix rangs après) quand De est un rang, sinon le défaut.
 */
export function sumBoundsShown(
	request: SumRequest | null,
	settings: Pick<SequenceSettings, 'engine' | 'memory' | 'angleUnit'>
): RankBounds {
	if (request === null) return { from: '', to: '' };
	const { name, bounds } = request;
	const defaults = sumDefaults(name, settings);
	const from = bounds.from.trim() === '' ? null : rankOf(bounds.from, 'De');
	const to =
		bounds.to.trim() !== ''
			? bounds.to
			: typeof from === 'number'
				? String(from + DEFAULT_SPAN)
				: defaults.to;
	return { from: bounds.from.trim() === '' ? defaults.from : bounds.from, to };
}

/**
 * La case Somme (K10b, Q-K10-6 (a)) : u(De) + … + u(À), par la ligne `somme …`
 * de Calculs. De vide : le premier rang de la suite ; À vide : De + 10, comme
 * le tableau.
 */
export function runSum(
	request: SumRequest | null,
	settings: SequenceSettings
): SequenceToolOutcome {
	if (request === null) return { kind: 'none' };
	const { name, bounds } = request;
	let from = Number(sumDefaults(name, settings).from);
	if (bounds.from.trim() !== '') {
		const read = rankOf(bounds.from, 'De');
		if (typeof read !== 'number') return { kind: 'refusal', message: read.refused };
		from = read;
	}
	let to = from + DEFAULT_SPAN;
	if (bounds.to.trim() !== '') {
		const read = rankOf(bounds.to, 'À');
		if (typeof read !== 'number') return { kind: 'refusal', message: read.refused };
		to = read;
	}
	return toolOutcome(`somme ${name} de ${from} à ${to}`, settings);
}

/** Le nuage : les cases du tableau qui ont une valeur, suite par suite. */
export function cloudsOf(table: TableOutcome | null): SequenceCloud[] {
	if (table?.kind !== 'table') return [];
	return table.columns.map((name, column) => ({
		name,
		points: table.rows.flatMap((row) => {
			const image = row.images[column];
			const n = Number(row.x);
			if (image?.kind !== 'value' || !Number.isFinite(n) || !Number.isFinite(image.value)) {
				return [];
			}
			return [{ n, value: image.value }];
		})
	}));
}

/**
 * La fenêtre du nuage : tous ses points, un rang de marge à gauche et à
 * droite, un dixième de la hauteur en haut et en bas ; `null` sans point.
 */
export function cloudViewport(clouds: readonly SequenceCloud[]): Viewport | null {
	const points = clouds.flatMap((cloud) => cloud.points);
	if (points.length === 0) return null;
	const ns = points.map((point) => point.n);
	const values = points.map((point) => point.value);
	const low = Math.min(...values);
	const high = Math.max(...values);
	const margin = high === low ? Math.max(1, Math.abs(high) / 10) : (high - low) / 10;
	return {
		xMin: Math.min(...ns) - 1,
		xMax: Math.max(...ns) + 1,
		yMin: low - margin,
		yMax: high + margin
	};
}
