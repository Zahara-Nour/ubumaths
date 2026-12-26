/**
 * Les deux structures de travail de `tidy`.
 *
 * `tidy` ne fabrique pas de forme normale : il met une expression au propre en
 * la relisant comme une **somme de termes**, chaque terme étant un
 * **coefficient rationnel** multiplié par des **facteurs** (base opaque +
 * exposant). Aucune de ces structures ne quitte le module : l'entrée et la
 * sortie de `tidy` restent des `MathNode`.
 *
 * @module mathAST/tidy/types
 */

import type { MathNode } from '../types';
import type { Unit } from '../units/types';
import type { Rational } from '../normal/types';

/**
 * Un facteur d'un terme : une base laissée telle quelle (variable, fonction,
 * somme, …) et son exposant rationnel. Un exposant négatif place le facteur au
 * dénominateur.
 *
 * `key` est le `hashMathNode` de la base, calculé une seule fois au moment de
 * l'accumulation : c'est lui qui sert à fusionner les facteurs semblables
 * (étape 6) puis à bâtir la clé du terme (étape 5).
 */
export type TidyFactor = {
	readonly base: MathNode;
	readonly exponent: Rational;
	readonly key: string;
	/**
	 * Clé de regroupement des termes semblables, quand elle diffère de
	 * `key^exposant` : une puissance tapée d'exponentielle (`(eˣ)²`) se regroupe
	 * avec sa forme selon la règle des exposants (`e^{2x}`, Q29).
	 */
	readonly likeKey?: string;
};

/**
 * Ce qu'il faut savoir d'une grandeur pour la regrouper et la réécrire (§D.3).
 *
 * `12[km]` et `500[m]` ont la même `dimension` : ils se regroupent, en
 * ramenant chaque coefficient à l'unité de base par son `factor` exact.
 */
export type TidyQuantity = {
	/** Le coefficient rationnel EXACT de l'unité écrite vers l'unité de base. */
	readonly factor: Rational;
	/** L'unité de base de la grandeur (`m`, `s`, `g.m/s^2`, …). */
	readonly baseUnit: Unit;
	/** La clé de dimension : deux grandeurs de même clé se regroupent. */
	readonly dimension: string;
};

/**
 * Un terme d'une somme : coefficient rationnel exact, facteurs triés
 * canoniquement, et l'unité éventuelle de la grandeur portée par le terme.
 *
 * `verbatim` marque un terme rendu **tel quel** : il contient un nœud opaque
 * (infini, zéro signé) et ne doit être ni regroupé ni simplifié.
 *
 * `quantity` n'est présent que si l'unité écrite se convertit exactement en
 * unités de base — une unité affine (°C) n'en a pas, elle reste opaque.
 * `decimal` demande l'écriture décimale du coefficient : c'est le choix de
 * §D.3 pour une grandeur numérique (`12,5 km`), jamais pour un nombre nu.
 */
export type TidyTerm = {
	readonly coefficient: Rational;
	readonly factors: readonly TidyFactor[];
	readonly unit: Unit | null;
	readonly verbatim: boolean;
	readonly quantity: TidyQuantity | null;
	readonly decimal: boolean;
	/**
	 * L'unité « écrite » d'une grandeur, pour `unitChoice: 'written'` : chaque
	 * dimension de base y prend la première unité écrite (`7[mm]·5[cm]` → `mm^2`,
	 * `120[km]/2[h]` → `km/h`). Dans une somme, celles de chaque terme du groupe,
	 * dans l'ordre d'écriture et sans doublon (`1[km]-999[m]` → `km`, `m`). Vide
	 * hors de ce mode, ou si aucune écriture ne s'en déduit.
	 */
	readonly written: readonly Unit[];
};

/**
 * Une condition qu'une simplification de `tidyWithConditions` a posée
 * (chantier tidy-conditions, 2026-10-26) : `expression ≠ 0`, `> 0` ou `≥ 0`.
 */
export type TidyCondition = {
	readonly expression: MathNode;
	readonly relation: 'nonzero' | 'positive' | 'nonnegative';
};

/**
 * Une condition de domaine, telle que `domainConditions` la lit : une
 * `TidyCondition`, ou « `expression` est définie » quand cela ne s'écrit pas
 * simplement (`sec(x)`, `arccosh(x)`) — comparée, jamais écrite.
 */
export type DomainCondition =
	TidyCondition | { readonly expression: MathNode; readonly relation: 'defined' };
