/**
 * Pièce déplacée d'une figure : `deplacer(…)` (outil n° 70)
 * ==========================================================
 *
 * Corrigé d'un découpage-recollement (CM2-071) : la pièce découpée glisse, puis tourne si besoin,
 * jusqu'à sa place ; une aire conservée se voit.
 *
 * ```
 * deplacer(D1, D2, D3, vers=(H1, H2, H3), couleur="orange", remplissage="orange")
 * ```
 *
 * Le 1er sommet va sur le 1er, le 2e sur le 2e… L'appel est réécrit AVANT l'exécution en deux
 * polygones ordinaires :
 * - la place de départ, en tirets, sans remplissage (couleur et épaisseur de l'auteur) ;
 * - la pièce, à sa place d'ARRIVÉE, avec le style de l'auteur.
 * Le dessin fixe (PDF, « réduire les animations ») est donc l'image finale ; seul l'écran rejoue le
 * déplacement (`moveTransform`, `FigureBlockView`).
 *
 * Pièces non superposables, ou qu'il faudrait retourner (image dans un miroir) : erreur d'auteur
 * (retournement refusé par David le 2026-11-30, le jour où un modèle en aura besoin).
 *
 * @module ubumark/utils/figure-moves
 */

import type {
	DslExpr,
	DslFunctionCallExpr,
	DslProgram,
	DslStatement
} from '#lib/geometry-core/dsl/types.ts';
import type { SymbolTable } from '#lib/geometry-core/dsl/symbol-table.ts';
import type { Figure } from '#lib/geometry-core/graph/figure.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';

// ============================================================================
// TYPES
// ============================================================================

interface Pt {
	x: number;
	y: number;
}

/** Un `deplacer(…)` lu dans le script, avant l'exécution */
interface MoveRequest {
	line: number;
	from: string[];
	to: string[];
	/** Nom donné au polygone de la pièce dans le script réécrit */
	pieceName: string;
}

/** Pièce déplacée, en coordonnées mathématiques */
export interface FigureMove {
	/** Id du polygone de la pièce (dessiné à l'arrivée) */
	elementId: string;
	from: Pt[];
	to: Pt[];
}

/** Pièce déplacée, en px de la fenêtre : centres de départ et d'arrivée, angle de l'écran */
export interface FigureMoveSvg {
	elementId: string;
	fromX: number;
	fromY: number;
	toX: number;
	toY: number;
	/** Angle de la rotation départ → arrivée, en degrés, sens de `rotate()` du SVG, dans ]−180 ; 180] */
	angle: number;
}

