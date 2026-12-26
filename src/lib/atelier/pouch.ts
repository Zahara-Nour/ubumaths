/**
 * La pochette de l'Atelier (ADR 0049) : ce que l'Atelier attache à un objet
 * pour le montrer — tracé ou non, couleur, trait, bornes du curseur.
 *
 * La mémoire des objets transporte la pochette sans l'ouvrir (son type, `Pouch`,
 * est une boîte fermée). L'Atelier, lui, la lit par `pouchOf` et la remplit par
 * `toPouch`. ⚠️ `#lib/object-memory` n'importe jamais ce fichier : c'est ce qui
 * tient la mémoire à l'écart de l'écran (garde : `pochette.test.ts`).
 */

import { COORDINATE_LIMIT } from '#lib/grapheur/types.ts';
import type {
	AtelierObject,
	CurveDisplay,
	CurveObject,
	FunctionObject,
	ListObject,
	PointDisplay,
	PointObject,
	Pouch,
	SequenceDisplay,
	SequenceObject,
	Slider,
	StrokeDisplay,
	ValueObject
} from '#lib/atelier/types.ts';

interface PouchBase {
	/**
	 * L'objet est-il affiché dans la vue Graphe ? Un état d'AFFICHAGE, pas une
	 * propriété mathématique : la vue n'en est qu'une projection.
	 */
	readonly plotted?: boolean;
}

export interface ValuePouch extends PouchBase {
	/** Les bornes et le pas du curseur. Présent si, et seulement si, la valeur est pilotable. */
	readonly slider?: Slider;
	/**
	 * Curseur affiché depuis le menu de la carte alors que la valeur n'est pas un
	 * paramètre (lot 4a de la refonte). Retenu avec l'atelier, comme la couleur
	 * d'une courbe (décision de David du 2026-10-18). Absent quand il est caché.
	 */
	readonly sliderShown?: true;
}

export interface FunctionPouch extends PouchBase {
	/** 𝒞f est-elle affichée dans la vue Géométrie ? (géométrie v2, K1). Absent = non affichée. */
	readonly inFigure?: boolean;
	/**
	 * Réglages d'affichage. Absents tant que la fonction n'a jamais été tracée :
	 * ils naissent au premier tracé, puis survivent au retrait (§1 L1).
	 */
	readonly display?: CurveDisplay;
}

export interface SequencePouch extends PouchBase {
	/**
	 * Réglages du tracé, nés au premier tracé (lot 5b, U2) : nuage des rangs ou
	 * escalier, comme le panneau du grapheur.
	 */
	readonly display?: SequenceDisplay;
}

export interface ListPouch extends PouchBase {
	/**
	 * Le nom de la liste qui sert d'ORDONNÉES quand celle-ci est tracée. Sans lui,
	 * la synchronisation recalculerait « la suivante du panneau » et ignorerait le
	 * choix que l'élève vient de faire en cliquant « Nuage avec N ».
	 */
	readonly plottedWith?: string;
}

export interface PointPouch extends PouchBase {
	/** Couleur, taille, étiquette (lot 4b). Absent : le dessin par défaut de la figure. */
	readonly display?: PointDisplay;
}

export interface CurvePouch extends PouchBase {
	/** Couleur et trait (lot 4b). Absent : le dessin par défaut de la figure. */
	readonly display?: StrokeDisplay;
}

/** La pochette qui va avec ce genre d'objet. */
export type PouchOf<O extends AtelierObject> = O extends ValueObject
	? ValuePouch
	: O extends FunctionObject
		? FunctionPouch
		: O extends SequenceObject
			? SequencePouch
			: O extends ListObject
				? ListPouch
				: O extends PointObject
					? PointPouch
					: O extends CurveObject
						? CurvePouch
						: never;

const EMPTY: PouchBase = Object.freeze({});

/**
 * Ouvrir la pochette d'un objet. Rien de réglé, ou pas d'objet : une pochette
 * vide, jamais `undefined`.
 */
export function pouchOf<O extends AtelierObject>(object: O | undefined): PouchOf<O> {
	return (object?.pouch ?? EMPTY) as unknown as PouchOf<O>;
}

/** Fermer une pochette pour la confier à la mémoire. Vide : pas de pochette du tout. */
export function toPouch<O extends AtelierObject>(content: PouchOf<O>): Pouch | undefined {
	return Object.keys(content).length === 0 ? undefined : (content as unknown as Pouch);
}

/** Bornes d'un curseur neuf — décision D3, reprises du grapheur. */
export const DEFAULT_SLIDER = { min: -10, max: 10, step: 0.1 } as const;

/**
 * Le curseur élargi pour contenir la valeur tapée (§4 L1) : `a = 25` sur un
 * curseur [−10 ; 10] le porte à [−10 ; 25] plutôt que de coller le pouce au bord.
 */
export function widenedSlider(slider: Slider, value: number | null): Slider {
	if (value === null) return { ...slider };
	// ⚠️ Jamais au-delà de ±1e9 (revue du lot 4) : `a = 1e300` donnait un curseur
	// dont le cran valait l'infini, et le pouce écrivait « NaN » dans `a`
	const limited = Math.max(-COORDINATE_LIMIT, Math.min(COORDINATE_LIMIT, value));
	return { ...slider, min: Math.min(slider.min, limited), max: Math.max(slider.max, limited) };
}
