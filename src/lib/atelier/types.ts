/**
 * Atelier — modèle d'objet
 *
 * Un objet de l'atelier = un nom + une définition + un état d'affichage.
 * C'est l'unité que les trois vues (Calcul, Graphe, Données) se partagent.
 *
 * Spécification : `docs/archive/wip/atelier-recherche-eleve-phase0.md` §1.
 *
 * @module atelier/types
 */

import type { Provenance } from './parse';
import type { CurveColor } from '#lib/grapheur/colors.ts';
import type { LineStyle } from '#lib/grapheur/types.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';

// =============================================================================
// Types
// =============================================================================

/**
 * Les quatre types du v1, et les deux de la géométrie (v2, lot 1 : `point`,
 * `curve`). Python (v3) en ajoutera.
 */
export type ObjectKind = 'value' | 'function' | 'sequence' | 'list' | 'point' | 'curve';

/**
 * L'état d'un objet. Décision D9.
 *
 * Priorité : `error` > `pending` > `incomplete` > `ok`. Une définition qu'on ne
 * sait pas lire ne peut rien promettre, donc l'erreur prime sur l'attente.
 */
export type ObjectStatus = 'ok' | 'incomplete' | 'pending' | 'error';

/**
 * Un nom cité par une définition et que l'atelier ne connaît pas.
 *
 * `as` vient de la grammaire, pas d'une devinette : un identifiant suivi d'une
 * parenthèse est une fonction, une lettre seule est une valeur — et seule la
 * seconde peut recevoir une offre de curseur (§2.5 N3 et L4).
 */
export interface MissingReference {
	readonly name: string;
	readonly as: 'value' | 'function';
}

/**
 * Bornes et pas d'un curseur.
 *
 * Décision D3 : toute valeur numérique libre est pilotable par un curseur,
 * bornes [-10 ; 10] par défaut, ajustables.
 */
export interface Slider {
	readonly min: number;
	readonly max: number;
	readonly step: number;
}

interface AtelierObjectBase {
	/** Une lettre latine, éventuellement suivie d'un indice numérique. Unique. */
	readonly name: string;
	readonly kind: ObjectKind;
	/**
	 * La définition telle que l'élève l'a saisie.
	 *
	 * Vide = objet « incomplet » : il existe, rien n'est tracé, et ce n'est
	 * PAS une erreur (§2.1 L2).
	 */
	readonly definition: string;
	/** Où en est cet objet. Voir `ObjectStatus`. */
	readonly status: ObjectStatus;
	/**
	 * Message en français, présent pour `error` et `pending`.
	 *
	 * L'objet existe et porte son état : l'atelier reste utilisable (§2.1 E2).
	 */
	readonly message?: string;
	/**
	 * La pochette (ADR 0049) : l'affichage que l'outil attache à l'objet — tracé
	 * ou non, couleur, bornes du curseur… La mémoire des objets la transporte
	 * (renommer, redéfinir, photographier, restaurer) sans jamais la lire ; seul
	 * l'outil l'ouvre (`pouchOf`, `#lib/atelier/pouch.ts`). Absente : rien de réglé.
	 */
	readonly pouch?: Pouch;
	/**
	 * Ce qui manque, pour `pending` seulement.
	 *
	 * Se vide tout seul dès que les objets nommés apparaissent : une attente se
	 * répare sans que l'élève ait à y revenir (§2.5 N2).
	 */
	readonly missing?: readonly MissingReference[];
	/**
	 * D'où vient la définition — décision D10 : c'est la provenance qui choisit
	 * le parseur, jamais le contenu.
	 *
	 * ⚠️ Elle vit SUR l'objet parce que `recomputeAll` repart toujours de
	 * `parseDefinition` : sans mémoire, une définition LaTeX serait relue en
	 * texte au premier recalcul, donc dès qu'un autre objet change.
	 */
	readonly provenance?: Provenance;
}

