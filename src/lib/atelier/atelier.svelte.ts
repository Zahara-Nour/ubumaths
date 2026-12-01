/**
 * Atelier — le modèle, avec sa réactivité
 *
 * L'atelier POSSÈDE l'état ; les vues (Calcul, Graphe, Données) n'en sont que
 * des projections (décision figée n° 1 du cadrage). Les runes portent l'état
 * directement : une classe pure ne peut pas notifier Svelte, et les deux
 * contournements — miroir d'état ou compteur `version` — coûtent la
 * granularité du recalcul (précédent documenté : `GeometryCanvas.svelte`).
 *
 * ⚠️ `structuredClone` jette sur un proxy `$state` : toute sérialisation
 * (URL, stockage local) doit passer par `$state.snapshot()`.
 *
 * Spécification : `docs/archive/wip/atelier-recherche-eleve-phase0.md` §2.
 *
 * @module atelier/atelier
 */

import { SvelteMap } from 'svelte/reactivity';
import {
	MAX_DEFINITION_LENGTH,
	MAX_FIGURE_OBJECTS,
	MAX_LISTS,
	isCurve,
	isFigureObject,
	isFunction,
	isList,
	isPoint,
	isSequence,
	isValue,
	parametersOf
} from './types';
import { constantOf } from './constant';
import type {
	AtelierObject,
	CurveDisplay,
	ObjectKind,
	ListObject,
	PointDisplay,
	SequenceDisplay,
	SequenceObject,
	Slider,
	StrokeDisplay
} from './types';
import {
	validateName,
	indexedNameClash,
	nextClashFreeName,
	nameRejectionMessage,
	derivativeOf,
	hasObjectNameShape,
	derivativeName,
	displayName,
	reciprocalName,
	reciprocalOf
} from './names';
import { reciprocalOfFunction, type ReciprocalOutcome } from './reciprocal';
import type { Provenance } from './parse';
import { parseDefinition, readNumber } from './parse';
import { z } from 'zod';
import { COORDINATE_LIMIT } from '#lib/grapheur/types.ts';
import type { ListChartKind } from './chart';
import {
	ATELIER_STATE_VERSION,
	migrateReservedNames,
	type AtelierState,
	type StoredObject
} from './persistence';
import {
	compactDisplay,
	fullDisplay,
	newDisplay,
	newPointDisplay,
	sameFigureDisplay,
	newSequenceDisplay,
	newStrokeDisplay,
	plainFigureDisplay,
	plainSequenceDisplay,
	pointDisplaySchema,
	readDisplayPatch,
	readFigureDisplayPatch,
	readSequenceDisplayPatch,
	sequenceDisplaySchema,
	strokeDisplaySchema,
	type StoredDisplay
} from './display';
import { astOf as astOfDefinition, readingMode } from './parse';
import { renameInObject } from './rename';
import { INTERNAL_LETTER, letterRejection, typedLetterOf } from './letter';
import {
	checkInterval,
	checkPieces,
	piecesNamesOf,
	ONLY_FUNCTIONS,
	readInterval,
	renamedInInterval,
	type CheckedInterval
} from './interval';
import { piecesOf, PIECEWISE_ONLY_FUNCTIONS, SEQUENCE_PIECES } from './piecewise';
import { getVariables } from '#lib/mathAST/eval/substitute.ts';
import { figureFullMessage } from './geometry';
import { DEFAULT_ANGLE_UNIT, type AngleUnit } from './angle-unit';
import type { MathNode } from '#lib/mathAST/types.ts';
import { type MeasuredText } from './measures';
import {
	positionSliderFor,
	positionTextOf,
	positionValueOf,
	supportOfPointOn,
	withPosition,
	type ConstructionMemo
} from './construction';
import { dragHoldOf, draggedCoordinates, positionAt, positionWithin } from './point-drag';
import { DEFAULT_POINT_DRAG_MODE, type PointDragMode } from './point-drag-mode';
import { DEFAULT_DOMAIN_MODE, type DomainMode } from './domain-mode';
import {
	computeGrid,
	gridTexts,
	isFormula,
	normalizeFormula,
	plainValue,
	referencesIn,
	shiftFormula,
	type CellValue,
	type GridState
} from './formula';
import {
	cellName,
	cellTextFromStored,
	columnLetter,
	columnOfLetter,
	definitionFrom,
	entriesOf,
	GRID_COLUMNS,
	GRID_ROWS,
	hasTitleRow,
	isInGrid,
	MAX_CELL_LENGTH,
	MAX_TITLE_LENGTH,
	readCellName,
	spreadText,
	storedCellText,
	type CellEdit
} from './grid';
import { transformAST } from '#lib/mathAST/visitor.ts';
import {
	CLEAR_PATCH,
	formatOf,
	isRemoval,
	normalizeFormats,
	sameFormats,
	MAX_FORMAT_ZONES,
	patchOf,
	patchRefusal,
	storedOf,
	styleAt as cellStyleAt,
	zoneInGrid,
	type CellStyle,
	type FormatZone,
	type GridZone,
	type StoredFormat,
	type StylePatch
} from './cell-format';
import { planTabulation, type TabulationRequest } from './tabulate';
import { HistoryStack } from './history-stack';
import {
	DEFAULT_SLIDER,
	ObjectMemory,
	widenedSlider,
	type ObjectStore
} from '#lib/object-memory/object-memory.ts';

// =============================================================================
// Types de retour
// =============================================================================

/** Ce que la barre d'icônes montre d'Annuler / Rétablir (lot 5). */
export interface HistoryState {
	/** Le nom de l'étape qu'Annuler défera (« supprimer f »), ou `null`. */
	readonly undo: string | null;
	/** Le nom de l'étape que Rétablir refera, ou `null`. */
	readonly redo: string | null;
	/** Le nombre d'étapes annulables. */
	readonly steps: number;
}

/** L'étape la plus externe en cours : `id` est posé à sa fermeture (`null` si vide). */
interface StepToken {
	id: number | null;
}

/** Une photo d'Annuler / Rétablir : l'état rangé, plus ce qui s'annule sans y être. */
interface AtelierPhoto {
	readonly state: AtelierState;
	readonly charts: [string, ListChartState][];
	readonly seed: number;
	/**
	 * Comment chaque définition a été écrite (revue de #1517) : une restauration
	 * ordinaire relit tout comme un lien (`url`), et le curseur d'une valeur lit
	 * sa constante selon la provenance.
	 */
	readonly provenances: [string, Provenance][];
}

/** Les réglages hors photo qu'un remplacement remet à leur défaut (`#settingsAcross`). */
interface AtelierSettings {
	readonly figureFrame: boolean;
	readonly laws: readonly [string, string][];
}

/** Ce qu'Annuler / Rétablir rendent : l'étape défaite ou refaite. */
export interface MovedStep {
	readonly id: number;
	readonly label: string;
}

/** « couleur de g », « affichage de f » : le nom d'un réglage d'affichage comme étape. */
function displayStepLabel(name: string, patch: object): string {
	return `${'color' in patch ? 'couleur' : 'affichage'} de ${displayName(name)}`;
}

/** Le nom d'une étape faite de changements hors étape (un curseur glissé, PR 2). */
export const OUTSIDE_STEP_LABEL = 'modifier l’atelier';

/** Un refus, avec son message déjà en français — l'UI l'affiche tel quel. */
export interface Refused {
	readonly ok: false;
	readonly message: string;
}

export interface Created {
	readonly ok: true;
	readonly object: AtelierObject;
	/** La dérivée existait déjà : rien n'a été créé (phase 0 `/grapheur` §2 L1). */
	readonly existed?: boolean;
}

export interface Renamed {
	readonly ok: true;
	/** Les autres objets dont la définition a été réécrite (§2.2 N1). */
	readonly updated: readonly string[];
}

export interface Removed {
	readonly ok: true;
	/** Les objets qui dépendaient du supprimé et passent en erreur (§2.4 L1). */
	readonly broken: readonly string[];
}

/**
 * Le reçu d'une suppression en cascade : ce qui est parti, et de quoi
 * l'annuler (`undoRemoval`). Opaque pour l'appelant, qui le rend tel quel.
 */
export interface RemovedWithDependents {
	readonly ok: true;
	/** L'objet puis ses dépendants, dans l'ordre des cartes. */
	readonly removed: readonly string[];
}

export interface Updated {
	readonly ok: true;
	readonly object: AtelierObject;
	/** Les objets recalculés en cascade (§2.3 N1). */
	readonly recomputed: readonly string[];
}

/** Un objet qu'une restauration n'a pas pu recréer, et pourquoi. */
export interface SkippedObject {
	readonly name: string;
	readonly reason: string;
}

/**
 * Ce qu'une restauration a pu faire.
 *
 * `skipped` non vide se **montre à l'élève** : c'est du travail qui n'a pas été
 * retrouvé, pas un détail technique.
 */
export interface RestoreReport {
	readonly restored: number;
	readonly skipped: readonly SkippedObject[];
	/**
	 * Les objets renommés à la relecture parce que leur nom est devenu réservé
	 * (`y`, G5 et Q2 de la géométrie) — à dire à l'élève, jamais à taire.
	 */
	readonly renamed: ReadonlyArray<{ readonly from: string; readonly to: string }>;
}

/** La carte `f⁻¹` créée ou mise à jour, avec ce que le calcul a donné (la ligne de Calcul). */
export interface ReciprocalCreated {
	readonly ok: true;
	readonly object: AtelierObject;
	/** La carte existait : même intervalle (`same`) ou nouvel intervalle (`updated`). */
	readonly existed?: 'same' | 'updated';
	readonly outcome: Extract<ReciprocalOutcome, { ok: true }>;
}

/** Ce qu'il faut pour créer un objet. Sans `name`, l'atelier en propose un. */
export interface CreateInput {
	readonly kind: ObjectKind;
	readonly definition?: string;
	readonly name?: string;
	/**
	 * Pour une fonction : la lettre de l'élève (`f(t) = …`), affichage seulement.
	 * ⚠️ `definition` est déjà en x (voir `letter.ts`).
	 */
	readonly letter?: string;
	/**
	 * Pour une fonction : l'ensemble écrit après « sur » (`interval.ts`), jugé à
	 * la création — illisible, vide ou hors du domaine, la création est refusée.
	 */
	readonly interval?: string;
	/** Pour une carte `f⁻¹` : l'intervalle tapé dans `.réciproque f sur I` (relecture). */
	readonly reciprocalOn?: string;
	/** Pour une suite : mode, rang et premier terme déjà connus (relecture, Calcul). */
	readonly sequence?: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>;
	/**
	 * Pour une liste : la colonne voulue (relecture, fusion, colonne nommée). Prise,
	 * ou absente : la première colonne libre.
	 */
	readonly column?: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** Plus grand rang de départ accepté : au-delà, rien ne s'afficherait. */
const MAX_FIRST_INDEX = 1000;

/** Le trait d'une dérivée selon son ordre : `f′`, `f″`, `f‴`. */
const DERIVATIVE_LINE_STYLES = ['dashed', 'dotted', 'dashdot'] as const;

/** Ce qu'un réglage de suite peut changer (S1, U1). */
const sequencePatchSchema = z
	.object({
		mode: z.enum(['explicit', 'recurrence']),
		firstIndex: z.number().int().min(0).max(MAX_FIRST_INDEX),
		firstTerm: z
			.string()
			.trim()
			.max(20)
			.refine((t) => readNumber(t) !== null || hasObjectNameShape(t))
	})
	.partial()
	.strict();

/** Pourquoi une suite ne peut pas se tracer en escalier, ou `null`. */
export function cobwebRefusal(
	sequence: SequenceObject,
	functionNames: readonly string[]
): string | null {
	if (sequence.mode !== 'recurrence') {
		return `L'escalier demande une récurrence : « ${sequence.name} » est une suite explicite.`;
	}
	// Les noms de fonctions, et celui de la suite : sans eux, `p(n)` se lisait
	// p·(n) et l'escalier était refusé à tort (revue du lot 5b)
	const ast = astOfDefinition(sequence.definition, sequence.provenance, [
		...functionNames,
		sequence.name
	]);
	// ⚠️ Le `n` de `u_n` / `u(n)` ne compte pas : seul un n HORS du terme
	// précédent rend l'escalier impossible (sinon `0,5u_n + 3` était refusée)
	const withoutSelf =
		ast === null
			? null
			: transformAST(ast, {
					enterSubscript: (node) =>
						node.base.type === 'variable' && node.base.name === sequence.name
							? { type: 'variable', name: 'self' }
							: undefined,
					enterFunction: (node) =>
						node.name === sequence.name ? { type: 'variable', name: 'self' } : undefined
				});
	if (withoutSelf !== null && getVariables(withoutSelf).has('n')) {
		return `L'escalier demande une récurrence qui ne dépend que du terme précédent : « ${sequence.name} » dépend aussi de n.`;
	}
	return null;
}

/** Ce qu'une suite rangée porte de son mode, de son rang et de son premier terme. */
export function sequenceInputOf(
	stored: StoredObject
): Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>> {
	return {
		...(stored.mode !== undefined && { mode: stored.mode }),
		...(stored.firstIndex !== undefined && { firstIndex: stored.firstIndex }),
		...(stored.firstTerm !== undefined && { firstTerm: stored.firstTerm })
	};
}

/** Les réglages d'une suite relus, validés ; un champ illisible garde sa valeur. */
function sequenceSettings(
	input: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>,
	built: SequenceObject
): Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'> {
	const read = sequencePatchSchema.safeParse(input);
	const data = read.success ? read.data : {};
	return {
		mode: data.mode ?? built.mode,
		firstIndex: data.firstIndex ?? built.firstIndex,
		firstTerm: data.firstTerm ?? built.firstTerm
	};
}

/** Ce qu'un réglage de curseur peut changer — mêmes bornes que le grapheur. */
const sliderPatchSchema = z
	.object({
		min: z.number().min(-COORDINATE_LIMIT).max(COORDINATE_LIMIT),
		max: z.number().min(-COORDINATE_LIMIT).max(COORDINATE_LIMIT),
		step: z.number().positive().max(COORDINATE_LIMIT)
	})
	.partial()
	.strict();

function isDefaultSlider(slider: Slider): boolean {
	return (
		slider.min === DEFAULT_SLIDER.min &&
		slider.max === DEFAULT_SLIDER.max &&
		slider.step === DEFAULT_SLIDER.step
	);
}

// `constantOf` vit dans `constant.ts` (le moteur s'en sert aussi, sans import
// circulaire) ; réexportée pour les composants qui la prenaient ici
export { constantOf } from './constant';

/**
 * Le nombre écrit par le curseur : arrondi au pas (pas de 0,30000000000000004)
 * et avec la virgule, comme l'élève l'écrit (lu 0,5 — mesuré).
 */
function formatSliderValue(value: number, step: number): string {
	// Arrondi aux DÉCIMALES du pas — le curseur, lui, pose déjà la valeur sur un cran
	return writtenNumber(Number(value.toFixed(stepDecimals(step))));
}

/**
 * Les décimales d'un pas, lues sur sa notation scientifique : `String(1e-7)`
 * vaut « 1e-7 » et donnait 0 décimale (revue du lot 4, M1).
 */
function stepDecimals(step: number): number {
	const [mantissa, exponent] = step.toExponential().split('e');
	return Math.min(12, Math.max(0, (mantissa.split('.')[1] ?? '').length - Number(exponent)));
}

/** Un nombre comme l'élève l'écrit : virgule décimale, jamais « -0 ». */
function writtenNumber(value: number): string {
	return String(value === 0 ? 0 : value).replace('.', ',');
}

const GRID_FULL = 'La grille est pleine : vide une colonne pour créer une liste.';

/**
 * Pourquoi ces entrées ne peuvent pas devenir la colonne d'une liste, ou `null`.
 *
 * ⚠️ Une définition plus longue que `MAX_DEFINITION_LENGTH` est écartée à la
 * relecture (`persistence.ts`) : la liste ET ses cellules disparaîtraient au
 * rechargement suivant (revue). 200 modalités de 20 caractères suffisent.
 */
function definitionTooLong(column: number, entries: readonly string[]): string | null {
	const length = definitionFrom(entries).length;
	if (length <= MAX_DEFINITION_LENGTH) return null;
	return `La colonne ${columnLetter(column)} ferait ${length} caractères : une liste en garde ${MAX_DEFINITION_LENGTH} au plus pour pouvoir être enregistrée.`;
}

/** Valeur d'un curseur neuf — même convention que `addParameter` du grapheur. */
const OFFER_DEFINITION = '1';

// =============================================================================
// Atelier
// =============================================================================

/** Le diagramme affiché sous une liste : partenaire des effectifs, genre (Q88) */
export interface ListChartState {
	readonly partner: string | null;
	/** Absent = bâtons (v1) */
	readonly kind?: ListChartKind;
}

export class Atelier {
	/** Les objets, dans leur ordre de création. */
	private items = $state<AtelierObject[]>([]);

