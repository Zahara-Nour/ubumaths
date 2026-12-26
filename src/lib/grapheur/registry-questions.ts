/**
 * Les questions que la vue Graphe pose au registre des commandes (PR C10b-1 du
 * chantier `registre-reference`, ADR 0049, complément du 2026-12-03 : une seule
 * réponse par question, calculée au registre).
 *
 * Extremums (PR C10b-2) : `.variations <f> dans ]xMin ; xMax[`, points rangés
 * avec leur nature (`extremum`) — la même méthode que `extrema(f)` du DSL.
 *
 * Zéros et intersections : la vue Graphe tape LA MÊME LIGNE qu'un élève
 * (Q-C10b-1 (a)), en langue interne — `.solve <f> = 0 dans ]xMin ; xMax[`,
 * `.solve <f> = <g> dans …` —, avec l'expression déjà substituée (paramètres
 * liés), et lit les points rangés de la réponse (`result.points`). Le registre
 * refuse : aucun point (C10b-E1).
 *
 * Les bornes de la fenêtre sont arrondies VERS L'EXTÉRIEUR à un millième de sa
 * largeur, plus un pas (l'intervalle est ouvert : un zéro sur le bord resterait
 * dehors) : deux fenêtres voisines posent la même ligne, et la réponse vient du
 * cache ; les points hors de la vraie fenêtre sont écartés ici.
 *
 * Tangente et aire (PR C10b-3) : `.tangent <f> en a`, `.integrate <f> de a à b` ;
 * la vue Graphe et le panneau de la courbe lisent la réponse rangée (pente,
 * point de contact, valeur de l'intégrale) et la phrase de refus du registre.
 *
 * Asymptotes (PR C10b-4) : `.asymptotes <f> dans ]xMin ; xMax[` ; l'intervalle
 * ne borne que les verticales. La vue Graphe trace ce qu'elle lit (exactes ou
 * approchées) ; un refus : rien de tracé.
 *
 * ⚠️ Un nombre en notation scientifique (`1e-7`, un paramètre lié) s'écrirait
 * `1e-7` et se relirait 1·e − 7, e d'Euler : la ligne l'écrit en décimal plein
 * (`0.0000001`, `plainNumbers`).
 *
 * @module grapheur/registry-questions
 */

import type { MathNode } from '#lib/mathAST/types.ts';
import type { Viewport } from './types';
import type { AnswerAsymptote, ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import { mapNode } from '#lib/mathAST/transforms.ts';
import { number } from '#lib/mathAST/factory.ts';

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
	/** Un extremum (`.variations`) : minimum ou maximum. */
	readonly extremum?: 'min' | 'max';
	/** Pile à une coupure d'une fonction par morceaux (posé par `piecewise-points.ts`). */
	readonly onCut?: true;
}

/** La réponse du registre à une question : la sienne, ou sa phrase de refus. */
export type RegistryAnswer =
	| { readonly ok: true; readonly result: ReplExecutionResult }
	| {
			readonly ok: false;
			readonly message: string | null;
			/** Le code du refus (`PARSE_ERROR` : la ligne posée n'a pas été lue) ; `null` si le registre a levé. */
			readonly code: string | null;
	  };

// =============================================================================
// Constantes
// =============================================================================

/** Le code d'une ligne que le registre n'a pas relue : la question n'a pas été posée. */
const UNREAD_LINE = 'PARSE_ERROR';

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

/** Les réponses entières (tangente, aire), par ligne posée. */
const results = new Map<string, RegistryAnswer>();

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les bornes de la fenêtre arrondies vers l'extérieur, au point décimal
 * (langue interne) : `[-2.0004 ; 8.3337]` → `-2.01`, `8.34`. `null` pour une
 * fenêtre vide ou non finie.
 */
export function outwardBounds(xMin: number, xMax: number): { lower: string; upper: string } | null {
	const width = xMax - xMin;
	if (!Number.isFinite(width) || !(width > 0)) return null;
	const exponent = Math.floor(Math.log10(width)) - ROUNDING_DIGITS;
	if (exponent >= 0) {
		const step = 10 ** exponent;
		return {
			lower: String((Math.floor(xMin / step) - 1) * step),
			upper: String((Math.ceil(xMax / step) + 1) * step)
		};
	}
	// Multiplier par 10^k (exact pour un entier) plutôt que diviser par 10^-k
	const scale = 10 ** -exponent;
	const places = -exponent;
	const written = (n: number) => (n / scale).toFixed(places).replace(/^-(0\.?0*)$/, '$1');
	return {
		lower: written(Math.floor(xMin * scale) - 1),
		upper: written(Math.ceil(xMax * scale) + 1)
	};
}

/** `1e-7` → `0.0000001`, `2.5e3` → `2500` ; `null` sans exposant. */
function plainDecimal(value: string): string | null {
	const scientific = /^(\d+)(?:\.(\d*))?e([-+]?\d+)$/i.exec(value);
	if (scientific === null) return null;
	const digits = `${scientific[1]}${scientific[2] ?? ''}`;
	const point = scientific[1].length + Number(scientific[3]);
	const whole =
		point <= 0
			? `0.${'0'.repeat(-point)}${digits}`
			: point >= digits.length
				? `${digits}${'0'.repeat(point - digits.length)}`
				: `${digits.slice(0, point)}.${digits.slice(point)}`;
	// Zéros de tête de la partie entière retirés (`007` → `7`, `0.5` gardé)
	return whole.replace(/^0+(?=\d)/, '');
}

