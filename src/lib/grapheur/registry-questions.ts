/**
 * Les questions que la vue Graphe pose au registre des commandes (PR C10b-1 du
 * chantier `registre-reference`, ADR 0049, complément du 2026-12-03 : une seule
 * réponse par question, calculée au registre).
 *
 * Zéros et intersections : la vue Graphe tape LA MÊME LIGNE qu'un élève
 * (Q-C10b-1 (a)), en langue interne — `.solve <f> = 0 dans ]xMin ; xMax[`,
 * `.solve <f> = <g> dans …` —, avec l'expression déjà substituée (paramètres
 * liés), et lit les points rangés de la réponse (`result.points`). Le registre
 * refuse : aucun point (C10b-E1).
 *
 * Les bornes de la fenêtre sont arrondies VERS L'EXTÉRIEUR à un millième de sa
 * largeur : deux fenêtres voisines posent la même ligne, et la réponse vient du
 * cache ; les points hors de la vraie fenêtre sont écartés ici.
 *
 * @module grapheur/registry-questions
 */

import type { MathNode } from '#lib/mathAST/types.ts';
import type { Viewport } from './types';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';

// =============================================================================
// Types
// =============================================================================

/** Un point de la réponse du registre, coordonnées exactes quand il les a. */
export interface RegistryPoint {
	readonly x: number;
	readonly y: number;
	/** L'abscisse exacte (`2 - \sqrt{3}`) ; absente quand elle n'est qu'approchée. */
	readonly exactX?: MathNode;
	/** L'ordonnée exacte ; absente quand elle n'est qu'approchée. */
	readonly exactY?: MathNode;
}

// =============================================================================
// Constantes
// =============================================================================

/** Lignes gardées en cache avant qu'il ne soit vidé (un panoramique en crée une par pas). */
const MAX_CACHED_LINES = 500;

/** Chiffres de la largeur de la fenêtre que gardent les bornes arrondies (10,33 → 0,01). */
const ROUNDING_DIGITS = 3;

// =============================================================================
// Variables
// =============================================================================

/** Un registre partagé, sans contexte : l'expression arrive déjà substituée. */
let engine: WebReplEngine | null = null;

/** Les réponses, par ligne posée. */
const answers = new Map<string, readonly RegistryPoint[]>();

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les bornes de la fenêtre arrondies vers l'extérieur, au point décimal
 * (langue interne) : `[-2.0004 ; 8.3337]` → `-2.01`, `8.34`. `null` pour une
 * fenêtre vide ou non finie.
 */
function outwardBounds(xMin: number, xMax: number): { lower: string; upper: string } | null {
	const width = xMax - xMin;
	if (!Number.isFinite(width) || !(width > 0)) return null;
	const exponent = Math.floor(Math.log10(width)) - ROUNDING_DIGITS;
	if (exponent >= 0) {
		const step = 10 ** exponent;
		return {
			lower: String(Math.floor(xMin / step) * step),
			upper: String(Math.ceil(xMax / step) * step)
		};
	}
	// Multiplier par 10^k (exact pour un entier) plutôt que diviser par 10^-k
	const scale = 10 ** -exponent;
	const places = -exponent;
	const written = (n: number) => (n / scale).toFixed(places).replace(/^-(0\.?0*)$/, '$1');
	return {
		lower: written(Math.floor(xMin * scale)),
		upper: written(Math.ceil(xMax * scale))
	};
}

/**
 * La ligne posée au registre : `.solve <gauche> = <droite> dans ]a ; b[`, en
 * langue interne ; `right` absent : `= 0` (les zéros). `null` pour une fenêtre
 * vide.
 */
export function registryLine(
	left: MathNode,
	right: MathNode | null,
	viewport: Viewport
): string | null {
	const bounds = outwardBounds(viewport.xMin, viewport.xMax);
	if (bounds === null) return null;
	const rightText = right === null ? '0' : toCustom(right);
	return `.solve ${toCustom(left)} = ${rightText} dans ]${bounds.lower} ; ${bounds.upper}[`;
}

/** La réponse du registre à une ligne, en points ; un refus : aucun point. */
function askRegistry(line: string): readonly RegistryPoint[] {
	const cached = answers.get(line);
	if (cached) return cached;
	if (answers.size >= MAX_CACHED_LINES) answers.clear();

	engine ??= new WebReplEngine();
	let points: readonly RegistryPoint[] = [];
	try {
		const result = engine.execute(line);
		points = result.success
			? (result.points ?? []).map((point) => ({
					x: point.x.value,
					y: point.y.value,
					...(point.x.exact && point.x.node !== undefined && { exactX: point.x.node }),
					...(point.y.exact && point.y.node !== undefined && { exactY: point.y.node })
				}))
			: [];
	} catch {
		// Le registre a levé : comme un refus, aucun point
		points = [];
	}
	answers.set(line, points);
	return points;
}

/**
 * Les solutions de `left = right` (ou `left = 0`) dans la fenêtre, demandées au
 * registre, triées par abscisse. L'ordonnée n'est pas filtrée : à l'appelant.
 */
export function solvedPoints(
	left: MathNode,
	right: MathNode | null,
	viewport: Viewport
): readonly RegistryPoint[] {
	const line = registryLine(left, right, viewport);
	if (line === null) return [];
	return askRegistry(line).filter((p) => p.x >= viewport.xMin && p.x <= viewport.xMax);
}