	/**
	 * Compteur de modifications — la SEULE source de « quelque chose a changé ».
	 *
	 * ⚠️ Sans lui, chaque endroit qui modifie l'atelier devait penser à prévenir
	 * la session ; un seul oubli et le travail de l'élève n'était plus enregistré.
	 * C'est arrivé : les créations depuis le panneau ne déclenchaient aucune
	 * sauvegarde. Un `$effect` qui lit `revision` couvre tout, y compris les
	 * actions qui n'existent pas encore.
	 */
	#revision = $state(0);

	get revision(): number {
		return this.#revision;
	}

	set revision(value: number) {
		this.#revision = value;
		this.#touchedOutsideStep();
	}

	/**
	 * Diagrammes affichés sous les listes, vue Données (outils statistiques,
	 * Q36) : liste → partenaire des effectifs, ou null.
	 *
	 * ⚠️ État d'AFFICHAGE, volontairement hors de `serialize()` (Q37) : il ne
	 * touche ni à la sauvegarde ni au lien de partage. Il ne passe pas non plus
	 * par `revision`, qui déclencherait un enregistrement pour rien.
	 */
	private charts = new SvelteMap<string, ListChartState>();

	/**
	 * Le repère de la vue Figure (géométrie v2, G4 et F3) : affiché par défaut —
	 * au lot 1, tout objet de la figure a des coordonnées ou une équation.
	 * Même statut que `charts` : affichage seulement, hors de `serialize()` et
	 * de `revision` ; `restore()` le rend à son défaut.
	 */
	#figureFrame = $state(true);

	/**
	 * Les cellules des colonnes SANS nom de la grille (vue Données), par adresse
	 * (`C3`). Celles d'une colonne nommée sont les entrées de la définition de
	 * sa liste (`grid.ts`) : chaque cellule a un seul propriétaire. Rangées avec
	 * l'atelier (`serialize`), contrairement aux diagrammes.
	 */
	private cells = new SvelteMap<string, string>();

	/** Les titres des colonnes (T4), texte libre, de toute colonne — nommée ou non. */
	private titles = new SvelteMap<number, string>();

	/**
	 * La mise en forme de la grille (reprise de V4, 2026-10-18) : des zones, dans
	 * l'ordre où elles ont été posées — la dernière qui touche une case l'emporte.
	 * Elle ne change que l'affichage (`cell-format.ts`).
	 */
	#formats = $state.raw<readonly FormatZone[]>([]);

	/**
	 * Les valeurs des FORMULES de la grille (tableur, lot 2), par adresse :
	 * recalculées à chaque changement de cellule ou d'objet (`#recomputeGrid`).
	 */
	#values = $state.raw<ReadonlyMap<string, CellValue>>(new Map());
	/** Le recalcul précédent : le suivant ne refait que les formules concernées (phase 0 §3). */
	#gridState: GridState | undefined = undefined;
	/**
	 * La graine des tirages de la grille (ALEA, lot 5) : un tirage ne dépend que
	 * d'elle et de sa place (T8, Q-L5-5) ; rangée, elle redonne les mêmes tirages
	 * au rechargement et dans le lien (Q-L5-4). « Relancer » la change.
	 */
	#seed = newGridSeed();
	/** Le nombre de formules évaluées par le dernier recalcul (0 : aucune n'était concernée). */
	lastGridComputed = 0;
	/** La grille réécrit une colonne nommée : la règle T2 ne s'applique pas à elle-même. */
	#gridWriting = false;

