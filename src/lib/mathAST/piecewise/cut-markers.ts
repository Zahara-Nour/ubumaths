/**
 * Les ronds d'une fonction par morceaux, coupure par coupure.
 *
 * Chantier `fonctions-par-morceaux`, PR 3 (phase 0 validée par David le
 * 2026-11-28, journal `docs/wip/fonctions-par-morceaux-progress.md` § PR 3) :
 * une seule règle pour le Graphe (`grapheur/`) et la Géométrie
 * (`geometry-core/rendering/svg-primitives.ts`), celle des manuels. À chaque
 * coupure a, on compare f(a) à ce que la courbe vaut juste à gauche et juste à
 * droite :
 *
 * - un bout de courbe qui atteint f(a) reçoit un rond PLEIN, sinon un rond VIDE ;
 * - deux bouts qui se rejoignent (pas de saut) n'ont qu'un rond, plein si f(a)
 *   y est (Q5 : `sin(x)/x` bouchée par 1), vide sinon (`x pour x ≠ 0`) ;
 * - f(a) qu'aucun bout n'atteint est un point PLEIN isolé
 *   (`(x² − 1)/(x − 1) pour x ≠ 1, 5 pour x = 1` : vide en (1 ; 2), plein en (1 ; 5)).
 *
 * La valeur décide, pas l'écriture de la condition : `x ≤ 2` et `x < 2, … pour
 * x = 2` donnent le même dessin. Les coupures viennent des conditions
 * (`x < 2`, `x = 0`, `x ≠ 1`, « ou », « et », un curseur par `bindings`).
 *
 * @module mathAST/piecewise/cut-markers
 */

import type { MathNode } from '../types';
import { isLogical, isPiecewise, isRelation } from '../guards';
import { flattenRelationChain } from '../flatten';
import { extractNumericValue, isXVariable } from './boundaries';

// =============================================================================
// Types
// =============================================================================

/** Un rond, en coordonnées mathématiques. */
export interface CutMarker {
	readonly x: number;
	readonly y: number;
	readonly filled: boolean;
}

/** Les ronds d'une coupure, et si la courbe y saute (le tracé se coupe alors). */
export interface CutMarkers {
	readonly jump: boolean;
	readonly markers: readonly CutMarker[];
}

// =============================================================================
// Constantes
// =============================================================================

/** L'écart des deux sondes autour d'une coupure, relatif à |a| (assez loin du bruit des flottants). */
const PROBE = 1e-9;

/** Écart relatif des deux sondes au-delà duquel la courbe part à l'infini. */
const STEADY = 1e-4;

/** Deux valeurs égales à cette précision relative près : le même point à l'écran. */
const SAME = 1e-6;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les abscisses où la formule d'une fonction par morceaux peut changer,
 * triées, sans doublon : chaque comparaison de x à un nombre dans une
 * condition (`x < 2`, `x = 0`, `x ≠ 1`, `0 ≤ x < 4`, sous « ou », « et »,
 * « non »). Une borne qui ne se lit pas en nombre (`x < 2a`) est sautée.
 *
 * @param bindings - Les valeurs des curseurs cités (`x = k` avec `{ k: 3 }`)
 */
export function extractPiecewiseCuts(
	node: MathNode,
	bindings: Record<string, number> = {}
): number[] {
	if (!isPiecewise(node)) return [];
	const cuts = new Map<string, number>();
	const visit = (condition: MathNode): void => {
		if (isRelation(condition)) {
			const chain = flattenRelationChain(condition);
			for (let i = 0; i + 1 < chain.operands.length; i++) {
				const [left, right] = [chain.operands[i], chain.operands[i + 1]];
				const bound = isXVariable(left) ? right : isXVariable(right) ? left : null;
				if (bound === null || isXVariable(bound)) continue;
				const value = extractNumericValue(bound, bindings);
				if (value !== null) cuts.set(value.toPrecision(12), value);
			}
			return;
		}
		if (isLogical(condition)) {
			visit(condition.left);
			visit(condition.right);
			return;
		}
		if (condition.type === 'logical-not') visit(condition.operand);
	};
	for (const piece of node.pieces) visit(piece.condition);
	return [...cuts.values()].sort((a, b) => a - b);
}

/**
 * Les ronds à la coupure `at` (règle en tête du module). `evaluate` rend f en
 * nombre, `null` là où elle n'est pas définie.
 */
export function cutMarkers(at: number, evaluate: (x: number) => number | null): CutMarkers {
	const left = sideLimit(at, -1, evaluate);
	const right = sideLimit(at, 1, evaluate);
	const value = finite(evaluate(at));

	const jump = left !== null && right !== null && !same(left, right);
	const sides = jump ? [left, right] : [left ?? right].filter((y) => y !== null);
	const markers: CutMarker[] = sides.map((y) => ({
		x: at,
		y,
		...(value !== null && same(value, y) ? { y: value, filled: true } : { filled: false })
	}));
	if (value !== null && !markers.some((m) => m.filled)) {
		markers.push({ x: at, y: value, filled: true });
	}
	return { jump, markers: markers.sort((a, b) => a.y - b.y) };
}

/**
 * `evaluate` qui, pile sur une coupure, rend la valeur juste à droite : le
 * tracé ne monte jamais jusqu'à un point isolé (c'est son rond qui le montre).
 */
export function avoidingCuts(
	evaluate: (x: number) => number | null,
	cuts: readonly number[]
): (x: number) => number | null {
	if (cuts.length === 0) return evaluate;
	return (x) => {
		const cut = cuts.find((c) => Math.abs(x - c) <= probe(c) / 2);
		return cut === undefined ? evaluate(x) : evaluate(cut + probe(cut));
	};
}

/** L'écart des sondes autour de `at`. */
function probe(at: number): number {
	return Math.max(PROBE, Math.abs(at) * PROBE);
}

/**
 * La limite de f en `at`, d'un côté (`side` = −1 à gauche, 1 à droite), ou
 * `null` : pas définie là, ou qui part à l'infini (`1/x` en 0 — un rond y
 * affirmerait une limite qui n'existe pas). Deux sondes, prolongées en ligne
 * droite : `2 f(a ± ε) − f(a ± 2ε)`, juste à ε² près.
 */
function sideLimit(
	at: number,
	side: -1 | 1,
	evaluate: (x: number) => number | null
): number | null {
	const eps = probe(at);
	const near = finite(evaluate(at + side * eps));
	const far = finite(evaluate(at + side * 2 * eps));
	if (near === null || far === null) return null;
	if (Math.abs(near - far) > STEADY * Math.max(1, Math.abs(near))) return null;
	return 2 * near - far;
}

function finite(y: number | null): number | null {
	return y !== null && Number.isFinite(y) ? y : null;
}

function same(a: number, b: number): boolean {
	return Math.abs(a - b) <= SAME * Math.max(1, Math.abs(a), Math.abs(b));
}