declare const pouchBrand: unique symbol;

/**
 * La pochette d'un objet, vue de la mémoire des objets : une boîte fermée. Son
 * contenu n'a pas de type ici, exprès — la mémoire ne peut pas en lire un champ.
 * L'outil la remplit et l'ouvre par ses propres fonctions (Atelier : `toPouch`
 * et `pouchOf`, `#lib/atelier/pouch.ts`).
 */
export interface Pouch {
	readonly [pouchBrand]: true;
}

export interface ValueObject extends AtelierObjectBase {
	readonly kind: 'value';
	/** Unité, quand la valeur est une grandeur. Décision D4 : pas de curseur. */
	readonly unit?: string;
	/**
	 * La valeur peut être pilotée (par un curseur, dans l'Atelier) : ni grandeur à
	 * unité (D4), ni mesure qui suit ses points. Un fait de calcul, tenu à jour
	 * par la mémoire des objets ; les bornes du curseur, elles, sont de
	 * l'affichage et vivent dans la pochette (tranché par David, 2026-12-01).
	 */
	readonly steerable?: true;
}

/**
 * Comment une fonction est dessinée — repris du panneau du grapheur.
 *
 * ⚠️ Vit dans la pochette de l'objet, et pas dans le grapheur : c'est l'atelier
 * qui détient l'état (décision figée n° 1). Le grapheur n'en reçoit qu'une copie
 * (`plot-sync`) ; un réglage qu'il garderait seul serait écrasé à la
 * synchronisation suivante. Phase 0 `/grapheur` §1, S1 à S4.
 *
 * Pas de `showDerivative` : la case « f′ » du grapheur est remplacée par
 * l'action « Dériver », qui crée la carte `f′` (phase 0, Q1).
 */
export interface CurveDisplay {
	readonly color: CurveColor;
	readonly lineStyle: LineStyle;
	readonly lineWidth: number;
	/** Abscisse du point de tangence, ou `null` sans tangente. */
	readonly tangentAt: number | null;
	/** Bornes de l'aire signée sous la courbe, ou `null` sans aire. */
	readonly integral: { readonly from: number; readonly to: number } | null;
	/** Cercle osculateur au point de tangence. */
	readonly showOsculating: boolean;
	/** Longueur de la courbe, sur les bornes de l'aire. */
	readonly showArcLength: boolean;
	/**
	 * Lecture graphique de l'image : les calculs `f(a)` de la console et un
	 * point glissant se lisent en pointillés (lot 3 bis de la refonte).
	 */
	readonly showReading: boolean;
}