export interface MoveIssue {
	line: number;
	reason: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const MOVE_CALL = 'deplacer';

const MOVE_SYNTAX = 'deplacer(A, B, C, vers=(D, E, F))';

/** Écart de longueur toléré, en part de la distance comparée */
const CONGRUENCE_TOLERANCE = 0.005;

/** Écart de longueur toujours toléré (sommets arrondis au millième) */
const CONGRUENCE_FLOOR = 0.003;

/** Aire sous laquelle la pièce est plate, en part du carré de sa plus grande distance */
const FLAT_SHARE = 1e-6;

/** Préfixe du nom du polygone de la pièce : la retrouver sans ambiguïté après l'exécution */
const PIECE_NAME_PREFIX = '__deplacer_piece_';

/** Part de la durée prise par le glissement quand la pièce tourne aussi */
const GLIDE_SHARE = 0.6;

// ============================================================================
// LECTURE DU SCRIPT
// ============================================================================

function namesOf(exprs: readonly DslExpr[]): string[] | null {
	const names: string[] = [];
	for (const e of exprs) {
		if (e.kind !== 'identifier') return null;
		names.push(e.name);
	}
	return names;
}

/** Lire un `deplacer(…)` posé seul sur sa ligne ; une erreur d'auteur sinon */
function readRequest(call: DslFunctionCallExpr, index: number): MoveRequest | MoveIssue {
	const line = call.line;
	const fail = (reason: string): MoveIssue => ({ line, reason: `deplacer() : ${reason}` });
	const from = namesOf(call.args);
	if (!from) return fail(`donner les sommets par leur nom : ${MOVE_SYNTAX}`);
	if (from.length < 3) return fail(`la pièce a au moins 3 sommets (${from.length} reçu(s))`);
	const target = call.namedArgs.get('vers');
	if (!target) return fail(`il manque la place d'arrivée, vers=(…) : ${MOVE_SYNTAX}`);
	const to = target.kind === 'tuple' || target.kind === 'list' ? namesOf(target.elements) : null;
	if (!to) return fail(`vers=(…) donne les sommets d'arrivée par leur nom : ${MOVE_SYNTAX}`);
	if (to.length !== from.length)
		return fail(
			`vers=(…) donne autant de sommets que la pièce (${from.length} ici, ${to.length} reçu(s))`
		);
	return { line, from, to, pieceName: `${PIECE_NAME_PREFIX}${index}` };
}

function identifier(name: string, line: number): DslExpr {
	return { kind: 'identifier', name, line };
}

/** Les deux polygones qui remplacent l'appel : place de départ en tirets, pièce à l'arrivée */
function rewrite(call: DslFunctionCallExpr, req: MoveRequest): DslStatement[] {
	const line = call.line;
	const ghostArgs = new Map<string, DslExpr>();
	for (const key of ['couleur', 'epaisseur']) {
		const value = call.namedArgs.get(key);
		if (value) ghostArgs.set(key, value);
	}
	ghostArgs.set('trait', { kind: 'string', value: 'tirets', line });
	const pieceArgs = new Map(call.namedArgs);
	pieceArgs.delete('vers');
	const polygon = (names: string[], namedArgs: Map<string, DslExpr>): DslExpr => ({
		kind: 'call',
		name: 'polygone',
		args: names.map((name) => identifier(name, line)),
		namedArgs,
		line
	});
	// La pièce est affectée à un nom réservé : un autre polygone(H1, H2, H3) de l'auteur ne la
	// remplace pas
	return [
		{ kind: 'exprStatement', line, expr: polygon(req.from, ghostArgs) },
		{ kind: 'assignment', line, name: req.pieceName, value: polygon(req.to, pieceArgs) }
	];
}

/**
 * Les `deplacer(…)` posés seuls sur leur ligne, au niveau du script, remplacés par leurs deux
 * polygones. Un `deplacer` ailleurs (affectation, boucle) reste dans le programme : la liste des
 * appels refusés de la figure le signale.
 */
export function extractMoves(
	program: DslProgram
): { program: DslProgram; requests: MoveRequest[] } | { issue: MoveIssue } {
	const requests: MoveRequest[] = [];
	const statements: DslStatement[] = [];
	for (const stmt of program.statements) {
		if (
			stmt.kind !== 'exprStatement' ||
			stmt.expr.kind !== 'call' ||
			stmt.expr.name !== MOVE_CALL
		) {
			statements.push(stmt);
			continue;
		}
		const read = readRequest(stmt.expr, requests.length);
		if ('reason' in read) return { issue: read };
		requests.push(read);
		statements.push(...rewrite(stmt.expr, read));
	}
	if (requests.length === 0) return { program, requests };
	return { program: { ...program, statements }, requests };
}

// ============================================================================
// APRÈS L'EXÉCUTION
// ============================================================================

function distance(a: Pt, b: Pt): number {
	return Math.hypot(a.x - b.x, a.y - b.y);
}

/** Les deux pièces ont-elles les mêmes distances entre sommets correspondants ? */
function sameShape(from: Pt[], to: Pt[]): boolean {
	for (let i = 0; i < from.length; i++)
		for (let j = i + 1; j < from.length; j++) {
			const d = distance(from[i], from[j]);
			const tolerance = Math.max(CONGRUENCE_FLOOR, CONGRUENCE_TOLERANCE * d);
			if (Math.abs(d - distance(to[i], to[j])) > tolerance) return false;
		}
	return true;
}

function maxDistance(pts: Pt[]): number {
	let max = 0;
	for (let i = 0; i < pts.length; i++)
		for (let j = i + 1; j < pts.length; j++) max = Math.max(max, distance(pts[i], pts[j]));
	return max;
}

function cross(a: Pt, b: Pt, c: Pt): number {
	return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
}

/** Le triangle de sommets de la pièce de plus grande aire (indices, double aire signée) */
function widestTriangle(pts: Pt[]): { corners: [number, number, number]; doubleArea: number } {
	let corners: [number, number, number] = [0, 1, 2];
	let doubleArea = 0;
	for (let i = 0; i < pts.length; i++)
		for (let j = i + 1; j < pts.length; j++)
			for (let k = j + 1; k < pts.length; k++) {
				const c = cross(pts[i], pts[j], pts[k]);
				if (Math.abs(c) > Math.abs(doubleArea)) {
					doubleArea = c;
					corners = [i, j, k];
				}
			}
	return { corners, doubleArea };
}

/**
 * Sens du plus grand triangle de sommets de la pièce de départ, comparé au même triangle à
 * l'arrivée : les distances étant les mêmes, des sens contraires veulent dire « miroir ». Plus sûr
 * que l'aire signée, qui s'annule pour un polygone croisé.
 */
function isMirrored(from: Pt[], to: Pt[]): boolean {
	const { corners, doubleArea } = widestTriangle(from);
	const [i, j, k] = corners;
	return Math.sign(doubleArea) !== Math.sign(cross(to[i], to[j], to[k]));
}

function positionOf(figure: Figure, symbols: SymbolTable, name: string): Pt | null {
	const entry = symbols.get(name);
	if (!entry || entry.type !== 'point' || !entry.figureId) return null;
	const pos = figure.getPosition(entry.figureId);
	if (!pos) return null;
	const x = geoToNumber(pos.x);
	const y = geoToNumber(pos.y);
	return Number.isFinite(x) && Number.isFinite(y) ? { x, y } : null;
}

/** Id du polygone de la pièce, par le nom réservé que lui donne la réécriture */
function pieceId(figure: Figure, symbols: SymbolTable, pieceName: string): string | null {
	const id = symbols.get(pieceName)?.figureId;
	return id && figure.getElementById(id)?.type === 'polygon' ? id : null;
}

/** Pièces déplacées, une fois le script exécuté ; erreur d'auteur si elles ne se superposent pas */
export function resolveMoves(
	requests: MoveRequest[],
	figure: Figure,
	symbols: SymbolTable
): { moves: FigureMove[] } | { issue: MoveIssue } {
	const moves: FigureMove[] = [];
	for (const req of requests) {
		const fail = (reason: string) => ({
			issue: { line: req.line, reason: `deplacer() : ${reason}` }
		});
		const names = [...req.from, ...req.to];
		const positions = names.map((n) => positionOf(figure, symbols, n));
		const unknown = names.find((_, i) => positions[i] === null);
		if (unknown !== undefined) return fail(`« ${unknown} » n'est pas un point de la figure`);
		const a = positions.slice(0, req.from.length) as Pt[];
		const b = positions.slice(req.from.length) as Pt[];
		// Plate : tous ses sommets presque alignés (l'aire signée, nulle pour une pièce en 8, ne dit rien)
		const size = maxDistance(a);
		if (Math.abs(widestTriangle(a).doubleArea) <= 2 * FLAT_SHARE * size * size)
			return fail('la pièce est plate (sommets alignés) : rien à déplacer');
		if (!sameShape(a, b)) return fail('les deux pièces ne sont pas superposables');
		if (isMirrored(a, b))
			return fail('il faudrait retourner la pièce (son image dans un miroir) : pas pris en charge');
		const elementId = pieceId(figure, symbols, req.pieceName);
		if (!elementId) return fail('la pièce n’a pas pu être dessinée');
		moves.push({ elementId, from: a, to: b });
	}
	return { moves };
}

// ============================================================================
// ÉCRAN
// ============================================================================

function centroid(pts: Pt[]): Pt {
	const n = pts.length;
	return {
		x: pts.reduce((s, p) => s + p.x, 0) / n,
		y: pts.reduce((s, p) => s + p.y, 0) / n
	};
}

/** Angle ramené dans ]−180 ; 180] : la pièce tourne par le plus court */
function normalizeDegrees(deg: number): number {
	let d = deg % 360;
	if (d <= -180) d += 360;
	if (d > 180) d -= 360;
	return Math.abs(d) < 1e-9 ? 0 : d;
}

/**
 * Pièce déplacée en px : `toSvg` est la conversion maths → écran de la fenêtre. L'angle est mesuré
 * à l'écran (axe des y vers le bas), donc directement celui de `rotate()`.
 */
export function moveToSvg(move: FigureMove, toSvg: (x: number, y: number) => Pt): FigureMoveSvg {
	const from = move.from.map((p) => toSvg(p.x, p.y));
	const to = move.to.map((p) => toSvg(p.x, p.y));
	const c0 = centroid(from);
	const c1 = centroid(to);
	// Direction centre → sommet le plus éloigné du centre (jamais nulle : la pièce n'est pas plate)
	let far = 0;
	for (let i = 1; i < from.length; i++)
		if (distance(from[i], c0) > distance(from[far], c0)) far = i;
	const a0 = Math.atan2(from[far].y - c0.y, from[far].x - c0.x);
	const a1 = Math.atan2(to[far].y - c1.y, to[far].x - c1.x);
	return {
		elementId: move.elementId,
		fromX: c0.x,
		fromY: c0.y,
		toX: c1.x,
		toY: c1.y,
		angle: normalizeDegrees(((a1 - a0) * 180) / Math.PI)
	};
}

/** Accélère puis ralentit */
function ease(t: number): number {
	return t < 0.5 ? 2 * t * t : 1 - 2 * (1 - t) * (1 - t);
}

/**
 * Transformation SVG de la pièce (dessinée à l'arrivée) à l'instant `t` ∈ [0 ; 1] : à 0 elle est
 * à sa place de départ, à 1 à l'arrivée. Elle glisse d'abord, sans tourner, puis tourne sur place.
 */
export function moveTransform(move: FigureMoveSvg, t: number): string {
	const clamped = Math.min(1, Math.max(0, t));
	const glideEnd = move.angle === 0 ? 1 : GLIDE_SHARE;
	const glide = ease(Math.min(1, clamped / glideEnd));
	const turn = move.angle === 0 ? 1 : ease(Math.max(0, (clamped - glideEnd) / (1 - glideEnd)));
	const x = move.fromX + (move.toX - move.fromX) * glide;
	const y = move.fromY + (move.toY - move.fromY) * glide;
	const rotation = -move.angle * (1 - turn);
	const f = (v: number) => (Math.abs(v) < 1e-9 ? 0 : v).toFixed(2);
	return `translate(${f(x)}, ${f(y)}) rotate(${f(rotation)}) translate(${f(-move.toX)}, ${f(-move.toY)})`;
}