	/** Les entrées de chaque colonne nommée, une par ligne, relues une fois par changement. */
	#entriesByColumn = $derived.by(() => {
		const byColumn = new Map<number, string[]>();
		for (const o of this.items) if (isList(o)) byColumn.set(o.column, entriesOf(o.definition));
		return byColumn;
	});

	/**
	 * Annuler / Rétablir (lot 5, phase 0 `atelier-annuler-retablir-phase0.md`) :
	 * une pile de PHOTOS de l'atelier, avant et après chaque étape. Une étape est
	 * un geste de l'élève (`step`) ; les étapes emboîtées n'en font qu'une.
	 * Perdue au rechargement, vidée par `restore()`.
	 */
	#history = new HistoryStack();
	/** La profondeur des étapes ouvertes : seule la plus externe enregistre. */
	#stepDepth = 0;
	/** L'étape la plus externe en cours : son identifiant est connu à sa fermeture. */
	#openStep: StepToken | null = null;
	/**
	 * La photo que la pile décrit (après la dernière étape, ou après une
	 * annulation). Un écart à la prochaine étape = un changement fait hors étape
	 * (un curseur glissé, PR 2) : il devient sa propre étape, jamais perdu.
	 */
	#baseline: string | null = null;
	/** Annuler ou rétablir remet une photo : rien de ce qu'il écrit n'est une étape. */
	#restoring = false;
	/**
	 * Une relecture d'atelier (Annuler, chargement, lien) est en cours : un
	 * ensemble à paramètre (`[k;5]`) y est repris tel qu'écrit, jamais jugé sur
	 * les valeurs du moment (k = 6 l'effacerait, revue).
	 */
	#restoringObjects = false;
	/** L'étape gardée par la dernière `step` (voir `lastStepId`). */
	#lastStepId: number | null = null;
	/** Le point glissé à la souris, jusqu'au relâcher (`endGesture`). */
	#draggedPoint: string | null = null;
	/** La suppression d'un reçu → son étape : le toast « Annuler » ne défait qu'elle. */
	#receipts = new WeakMap<RemovedWithDependents, StepToken>();
	/** Les étapes de `replaceWith` qui veulent savoir quand on les quitte (`onLeave`). */
	#onLeave = new Map<number, (left: AtelierState) => void>();
	/**
	 * Les réglages de l'AUTRE côté d'une étape de `replaceWith` : lois et repère,
	 * hors des photos (ce sont des réglages), que le remplacement remet à leur
	 * défaut. Annuler et Rétablir échangent ceux de l'écran contre ceux-là
	 * (revue de #1524 : Annuler un chargement les perdait).
	 */
	#settingsAcross = new Map<number, AtelierSettings>();
	/** Ce que la barre affiche : l'étape qu'Annuler défera, celle que Rétablir refera. */
	history = $state<HistoryState>({ undo: null, redo: null, steps: 0 });

	/**
	 * Les lois des variables aléatoires (décision de David, 2026-10-09) :
	 * variable → ligne de tête du bloc ```loi (`X ~ B(10 ; 0,3)`), posée par
	 * `.binomiale`, `.geometrique`, `.uniforme`, `.exponentielle`, `.normale`,
	 * pour que `P(X ⩽ 3)` tapé seul se calcule.
	 *
	 * ⚠️ Hors de `serialize()` : rien de rangé d'une visite à l'autre, et ce
	 * n'est PAS un objet de l'atelier (aucune liste créée, Q142) — X peut
	 * nommer en même temps un objet et une variable aléatoire. Pas réactif :
	 * aucune vue ne l'affiche. `restore()` (vider, rejouer, charger) l'oublie.
	 */
	#laws = new Map<string, string>();

	/**
	 * La mémoire des objets de CET atelier (ADR 0048) : les liens entre objets et
	 * leurs états. Elle range dans `items` et compte dans `revision`, par le
	 * rangement que l'atelier lui prête — le tableau reste réactif, elle l'ignore.
	 */
	#memory = new ObjectMemory(this.#ownStore(), this, () => this.#recomputeGrid());

	/** Le rangement prêté à la mémoire : `items` et `revision`, lus et écrits ici. */
	#ownStore(): ObjectStore {
		const items = () => this.items;
		const setItems = (value: AtelierObject[]) => {
			this.items = value;
		};
		const revision = () => this.revision;
		const setRevision = (value: number) => {
			this.revision = value;
		};
		return {
			get items() {
				return items();
			},
			set items(value) {
				setItems(value);
			},
			get revision() {
				return revision();
			},
			set revision(value) {
				setRevision(value);
			}
		};
	}

	get objects(): readonly AtelierObject[] {
		return this.items;
	}

	/**
	 * Ni objet, ni grille (titres et mise en forme compris) : ce que
	 * `isBlankAtelier(serialize())` dirait, sans tout ranger. Réactif.
	 */
	get isBlank(): boolean {
		return (
			this.items.length === 0 &&
			this.cells.size === 0 &&
			this.titles.size === 0 &&
			this.#formats.length === 0
		);
	}

	/** Les noms portés par une FONCTION ou une SUITE (`ObjectMemory.functionNames`). */
	get functionNames(): readonly string[] {
		return this.#memory.functionNames;
	}

	/** Les noms pris, tous types confondus (décision D1). */
	get names(): readonly string[] {
		return this.#memory.names;
	}

	get(name: string): AtelierObject | undefined {
		return this.#memory.get(name);
	}

	// ---------------------------------------------------------------------------
	// Ce que la mémoire des objets sait, redit tel quel (les vues et les
	// calculateurs voisins le demandent encore à l'Atelier — étape A6)
	// ---------------------------------------------------------------------------

	/**
	 * L'objet est-il en erreur à cause de SA ligne — illisible, circulaire, ou
	 * une fonction citée comme un nombre (V58) ? Faux pour un objet qui suit
	 * un autre objet en erreur, ou que l'atelier ne sait pas encore traiter :
	 * ce n'est pas sa définition qu'il faut corriger.
	 */
	isMiswritten(name: string): boolean {
		return this.#memory.isMiswritten(name);
	}

	/** Les objets dont la définition cite `name`, directement. */
	dependents(name: string): readonly string[] {
		return this.#memory.dependents(name);
	}

	/** Les noms que cite l'objet `name` (sa définition, le premier terme d'une récurrence). */
	citedNames(name: string): readonly string[] {
		return this.#memory.citedNames(name);
	}

	/** Les valeurs qui SONT une grandeur d'angle (`T = angle(…)`, `2T`). */
	angleQuantities(): ReadonlySet<string> {
		return this.#memory.angleQuantities();
	}

	/** Une mesure relue : sa définition, chaque mesure remplacée par sa valeur exacte. */
	measuredOf(object: AtelierObject): MeasuredText | null {
		return this.#memory.measuredOf(object);
	}

	/** Un TEXTE (une coordonnée, le rayon d'un cercle), mesures remplacées par leur valeur. */
	measuredTextOf(text: string, provenance: Provenance): MeasuredText {
		return this.#memory.measuredTextOf(text, provenance);
	}

	/** Les objets dont la valeur n'est qu'approchée (une mesure d'angle non remarquable). */
	approximateNames(): ReadonlySet<string> {
		return this.#memory.approximateNames();
	}

	/** Ce que lit le moteur : la définition, mesures remplacées par leur valeur (`engine.ts`). */
	readableDefinition(object: AtelierObject): string {
		return this.#memory.readableDefinition(object);
	}

	/** L'ARBRE d'une définition, chaque mesure remplacée par son nœud exact. */
	definitionAst(object: AtelierObject): MathNode | null {
		return this.#memory.definitionAst(object);
	}

	/** L'arbre d'un TEXTE (coordonnée, rayon), mesures remplacées. */
	textAst(
		text: string,
		provenance: Provenance
	):
		| { readonly ok: true; readonly ast: MathNode | null }
		| { readonly ok: false; readonly message: string } {
		return this.#memory.textAst(text, provenance);
	}

	/** Le mémo des constructions de la révision courante (`construction.ts`). */
	constructionMemo(): ConstructionMemo {
		return this.#memory.constructionMemo();
	}

	/** Retenir la loi de `variable` : remplace la précédente (2026-10-09) */
	rememberLaw(variable: string, head: string): void {
		this.#laws.set(variable, head);
	}

	/** La ligne de tête de la loi de `variable`, si une commande l'a définie */
	lawOf(variable: string): string | undefined {
		return this.#laws.get(variable);
	}

	// ---------------------------------------------------------------------------
	// Création
	// ---------------------------------------------------------------------------

	create(input: CreateInput, provenance: Provenance = 'url'): Created | Refused {
		const shown = input.name === undefined ? 'une carte' : displayName(input.name);
		return this.step(`ajouter ${shown}`, () => this.#create(input, provenance));
	}

	#create(input: CreateInput, provenance: Provenance): Created | Refused {
		const definition = input.definition ?? '';

		// Plafonds du v1 (décision D8) : ils existent pour qu'un atelier tienne
		// dans une URL, qui est le seul moyen de partager sans compte.
		if (input.kind === 'list' && this.items.filter((o) => o.kind === 'list').length >= MAX_LISTS) {
			return {
				ok: false,
				message: `Un atelier ne peut pas contenir plus de ${MAX_LISTS} listes.`
			};
		}
		// M2 (Q3) : points et courbes réunis, même esprit que D8
		if (
			(input.kind === 'point' || input.kind === 'curve') &&
			this.items.filter(isFigureObject).length >= MAX_FIGURE_OBJECTS
		) {
			return { ok: false, message: figureFullMessage(MAX_FIGURE_OBJECTS) };
		}
		// Une liste EST une colonne de la grille (T1) : la voulue si elle est libre,
		// sinon la première libre
		let column: number | undefined;
		if (input.kind === 'list') {
			// Une colonne DEMANDÉE (relecture, fusion, colonne nommée) peut porter un
			// titre : il est le sien ; la recherche d'une colonne libre les évite
			column =
				input.column !== undefined && this.#holdsNoData(input.column)
					? input.column
					: this.#firstFreeColumn();
			if (column === undefined) return { ok: false, message: GRID_FULL };
		}

		let name: string;
		if (input.name === undefined) {
			// #329 : ne pas se nommer comme un objet que la définition cite déjà,
			// sinon l'atelier fabrique lui-même la circularité qu'il dénonce.
			const cited = this.#memory.cited(input.kind, definition, provenance).map((r) => r.name);
			// Jamais `u_1` d'office à côté d'une suite u : il désignerait son terme
			name = nextClashFreeName(input.kind, this.names, this.items, cited);
		} else if (derivativeOf(input.name) !== null) {
			// La carte `f′` n'a qu'une définition possible : elle-même, que le
			// parseur lit comme la dérivée de `f`. Toute autre est refusée — une
			// dérivée se calcule, elle ne se définit pas (§2 E1).
			if (input.kind !== 'function' || definition !== `${input.name}(x)`) {
				return {
					ok: false,
					message: `${displayName(input.name)} est la dérivée de ${derivativeOf(input.name)!.base} : elle se calcule, elle ne se définit pas.`
				};
			}
			if (this.names.includes(input.name)) {
				return { ok: false, message: nameRejectionMessage('taken', input.name) };
			}
			name = input.name;
		} else if (reciprocalOf(input.name) !== null) {
			// La carte `f⁻¹` se CALCULE depuis f (`ObjectMemory.#reciprocals`) : une définition
			// rangée (lien, sauvegarde) est ignorée, l'intervalle tapé est gardé
			if (input.kind !== 'function') {
				return {
					ok: false,
					message: `${displayName(input.name)} est la réciproque de ${reciprocalOf(input.name)} : elle se calcule, elle ne se définit pas.`
				};
			}
			if (this.names.includes(input.name)) {
				return { ok: false, message: nameRejectionMessage('taken', input.name) };
			}
			this.items.push({
				...this.#memory.build(input.name, 'function', '', 'text'),
				...(input.reciprocalOn !== undefined && { reciprocalOn: input.reciprocalOn })
			} as AtelierObject);
			this.#memory.recomputeAll();
			return { ok: true, object: this.get(input.name)! };
		} else {
			const rejection = validateName(input.name, this.names);
			if (rejection) return { ok: false, message: nameRejectionMessage(rejection, input.name) };
			const asLetter = this.#letterUse(input.name);
			if (asLetter !== null) return { ok: false, message: asLetter };
			// `u_3` et une suite `u` : deux sens pour un nom (décision de David, 2026-10-19)
			const clash = indexedNameClash(input.name, input.kind, this.items);
			if (clash !== null) return { ok: false, message: clash };
			name = input.name;
		}

		const letter = input.kind === 'function' ? input.letter : undefined;
		if (letter !== undefined) {
			const refused = letterRejection(letter, name, this.names);
			if (refused !== null) return { ok: false, message: refused };
		}

		// `f(x) = x pour x < k, x^2 pour x ≥ k` : les morceaux font l'ensemble (`checkPieces`)
		const pieces = this.#checkedPieces(input.kind, definition, provenance, letter);
		if (!pieces.ok) return pieces;

		let interval: string | undefined;
		if (input.interval !== undefined) {
			const checked = this.#checkedInterval(
				input.kind,
				input.interval,
				definition,
				provenance,
				letter
			);
			if (!checked.ok) return { ok: false, message: checked.message };
			interval = checked.interval;
		}

		const built = this.#memory.build(
			name,
			input.kind,
			definition,
			provenance,
			letter,
			interval,
			column
		);
		this.items.push(
			isSequence(built) && input.sequence
				? { ...built, ...sequenceSettings(input.sequence, built) }
				: built
		);
		this.#memory.recomputeAll();
		return { ok: true, object: this.get(name)! };
	}

	/**
	 * Créer la carte de la dérivée de `name` : `f` donne `f′`, `f′` donne `f″`.
	 *
	 * Phase 0 `/grapheur` §2 (décision G6) : un objet nommé `f'`, défini par
	 * `f'(x)` — c'est-à-dire VIVANT : il suit `f`, puisque le parseur relit la
	 * dérivée de `f` à chaque calcul. Tracé d'office si `f` l'est (D2). Déjà là,
	 * il est rendu tel quel (L1, `existed`).
	 */
	createDerivative(name: string): Created | Refused {
		return this.step(`dériver ${displayName(name)}`, () => this.#createDerivative(name));
	}

	#createDerivative(name: string): Created | Refused {
		const base = this.get(name);
		if (base === undefined) return { ok: false, message: `« ${displayName(name)} » n'existe pas.` };
		if (base.kind !== 'function') {
			return { ok: false, message: `Seule une fonction se dérive : « ${name} » n'en est pas une.` };
		}
		if (reciprocalOf(name) !== null) {
			return {
				ok: false,
				message: `${displayName(name)} n'a pas de carte dérivée : tape .dériver suivi de sa formule.`
			};
		}
		// Une fonction à paramètre (`f(x) = a x`) se dérive comme `.dériver f`
		// (Q4, David, 2026-10-14) : sa carte f′ attend a, comme f
		const parameterized = parametersOf(base) !== null;
		if (base.status !== 'ok' && !parameterized) {
			// Le message de l'objet d'abord : une fonction EN ATTENTE n'est pas
			// illisible, elle attend un nom (`a`) — le dire autrement serait faux
			return {
				ok: false,
				message:
					base.definition.trim() === ''
						? `« ${displayName(name)} » est vide : il n'y a rien à dériver.`
						: (base.message ??
							`« ${displayName(name)} » ne se lit pas : il faut la corriger avant de la dériver.`)
			};
		}

		const derived = derivativeName(name);
		const existing = this.get(derived);
		if (existing !== undefined) return { ok: true, object: existing, existed: true };

		const created = this.create(
			{ kind: 'function', name: derived, definition: `${derived}(x)` },
			'text'
		);
		if (!created.ok) return created;
		// E3 : une dérivée qui ne se calcule pas ne laisse pas de carte en erreur
		// (`recomputeAll` l'a passée en erreur : voir `ObjectMemory.#underivable`)
		const card = this.get(derived);
		if (card === undefined || (card.status !== 'ok' && parametersOf(card) === null)) {
			this.remove(derived);
			return { ok: false, message: `La dérivée de « ${displayName(name)} » ne se calcule pas.` };
		}
		if (base.plotted) this.setPlotted(derived, true);
		// Comme le tracé : `f′` naît là où `f` est montrée (K3)
		if (isFunction(base) && base.inFigure) this.setInFigure(derived, true);
		return { ok: true, object: this.get(derived)! };
	}

	/**
	 * La réciproque de f telle que `f⁻¹` tapé dans Calcul la calcule, à la volée
	 * (`engine.ts`) : sur l'intervalle tapé pour la carte `f⁻¹` quand elle
	 * existe, pour que la carte et `f⁻¹(5)` disent la même chose.
	 */
	reciprocalOutcome(base: string): ReciprocalOutcome {
		const card = this.get(reciprocalName(base));
		return reciprocalOfFunction(
			this,
			base,
			card !== undefined && isFunction(card) ? card.reciprocalOn : undefined
		);
	}

	/**
	 * Créer — ou mettre à jour — la carte `f⁻¹` (lot 3 de
	 * `docs/archive/wip/atelier-reciproque-phase0.md`, R1).
	 *
	 * Refusée sans carte quand f n'a pas de réciproque (constante, non bijective,
	 * le moteur ne sait pas) : le refus dit pourquoi. La carte SUIT f
	 * (`ObjectMemory.#reciprocals`) ; elle est tracée d'office si f l'est, comme `f′`.
	 *
	 * @param on - l'intervalle tapé après « sur » ; croisé avec celui de f
	 */
	createReciprocal(base: string, on?: string): ReciprocalCreated | (Refused & { formulas?: true }) {
		return this.step(`réciproque de ${displayName(base)}`, () => this.#createReciprocal(base, on));
	}

	#createReciprocal(
		base: string,
		on?: string
	): ReciprocalCreated | (Refused & { formulas?: true }) {
		// Sans « sur » (le bouton), la carte existante garde l'intervalle tapé avant
		const existing = this.get(reciprocalName(base));
		const wanted =
			on ?? (existing !== undefined && isFunction(existing) ? existing.reciprocalOn : undefined);
		const outcome = reciprocalOfFunction(this, base, wanted);
		if (!outcome.ok) return outcome;
		// `sur ℝ` ne restreint rien : rien à ranger
		const owner = this.get(base)!;
		const read = wanted === undefined ? null : readInterval(wanted, typedLetterOf(this, owner));
		const kept = read === null || (read.ok && read.domain === null) ? undefined : wanted!.trim();
		const name = reciprocalName(base);
		const index = this.items.findIndex((o) => o.name === name);
		if (index !== -1) {
			const current = this.items[index];
			const same = isFunction(current) && current.reciprocalOn === kept;
			if (!same && isFunction(current)) {
				const { reciprocalOn: _dropped, ...rest } = current;
				this.items[index] = kept === undefined ? rest : { ...rest, reciprocalOn: kept };
				this.#memory.recomputeAll();
			}
			return { ok: true, object: this.get(name)!, existed: same ? 'same' : 'updated', outcome };
		}
		const created = this.create({
			kind: 'function',
			name,
			...(kept !== undefined && { reciprocalOn: kept })
		});
		if (!created.ok) return created;
		if (owner.plotted) this.setPlotted(name, true);
		if (isFunction(owner) && owner.inFigure) this.setInFigure(name, true);
		return { ok: true, object: this.get(name)!, outcome };
	}

	// ---------------------------------------------------------------------------
	// Curseurs (phase 0 `/grapheur` §4)
	// ---------------------------------------------------------------------------

	/**
	 * Régler les bornes et le pas du curseur d'une valeur (K1).
	 *
	 * Refusé avec sa raison, l'ancien réglage gardé (E1). Pas de recalcul : un
	 * réglage de curseur ne change aucune valeur — seul le compteur bouge, pour
	 * la sauvegarde.
	 */
	setSlider(name: string, patch: Partial<Slider>, gesture?: string): { ok: true } | Refused {
		return this.step(
			`réglages du curseur de ${displayName(name)}`,
			() => this.#setSlider(name, patch),
			gesture
		);
	}

	#setSlider(name: string, patch: Partial<Slider>): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isValue(current) || current.slider === undefined) {
			return {
				ok: false,
				message:
					current !== undefined && isValue(current) && current.unit !== undefined
						? `« ${name} » est une grandeur en ${current.unit} : un curseur n’aurait pas de sens ici.`
						: `« ${name} » n'a pas de curseur.`
			};
		}
		const read = sliderPatchSchema.safeParse(patch);
		if (!read.success) return { ok: false, message: 'Ce réglage du curseur n’est pas valable.' };
		// Le curseur ENTIER est revalidé, pas seulement le patch (revue du lot 4)
		const whole = sliderPatchSchema.required().safeParse({ ...current.slider, ...read.data });
		if (!whole.success) return { ok: false, message: 'Ce réglage du curseur n’est pas valable.' };
		const next = whole.data;
		if (next.min >= next.max) {
			return { ok: false, message: 'Le minimum doit être plus petit que le maximum.' };
		}
		if (next.step > next.max - next.min) {
			return { ok: false, message: 'Le pas doit tenir entre les deux bornes.' };
		}
		this.items[index] = { ...current, slider: next };

		// A2, tranché par David (2026-10-04) : des bornes resserrées sous la valeur
		// la RAMÈNENT dedans — sinon le pouce, collé au bord, montrait une valeur
		// fausse, et la relecture rélargissait en silence. Une valeur calculée
		// n'est pas touchée : le curseur effacerait sa formule.
		const value = constantOf(current.definition, current.provenance, this.functionNames);
		if (value !== null && (value < next.min || value > next.max)) {
			const clamped = Math.min(next.max, Math.max(next.min, value));
			this.update(name, formatSliderValue(clamped, next.step), 'text');
			return { ok: true };
		}
		this.revision++;
		return { ok: true };
	}

	/**
	 * Bouger le curseur : la valeur devient ce nombre, arrondi au pas et gardé
	 * dans les bornes (K2). Les fonctions qui la citent suivent.
	 *
	 * ⚠️ Refusé sur une valeur CALCULÉE (`a = b + 1`) : y écrire un nombre
	 * effacerait la formule de l'élève.
	 */
	slideTo(name: string, value: number): Updated | Refused {
		const current = this.get(name);
		if (current === undefined || !isValue(current) || current.slider === undefined) {
			return { ok: false, message: `« ${name} » n'a pas de curseur.` };
		}
		if (!Number.isFinite(value)) return { ok: false, message: 'Cette valeur n’est pas un nombre.' };
		if (constantOf(current.definition, current.provenance, this.functionNames) === null) {
			return {
				ok: false,
				message: `« ${name} » est calculée à partir d'autres objets : le curseur effacerait sa formule.`
			};
		}
		const { min, max, step } = current.slider;
		const clamped = Math.min(max, Math.max(min, value));
		const written = formatSliderValue(clamped, step);
		// Un cran qui ne change rien ne recalcule rien (revue du lot 4, M6)
		if (written === current.definition) {
			return { ok: true, object: current, recomputed: [] };
		}
		// Tout un glissé = UNE étape (lot 5, PR 2) : fermée au relâchement (`endGesture`)
		return this.step(
			`curseur de ${displayName(name)}`,
			() => this.update(name, written, 'text'),
			`curseur:${name}`
		);
	}

	/**
	 * Le curseur de position d'un `point_sur` à position écrite (PR 3, L5), ou
	 * `null` : bornes de l'objet ([0 ; 1] sur un segment, [0 ; 360] sur un cercle).
	 * Lu sur la définition, jamais rangé — la sauvegarde ne change pas.
	 */
	positionSliderOf(name: string): Slider | null {
		return positionSliderFor(this, name);
	}

	/** La position écrite d'un `point_sur`, en nombre, ou `null`. */
	positionOf(name: string): number | null {
		return positionValueOf(this, name);
	}

	/**
	 * Glisser la position d'un `point_sur` : le nombre écrit devient celui-ci,
	 * arrondi au pas et gardé dans les bornes — comme `slideTo` pour une valeur.
	 * Ce qui cite le point suit. `tolerance` (déplacement fluide, un pixel en
	 * unités) : plus fin que le pas s'il le faut pour que le point retombe à
	 * moins d'un pixel de la souris.
	 */
	slidePosition(name: string, value: number, tolerance = 0): Updated | Refused {
		const current = this.get(name);
		const slider = this.positionSliderOf(name);
		if (current === undefined || slider === null) {
			return { ok: false, message: `« ${name} » n’a pas de curseur de position.` };
		}
		if (!Number.isFinite(value)) return { ok: false, message: 'Cette valeur n’est pas un nombre.' };
		const clamped = Math.min(slider.max, Math.max(slider.min, value));
		const support = tolerance > 0 ? supportOfPointOn(this, name) : null;
		const written =
			support === null
				? formatSliderValue(clamped, slider.step)
				: writtenNumber(positionWithin(support, clamped, stepDecimals(slider.step), tolerance));
		// Un cran qui ne change pas le nombre ÉCRIT ne réécrit rien ; `1/3` glissé à 0,33, si
		if (written === positionTextOf(this, name)) {
			return { ok: true, object: current, recomputed: [] };
		}
		const definition = withPosition(current.definition, current.provenance ?? 'url', written);
		if (definition === null) {
			return { ok: false, message: `« ${name} » n’a pas de curseur de position.` };
		}
		return this.step(
			`position de ${displayName(name)}`,
			() => this.update(name, definition, 'text'),
			`position:${name}`
		);
	}

	/**
	 * Pourquoi le point `name` ne se glisse pas à la souris, ou `null` s'il se
	 * glisse (géométrie lot 3, M2) : la phrase dit quoi déplacer à la place.
	 */
	dragRefusal(name: string): string | null {
		const hold = dragHoldOf(this, name);
		return hold.kind === 'refused' ? hold.message : null;
	}

	/**
	 * Glisser le point `name` en (x ; y) à la souris (géométrie lot 3, M1, M2) :
	 * sa définition est réécrite (coordonnées, ou position d'un `point_sur`), et
	 * tout ce qui le cite suit PENDANT le geste. `snap` : l'écart, en unités du
	 * repère, sous lequel une coordonnée s'aimante à l'entier ; `pixel` : la
	 * taille d'un pixel, en unités, que suit le déplacement fluide
	 * (`pointDragMode`) — nulle, le point reste aimanté.
	 *
	 * Tout un glisser = UNE étape (M7), fermée au relâcher (`endGesture`).
	 */
	dragPoint(name: string, x: number, y: number, snap = 0, pixel = 0): Updated | Refused {
		const hold = dragHoldOf(this, name);
		if (hold.kind === 'refused') return { ok: false, message: hold.message };
		this.#draggedPoint = name;
		if (!Number.isFinite(x) || !Number.isFinite(y)) {
			return { ok: false, message: 'Cette position n’est pas un nombre.' };
		}
		if (hold.kind === 'position') {
			const support = supportOfPointOn(this, name);
			const position = support === null ? null : positionAt(support, x, y);
			if (position === null) {
				return { ok: false, message: `« ${displayName(name)} » ne peut pas se glisser ici.` };
			}
			return this.slidePosition(name, position, this.fluidPixel(pixel) ?? 0);
		}
		const current = this.get(name)!;
		const written = draggedCoordinates(x, y, snap, this.fluidPixel(pixel));
		// Un mouvement qui ne change pas le couple ÉCRIT ne recalcule rien
		if (written === current.definition) {
			return { ok: true, object: current, recomputed: [] };
		}
		return this.step(
			`déplacer ${displayName(name)}`,
			() => this.update(name, written, 'text'),
			`glisser:${name}`
		);
	}

	/**
	 * Relever (`.relever`, géométrie lot 2, PR 4) : poser tour à tour chaque
	 * définition de `name` (une valeur, la position d'un `point_sur`), tout
	 * recalculer et lire ce qu'il faut — `null` pour un pas que l'atelier refuse.
	 *
	 * ⚠️ L'atelier est ensuite rendu EXACTEMENT tel qu'il était, tous les objets
	 * et pas seulement `name` : `update` élargit le curseur d'une valeur posée
	 * hors de ses bornes, et la rendre par `update` le laisserait élargi.
	 */
	sweep<T>(name: string, definitions: readonly string[], read: () => T): (T | null)[] {
		if (this.get(name) === undefined) return [];
		// Une copie du TABLEAU suffit : un objet n'est jamais modifié en place,
		// `update` le remplace. ⚠️ Pas `$state.snapshot` : hors navigateur, il
		// rend le tableau lui-même, que le premier pas modifiait (mesuré)
		const saved = [...this.items];
		try {
			return definitions.map((definition) =>
				this.update(name, definition, 'text').ok ? read() : null
			);
		} finally {
			this.items = saved;
			this.#memory.recomputeAll();
		}
	}

	// ---------------------------------------------------------------------------
	// Renommage
	// ---------------------------------------------------------------------------

	/**
	 * L'ensemble à ranger pour une fonction (I3 : dans son domaine), ou le refus.
	 * `sur ℝ` ne range rien. Une valeur, une suite, une liste n'en ont pas.
	 */
	#checkedInterval(
		kind: ObjectKind,
		written: string,
		definition: string,
		provenance: Provenance,
		letter: string | undefined,
		kept = false
	): CheckedInterval {
		if (kind !== 'function') return { ok: false, message: ONLY_FUNCTIONS };
		const values = this.#memory.intervalValues(written, letter ?? INTERNAL_LETTER);
		// Une valeur citée pas encore là (`[k;5]` avant `k = 2`) : la fonction l'attendra
		if (values === 'waiting') return { ok: true, interval: written.trim() };
		// Un ensemble à paramètre déjà accepté (relu par Annuler ou un chargement,
		// gardé par une formule modifiée) : son écriture fait foi. Les valeurs du
		// moment (k = 6 → vide) mettent la fonction en erreur au recalcul, comme un
		// curseur glissé — jamais l'ensemble effacé ni la formule refusée (revue)
		if (values !== undefined && (kept || this.#restoringObjects)) {
			return { ok: true, interval: written.trim() };
		}
		return checkInterval(written, definition, provenance, this.functionNames, letter, values);
	}

	/**
	 * Une définition par morceaux (`x pour x < k, x^2 pour x ≥ k`) : acceptée,
	 * ou le refus de `checkPieces`. Une autre définition passe. Mêmes règles que
	 * `#checkedInterval` pour les valeurs des conditions : `k` absent, la fonction
	 * l'attend ; déjà acceptée (`kept`, Annuler, chargement), elle passe et le
	 * recalcul dit l'erreur du moment.
	 */
	#checkedPieces(
		kind: ObjectKind,
		definition: string,
		provenance: Provenance,
		letter: string | undefined,
		kept = false
	): { readonly ok: true } | { readonly ok: false; readonly message: string } {
		if (piecesOf(definition, readingMode(provenance)) === null) return { ok: true };
		if (kind === 'sequence') return { ok: false, message: SEQUENCE_PIECES };
		if (kind !== 'function') return { ok: false, message: PIECEWISE_ONLY_FUNCTIONS };
		const values = this.#memory.valuesOf(piecesNamesOf(definition, provenance));
		if (values === 'waiting') return { ok: true };
		if (values !== undefined && (kept || this.#restoringObjects)) return { ok: true };
		const checked = checkPieces(definition, provenance, this.functionNames, letter, values);
		return checked.ok ? { ok: true } : checked;
	}

	/**
	 * Le refus d'un nom qui est la LETTRE d'une fonction (`t` après `f(t)`), ou
	 * `null`. Sinon la carte de `f` montrerait `t` pour deux choses à la fois.
	 */
	#letterUse(name: string): string | null {
		const owner = this.items.find((o) => isFunction(o) && o.letter === name);
		return owner === undefined
			? null
			: `« ${name} » est la variable de ${owner.name}(${name}) : choisis un autre nom.`;
	}

	/** La définition après renommage (`rename.ts` : la même règle que la fusion). */
	#renamedIn(object: AtelierObject, from: string, to: string): string {
		const isPoint = (name: string) => this.get(name === from ? to : name)?.kind === 'point';
		// Une suite (ou une fonction) renommée emmène ses termes : `u_3` → `v_3`
		const owner = this.get(to) ?? this.get(from);
		const hasTerms = owner?.kind === 'sequence' || owner?.kind === 'function';
		const isTerm = hasTerms ? (name: string) => this.get(name) === undefined : undefined;
		return renameInObject(object, from, to, isPoint, isTerm);
	}

	rename(from: string, to: string): Renamed | Refused {
		return this.step(`renommer ${displayName(from)} en ${displayName(to)}`, () =>
			this.#rename(from, to)
		);
	}

	#rename(from: string, to: string): Renamed | Refused {
		const index = this.items.findIndex((o) => o.name === from);
		if (index === -1) return { ok: false, message: `« ${from} » n'existe pas.` };

		// Revue du lot 3a, C3 : `f′` suit `f`, elle n'a pas de nom à elle
		const ownDerivative = derivativeOf(from);
		if (ownDerivative !== null) {
			return {
				ok: false,
				message: `${displayName(from)} suit ${ownDerivative.base} : c'est ${ownDerivative.base} qu'on renomme, et sa dérivée suit.`
			};
		}
		const ownReciprocal = reciprocalOf(from);
		if (ownReciprocal !== null) {
			return {
				ok: false,
				message: `${displayName(from)} suit ${ownReciprocal} : c'est ${ownReciprocal} qu'on renomme, et sa réciproque suit.`
			};
		}
		if (this.names.includes(reciprocalName(from)) && this.names.includes(reciprocalName(to))) {
			return {
				ok: false,
				message: `${displayName(reciprocalName(to))} existe déjà : renommer « ${from} » en « ${to} » en ferait deux.`
			};
		}
		// Revue du lot 3a, B2 : les dérivées de `from` prennent le nom de `to` —
		// jamais celui d'un objet qui existe déjà (une `f′` restée orpheline)
		for (const o of this.items) {
			const derivative = derivativeOf(o.name);
			if (derivative?.base !== from) continue;
			const target = `${to}${"'".repeat(derivative.order)}`;
			if (this.names.includes(target)) {
				return {
					ok: false,
					message: `${displayName(target)} existe déjà : renommer « ${from} » en « ${to} » en ferait deux.`
				};
			}
		}

		const others = this.names.filter((n) => n !== from);
		const rejection = validateName(to, others);
		if (rejection) return { ok: false, message: nameRejectionMessage(rejection, to) };
		const asLetter = this.#letterUse(to);
		if (asLetter !== null) return { ok: false, message: asLetter };
		const clash = indexedNameClash(
			to,
			this.items[index].kind,
			this.items.filter((o) => o.name !== from)
		);
		if (clash !== null) return { ok: false, message: clash };

		// L'objet renommé voit sa PROPRE définition réécrite lui aussi : une suite
		// récurrente se cite elle-même (`u(n+1) = 2·u(n)`), et l'oublier la
		// laisserait en attente de son ancien nom.
		this.items[index] = {
			...this.items[index],
			name: to,
			definition: this.#renamedIn(this.items[index], from, to)
		} as AtelierObject;

		// Les dérivées suivent leur fonction : `f′` devient `h′` (sinon la carte
		// `f′` resterait en attente d'une fonction `f` qui n'existe plus)
		this.items.forEach((o, i) => {
			const derivative = derivativeOf(o.name);
			if (derivative?.base !== from) return;
			const renamed = `${to}${"'".repeat(derivative.order)}`;
			this.items[i] = { ...o, name: renamed, definition: `${renamed}(x)` } as AtelierObject;
		});
		// La réciproque aussi : `f⁻¹` devient `h⁻¹` (sa formule se recalcule)
		this.items.forEach((o, i) => {
			if (reciprocalOf(o.name) === from) this.items[i] = { ...o, name: reciprocalName(to) };
		});

		// Les définitions qui citaient l'ancien nom suivent : c'est ce qu'attend
		// un élève, et on le lui dit en rendant la liste. L'objet renommé n'y
		// figure pas — il n'a pas été « mis à jour », il a été renommé.
		const updated: string[] = [];
		this.items.forEach((o, i) => {
			if (o.name === to || derivativeOf(o.name)?.base === to || reciprocalOf(o.name) !== null) {
				return;
			}
			const rewritten = this.#renamedIn(o, from, to);
			// Le premier terme d'une suite peut citer la valeur renommée (S1)
			const firstTerm = isSequence(o) && o.firstTerm === from ? to : undefined;
			// Les bornes d'un ensemble aussi (`[k;5]` → `[m;5]`)
			const interval =
				isFunction(o) && o.interval !== undefined
					? renamedInInterval(o.interval, from, to, o.letter ?? INTERNAL_LETTER)
					: undefined;
			const intervalChanged = isFunction(o) && interval !== o.interval;
			if (rewritten !== o.definition || firstTerm !== undefined || intervalChanged) {
				this.items[i] = {
					...o,
					definition: rewritten,
					...(firstTerm !== undefined && { firstTerm }),
					...(intervalChanged && { interval })
				} as AtelierObject;
				updated.push(o.name);
			}
		});

		// Les diagrammes suivent le nouveau nom, de la liste comme de la partenaire
		for (const [list, chart] of [...this.charts]) {
			const partner = chart.partner === from ? to : chart.partner;
			this.charts.delete(list);
			this.charts.set(list === from ? to : list, { ...chart, partner });
		}

		this.#memory.recomputeAll();
		return { ok: true, updated };
	}

	// ---------------------------------------------------------------------------
	// Modification
	// ---------------------------------------------------------------------------

	/**
	 * @param letter - Pour une fonction : la lettre de l'élève, ou `undefined`
	 *   pour garder la sienne. ⚠️ `definition` est déjà en x (`letter.ts`).
	 * @param interval - Pour une fonction : l'ensemble écrit après « sur », `null`
	 *   pour le retirer (I6), `undefined` pour garder le sien.
	 */
	update(
		name: string,
		definition: string,
		provenance: Provenance = 'url',
		letter?: string,
		interval?: string | null
	): Updated | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return { ok: false, message: `« ${name} » n'existe pas.` };
		// T2 (tableur) : une colonne qui contient des formules se modifie dans la
		// grille, jamais par sa carte ni par `L = …`
		const current = this.items[index];
		if (isList(current) && !this.#gridWriting && entriesOf(current.definition).some(isFormula)) {
			return {
				ok: false,
				message: `${name} est calculée dans la grille : modifie ses cellules dans l’onglet Données.`
			};
		}
		if (letter !== undefined) {
			const refused = letterRejection(
				letter,
				name,
				this.names.filter((n) => n !== name)
			);
			if (refused !== null) return { ok: false, message: refused };
		}

		const dependents = this.#memory.allDependents(name);
		// ⚠️ `build()` fabrique un objet NEUF : ce qui relève de l'affichage doit
		// être reporté à la main, sinon modifier une fonction fait disparaître sa
		// courbe. Même famille que le curseur écrasé (revue #334, point 7) : tout
		// état d'affichage ajouté ici devra être reporté là.
		const previous = this.items[index];
		const keptLetter = letter ?? (isFunction(previous) ? previous.letter : undefined);
		const wanted =
			interval === undefined ? (isFunction(previous) ? previous.interval : undefined) : interval;
		const pieces = this.#checkedPieces(
			previous.kind,
			definition,
			provenance,
			keptLetter,
			definition === previous.definition
		);
		if (!pieces.ok) return pieces;
		// Par morceaux, chaque condition fait l'ensemble : un « sur » d'avant ne reste pas
		const piecewise = piecesOf(definition, readingMode(provenance)) !== null;
		let keptInterval: string | undefined;
		if (wanted !== null && wanted !== undefined && !piecewise) {
			const checked = this.#checkedInterval(
				previous.kind,
				wanted,
				definition,
				provenance,
				keptLetter,
				interval === undefined
			);
			if (!checked.ok) return { ok: false, message: checked.message };
			keptInterval = checked.interval;
		}
		const rebuilt = this.#memory.build(
			name,
			previous.kind,
			definition,
			provenance,
			keptLetter,
			keptInterval,
			// Une liste redéfinie (carte, `L = …`) garde sa colonne : T2
			isList(previous) ? previous.column : undefined
		);
		// K3 (dette n° 2) : le curseur réglé survit à la définition — `build()`
		// en fabrique un neuf, qu'on remplace par l'ancien, élargi si besoin (L1)
		const keptSlider =
			isValue(previous) && previous.slider && isValue(rebuilt) && rebuilt.slider
				? widenedSlider(previous.slider, constantOf(definition, provenance, this.functionNames))
				: undefined;
		// Le rang et le premier terme d'une suite survivent à la définition. Son
		// mode, lui, est REDÉDUIT (revue du lot 5a, B1) : garder « récurrence »
		// sur `u(n) = 2n + 1` faisait valoir u(3) = 5 au lieu de 7, sans un mot.
		// Une récurrence constante (`u(n+1) = 3`) se demande explicitement.
		const keptSequence =
			isSequence(previous) && isSequence(rebuilt)
				? {
						// Tranché par David (revue du lot 5b) : le mode CHOISI est gardé,
						// sauf si la définition se met à se citer (→ récurrence). Calcul dit
						// le mode par la forme tapée (`u(n) =` / `u(n+1) =`) : c'est là que
						// le cas B1 du lot 5a (u(3) = 5 au lieu de 7) est réglé.
						mode: rebuilt.mode === 'recurrence' ? rebuilt.mode : previous.mode,
						firstIndex: previous.firstIndex,
						firstTerm: previous.firstTerm
					}
				: undefined;
		this.items[index] = {
			...rebuilt,
			...keptSequence,
			...(previous.plotted && { plotted: true }),
			...(isFunction(previous) && isFunction(rebuilt) && previous.inFigure && { inFigure: true }),
			// Un point ou une courbe garde son dessin (lot 4b) : la définition change, pas la couleur
			...((isFunction(previous) || isSequence(previous) || isFigureObject(previous)) &&
				previous.display && { display: previous.display }),
			...(keptSlider && { slider: keptSlider }),
			// Le curseur affiché à la main reste affiché, tant que la valeur en a un
			...(isValue(previous) && previous.sliderShown && keptSlider && { sliderShown: true })
		} as AtelierObject;
		this.#dropImpossibleCobweb(index);
		this.#memory.recomputeAll();

		return { ok: true, object: this.get(name)!, recomputed: dependents };
	}

	// ---------------------------------------------------------------------------
	// Suppression
	// ---------------------------------------------------------------------------

	remove(name: string): Removed | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return { ok: false, message: `« ${name} » n'existe pas.` };

		const broken = this.#memory.allDependents(name);
		this.items.splice(index, 1);
		this.charts.delete(name);
		// Les diagrammes dont elle donnait les effectifs disparaissent avec elle :
		// sinon, une liste recréée sous ce nom s'y rattacherait en silence
		for (const [list, chart] of [...this.charts]) {
			if (chart.partner === name) this.charts.delete(list);
		}
		this.#memory.recomputeAll();

		return { ok: true, broken };
	}

	/**
	 * Ce qu'emporterait la suppression de `name` : ses dépendants, directs ou en
	 * chaîne, dans l'ordre des cartes (lot B, N2 et L1).
	 */
	removalOf(name: string): readonly string[] {
		const dependents = new Set(this.#memory.allDependents(name));
		// Un cycle (`f` cite `g` qui cite `f`) ramène `name` parmi ses propres
		// dépendants : il serait annoncé et compté deux fois (revue du lot B)
		dependents.delete(name);
		return this.items.filter((o) => dependents.has(o.name)).map((o) => o.name);
	}

	/**
	 * Supprimer `name` ET ses dépendants (décision de David, 2026-10-05 : ils ne
	 * restent plus « en attente »). La confirmation est l'affaire de la vue.
	 *
	 * Le reçu rendu permet UNE annulation, tant que rien d'autre n'a changé.
	 */
	removeWithDependents(name: string): RemovedWithDependents | Refused {
		return this.step(`supprimer ${displayName(name)}`, () => this.#removeWithDependents(name));
	}

	/**
	 * @param unnamed - Retirer le NOM d'une colonne : ce qui fait partie du même
	 *   geste (y verser ses cellules), fait avant de noter la révision — sinon
	 *   « Annuler » se croirait dépassé par un changement venu d'ailleurs. Sans
	 *   lui, c'est une suppression : les colonnes des listes supprimées sont
	 *   vidées, titre compris (T3).
	 */
	#removeWithDependents(name: string, unnamed?: () => void): RemovedWithDependents | Refused {
		if (this.get(name) === undefined) {
			return { ok: false, message: `« ${displayName(name)} » n'existe pas.` };
		}
		const removed = [name, ...this.removalOf(name)];
		const gone = new Set(removed);
		const charts = [...this.charts].filter(
			([list, c]) => gone.has(list) || gone.has(c.partner ?? '')
		);
		const columns = this.items.flatMap((o) => (isList(o) && gone.has(o.name) ? [o.column] : []));

		this.items = this.items.filter((o) => !gone.has(o.name));
		for (const [list] of charts) this.charts.delete(list);
		this.#memory.recomputeAll();
		if (unnamed !== undefined) unnamed();
		else for (const column of columns) this.titles.delete(column);

		const receipt: RemovedWithDependents = { ok: true, removed };
		if (this.#openStep !== null) this.#receipts.set(receipt, this.#openStep);
		return receipt;
	}

	/**
	 * Annuler la suppression de ce reçu (le toast « Annuler »). Refusé — et rien
	 * ne bouge — si elle n'est plus la dernière étape : une autre l'a suivie, elle
	 * est déjà annulée, ou l'atelier a changé depuis (L4). Ctrl+Z et le bouton
	 * Annuler de la barre, eux, défont toujours la dernière étape.
	 */
	undoRemoval(receipt: RemovedWithDependents): boolean {
		const token = this.#receipts.get(receipt);
		if (token === undefined || this.#stepDepth > 0) return false;
		this.#capture(this.#photo());
		if (token.id === null || token.id !== this.#history.topId) {
			this.#publish();
			return false;
		}
		return this.undo() !== null;
	}

	// ---------------------------------------------------------------------------
	// Annuler / Rétablir (lot 5)
	// ---------------------------------------------------------------------------

	/**
	 * Faire de `run` UNE étape d'Annuler / Rétablir, nommée `label` (« supprimer
	 * f »). Emboîtée dans une autre, elle se fond dans la plus externe : une ligne
	 * de console qui fait cent mises à jour puis crée deux listes est une étape.
	 * Une étape qui ne change rien (un calcul) n'est pas gardée.
	 *
	 * `gesture` : la clé d'un geste CONTINU (un curseur glissé, un champ tapé à
	 * chaque frappe, PR 2). Ses écritures se fondent dans une seule étape jusqu'à
	 * `endGesture()` — décision de David : « tout un glissé = une étape ».
	 */
	step<T>(label: string, run: () => T, gesture?: string): T {
		if (this.#stepDepth > 0 || this.#restoring) return run();
		const before = this.#photo();
		this.#capture(before);
		const token: StepToken = { id: null };
		this.#openStep = token;
		this.#stepDepth++;
		try {
			return run();
		} finally {
			this.#stepDepth--;
			this.#openStep = null;
			const after = this.#photo();
			token.id = this.#history.push({ label, before, after }, gesture);
			this.#lastStepId = token.id;
			this.#baseline = after;
			this.#publish();
		}
	}

	/**
	 * L'identifiant de l'étape que la dernière `step` a gardée (ou dans laquelle
	 * elle s'est fondue), `null` si elle n'a rien changé : la console l'attache à
	 * sa ligne, pour la barrer quand l'étape est annulée.
	 */
	get lastStepId(): number | null {
		return this.#lastStepId;
	}

	/**
	 * L'étape qu'Annuler défera maintenant, `null` sans étape : le toast d'un
	 * chargement ou de « Repartir de zéro » ne défait que la sienne (lot 5, PR 3).
	 */
	get topStepId(): number | null {
		return this.#history.topId;
	}

	/**
	 * L'étape `stepId` est-elle celle qu'Annuler défera maintenant ? Une
	 * modification faite hors étape depuis compte (`#capture`) : Annuler la
	 * déferait, elle, et pas `stepId` (revue de #1524, toast d'un remplacement).
	 */
	isTopStep(stepId: number): boolean {
		if (this.#stepDepth > 0) return false;
		this.#capture(this.#photo());
		this.#publish();
		return this.#history.topId === stepId;
	}

	/** Une étape est-elle ouverte ? Une `step` appelée dedans s'y fond. */
	get inStep(): boolean {
		return this.#stepDepth > 0;
	}

	/** Fermer le geste continu en cours : le prochain fera une nouvelle étape. */
	endGesture(): void {
		this.#draggedPoint = null;
		this.#history.seal();
	}

	/**
	 * Un point est-il glissé à la souris (`dragPoint` jusqu'à `endGesture`) ?
	 * Annuler / Rétablir attendent le relâcher : défaire l'étape en plein geste,
	 * c'est la voir renaître au mouvement suivant.
	 */
	get draggingPoint(): boolean {
		return this.#draggedPoint !== null;
	}

	/**
	 * Faire `run` sans étape, et sans qu'Annuler le défasse ensuite : la carte
	 * prête à taper d'un atelier vide (B3) n'est pas un geste de l'élève.
	 */
	untracked<T>(run: () => T): T {
		if (this.#stepDepth > 0) return run();
		const restoring = this.#restoring;
		this.#restoring = true;
		try {
			return run();
		} finally {
			this.#restoring = restoring;
			if (this.#baseline !== null) this.#baseline = this.#photo();
		}
	}

	/** Défaire la dernière étape ; rend son nom, ou `null` s'il n'y a rien à annuler. */
	undo(): string | null {
		return this.undoStep()?.label ?? null;
	}

	/** Refaire la dernière étape annulée ; rend son nom, ou `null`. */
	redo(): string | null {
		return this.redoStep()?.label ?? null;
	}

	/** Comme `undo`, avec l'identifiant de l'étape : la console barre sa ligne. */
	undoStep(): MovedStep | null {
		if (this.#stepDepth > 0) return null;
		this.#capture(this.#photo());
		const step = this.#history.undo();
		if (step !== null) {
			this.#apply(step.before);
			this.#swapSettings(step.id);
			this.#left(step.id, step.after);
		}
		this.#publish();
		return step === null ? null : { id: step.id, label: step.label };
	}

	/** Comme `redo`, avec l'identifiant de l'étape : la console débarre sa ligne. */
	redoStep(): MovedStep | null {
		if (this.#stepDepth > 0) return null;
		// Un changement fait après l'annulation a déjà oublié ce qui restait à rétablir
		this.#capture(this.#photo());
		const step = this.#history.redo();
		if (step !== null) {
			this.#apply(step.after);
			this.#swapSettings(step.id);
			this.#left(step.id, step.before);
		}
		this.#publish();
		return step === null ? null : { id: step.id, label: step.label };
	}

	/**
	 * La photo de l'atelier : ce que `serialize()` range, plus ce qui doit
	 * s'annuler sans y être — les diagrammes affichés (Q37) et la graine, rangée
	 * seulement quand la grille tire au hasard. Le réglage des angles, le repère
	 * de la vue Géométrie et le mode de la console n'en sont pas : ce sont des
	 * réglages, pas des gestes.
	 */
	#photo(): string {
		const photo: AtelierPhoto = {
			state: this.serialize(),
			charts: [...this.charts].map(([list, chart]) => [list, { ...chart }]),
			seed: this.#seed,
			provenances: this.items.flatMap((o): [string, Provenance][] =>
				o.provenance === undefined ? [] : [[o.name, o.provenance]]
			)
		};
		return JSON.stringify(photo);
	}

	/** Un changement fait hors étape devient sa propre étape : Annuler ne le perd jamais. */
	#capture(current: string): void {
		if (this.#baseline !== null && current !== this.#baseline) {
			this.#history.push({ label: OUTSIDE_STEP_LABEL, before: this.#baseline, after: current });
		}
		this.#baseline = current;
	}

	/**
	 * Remettre une photo. Comme `restore()`, sauf ce que `restore()` remet à zéro
	 * pour un chargement et qu'une annulation doit garder : les lois des variables
	 * aléatoires (`#laws`) et le repère de la vue Géométrie.
	 */
	#apply(text: string): void {
		const photo = JSON.parse(text) as AtelierPhoto;
		const frame = this.#figureFrame;
		const laws = [...this.#laws];
		this.#restoring = true;
		try {
			this.#restoreState(
				{ ...photo.state, grid: { ...photo.state.grid, seed: photo.seed } },
				new Map(photo.provenances)
			);
		} finally {
			this.#restoring = false;
		}
		this.#figureFrame = frame;
		for (const [variable, head] of laws) this.#laws.set(variable, head);
		for (const [list, chart] of photo.charts) this.charts.set(list, chart);
		this.#baseline = this.#photo();
	}

	#settings(): AtelierSettings {
		return { figureFrame: this.#figureFrame, laws: [...this.#laws] };
	}

	/** Une étape de `replaceWith` franchie : ses réglages d'en face contre ceux de l'écran. */
	#swapSettings(id: number): void {
		const across = this.#settingsAcross.get(id);
		if (across === undefined) return;
		this.#settingsAcross.set(id, this.#settings());
		this.#figureFrame = across.figureFrame;
		this.#laws = new Map(across.laws);
	}

	/** Une étape de `replaceWith` quittée : son `onLeave` reçoit l'atelier quitté. */
	#left(id: number, photo: string): void {
		const onLeave = this.#onLeave.get(id);
		if (onLeave !== undefined) onLeave((JSON.parse(photo) as AtelierPhoto).state);
	}

	/**
	 * Une modification hors de toute étape (revue de #1517) : la barre le dit
	 * tout de suite — « Annuler : modifier l'atelier » —, sans attendre la
	 * prochaine étape qui la rangera (`#capture`). Rien n'est photographié ici :
	 * une modification par cran resterait coûteuse.
	 */
	#touchedOutsideStep(): void {
		if (this.#stepDepth > 0 || this.#restoring || this.#baseline === null) return;
		if (this.history.undo === OUTSIDE_STEP_LABEL && this.history.redo === null) return;
		this.history = {
			undo: OUTSIDE_STEP_LABEL,
			redo: null,
			steps: this.#history.size + 1
		};
	}

	#publish(): void {
		this.history = {
			undo: this.#history.undoLabel,
			redo: this.#history.redoLabel,
			steps: this.#history.size
		};
	}

	#forgetHistory(): void {
		this.#history.clear();
		this.#onLeave.clear();
		this.#settingsAcross.clear();
		this.#baseline = null;
		this.#publish();
	}

	// ---------------------------------------------------------------------------
	// Repère de la vue Figure
	// ---------------------------------------------------------------------------

	/** Le repère de la vue Figure est-il affiché ? (F3) */
	get figureFrame(): boolean {
		return this.#figureFrame;
	}

	/** Afficher ou masquer le repère de la vue Figure (F3) — sans rien enregistrer. */
	setFigureFrame(shown: boolean): void {
		this.#figureFrame = shown;
	}

	/**
	 * L'unité des mesures d'angle (réglage « Angles », 2026-10-18) : un réglage de
	 * ce navigateur, hors `serialize()`, comme le repère de la vue Figure.
	 */
	#angleUnit = $state<AngleUnit>(DEFAULT_ANGLE_UNIT);

	get angleUnit(): AngleUnit {
		return this.#angleUnit;
	}

	/**
	 * Le mode de la console (exact / décimal), que la carte d'une mesure recopie
	 * pour dire ce que dit Calcul (`valueAnswerOf`, revue de la PR 2). Posé par le
	 * pupitre après chaque saisie ; hors `serialize()`.
	 */
	#calcMode = $state<'exact' | 'decimal'>('exact');

	get calcMode(): 'exact' | 'decimal' {
		return this.#calcMode;
	}

	setCalcMode(mode: 'exact' | 'decimal'): void {
		this.#calcMode = mode;
	}

	/**
	 * Le déplacement des points à la souris (réglage, 2026-10-22) : aimanté ou
	 * fluide. Un réglage de ce navigateur, hors `serialize()` ; rien à recalculer.
	 */
	#pointDragMode = $state<PointDragMode>(DEFAULT_POINT_DRAG_MODE);

	get pointDragMode(): PointDragMode {
		return this.#pointDragMode;
	}

	setPointDragMode(mode: PointDragMode): void {
		this.#pointDragMode = mode;
	}

	/**
	 * Les simplifications qui changent le domaine (réglage, tidy-conditions,
	 * 2026-10-26) : garder l'écriture, ou simplifier en disant la condition.
	 * Lu à la création d'une ligne seulement ; hors `serialize()`.
	 */
	#domainMode = $state<DomainMode>(DEFAULT_DOMAIN_MODE);

	get domainMode(): DomainMode {
		return this.#domainMode;
	}

	setDomainMode(mode: DomainMode): void {
		this.#domainMode = mode;
	}

	/** Le pixel que suit un point glissé ou posé : en fluide seulement, s'il est connu. */
	fluidPixel(pixel: number): number | null {
		return this.#pointDragMode === 'fluid' && pixel > 0 ? pixel : null;
	}

	/** Changer l'unité des angles recalcule les mesures d'angle (`T = angle(…)`). */
	setAngleUnit(unit: AngleUnit): void {
		if (unit === this.#angleUnit) return;
		this.#angleUnit = unit;
		this.#memory.recomputeAll();
	}

	// ---------------------------------------------------------------------------
	// Diagrammes des listes (vue Données)
	// ---------------------------------------------------------------------------

	/** Le diagramme affiché sous cette liste, s'il y en a un. */
	chartOf(name: string): ListChartState | undefined {
		const chart = this.charts.get(name);
		if (chart?.kind === undefined) return chart;
		// Une liste redevenue numérique n'a que des bâtons : un « circulaire »
		// resté collé faisait mentir le bouton (revue)
		const list = this.get(name);
		const qualitative = list !== undefined && isList(list) && list.categories !== undefined;
		return qualitative ? chart : { partner: chart.partner };
	}

	/**
	 * Afficher ou retirer le diagramme d'une liste. Le même geste avec une autre
	 * partenaire remplace le diagramme au lieu de le retirer.
	 *
	 * @returns le diagramme est-il affiché après le geste ?
	 */
	toggleChart(name: string, partner: string | null, kind: ListChartKind = 'barres'): boolean {
		return this.step(`diagramme de ${displayName(name)}`, () =>
			this.#toggleChart(name, partner, kind)
		);
	}

	#toggleChart(name: string, partner: string | null, kind: ListChartKind): boolean {
		const shown = this.chartOf(name);
		if (shown?.partner === partner && (shown.kind ?? 'barres') === kind) {
			this.charts.delete(name);
			return false;
		}
		// Le genre n'est noté que pour un circulaire : les bâtons gardent leur forme v1
		this.charts.set(name, { partner, ...(kind !== 'barres' && { kind }) });
		return true;
	}

	// ---------------------------------------------------------------------------
	// Grille (vue Données) — tableur intégré, lot 1
	// ---------------------------------------------------------------------------

	/** La colonne de la liste `name`, ou `undefined` si ce n'est pas une liste. */
	columnOf(name: string): number | undefined {
		const object = this.get(name);
		return object !== undefined && isList(object) ? object.column : undefined;
	}

	/** La liste qui occupe cette colonne, s'il y en a une. */
	listAt(column: number): ListObject | undefined {
		return this.items.find((o): o is ListObject => isList(o) && o.column === column);
	}

	/**
	 * Ce que vaut une cellule : rien, un nombre (exact ou approché), un mot, ou
	 * une erreur avec sa phrase. Une formule vaut ce que le moteur a calculé.
	 */
	cellValue(column: number, row: number): CellValue {
		const text = this.cell(column, row);
		if (!isFormula(text)) return plainValue(text);
		return this.#values.get(cellName(column, row)) ?? { kind: 'empty' };
	}

	/**
	 * Le nombre de formules, HORS de la colonne de la liste `name`, qui se
	 * videront si la liste est supprimée (T3, T5) : celles qui citent une de ses
	 * cases remplies, et celles qui en dépendent en chaîne — la confirmation le dit.
	 */
	citingCells(name: string): number {
		const column = this.columnOf(name);
		if (column === undefined) return 0;
		const letter = columnLetter(column);
		const texts = gridTexts(this.#entriesByColumn, this.cells);
		// Les cases de la colonne qui ont aujourd'hui une valeur : elles disparaîtront
		const vanishing = new Set([...texts.keys()].filter((address) => address.startsWith(letter)));
		// Puis, de proche en proche, les formules d'AUTRES colonnes qui en dépendent
		// (C1 = B1, B1 = A1 : les deux se vident) — seulement celles qui ont une
		// valeur aujourd'hui : une formule déjà vide ne change pas (revue)
		const counted = new Set<string>();
		let grew = true;
		while (grew) {
			grew = false;
			for (const [address, text] of texts) {
				if (vanishing.has(address) || address.startsWith(letter)) continue;
				if (!referencesIn(text).some((ref) => vanishing.has(ref))) continue;
				vanishing.add(address);
				const at = readCellName(address);
				if (at !== null && this.cellValue(at.column, at.row).kind !== 'empty') counted.add(address);
				grew = true;
			}
		}
		return counted.size;
	}

	/** Le texte brut d'une cellule (ligne 1 à 200), `''` si elle est vide. */
	cell(column: number, row: number): string {
		const entries = this.#entriesByColumn.get(column);
		if (entries !== undefined) return entries[row - 1] ?? '';
		return this.cells.get(cellName(column, row)) ?? '';
	}

	/** Le titre d'une colonne (T4), `''` sans titre. */
	titleOf(column: number): string {
		return this.titles.get(column) ?? '';
	}

	/**
	 * Poser le titre d'une colonne ; vide, le retirer. `recorded: false` : sans
	 * étape propre (`.relever`, dont la ligne de console est l'étape).
	 */
	setTitle(
		column: number,
		text: string,
		options: { readonly recorded?: boolean } = {}
	): { ok: true } | Refused {
		if (!isInGrid(column, 1)) {
			return { ok: false, message: 'Cette colonne est hors de la grille (A à Z).' };
		}
		const title = text.trim();
		if (title.length > MAX_TITLE_LENGTH) {
			return { ok: false, message: `Un titre garde au plus ${MAX_TITLE_LENGTH} caractères.` };
		}
		if (title === this.titleOf(column)) return { ok: true };
		const write = () => {
			if (title === '') this.titles.delete(column);
			else this.titles.set(column, title);
			this.revision++;
		};
		// `recorded: false` (`.relever`) : pas d'étape à lui — la ligne de console
		// qui l'appelle en est une, qui l'emporte (lot 5)
		if (options.recorded === false) write();
		else this.step(`titre de la colonne ${columnLetter(column)}`, write);
		return { ok: true };
	}

	/**
	 * Coller un tableau à partir d'une cellule (§4), tout ou rien. Une première
	 * ligne de mots au-dessus de nombres devient les titres des colonnes (T4).
	 * Un tableau qui déborde de A1-Z200 est refusé ENTIER, avec sa taille :
	 * jamais tronqué en silence (Q3).
	 */
	pasteTable(
		column: number,
		row: number,
		table: readonly (readonly string[])[],
		/**
		 * Copié DANS la grille, depuis cette case : les formules se décalent comme
		 * une recopie (Q-L2-4), et aucune ligne de titres n'est devinée.
		 */
		origin?: { readonly column: number; readonly row: number },
		/** Copié DANS la grille : la mise en forme de chaque case copiée (Q-MF-4). */
		styles?: readonly (readonly CellStyle[])[]
	): { ok: true } | Refused {
		if (origin !== undefined) {
			table = table.map((cells) =>
				cells.map((text) => shiftFormula(text, column - origin.column, row - origin.row))
			);
		}
		const titles = origin === undefined && hasTitleRow(table) ? table[0] : null;
		const body = titles === null ? table : table.slice(1);
		const width = Math.max(titles?.length ?? 0, ...body.map((cells) => cells.length));
		if (width === 0) return { ok: true };
		if (column + width > GRID_COLUMNS) {
			return {
				ok: false,
				message: `${width} colonnes à partir de la colonne ${columnLetter(column)} : la grille s’arrête à la colonne Z. Rien n’a été collé.`
			};
		}
		if (row + body.length - 1 > GRID_ROWS) {
			return {
				ok: false,
				message: `${body.length} lignes à partir de la ligne ${row} : la grille en garde ${GRID_ROWS}. Rien n’a été collé.`
			};
		}
		const single = body.length === 1 && body[0].length === 1 && titles === null;
		// Une case seule avec « ; » se répartit vers le bas, comme tapée (P2). Dans
		// un tableau, une case avec « ; » est refusée : la relire `3,4` en ferait
		// un faux nombre, la répartir écraserait les lignes du dessous (revue)
		// (une formule garde son « ; » : il sépare des arguments, `=max(1 ; A1)`)
		const withSemicolon = single
			? undefined
			: body.flat().find((text) => text.includes(';') && !isFormula(text));
		if (withSemicolon !== undefined) {
			return {
				ok: false,
				message: `La case « ${withSemicolon} » contient un « ; » : sépare les cases par des tabulations (copie depuis un tableur). Rien n’a été collé.`
			};
		}
		// Jamais tronqué en silence (Q3) : un titre trop long refuse le collage
		const longTitle = titles?.find((title) => title.trim().length > MAX_TITLE_LENGTH);
		if (longTitle !== undefined) {
			return {
				ok: false,
				message: `Le titre « ${longTitle.trim().slice(0, 20)}… » dépasse ${MAX_TITLE_LENGTH} caractères. Rien n’a été collé.`
			};
		}
		// Les retours à la ligne d'une case (Excel) deviennent des espaces
		const edits = body.flatMap((cells, i) =>
			cells.map((text, j) => ({
				column: column + j,
				row: row + i,
				text: text.replace(/\s*\n\s*/g, ' ').trim()
			}))
		);
		// La mise en forme copiée suit le collage (Q-MF-4) ; le plafond se juge
		// AVANT d'écrire : tout ou rien (revue)
		const pasted: FormatZone[] = [];
		styles?.forEach((line, i) =>
			line.forEach((style, j) => {
				const target = { left: column + j, right: column + j, top: row + i, bottom: row + i };
				pasted.push({ zone: target, patch: patchOf(style) });
			})
		);
		if (this.#formatsWith(pasted) === null) return { ok: false, message: FORMATS_FULL };
		// Cases, titres, mise en forme : UN geste, qu'une seule annulation défait (T6)
		return this.step('coller dans la grille', () => {
			const written = this.editCells(edits);
			if (!written.ok) return written;
			titles?.forEach((title, j) => {
				if (title.trim() !== '') this.setTitle(column + j, title);
			});
			return this.#addFormats(pasted);
		});
	}

	/**
	 * Recopier vers le bas (§5) : la première ligne de la zone, sur toutes les
	 * suivantes ; les références relatives se décalent, `$` les fige, une valeur
	 * se recopie telle quelle. Un seul geste (T6), tout ou rien.
	 */
	fillDown(zone: {
		readonly left: number;
		readonly right: number;
		readonly top: number;
		readonly bottom: number;
	}): { ok: true } | Refused {
		if (zone.bottom > GRID_ROWS) {
			return {
				ok: false,
				message: `Recopier jusqu’à la ligne ${zone.bottom} : la grille en garde ${GRID_ROWS}. Rien n’a été recopié.`
			};
		}
		const edits: CellEdit[] = [];
		for (let column = zone.left; column <= zone.right; column++) {
			const source = this.cell(column, zone.top);
			for (let row = zone.top + 1; row <= zone.bottom; row++) {
				edits.push({ column, row, text: shiftFormula(source, 0, row - zone.top) });
			}
		}
		if (edits.length === 0) return { ok: true };
		// La mise en forme de la première ligne suit la recopie (Q-MF-4), dans le même geste
		const styles: FormatZone[] = [];
		for (let column = zone.left; column <= zone.right; column++) {
			const target = { left: column, right: column, top: zone.top + 1, bottom: zone.bottom };
			styles.push({ zone: target, patch: patchOf(this.styleAt(column, zone.top)) });
		}
		// Tout ou rien : le plafond de mise en forme se juge AVANT d'écrire (revue)
		if (this.#formatsWith(styles) === null) return { ok: false, message: FORMATS_FULL };
		return this.step('recopier vers le bas', () => {
			const written = this.editCells(edits);
			if (!written.ok) return written;
			return this.#addFormats(styles);
		});
	}

	// ---------------------------------------------------------------------------
	// Mise en forme (reprise de V4, 2026-10-18)
	// ---------------------------------------------------------------------------

	/** Le style d'une case (`{}` sans mise en forme). */
	styleAt(column: number, row: number): CellStyle {
		return cellStyleAt(this.#formats, column, row);
	}

	/** Les zones de mise en forme, dans l'ordre (lues par la vue et par la fusion). */
	get formats(): readonly FormatZone[] {
		return this.#formats;
	}

	/** Mettre en forme une zone (Q-MF-2) : un geste de la grille, annulable (T6). */
	applyStyle(zone: GridZone, patch: StylePatch): { ok: true } | Refused {
		if (!zoneInGrid(zone)) return { ok: false, message: 'Cette zone sort de la grille.' };
		const refusal = patchRefusal(patch);
		if (refusal !== null) return { ok: false, message: refusal };
		return this.step('mise en forme', () => this.#addFormats([{ zone, patch }]));
	}

	/** « Effacer la mise en forme » de la zone. */
	clearStyle(zone: GridZone): { ok: true } | Refused {
		return this.applyStyle(zone, CLEAR_PATCH);
	}

	/**
	 * Des zones reçues d'un autre atelier (T7, `mergeInto`) : posées comme un geste,
	 * sans contrôle du patch déjà validé au rangement.
	 */
	adoptFormats(formats: readonly FormatZone[]): { ok: true } | Refused {
		return formats.length === 0 ? { ok: true } : this.#addFormats(formats);
	}

	/**
	 * Ajouter des zones, puis ranger la mise en forme sous sa forme CANONIQUE
	 * (`normalizeFormats`) : effacer retire vraiment, un bloc collé redevient un
	 * rectangle, un geste sans effet n'est pas noté (revue de la PR 1).
	 */
	#addFormats(added: readonly FormatZone[]): { ok: true } | Refused {
		const after = this.#formatsWith(added);
		if (after === null) return { ok: false, message: FORMATS_FULL };
		if (sameFormats(after, this.#formats)) return { ok: true };
		this.#setFormats(after);
		return { ok: true };
	}

	/** La mise en forme canonique avec ces zones en plus, ou `null` au-delà du plafond. */
	#formatsWith(added: readonly FormatZone[]): FormatZone[] | null {
		if (added.length === 0) return [...this.#formats];
		const after = normalizeFormats([...this.#formats, ...added]);
		// « Effacer » passe toujours : effacer une case découpe un rectangle et peut
		// dépasser le plafond, et l'élève doit pouvoir s'en sortir (contre-revue)
		if (added.every((zone) => isRemoval(zone.patch))) return after;
		return after.length > MAX_FORMAT_ZONES ? null : after;
	}

	/**
	 * Faire de `run` UN geste de la grille (une seule annulation) : la fusion d'un
	 * atelier reçu écrit cases et mise en forme ensemble (revue).
	 */
	asOneGesture<T>(run: () => T): T {
		return this.step('modifier la grille', run);
	}

	#setFormats(formats: readonly FormatZone[]): void {
		this.#formats = formats;
		this.revision++;
	}

	/**
	 * Tabuler une fonction (lot 3) : deux colonnes de formules dans les deux
	 * premières colonnes libres — abscisses `-2`, `=A1+0,5`…, images `=f(A1)`… —
	 * titrées `x` et `f(x)`. Un seul geste (T6), tout ou rien ; jamais
	 * d'écrasement (Q-L3-4 : tabuler deux fois écrit deux nouvelles colonnes).
	 */
	tabulate(request: TabulationRequest):
		| {
				ok: true;
				columns: [number, number];
				rows: number;
				note: string | null;
		  }
		| Refused {
		const object = this.get(request.name);
		const [x = 0, image = 1] = this.freeColumns;
		const letter = object === undefined ? INTERNAL_LETTER : typedLetterOf(this, object);
		const plan = planTabulation(object, request, letter, { x, image });
		if (!plan.ok) return plan;
		if (this.freeColumns.length < 2) {
			return { ok: false, message: 'Il faut deux colonnes libres dans la grille.' };
		}
		const written = this.step(`tabuler ${displayName(request.name)}`, () => {
			const edited = this.editCells(plan.edits);
			if (!edited.ok) return edited;
			this.setTitle(x, plan.titles[0]);
			this.setTitle(image, plan.titles[1]);
			return { ok: true } as const;
		});
		if (!written.ok) return written;
		// La dernière abscisse telle que la case la montre (`12/7`), jamais un flottant
		const last = this.cellValue(x, plan.rows);
		const note =
			plan.shortOf === null || last.kind !== 'number'
				? null
				: `Le pas ne tombe pas juste sur ${plan.shortOf} : le tableau s’arrête à ${last.shown}.`;
		return { ok: true, columns: [x, image], rows: plan.rows, note };
	}

	/**
	 * La zone utilisée : colonnes jusqu'à la dernière nommée ou remplie, lignes
	 * jusqu'à la dernière remplie. La vue y ajoute sa marge.
	 */
	get usedExtent(): { readonly columns: number; readonly rows: number } {
		let columns = 0;
		let rows = 0;
		for (const [column, entries] of this.#entriesByColumn) {
			columns = Math.max(columns, column + 1);
			rows = Math.max(rows, entries.length);
		}
		for (const address of this.cells.keys()) {
			const at = readCellName(address);
			if (at === null) continue;
			columns = Math.max(columns, at.column + 1);
			rows = Math.max(rows, at.row);
		}
		return { columns, rows };
	}

	/**
	 * Écrire des cellules, en un seul geste (saisie, collage, effacement). Un
	 * texte avec « ; » se répartit vers le bas (P2). Tout ou rien : une cellule
	 * hors de la grille ou trop longue refuse le geste entier.
	 */
	editCells(edits: readonly CellEdit[]): { ok: true } | Refused {
		return this.step('modifier la grille', () => this.#editCells(edits));
	}

	#editCells(edits: readonly CellEdit[]): { ok: true } | Refused {
		// `=a2+1` → `=A2+1` (lot 2) ; une formule n'est jamais répartie (P2)
		const spread = edits.flatMap((edit) =>
			spreadText(edit.row, edit.text).map((piece) => ({
				column: edit.column,
				row: piece.row,
				text: normalizeFormula(piece.text)
			}))
		);
		for (const edit of spread) {
			if (edit.row > GRID_ROWS && Number.isInteger(edit.row)) {
				return {
					ok: false,
					message: `Ces valeurs dépassent la ligne ${GRID_ROWS} : la grille en garde ${GRID_ROWS}.`
				};
			}
			if (!isInGrid(edit.column, edit.row)) {
				return { ok: false, message: 'Cette cellule est hors de la grille (A1 à Z200).' };
			}
			if (edit.text.length > MAX_CELL_LENGTH) {
				return {
					ok: false,
					message: `Une cellule garde au plus ${MAX_CELL_LENGTH} caractères.`
				};
			}
		}

		// Un geste sans effet ne compte pas : il ferait monter `revision`, et
		// « Annuler » une suppression deviendrait impossible (revue)
		// Une case écrite deux fois dans le geste (`1 ; 2` en A1, puis 9 en A2) :
		// la dernière écriture compte, une seule fois (revue de la PR 3a)
		const latest = new Map(spread.map((edit) => [cellName(edit.column, edit.row), edit]));
		const changes = [...latest.values()].filter(
			(edit) => this.cell(edit.column, edit.row) !== edit.text
		);

		// Les colonnes nommées : une réécriture de la liste par colonne touchée,
		// vérifiée AVANT d'écrire quoi que ce soit (tout ou rien)
		const rewritten = new Map<number, string[]>();
		for (const edit of changes) {
			const list = this.listAt(edit.column);
			if (list === undefined) continue;
			const entries = rewritten.get(edit.column) ?? [...entriesOf(list.definition)];
			while (entries.length < edit.row) entries.push('');
			entries[edit.row - 1] = edit.text;
			rewritten.set(edit.column, entries);
		}
		for (const [column, entries] of rewritten) {
			const tooLong = definitionTooLong(column, entries);
			if (tooLong !== null) return { ok: false, message: tooLong };
		}

		let unnamedChanged = false;
		for (const edit of changes) {
			if (this.listAt(edit.column) !== undefined) continue;
			const address = cellName(edit.column, edit.row);
			if (edit.text === '') this.cells.delete(address);
			else this.cells.set(address, edit.text);
			unnamedChanged = true;
		}
		this.#gridWriting = true;
		try {
			for (const [column, entries] of rewritten) {
				this.update(this.listAt(column)!.name, definitionFrom(entries));
			}
		} finally {
			this.#gridWriting = false;
		}
		// Une colonne sans nom ne touche aucun objet : pas de recalcul des objets,
		// mais les formules (lot 2) et la sauvegarde doivent l'entendre
		if (unnamedChanged && rewritten.size === 0) {
			this.#recomputeGrid();
			this.revision++;
		}
		return { ok: true };
	}

	/**
	 * Nommer une colonne : elle devient la liste `name`, avec ses cellules
	 * (phase 0 §1). Les refus de nom sont ceux d'aujourd'hui (`create`).
	 */
	nameColumn(column: number, name: string): Created | Refused {
		return this.step(`nommer la colonne ${columnLetter(column)}`, () =>
			this.#nameColumn(column, name)
		);
	}

	#nameColumn(column: number, name: string): Created | Refused {
		if (!isInGrid(column, 1)) {
			return { ok: false, message: 'Cette colonne est hors de la grille (A à Z).' };
		}
		const named = this.listAt(column);
		if (named !== undefined) {
			return {
				ok: false,
				message: `La colonne ${columnLetter(column)} est déjà la liste ${named.name}.`
			};
		}
		// Les cellules passent à la liste : retirées de la grille AVANT la création,
		// sinon la colonne ne serait pas libre ; remises si la création est refusée
		const entries: string[] = [];
		const moved: [string, string][] = [];
		for (let row = 1; row <= GRID_ROWS; row++) {
			const address = cellName(column, row);
			const text = this.cells.get(address);
			if (text === undefined) continue;
			while (entries.length < row - 1) entries.push('');
			entries.push(text);
			moved.push([address, text]);
		}
		// Rangée trop longue, la liste serait écartée au rechargement — avec ses cellules
		const tooLong = definitionTooLong(column, entries);
		if (tooLong !== null) return { ok: false, message: tooLong };
		for (const [address] of moved) this.cells.delete(address);
		const created = this.create({
			kind: 'list',
			name,
			definition: definitionFrom(entries),
			column
		});
		if (!created.ok) for (const [address, text] of moved) this.cells.set(address, text);
		return created;
	}

	/**
	 * Retirer le nom d'une colonne : la liste disparaît (suppression en cascade,
	 * à confirmer par la vue), ses cellules restent dans la grille. Le reçu
	 * s'annule comme toute suppression (`undoRemoval`).
	 */
	unnameColumn(column: number): RemovedWithDependents | Refused {
		const list = this.listAt(column);
		if (list === undefined) {
			return { ok: false, message: `La colonne ${columnLetter(column)} n'a pas de nom.` };
		}
		const entries = entriesOf(list.definition);
		return this.step(`retirer le nom de la colonne ${columnLetter(column)}`, () =>
			this.#removeWithDependents(list.name, () => {
				entries.forEach((text, index) => {
					if (text !== '') this.cells.set(cellName(column, index + 1), text);
				});
			})
		);
	}

	/** Ni liste, ni cellule sans nom : une liste peut s'y poser (un titre reste le sien). */
	#holdsNoData(column: number): boolean {
		if (!isInGrid(column, 1) || this.listAt(column) !== undefined) return false;
		for (const address of this.cells.keys()) {
			if (readCellName(address)?.column === column) return false;
		}
		return true;
	}

	/** Libre : ni liste, ni cellule sans nom, ni titre. */
	#isFreeColumn(column: number): boolean {
		return this.#holdsNoData(column) && !this.titles.has(column);
	}

	#firstFreeColumn(): number | undefined {
		for (let column = 0; column < GRID_COLUMNS; column++) {
			if (this.#isFreeColumn(column)) return column;
		}
		return undefined;
	}

	/** Les colonnes libres, de gauche à droite (fusion d'un atelier reçu, T7). */
	get freeColumns(): readonly number[] {
		const free: number[] = [];
		for (let column = 0; column < GRID_COLUMNS; column++) {
			if (this.#isFreeColumn(column)) free.push(column);
		}
		return free;
	}

	// ---------------------------------------------------------------------------
	// Ranger et relire (§5)
	// ---------------------------------------------------------------------------

	/**
	 * Ce qu'il faut ranger pour reconstruire cet atelier.
	 *
	 * ⚠️ **Ne jamais rendre `this.items` directement.** `structuredClone` — et
	 * tout ce qui sérialise en profondeur — jette `DataCloneError` sur un proxy
	 * `$state` ; le projet l'a déjà payé en production (configuration d'école,
	 * 2026-09-02). Ici chaque champ est recopié, donc ce qui sort est fait de
	 * chaînes ordinaires, clonables.
	 *
	 * `$state.snapshot()` serait redondant tant que seules des primitives sont
	 * recopiées — mesuré : le test reste vert sans lui. Il deviendrait nécessaire
	 * le jour où un champ non primitif entrerait ici (un curseur, un tableau de
	 * valeurs). Vérifié par `serialize.svelte.test.ts`, **dans un navigateur** :
	 * en node les proxies ne sont pas les mêmes objets et rien ne jette.
	 *
	 * Statut, message et manquants ne sont PAS rangés : ils se recalculent à la
	 * relecture. Les ranger reviendrait à relire un verdict devenu faux — par
	 * exemple « en attente de `a` » alors que `a` a été défini entre-temps.
	 */
	serialize(): AtelierState {
		const objects: StoredObject[] = this.items.map((o) => ({
			name: o.name,
			kind: o.kind,
			definition: reciprocalOf(o.name) === null ? o.definition : '',
			// Rangé seulement quand il est vrai : un atelier sans courbe tracée ne
			// paie pas ce champ dans l'URL, qui est le mécanisme de partage.
			...(o.plotted ? { plotted: true } : {}),
			// 𝒞f dans la vue Géométrie (K1) : rangé seulement quand c'est vrai, comme `plotted`
			...(isFunction(o) && o.inFigure ? { inFigure: true } : {}),
			// Recopié champ par champ : `display` est un objet, donc un proxy
			// `$state` — tel quel, `structuredClone` jetterait (voir plus haut).
			...(isFunction(o) && o.display ? { display: compactDisplay(o.display) } : {}),
			// La lettre de l'élève (`f(t)`) : absente pour x, qui ne pèse rien
			...(isFunction(o) && o.letter ? { letter: o.letter } : {}),
			// L'ensemble écrit après « sur » : absent sans intervalle. Celui d'une
			// dérivée se relit sur sa fonction (`ObjectMemory.#inheritIntervals`)
			// Celui d'une réciproque est son ensemble de départ, recalculé (`ObjectMemory.#reciprocals`)
			...(isFunction(o) &&
			o.interval !== undefined &&
			derivativeOf(o.name) === null &&
			reciprocalOf(o.name) === null
				? { interval: o.interval }
				: {}),
			// La carte `f⁻¹` range l'intervalle TAPÉ, jamais sa formule (elle se recalcule)
			...(isFunction(o) && o.reciprocalOn !== undefined ? { reciprocalOn: o.reciprocalOn } : {}),
			// Seulement s'il a été réglé : un curseur par défaut ne pèse rien dans le lien
			...(isValue(o) && o.slider && !isDefaultSlider(o.slider)
				? { slider: { min: o.slider.min, max: o.slider.max, step: o.slider.step } }
				: {}),
			// Le curseur affiché depuis le menu : seulement quand il l'est (pas de version neuve)
			...(isValue(o) && o.sliderShown ? { sliderShown: true } : {}),
			// Le mode toujours (une récurrence constante ne se devine pas), le rang
			// et le premier terme seulement s'ils diffèrent du défaut
			...(isSequence(o) && o.display ? { sequenceDisplay: plainSequenceDisplay(o.display) } : {}),
			// Point ou courbe de la figure (lot 4b) : absent tant que rien n'est réglé
			...(isFigureObject(o) && o.display ? { figureDisplay: plainFigureDisplay(o.display) } : {}),
			...(isSequence(o)
				? {
						mode: o.mode,
						...(o.firstIndex !== 0 && { firstIndex: o.firstIndex }),
						...(o.firstTerm !== '0' && { firstTerm: o.firstTerm })
					}
				: {}),
			// La colonne d'une liste : ses cellules sont sa définition (tableur, T1)
			...(isList(o) ? { column: columnLetter(o.column) } : {})
		}));
		// Les cellules des colonnes sans nom, absentes quand il n'y en a pas : un
		// atelier sans grille ne paie rien dans le lien
		const cells = Object.fromEntries(
			[...this.cells].map(([address, text]) => [address, storedCellText(text)])
		);
		const titles = Object.fromEntries(
			[...this.titles].map(([column, title]) => [columnLetter(column), title])
		);
		// La graine, seulement s'il y a du hasard : une grille sans ALEA ne paie rien
		const random = [...gridTexts(this.#entriesByColumn, this.cells).values()].some(
			(text) => isFormula(text) && /ALEA/i.test(text)
		);
		const grid = {
			...(this.cells.size > 0 && { cells }),
			...(this.titles.size > 0 && { titles }),
			...(random && { seed: this.#seed }),
			...(this.#formats.length > 0 && { formats: this.#formats.map(storedOf) })
		};
		return {
			version: ATELIER_STATE_VERSION,
			objects,
			...(Object.keys(grid).length > 0 && { grid })
		};
	}

	/**
	 * Remplacer le contenu de l'atelier par un état rangé.
	 *
	 * Les objets refusés sont **écartés un par un** — un seul nom invalide ne
	 * doit pas coûter tout l'atelier — mais ⚠️ **jamais en silence** : le rapport
	 * rendu les nomme avec leur raison. Sans compte, cet atelier est la seule
	 * mémoire de l'élève ; ce qu'on ne sait pas restaurer doit au moins être dit.
	 *
	 * Les états sont recalculés, jamais relus.
	 */
	restore(stored: AtelierState): RestoreReport {
		const report = this.#restoreState(stored);
		// Un autre atelier (chargement, autre onglet, lien reçu) : la pile ne le décrit pas
		this.#forgetHistory();
		return report;
	}

	/**
	 * Remplacer TOUT l'atelier (objets, grille, réglages rangés) par `state`, en
	 * UNE étape d'Annuler nommée `label` — « remplacer mon atelier », « retrouver
	 * mon atelier précédent » (`docs/archive/wip/atelier-remplacer-phase0.md`, coordination
	 * avec le lot 5).
	 *
	 * La différence avec `restore()` : la pile est GARDÉE. Un Ctrl+Z rend
	 * l'atelier d'avant, tant que la page est ouverte ; les étapes d'avant restent
	 * annulables. Même relecture que `restore()` (objets refusés écartés un par un
	 * et nommés, migration de `y`), même rapport. La console n'est PAS remplacée,
	 * ni dans la photo de l'étape (R4) : elle est au pupitre, pas à l'atelier.
	 *
	 * `onLeave` (facultatif) : appelé quand Annuler ou Rétablir QUITTE l'un des
	 * deux côtés de cette étape, avec l'atelier quitté — Annuler quitte `state`,
	 * Rétablir l'atelier d'avant. C'est ce qui garde la copie mise de côté
	 * d'accord avec l'écran (B3 : rien n'est jamais perdu).
	 *
	 * Pour la PR 3 du lot 5 : Charger et Repartir de zéro s'y brancheront tels
	 * quels (`replaceWith(fichier, 'charger un atelier')`).
	 */
	replaceWith(
		state: AtelierState,
		label: string,
		options: { readonly onLeave?: (left: AtelierState) => void } = {}
	): RestoreReport {
		const outermost = this.#stepDepth === 0 && !this.#restoring;
		const before = this.#settings();
		// Comme une relecture : les lois et le repère repartent de leur défaut. Le
		// recalcul fait bouger `revision` : la session range l'atelier remplacé
		const report = this.step(label, () => this.#restoreState(state));
		const id = this.#lastStepId;
		// ⚠️ Imbriqué ou en relecture, pas d'étape à soi : rien à rendre, Annuler les
		// perdrait (aucun appel ne le fait aujourd'hui)
		if (outermost && id !== null) {
			// Annuler les rend (`#swapSettings`)
			this.#settingsAcross.set(id, before);
			if (options.onLeave !== undefined) this.#onLeave.set(id, options.onLeave);
		}
		return report;
	}

	#restoreState(
		stored: AtelierState,
		provenances?: ReadonlyMap<string, Provenance>
	): RestoreReport {
		// Une relecture n'est jamais une étape : les réglages qu'elle repose non plus
		const restoring = this.#restoring;
		const restoringObjects = this.#restoringObjects;
		this.#restoring = true;
		this.#restoringObjects = true;
		try {
			return this.#restoreObjects(stored, provenances);
		} finally {
			this.#restoring = restoring;
			this.#restoringObjects = restoringObjects;
		}
	}

	#restoreObjects(
		stored: AtelierState,
		provenances?: ReadonlyMap<string, Provenance>
	): RestoreReport {
		// Q2 de la géométrie : un objet `y` (nom réservé depuis) est renommé, et
		// les définitions qui le citent suivent — l'appelant le dit à l'élève
		const { state, renamed } = migrateReservedNames(stored);
		this.#seed = state.grid?.seed ?? newGridSeed();
		const read = restoredFormats(state.grid?.formats ?? []);
		this.#formats = read.formats;
		this.items = [];
		this.charts.clear();
		this.#figureFrame = true;
		this.cells.clear();
		this.titles.clear();
		this.#laws.clear();
		const skipped: SkippedObject[] = [];
		// Une mise en forme trop riche (lien forgé ou ancien) : la plus longue partie
		// qui tient, et on le dit (contre-revue : elle disparaissait en silence)
		if (read.lost) {
			skipped.push({
				name: 'une partie de la mise en forme',
				reason: `Au-delà de ${MAX_FORMAT_ZONES} zones de mise en forme.`
			});
		}

		// Les titres d'abord : ils appartiennent à leur colonne, nommée ou non
		for (const [letter, title] of Object.entries(state.grid?.titles ?? {})) {
			const column = columnOfLetter(letter);
			if (column !== null) this.titles.set(column, title);
		}

		// Les cellules sans nom AVANT les listes, hors des colonnes qu'une liste
		// réclame : une liste rangée sans colonne (version 1) prend alors une
		// colonne vraiment libre, et une cellule posée sur la colonne d'une liste
		// (état abîmé) n'a pas de propriétaire possible — la liste gagne
		const claimed = new Set(
			state.objects.flatMap((o) =>
				o.kind === 'list' && o.column !== undefined ? [columnOfLetter(o.column)] : []
			)
		);
		for (const [address, text] of Object.entries(state.grid?.cells ?? {})) {
			const at = readCellName(address);
			if (at !== null && !claimed.has(at.column)) this.cells.set(address, cellTextFromStored(text));
		}

		for (const stored of state.objects) {
			const input: CreateInput = {
				kind: stored.kind,
				name: stored.name,
				definition: stored.definition,
				...(stored.kind === 'function' && stored.letter && { letter: stored.letter }),
				...(stored.kind === 'function' && stored.interval && { interval: stored.interval }),
				...(stored.kind === 'function' &&
					stored.reciprocalOn && { reciprocalOn: stored.reciprocalOn }),
				...(stored.kind === 'sequence' && { sequence: sequenceInputOf(stored) }),
				// Version 1 : sans colonne, la liste prend la première libre (ordre des cartes)
				...(stored.kind === 'list' &&
					stored.column !== undefined && { column: columnOfLetter(stored.column) ?? undefined })
			};
			let attempt = input;
			// Annuler : chaque définition relue comme elle avait été écrite
			const provenance = provenances?.get(stored.name);
			let result = this.create(attempt, provenance);
			// Un ensemble refusé (lien abîmé, domaine changé) : la fonction est gardée
			// sur son domaine — perdre f pour son intervalle serait disproportionné
			if (!result.ok && attempt.interval !== undefined) {
				attempt = { ...attempt, interval: undefined };
				result = this.create(attempt, provenance);
			}
			// Une lettre refusée (`e`, `n`, le nom de la fonction) : la fonction est
			// gardée en x — sa définition rangée l'est déjà (`persistence.ts`). Les
			// relances s'ENCHAÎNENT : ensemble et lettre refusés, f reste (revue)
			if (!result.ok && attempt.letter !== undefined) {
				attempt = { ...attempt, letter: undefined };
				result = this.create(attempt, provenance);
			}
			if (!result.ok) {
				skipped.push({ name: stored.name, reason: result.message });
				continue;
			}
			// Les réglages AVANT le tracé : sinon `setPlotted` attribuerait une
			// couleur neuve à une courbe qui avait déjà la sienne.
			if (stored.display) this.adoptDisplay(stored.name, stored.display);
			if (stored.sequenceDisplay) this.adoptSequenceDisplay(stored.name, stored.sequenceDisplay);
			if (stored.figureDisplay) this.adoptFigureDisplay(stored.name, stored.figureDisplay);
			if (stored.slider) this.adoptSlider(stored.name, stored.slider);
			if (stored.sliderShown) this.setSliderShown(stored.name, true);
			if (stored.plotted) this.setPlotted(stored.name, true);
			if (stored.inFigure) this.setInFigure(stored.name, true);
		}

		this.#memory.recomputeAll();
		return { restored: this.items.length, skipped, renamed };
	}

	/**
	 * Afficher — ou retirer — la courbe de cette fonction dans la vue Géométrie
	 * (géométrie v2, K1). Comme `setPlotted`, le modèle ne juge pas : une
	 * fonction en attente peut être marquée, la vue ne dessine que ce qui est `ok`.
	 * Rien pour un autre type d'objet.
	 */
	setInFigure(name: string, shown: boolean): void {
		const label = `${shown ? 'montrer' : 'retirer'} ${displayName(name)} dans Géométrie`;
		this.step(label, () => this.#setInFigure(name, shown));
	}

	#setInFigure(name: string, shown: boolean): void {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return;
		const current = this.items[index];
		if (!isFunction(current) || (current.inFigure === true) === shown) return;
		this.items[index] = { ...current, inFigure: shown };
		this.#memory.recomputeAll();
	}

	/**
	 * Afficher — ou retirer — cet objet de la vue Graphe.
	 *
	 * Le modèle ne juge pas : marquer un objet en attente est permis, c'est la
	 * vue qui décide de ce qu'elle sait dessiner. Sinon l'élève cliquerait
	 * « Tracer » sans rien voir se passer, une fois de plus.
	 */
	setPlotted(name: string, plotted: boolean, withList?: string): void {
		const label = `${plotted ? 'tracer' : 'masquer'} ${displayName(name)}`;
		this.step(label, () => this.#setPlotted(name, plotted, withList));
	}

	#setPlotted(name: string, plotted: boolean, withList?: string): void {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return;
		// Un point, une courbe ne vont jamais dans Graphe (G0) : la vue Figure les montrera
		if (isFigureObject(this.items[index])) return;
		// `plottedWith` ne vaut que pour une liste ; posé ici pour que la
		// synchronisation n'ait rien à redeviner.
		const current = this.items[index];
		// Une fonction reçoit ses réglages à son PREMIER tracé, et les garde
		// ensuite, retirée ou non (phase 0 `/grapheur` §1 L1).
		const display =
			plotted && isFunction(current) && current.display === undefined
				? this.#firstDisplay(name)
				: plotted && isSequence(current) && current.display === undefined
					? newSequenceDisplay(this.#displays())
					: undefined;
		this.items[index] = {
			...current,
			plotted,
			...(withList !== undefined && { plottedWith: withList }),
			...(display && { display })
		} as AtelierObject;
		// `f′` tracée avant `f` s'aligne sur la couleur que `f` reçoit ici
		if (display !== undefined && isFunction(current)) {
			this.#recolorDerivatives(name, display.color);
		}
		this.#memory.recomputeAll();
	}

	/**
	 * Modifier les réglages d'affichage d'une fonction (couleur, tangente, aire…).
	 *
	 * Le patch est validé ici et non par l'appelant : la carte, une relecture et
	 * un lien passent tous par cette porte, et doivent obéir à la même règle.
	 * Une fonction jamais tracée reçoit d'abord les réglages d'une courbe neuve.
	 */
	setDisplay(name: string, patch: Partial<CurveDisplay>, gesture?: string): { ok: true } | Refused {
		return this.step(displayStepLabel(name, patch), () => this.#setDisplay(name, patch), gesture);
	}

	#setDisplay(name: string, patch: Partial<CurveDisplay>): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		if (index === -1) return { ok: false, message: `« ${name} » n'existe pas.` };
		const current = this.items[index];
		if (!isFunction(current)) {
			return { ok: false, message: 'Seule une fonction a des réglages de courbe.' };
		}
		const read = readDisplayPatch(patch);
		if (!read.ok) return { ok: false, message: read.message };
		// Rien à changer, rien à sauvegarder
		if (Object.keys(read.patch).length === 0) return { ok: true };

		const base = current.display ?? this.#firstDisplay(name);
		const display = { ...base, ...read.patch };
		this.items[index] = { ...current, display };
		// Ses dérivées suivent sa couleur (décision de David, 2026-10-05) — y
		// compris quand `f` reçoit ici ses premiers réglages. Les relectures
		// (`restore`, `mergeInto`) posent par `adoptDisplay` et ne passent pas ici
		if (current.display?.color !== display.color) this.#recolorDerivatives(name, display.color);
		// ⚠️ Pas de `recomputeAll` : un réglage ne change aucun statut, et le
		// curseur de la tangente en enverrait un par mouvement. Seul le compteur
		// bouge — c'est lui que la sauvegarde et le tracé écoutent.
		this.revision++;
		return { ok: true };
	}

	/**
	 * Afficher — ou cacher — le curseur d'une valeur qui n'est pas un paramètre
	 * (Affichage → Curseur, lot 4a). Retenu avec l'atelier (décision de David du
	 * 2026-10-18). Refusé pour une valeur sans curseur (grandeur, mesure).
	 */
	setSliderShown(name: string, shown: boolean): { ok: true } | Refused {
		return this.step(`curseur de ${displayName(name)}`, () => this.#setSliderShown(name, shown));
	}

	#setSliderShown(name: string, shown: boolean): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isValue(current) || current.slider === undefined) {
			return { ok: false, message: `« ${name} » n'a pas de curseur.` };
		}
		if ((current.sliderShown === true) === shown) return { ok: true };
		const { sliderShown: _, ...rest } = current;
		this.items[index] = shown ? { ...rest, sliderShown: true } : rest;
		// Un affichage : aucun statut ne change, seul le compteur (la sauvegarde l'écoute)
		this.revision++;
		return { ok: true };
	}

	/** Poser un curseur relu (sauvegarde, lien) sans recalcul. */
	adoptSlider(name: string, slider: Slider): void {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isValue(current) || current.slider === undefined) return;
		// ⚠️ Validé ICI, et pas seulement par le schéma de relecture : `restore` et
		// `mergeInto` reçoivent aussi des états qui n'y sont pas passés. Un curseur
		// incohérent est oublié, le défaut reste (revue du lot 4, A3)
		const read = sliderPatchSchema.required().safeParse(slider);
		if (!read.success || read.data.min >= read.data.max) return;
		if (read.data.step > read.data.max - read.data.min) return;
		this.items[index] = {
			...current,
			slider: widenedSlider(
				read.data,
				constantOf(current.definition, current.provenance, this.functionNames)
			)
		};
	}

	/**
	 * Poser des réglages relus (sauvegarde, lien) sans recalcul : l'appelant
	 * recalcule une fois à la fin.
	 */
	adoptDisplay(name: string, stored: StoredDisplay): void {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isFunction(current)) return;
		this.items[index] = { ...current, display: fullDisplay(stored) };
	}

	/**
	 * Les réglages d'une fonction à son premier tracé. Une dérivée prend la
	 * couleur de sa fonction, et un trait qui dit son ordre (comme la case
	 * « f′ » de l'ancien grapheur) : `f′` en tirets, `f″` en pointillés.
	 */
	#firstDisplay(name: string): CurveDisplay {
		const fresh = newDisplay(this.#displays());
		const derivative = derivativeOf(name);
		if (derivative === null) return fresh;
		const lineStyle = DERIVATIVE_LINE_STYLES[derivative.order - 1] ?? 'dashed';
		const base = this.get(derivative.base);
		const color = base !== undefined && isFunction(base) ? base.display?.color : undefined;
		return { ...fresh, lineStyle, ...(color !== undefined && { color }) };
	}

	/** Donner à toutes les dérivées déjà tracées de `name` sa nouvelle couleur. */
	#recolorDerivatives(name: string, color: CurveDisplay['color']): void {
		this.items = this.items.map((o) =>
			isFunction(o) && o.display !== undefined && derivativeOf(o.name)?.base === name
				? { ...o, display: { ...o.display, color } }
				: o
		);
	}

	/** Les couples couleur/style déjà pris (fonctions et suites) — pour ne pas les doubler. */
	#displays(): Pick<CurveDisplay, 'color' | 'lineStyle'>[] {
		return this.items.flatMap((o) =>
			(isFunction(o) || isSequence(o)) && o.display ? [o.display] : []
		);
	}

	/**
	 * Régler le tracé d'une suite (U2) : couleur, style, nuage ou escalier.
	 *
	 * L'escalier est refusé, avec sa raison, sur une suite explicite ou une
	 * récurrence qui dépend de n : il porte uₙ₊₁ en fonction de uₙ, et rien
	 * d'autre — c'est la règle du grapheur.
	 */
	setSequenceDisplay(name: string, patch: Partial<SequenceDisplay>): { ok: true } | Refused {
		return this.step(displayStepLabel(name, patch), () => this.#setSequenceDisplay(name, patch));
	}

	#setSequenceDisplay(name: string, patch: Partial<SequenceDisplay>): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isSequence(current)) {
			return { ok: false, message: `« ${name} » n'est pas une suite.` };
		}
		const read = readSequenceDisplayPatch(patch);
		if (!read.ok) return { ok: false, message: read.message };
		if (read.patch.representation === 'cobweb') {
			const reason = cobwebRefusal(current, this.functionNames);
			if (reason !== null) return { ok: false, message: reason };
		}
		if (Object.keys(read.patch).length === 0) return { ok: true };
		const base = current.display ?? newSequenceDisplay(this.#displays());
		this.items[index] = { ...current, display: { ...base, ...read.patch } };
		this.revision++;
		return { ok: true };
	}

	/** Poser un réglage de suite relu (sauvegarde, lien), validé. */
	adoptSequenceDisplay(name: string, stored: unknown): void {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isSequence(current)) return;
		const read = sequenceDisplaySchema.safeParse(stored);
		if (!read.success) return;
		this.items[index] = { ...current, display: read.data };
	}

	/**
	 * Régler le dessin d'un point (couleur, taille, étiquette) ou d'une courbe de
	 * la figure (couleur, trait) — lot 4b de la refonte.
	 *
	 * Même porte que `setDisplay` : le patch est validé ici, un réglage qui n'est
	 * pas celui de l'objet est refusé. Le premier réglage part de ce qui est
	 * DESSINÉ (taille moyenne, trait continu, couleur par défaut de la figure) :
	 * régler la taille seule ne repeint pas le point. Un réglage qui ne change
	 * rien (la taille déjà active) n'enregistre rien. La vue Géométrie le lit par
	 * `syncFigure`.
	 */
	setFigureDisplay(
		name: string,
		patch: Partial<PointDisplay> | Partial<StrokeDisplay>
	): { ok: true } | Refused {
		return this.step(displayStepLabel(name, patch), () => this.#setFigureDisplay(name, patch));
	}

	#setFigureDisplay(
		name: string,
		patch: Partial<PointDisplay> | Partial<StrokeDisplay>
	): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isFigureObject(current)) {
			return { ok: false, message: `« ${name} » n'est ni un point ni une courbe.` };
		}
		const read = readFigureDisplayPatch(current.kind, patch);
		if (!read.ok) return { ok: false, message: read.message };
		if (Object.keys(read.patch).length === 0) return { ok: true };
		if (isPoint(current)) {
			const base = current.display ?? newPointDisplay();
			const next = { ...base, ...read.patch } as PointDisplay;
			if (sameFigureDisplay(base, next)) return { ok: true };
			this.items[index] = { ...current, display: next };
		} else {
			const base = current.display ?? newStrokeDisplay();
			const next = { ...base, ...read.patch } as StrokeDisplay;
			if (sameFigureDisplay(base, next)) return { ok: true };
			this.items[index] = { ...current, display: next };
		}
		// Comme `setDisplay` : un réglage ne change aucun statut, seul le compteur bouge
		this.revision++;
		return { ok: true };
	}

	/** Poser un réglage de point ou de courbe relu (sauvegarde, lien), validé : abîmé, oublié. */
	adoptFigureDisplay(name: string, stored: unknown): void {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined) return;
		if (isPoint(current)) {
			const read = pointDisplaySchema.safeParse(stored);
			if (read.success) this.items[index] = { ...current, display: read.data };
		} else if (isCurve(current)) {
			// `.strict()` : le réglage d'un point posé sur une courbe n'est pas le sien
			const read = strokeDisplaySchema.strict().safeParse(stored);
			if (read.success) this.items[index] = { ...current, display: read.data };
		}
	}

	/**
	 * Régler le mode, le rang du premier terme et le premier terme d'une suite
	 * (phase 0 `/grapheur` §5 U1, décisions S1 à S4).
	 *
	 * Le premier terme est un nombre ou le nom d'une valeur ; une valeur absente
	 * met la suite en attente, comme tout nom manquant.
	 */
	setSequence(
		name: string,
		patch: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>
	): { ok: true } | Refused {
		return this.step(`modifier ${displayName(name)}`, () => this.#setSequence(name, patch));
	}

	#setSequence(
		name: string,
		patch: Partial<Pick<SequenceObject, 'mode' | 'firstIndex' | 'firstTerm'>>
	): { ok: true } | Refused {
		const index = this.items.findIndex((o) => o.name === name);
		const current = this.items[index];
		if (current === undefined || !isSequence(current)) {
			return { ok: false, message: `« ${name} » n'est pas une suite.` };
		}
		const read = sequencePatchSchema.safeParse(patch);
		if (!read.success) {
			return {
				ok: false,
				message:
					'Le rang doit être un entier positif, le premier terme un nombre ou le nom d’une valeur.'
			};
		}
		const next = { ...current, ...read.data };
		if (next.firstTerm === name) {
			return {
				ok: false,
				message: `Le premier terme de « ${name} » ne peut pas être la suite elle-même.`
			};
		}
		if (
			next.mode === 'explicit' &&
			this.#memory.citesItself(name, next.definition, next.provenance ?? 'url')
		) {
			return {
				ok: false,
				message: `« ${name} » se cite elle-même : c'est une récurrence, pas une suite explicite.`
			};
		}
		this.items[index] = next;
		this.#dropImpossibleCobweb(index);
		this.#memory.recomputeAll();
		return { ok: true };
	}

	/**
	 * Une suite en escalier qui ne peut plus l'être — passée en explicite, ou
	 * récurrence qui dépend désormais de n — revient au nuage (revue de #1501 :
	 * le menu ne cochait plus rien, les marches restaient affichées, et le graphe
	 * dessinait un nuage). Même règle que le refus de `setSequenceDisplay`.
	 */
	#dropImpossibleCobweb(index: number): void {
		const current = this.items[index];
		if (!isSequence(current) || current.display?.representation !== 'cobweb') return;
		if (cobwebRefusal(current, this.functionNames) === null) return;
		this.items[index] = { ...current, display: { ...current.display, representation: 'ranks' } };
	}

	/**
	 * Accepter l'offre de curseur portée par un objet en attente (§2.5 N4).
	 *
	 * Refusée si personne n'attend ce nom comme valeur : une offre ne se
	 * fabrique pas, elle se saisit.
	 */
	createFromOffer(name: string): Created | Refused {
		return this.step(`ajouter ${displayName(name)}`, () => this.#createFromOffer(name));
	}

	#createFromOffer(name: string): Created | Refused {
		const offered = this.items.some((o) =>
			(o.missing ?? []).some((m) => m.name === name && m.as === 'value')
		);
		if (!offered) {
			return { ok: false, message: `Aucun objet n'attend « ${name} ».` };
		}
		return this.create({ kind: 'value', name, definition: OFFER_DEFINITION });
	}

	// ---------------------------------------------------------------------------
	// Interne
	// ---------------------------------------------------------------------------

	/** La graine des tirages (lot 5), lue par le calcul de la grille. */
	get gridSeed(): number {
		return this.#seed;
	}

	/**
	 * « Relancer » (lot 5, T8) : une nouvelle graine, donc de nouveaux tirages pour
	 * toutes les cases à hasard, et ce qui les cite se recalcule.
	 */
	relaunch(): void {
		let next = newGridSeed();
		while (next === this.#seed) next = newGridSeed();
		// Une étape : Ctrl+Z retrouve les tirages d'avant (Q-L5-3)
		this.step('relancer les tirages', () => this.#setSeed(next));
	}

	#setSeed(seed: number): void {
		this.#seed = seed;
		this.revision++;
		this.#recomputeGrid();
	}

	/**
	 * Le nombre de cases qui tirent au hasard (lot 5) : le bouton « Relancer »
	 * n'apparaît que s'il y en a (Q-L5-2), et l'annonce les compte.
	 */
	get randomCells(): number {
		let count = 0;
		for (const text of gridTexts(this.#entriesByColumn, this.cells).values()) {
			if (isFormula(text) && /ALEA/i.test(text)) count++;
		}
		return count;
	}

	/**
	 * Recalculer les formules de la grille (lot 2), puis les listes dont la
	 * colonne en contient : leurs valeurs sont celles des formules. Seules les
	 * formules concernées par un changement (texte, cellule citée, objet cité)
	 * sont recalculées (`computeGrid`, état précédent gardé).
	 *
	 * ⚠️ Appelé en DERNIER par `ObjectMemory.recomputeAll` (son rappel `#afterStatuses`) : les formules lisent les objets
	 * avec leur statut définitif. Aucun objet ne lit la grille (Q1) : les listes
	 * se refont ici sans relancer `recomputeAll`.
	 */
	#recomputeGrid(): void {
		const texts = gridTexts(this.#entriesByColumn, this.cells);
		const state = computeGrid(texts, this, this.#gridState);
		this.#gridState = state;
		this.lastGridComputed = state.computed;
		if (state.computed > 0 || state.values.size !== this.#values.size) this.#values = state.values;

		// Les listes à formules se refont TOUJOURS (peu coûteux) : nommer une
		// colonne ne change ni ses textes ni l'empreinte, mais crée la liste

		let changed = false;
		const items = this.items.map((o) => {
			if (!isList(o) || !entriesOf(o.definition).some(isFormula)) return o;
			changed = true;
			return this.#formulaList(o);
		});
		if (changed) this.items = items;
	}

	/** Une liste dont la colonne contient des formules : leurs VALEURS, ligne par ligne. */
	#formulaList(list: ListObject): ListObject {
		let errors = 0;
		const shown = entriesOf(list.definition).map((text, i) => {
			if (!isFormula(text)) return text;
			const value = this.#values.get(cellName(list.column, i + 1));
			if (value?.kind === 'number') return String(value.value);
			if (value?.kind === 'error') errors++;
			return '';
		});
		const parsed = parseDefinition('list', shown.join(' ; '));
		const rebuilt: ListObject = {
			name: list.name,
			kind: 'list',
			column: list.column,
			definition: list.definition,
			provenance: list.provenance,
			status: parsed.error ? 'error' : 'ok',
			...(parsed.error !== undefined && { message: parsed.error }),
			...(list.plotted && { plotted: true }),
			...(list.plottedWith !== undefined && { plottedWith: list.plottedWith }),
			values: parsed.values ?? [],
			rows: parsed.rows ?? [],
			skipped: parsed.skipped ?? 0,
			...(parsed.categories && { categories: parsed.categories }),
			...(parsed.qualitativeBecause !== undefined && {
				qualitativeBecause: parsed.qualitativeBecause
			}),
			...(errors > 0 && { formulaErrors: errors })
		};
		return rebuilt;
	}
}

/**
 * La mise en forme relue, canonique et sous le plafond : la plus longue suite de
 * zones rangées qui y tient (par dichotomie), et si une partie a été perdue.
 */
function restoredFormats(stored: readonly StoredFormat[]): {
	formats: FormatZone[];
	lost: boolean;
} {
	const zones = stored.flatMap((one) => {
		const format = formatOf(one);
		return format === null ? [] : [format];
	});
	const whole = normalizeFormats(zones);
	if (whole.length <= MAX_FORMAT_ZONES) return { formats: whole, lost: false };
	let fits = 0;
	let tooMany = zones.length;
	while (tooMany - fits > 1) {
		const middle = Math.floor((fits + tooMany) / 2);
		if (normalizeFormats(zones.slice(0, middle)).length <= MAX_FORMAT_ZONES) fits = middle;
		else tooMany = middle;
	}
	return { formats: normalizeFormats(zones.slice(0, fits)), lost: true };
}

/** Le refus d'une mise en forme au-delà du plafond. */
const FORMATS_FULL = `La grille garde ${MAX_FORMAT_ZONES} zones de mise en forme : efface-en avant d’en poser d’autres.`;

/** Une graine de tirages : un entier de 32 bits. */
function newGridSeed(): number {
	return Math.floor(Math.random() * 2 ** 32);
}