export interface FunctionObject extends AtelierObjectBase {
	readonly kind: 'function';
	/** Décision D2 : `x` seulement en v1 — `createEvaluator` la code en dur. */
	readonly variable: 'x';
	/**
	 * La lettre que l'élève a choisie (`f(t) = t^2`), pour l'AFFICHAGE seulement.
	 * Absente = x. ⚠️ La définition rangée est TOUJOURS en x (décision de David,
	 * 2026-10-06) : tout l'atelier calcule en x, seule la carte montre `t`.
	 * Voir `letter.ts`.
	 */
	readonly letter?: string;
	/**
	 * L'ensemble sur lequel l'élève a défini la fonction (`f(x) = x^2 sur [0;+∞[`),
	 * tel qu'il l'a ÉCRIT après « sur » — texte ou LaTeX selon `provenance`, relu
	 * par `parseStudentDomain` (`interval.ts`). Absent = définie sur son domaine ;
	 * `sur ℝ` n'est pas rangé.
	 */
	readonly interval?: string;
	/**
	 * L'ensemble HÉRITÉ des fonctions que la définition cite (`g(x) = f(x) + 1`
	 * avec f sur [0 ; +∞[, décision d du 2026-10-13) : recalculé à chaque passage
	 * (`citedIntervals`), jamais sauvegardé. L'ensemble de la fonction est son
	 * intersection avec `interval` (`intervalDomainOf`).
	 */
	readonly inheritedInterval?: Domain;
	/**
	 * L'ensemble `interval` LU avec les valeurs du moment quand ses bornes citent
	 * des valeurs (`[k;5]` avec k = 2 → [2 ; 5], chantier fonctions-morceaux) :
	 * recalculé à chaque passage, jamais sauvegardé. Absent sans paramètre, ou
	 * quand une valeur manque (la fonction attend).
	 */
	readonly parameterInterval?: Domain;
	/**
	 * Les conditions des composées qui ont donné `inheritedInterval`
	 * (`g(x) = f(2x)` → « 2x doit être dans [0 ; +∞[ », chantier composees,
	 * Q2), dites par `.domaine g`. Recalculées avec lui, jamais sauvegardées.
	 */
	readonly inheritedConditions?: readonly string[];
	/**
	 * Carte `f⁻¹` seulement : l'intervalle I tapé dans `.réciproque f sur I`, sur
	 * lequel f est inversée — CROISÉ avec celui de f à chaque recalcul. Absent =
	 * celui de f (ou son domaine). L'`interval` de la carte, lui, est son ensemble de départ f(I),
	 * recalculé avec la formule (`reciprocal.ts`), jamais rangé.
	 */
	readonly reciprocalOn?: string;
}

/** Explicite `u(n) = f(n)`, ou récurrence d'ordre 1 `u(n+1) = f(u(n))`. */
export type SequenceMode = 'explicit' | 'recurrence';

export interface SequenceObject extends AtelierObjectBase {
	readonly kind: 'sequence';
	/** Décision D2 : `n` seulement en v1. */
	readonly variable: 'n';
	/**
	 * Le mode. Une définition qui se cite elle-même est une récurrence ; les
	 * suites rangées avant le lot 5 (sans mode) le retrouvent ainsi (S4).
	 */
	readonly mode: SequenceMode;
	/** Le rang du premier terme (n₀), entier positif ou nul. */
	readonly firstIndex: number;
	/**
	 * Le premier terme d'une récurrence : toute expression qui a une valeur
	 * (`3`, `3/2`, `a + 1` — Q-C5-1, David, 2026-12-02). Quand il cite une valeur
	 * de l'atelier, son curseur fait varier u₀. Ignoré pour une suite explicite.
	 */
	readonly firstTerm: string;
}

/** Comment une suite est dessinée — repris du panneau du grapheur (U2). */
export interface SequenceDisplay {
	readonly color: CurveColor;
	readonly lineStyle: LineStyle;
	readonly lineWidth: number;
	/** Nuage des points (n, uₙ), ou escalier (récurrence seulement). */
	readonly representation: 'ranks' | 'cobweb';
	/** Nombre de marches de l'escalier. */
	readonly cobwebSteps: number;
}

/**
 * Le trait d'une courbe de la figure (lot 4b de la refonte) : les trois champs
 * de `CurveDisplay` qu'une courbe peut porter — ni tangente ni aire, elle ne va
 * jamais dans Graphe (G0). Absent tant que l'élève n'a rien réglé.
 *
 * `color` absente : la couleur par défaut de la figure, celle qui est peinte —
 * régler le trait seul ne repeint pas la courbe d'une autre couleur.
 */
export interface StrokeDisplay extends Pick<CurveDisplay, 'lineStyle' | 'lineWidth'> {
	readonly color?: CurveColor;
}

/** La taille d'un point de la figure. */
export const POINT_SIZES = ['small', 'medium', 'large'] as const;
export type PointSize = (typeof POINT_SIZES)[number];

/**
 * Comment un point de la figure est dessiné (lot 4b de la refonte) : couleur,
 * taille, et son étiquette (son nom écrit près de lui). Absent tant que
 * l'élève n'a rien réglé.
 */
