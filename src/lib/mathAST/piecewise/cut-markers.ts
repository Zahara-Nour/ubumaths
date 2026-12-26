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
import { compile } from '../eval/compile';
import { isXVariable } from './boundaries';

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

/**
 * Les distances des sondes à une coupure, relatives à max(1, |a|), de loin en
 * près. 10⁻⁶ au plus près et pas moins : `1 − cos x` s'annule en flottants
 * (`(1 − cos x)/x²` valait 0 en 10⁻⁹ au lieu de 1/2, revue de la PR 3).
 */
const PROBES = [1e-2, 1e-4, 1e-6] as const;

/** La sonde la plus proche, relative : aussi l'écart que le tracé garde de part et d'autre. */
export const CUT_PROBE = PROBES[2];

/** L'écart entre sondes doit diminuer au moins de ce facteur en s'approchant, sinon : infini. */
const CONVERGING = 0.9;

/** Deux valeurs égales à cette précision relative près : le même point à l'écran. */
const SAME = 1e-3;

/** Les constantes qu'une borne peut citer (`x < π`), sous les noms du parseur. */
const CONSTANTS: Record<string, number> = { π: Math.PI, pi: Math.PI, e: Math.E };

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les abscisses où la formule d'une fonction par morceaux peut changer,
 * triées, sans doublon : chaque comparaison de x à un nombre dans une
 * condition (`x < 2`, `x = 0`, `x ≠ 1`, `0 ≤ x < 4`, sous « ou », « et »,
 * « non »). Une borne se calcule (`1/2`, `π`, `2k`) ; celle qui ne se calcule
 * pas (curseur sans valeur, x cité) est sautée.
 *
 * @param bindings - Les valeurs des curseurs cités (`x = k` avec `{ k: 3 }`)
 */
export function extractPiecewiseCuts(
	node: MathNode,
	bindings: Record<string, number> = {}
): number[] {
	return exactPiecewiseCuts(node, bindings).cuts.map((cut) => cut.value);
}

/** Une coupure : sa valeur, et la borne telle qu'écrite dans la condition (`√2`). */
export interface ExactCut {
	readonly value: number;
	readonly bound: MathNode;
}

/**
 * Les coupures de `extractPiecewiseCuts`, avec leur borne écrite. `complete` :
 * chaque comparaison a été lue ; `false` quand l'une a été sautée (`2x < 3`,
 * curseur sans valeur) — la formule peut alors changer ailleurs.
 */
export function exactPiecewiseCuts(
	node: MathNode,
	bindings: Record<string, number> = {}
): { readonly cuts: readonly ExactCut[]; readonly complete: boolean } {
	if (!isPiecewise(node)) return { cuts: [], complete: true };
	const cuts = new Map<string, ExactCut>();
	let complete = true;
	const visit = (condition: MathNode): void => {
		if (isRelation(condition)) {
			const chain = flattenRelationChain(condition);
			for (let i = 0; i + 1 < chain.operands.length; i++) {
				const [left, right] = [chain.operands[i], chain.operands[i + 1]];
				const bound = isXVariable(left) ? right : isXVariable(right) ? left : null;
				const value = bound === null || isXVariable(bound) ? null : numericBound(bound, bindings);
				if (bound === null || value === null) complete = false;
				else cuts.set(value.toPrecision(12), { value, bound });
			}
			return;
		}
		if (isLogical(condition)) {
			visit(condition.left);
			visit(condition.right);
			return;
		}
		if (condition.type === 'logical-not') visit(condition.operand);
		else complete = false;
	};
	for (const piece of node.pieces) visit(piece.condition);
	return { cuts: [...cuts.values()].sort((a, b) => a.value - b.value), complete };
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

/** L'écart de la sonde la plus proche autour de `at`. */
function probe(at: number): number {
	return CUT_PROBE * Math.max(1, Math.abs(at));
}

/** Une borne en nombre (`2`, `−3`, `1/2`, `π`, `2k` avec ses curseurs), ou `null`. */
function numericBound(bound: MathNode, bindings: Record<string, number>): number | null {
	try {
		const value = compile(bound)({ ...CONSTANTS, ...bindings });
		return Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

/**
 * La limite de f en `at`, d'un côté (`side` = −1 à gauche, 1 à droite), ou
 * `null` : pas définie là, ou qui part à l'infini — un rond y affirmerait une
 * limite qui n'existe pas. Trois sondes de loin en près : la limite existe
 * quand l'écart entre deux sondes diminue en s'approchant (`∛x`, `10√x` en 0,
 * tangente verticale comprise) ou reste dans le bruit des flottants ; il se
 * maintient (`ln x`) ou grandit (`1/x`) quand elle part à l'infini. Valeur :
 * la sonde la plus proche, prolongée en ligne droite (`2 f(a ± ε) − f(a ± 2ε)`).
 */
function sideLimit(
	at: number,
	side: -1 | 1,
	evaluate: (x: number) => number | null
): number | null {
	const scale = Math.max(1, Math.abs(at));
	const [far, mid, near] = PROBES.map((p) => finite(evaluate(at + side * p * scale)));
	if (far === null || mid === null || near === null) return null;
	const before = Math.abs(mid - far);
	const after = Math.abs(near - mid);
	const noise = SAME * Math.max(1, Math.abs(near));
	if (after > noise && after >= CONVERGING * before) return null;
	const nearer = finite(evaluate(at + side * 2 * CUT_PROBE * scale));
	return nearer === null ? near : 2 * near - nearer;
}

function finite(y: number | null): number | null {
	return y !== null && Number.isFinite(y) ? y : null;
}

function same(a: number, b: number): boolean {
	return Math.abs(a - b) <= SAME * Math.max(1, Math.abs(a), Math.abs(b));
}
