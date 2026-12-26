/**
 * Types de la brique des points périodiques (ADR 0047).
 *
 * Un ensemble de points = des points de base + une période commune + des
 * points isolés : `{−π/4 ; 0 ; π/4} + kπ`, et à côté `{1}`. Le domaine
 * (valeurs interdites) et le solveur (solutions) en sont deux lecteurs ; la
 * brique n'en connaît aucun : elle manipule des points de type `P` (un nœud
 * pour le domaine, une `Solution` pour le solveur) par un `PointKit<P>`.
 *
 * @module mathAST/periodic-points/types
 */

import type { MathNode } from '../types';

/** Une période : son nœud et sa valeur approchée (> 0). */
export interface Period {
	readonly node: MathNode;
	readonly numeric: number;
}

/**
 * `bases + k·period` (k ∈ ℤ) réunis aux `isolated`. `period` est `null`
 * exactement quand il n'y a aucune base (des points isolés seuls).
 */
export interface PeriodicPoints<P> {
	readonly bases: readonly P[];
	readonly period: Period | null;
	readonly isolated: readonly P[];
}

/**
 * Ce que la brique sait faire d'un point de l'appelant. Les nouveaux points
 * (recopies sur une période commune) et les nouvelles périodes sont écrits
 * par l'appelant, chacun selon ses habitudes d'écriture.
 */
export interface PointKit<P> {
	/** Le nœud du point, lu pour le calcul exact `c + q·π`. */
	readonly node: (point: P) => MathNode;
	/** Sa valeur approchée, `null` si on ne la connaît pas. */
	readonly numeric: (point: P) => number | null;
	/**
	 * Le point `point + k·period` (k ∈ ℤ), de valeur approchée `numeric`.
	 * k = 0 : le point lui-même, recopié tel quel sur la période commune.
	 * k < 0 : seulement pour ramener une base près de la valeur sans π de sa
	 * famille (`5π/4 − 3` → `π/4 − 3`).
	 */
	readonly translate: (point: P, k: number, period: Period, numeric: number) => P;
	/** `m·period` (m ≥ 2). */
	readonly multiplyPeriod: (period: MathNode, m: number) => MathNode;
	/** `period/d` (d ≥ 2). */
	readonly dividePeriod: (period: MathNode, d: number) => MathNode;
}

export interface PeriodicOptions {
	/**
	 * Repli approché (tolérance 10⁻⁹) quand un point ou une période ne se lit
	 * pas `c + q·π` (`arcsin(1/3) + 2kπ`). Le solveur seulement : sans lui, un
	 * tel point rend `null` (le domaine refuse ce qui n'est pas exact).
	 */
	readonly approximate?: boolean;
	/**
	 * Diviseurs essayés, dans l'ordre, pour raccourcir la période. Par défaut :
	 * tous (la période la plus courte).
	 */
	readonly divisors?: readonly number[];
	/** Nombre maximal de divisions successives de la période (par défaut : sans borne). */
	readonly maxDivisions?: number;
	/**
	 * Plus grand multiple permis de la plus longue période pour la période
	 * commune (par défaut : sans autre borne que celle des 512 points).
	 */
	readonly maxCommonMultiple?: number;
	/**
	 * Plus grand nombre de points recopiés sur la période commune (par défaut :
	 * 512). Le solveur le lève (`Infinity`) : il n'a jamais eu que la borne du
	 * multiple commun, et aucune de ses réponses ne doit changer (ADR 0047, étape 1).
	 */
	readonly maxPoints?: number;
}