export interface PointDisplay {
	/** Absente : la couleur par défaut de la figure (comme `StrokeDisplay`). */
	readonly color?: CurveColor;
	readonly size: PointSize;
	readonly showLabel: boolean;
}

export interface ListObject extends AtelierObjectBase {
	readonly kind: 'list';
	/**
	 * Sa colonne dans la grille de la vue Données, 0 à 25 (A à Z) : une liste EST
	 * une colonne nommée (tableur intégré, T1). Ses cellules sont les entrées de
	 * `definition`, une par ligne (`grid.ts`).
	 */
	readonly column: number;
	/** Les valeurs analysées. Les entrées non numériques sont écartées (§4 E1). */
	readonly values: readonly number[];
	/** Nombre d'entrées écartées, pour pouvoir le signaler (§4 E1). */
	readonly skipped: number;
	/**
	 * La ligne de la grille (1, 2…) de chaque élément de `values` — ou de
	 * `categories` pour une liste qualitative. Deux listes s'associent PAR
	 * LIGNE (décision P1) : voir `pairs.ts`.
	 */
	readonly rows: readonly number[];
	/**
	 * Tableur, lot 2 : le nombre de cellules de sa colonne dont la FORMULE est en
	 * erreur — leurs lignes n'ont pas de valeur. Absent sans formule en erreur.
	 */
	readonly formulaErrors?: number;
	/**
	 * Liste QUALITATIVE (Q84) : une modalité par entrée, dans l'ordre, chacune
	 * écrite comme sa première occurrence (Q85). Absent pour une liste de
	 * nombres ; `values` est alors vide.
	 */
	readonly categories?: readonly string[];
	/** La 1re entrée-mot d'une liste qui mélange nombres et mots (Q92) : l'aperçu la nomme */
	readonly qualitativeBecause?: string;
}

/**
 * Un point du plan (géométrie v2, décision G3) : `A = (1 ; 2)`.
 *
 * `definition` est le couple TEL QU'ÉCRIT, parenthèses comprises (`(a ; 2a)`) :
 * ses coordonnées se calculent comme une valeur, exactes d'abord, et suivent
 * les curseurs qu'elles citent. Pas de curseur à lui, pas de tracé dans Graphe
 * (la vue Figure, PR 2, le montrera).
 */
export interface PointObject extends AtelierObjectBase {
	readonly kind: 'point';
}

/**
 * Une courbe définie par une équation (décision G0) : `d : y = 3x − 2`,
 * `C : x² + y² = 1`, `v : x = 2`.
 *
 * `definition` est l'équation TELLE QU'ÉCRITE, sans le nom ni le « : » — jamais
 * réécrite en forme réduite (C7). Une courbe ne va jamais dans Graphe (G0).
 */
export interface CurveObject extends AtelierObjectBase {
	readonly kind: 'curve';
}

export type AtelierObject =
	ValueObject | FunctionObject | SequenceObject | ListObject | PointObject | CurveObject;

// =============================================================================
// Constantes
// =============================================================================

/**
 * Plafonds de la décision D8.
 *
 * Choisis pour qu'un atelier complet tienne sous les 2 000 caractères d'URL
 * qui passent partout — ce ne sont pas les navigateurs qui tronquent, ce sont
 * les messageries et les ENT.
 */
export const MAX_LIST_VALUES = 200;
export const MAX_LISTS = 8;
/**
 * Longueur d'une définition rangée (sauvegarde, URL) : au-delà, la relecture
 * l'écarte. Une liste plus longue est refusée À LA SAISIE — 200 modalités de
 * 40 caractères étaient acceptées, puis perdues au rechargement (revue).
 */
export const MAX_DEFINITION_LENGTH = 4000;

/** Longueur d'un ensemble écrit après « sur » (`interval.ts`) : saisie, sauvegarde, lien. */
export { MAX_WRITTEN_SET_LENGTH as MAX_INTERVAL_LENGTH } from '#lib/mathAST/cli/core/written-set.ts';