/** Un nombre écrit en décimal plein, signe compris : `-1e-7` → `-0.0000001`. */
function plainNumber(value: number): string {
	const written = String(Math.abs(value));
	const plain = plainDecimal(written) ?? written;
	return value < 0 ? `-${plain}` : plain;
}

/** L'expression, chaque nombre en notation scientifique réécrit en décimal plein. */
function plainNumbers(node: MathNode): MathNode {
	return mapNode(node, (child) => {
		if (child.type !== 'number') return child;
		const plain = plainDecimal(child.value);
		return plain === null ? child : number(plain);
	});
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
	const rightText = right === null ? '0' : toCustom(plainNumbers(right));
	return `.solve ${toCustom(plainNumbers(left))} = ${rightText} dans ]${bounds.lower} ; ${bounds.upper}[`;
}

/**
 * La ligne posée au registre pour les extremums : `.variations <f> dans ]a ; b[`,
 * en langue interne ; `null` pour une fenêtre vide.
 */
export function variationsLine(expression: MathNode, viewport: Viewport): string | null {
	const bounds = outwardBounds(viewport.xMin, viewport.xMax);
	if (bounds === null) return null;
	return `.variations ${toCustom(plainNumbers(expression))} dans ]${bounds.lower} ; ${bounds.upper}[`;
}

/** Minimum ou maximum, d'après la nature rangée par `.variations`. */
function senseOf(extremum: string | undefined): 'min' | 'max' | undefined {
	if (extremum === undefined) return undefined;
	return extremum.endsWith('minimum') ? 'min' : 'max';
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
					...(point.y.exact && point.y.node !== undefined && { exactY: point.y.node }),
					...(senseOf(point.extremum) !== undefined && { extremum: senseOf(point.extremum) })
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

/**
 * Les extremums de `expression` dans la fenêtre, demandés au registre (PR
 * C10b-2), triés par abscisse. L'ordonnée n'est pas filtrée : à l'appelant.
 */
export function extremaPoints(expression: MathNode, viewport: Viewport): readonly RegistryPoint[] {
	const line = variationsLine(expression, viewport);
	if (line === null) return [];
	return askRegistry(line).filter(
		(p) => p.extremum !== undefined && p.x >= viewport.xMin && p.x <= viewport.xMax
	);
}

/**
 * La ligne posée au registre pour les asymptotes (PR C10b-4) :
 * `.asymptotes <f> dans ]a ; b[`, en langue interne ; `null` pour une fenêtre vide.
 */
export function asymptotesLine(expression: MathNode, viewport: Viewport): string | null {
	const bounds = outwardBounds(viewport.xMin, viewport.xMax);
	if (bounds === null) return null;
	return `.asymptotes ${toCustom(plainNumbers(expression))} dans ]${bounds.lower} ; ${bounds.upper}[`;
}

/**
 * Les asymptotes de `expression`, demandées au registre (PR C10b-4) ; un refus :
 * aucune (C10b-E1). Les verticales hors de la fenêtre sont à écarter par l'appelant.
 *
 * `null` quand la question n'a pas pu être POSÉE : ligne que le registre ne
 * relit pas (`PARSE_ERROR` : une fonction par morceaux s'écrit `{ … si … }`,
 * qu'il ne lit pas) ou registre qui lève. Ce n'est pas un refus : l'appelant
 * garde alors le sondage d'avant (revue de C10b-4).
 */
export function registryAsymptotes(
	expression: MathNode,
	viewport: Viewport
): readonly AnswerAsymptote[] | null {
	const line = asymptotesLine(expression, viewport);
	if (line === null) return [];
	const answer = askRegistryAnswer(line);
	if (answer.ok) return answer.result.asymptotes ?? [];
	return answer.code === null || answer.code === UNREAD_LINE ? null : [];
}

/**
 * La ligne posée au registre pour la tangente (PR C10b-3) : `.tangent <f> en a`,
 * en langue interne ; `null` pour une abscisse non finie.
 */
export function tangentLine(expression: MathNode, at: number): string | null {
	if (!Number.isFinite(at)) return null;
	return `.tangent ${toCustom(plainNumbers(expression))} en ${plainNumber(at)}`;
}

/**
 * La ligne posée au registre pour l'aire (PR C10b-3) : `.integrate <f> de a à b`,
 * bornes dans l'ordre croissant ; `null` pour des bornes non finies ou égales.
 */
export function integralLine(expression: MathNode, from: number, to: number): string | null {
	if (!Number.isFinite(from) || !Number.isFinite(to) || from === to) return null;
	const [lower, upper] = from < to ? [from, to] : [to, from];
	return `.integrate ${toCustom(plainNumbers(expression))} de ${plainNumber(lower)} à ${plainNumber(upper)}`;
}

/**
 * La réponse entière du registre à une ligne, gardée en cache ; un refus : sa
 * phrase (`null` quand le registre a levé).
 */
export function askRegistryAnswer(line: string): RegistryAnswer {
	const cached = results.get(line);
	if (cached) return cached;
	if (results.size >= MAX_CACHED_LINES) results.clear();

	engine ??= new WebReplEngine();
	let answer: RegistryAnswer;
	try {
		const result = engine.execute(line);
		answer = result.success
			? { ok: true, result }
			: { ok: false, message: result.error?.message ?? null, code: result.error?.code ?? null };
	} catch {
		answer = { ok: false, message: null, code: null };
	}
	results.set(line, answer);
	return answer;
}