/**
 * Plafond des objets de la figure, points et courbes réunis (M2, Q3 du
 * 2026-10-18) : même esprit que D8, pour qu'un atelier tienne dans une URL.
 */
export const MAX_FIGURE_OBJECTS = 50;

/** Liste qualitative (Q91) : modalités distinctes, longueur d'une modalité */
export const MAX_CATEGORIES = 20;
export const MAX_CATEGORY_LENGTH = 40;

// =============================================================================
// Gardes de type
// =============================================================================

export function isValue(o: AtelierObject): o is ValueObject {
	return o.kind === 'value';
}

export function isFunction(o: AtelierObject): o is FunctionObject {
	return o.kind === 'function';
}

export function isSequence(o: AtelierObject): o is SequenceObject {
	return o.kind === 'sequence';
}

export function isList(o: AtelierObject): o is ListObject {
	return o.kind === 'list';
}

export function isPoint(o: AtelierObject): o is PointObject {
	return o.kind === 'point';
}

export function isCurve(o: AtelierObject): o is CurveObject {
	return o.kind === 'curve';
}

/** Un objet de la figure : un point ou une courbe (plafond M2). */
export function isFigureObject(o: AtelierObject): o is PointObject | CurveObject {
	return o.kind === 'point' || o.kind === 'curve';
}

/** Une liste qualitative (Q84) : ses entrées sont des modalités, pas des nombres. */
export function isQualitative(
	list: ListObject
): list is ListObject & { categories: readonly string[] } {
	return list.categories !== undefined;
}

// =============================================================================
// Fonction à paramètre (V56)
// =============================================================================

/**
 * Une fonction ou une suite explicite qui attend une FONCTION : `missing` en
 * `as: 'function'`, ou un nom inconnu écrit comme un appel de sa propre lettre —
 * `p(x) = q(x) + 1` sans q. La grammaire y lit le produit q·x (q n'est pas
 * encore une fonction) ; l'élève, lui, a écrit l'image de x par q. Refusée
 * partout tant que q n'existe pas (Q-C4-1, David, 2026-12-02) : `p(2)` répondait
 * `2q + 1`. Un produit reste un produit : `f(x) = a(x+1)` est à paramètre a.
 */
export function awaitsFunction(object: AtelierObject): boolean {
	if (object.status !== 'pending') return false;
	if (object.kind !== 'function' && object.kind !== 'sequence') return false;
	const missing = object.missing ?? [];
	if (missing.some((m) => m.as !== 'value')) return true;
	const letters =
		object.kind === 'function'
			? ['x', ...(object.letter === undefined ? [] : [object.letter])]
			: ['n'];
	return missing.some((m) =>
		letters.some((letter) =>
			// `q(x)`, et l'écriture du champ : `q\\left(x\\right)`
			new RegExp(
				`(?<![A-Za-z_\\\\])${m.name}\\s*(?:\\\\left)?\\(\\s*${letter}\\s*(?:\\\\right)?\\)`
			).test(object.definition)
		)
	);
}

/**
 * Les paramètres d'une fonction « à paramètre » : en attente de VALEURS
 * seulement (`f(x) = a x`, `a` non posé → `['a']`). `null` pour tout autre
 * objet — une fonction prête, ou en attente d'une FONCTION (`awaitsFunction`),
 * dont l'expression ne vaut rien sans elle (V56).
 */
export function parametersOf(object: AtelierObject): readonly string[] | null {
	if (object.kind !== 'function' || object.status !== 'pending') return null;
	const missing = object.missing ?? [];
	if (missing.length === 0 || awaitsFunction(object)) return null;
	return missing.map((m) => m.name);
}

// Descendus dans le registre (registre-reference, PR 2c) : le refus V57 y vit
export { dependsOnMessage, lettersText } from '#lib/mathAST/cli/core/parameter-refusal.ts';
