/**
 * Région à colorier (vérification `colorier`, outil n° 82, chantier `outil-colorier-region`)
 * =====================================================================================
 *
 * `verifier: colorier disque(O, rayon=3 cm)` : l'élève trace le cercle au compas (jugé
 * comme `cercle(O, rayon=3 cm)`), puis colorie au pot de peinture : un toucher colore la
 * zone fermée qui l'entoure, jusqu'aux traits de la figure et aux siens ; retoucher une
 * zone coloriée la décolore. Variantes : la couronne, `sauf disque(O, rayon=2 cm)`, et la
 * partie commune avec un polygone de la figure, `dans polygone(A, B, C, D)` (la chèvre
 * dans son enclos). Phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-colorier-region-progress.md`).
 *
 * Les zones : la fenêtre découpée en cases d'environ un demi-millimètre ; une case à moins
 * d'un trait (de la figure ou de l'élève) est un mur ; les zones sont les morceaux d'un
 * seul tenant des autres cases (voisines par un côté). Les zones se calculent sur les
 * traits de la FIN : un cercle tracé après coup coupe la zone coloriée. Une zone qui
 * touche le bord de la fenêtre est ouverte.
 *
 * Juste : la zone coloriée à la fin est la région attendue, à une bande de ~1,5 mm près
 * autour de son bord (et sans compter les murs). Messages, dans l'ordre :
 *
 * 1. une zone ouverte coloriée qui déborde sur la région, sans aucun cercle tracé → « Trace d'abord le bord… » ;
 * 2. le cercle (et le petit cercle d'une couronne) : les messages du juge des cercles ;
 * 3. rien de colorié → « Colorie la région demandée. » ;
 * 4. colorié hors de la région : seulement dehors → l'extérieur du disque, le petit disque,
 *    au-delà des côtés du polygone ; en plus de la région → les mêmes, « aussi » ;
 * 5. une partie de la région n'est pas coloriée → « Il en manque une partie… ».
 *
 * Pur : positions, traits de la figure et cercles attendus donnés par l'appelant.
 *
 * @module questions/construction/region
 */

import {
	REGION_DISC_NAME,
	REGION_HOLE_NAME,
	regionCircles,
	type RegionCheck
} from '#lib/ubumark/types/construction.ts';
import { isDrawnFill, type DrawnFill, type DrawnObject } from './answer';
import { CircleAuthorError, assertCircles, judgeCircles } from './circle';
import { distanceToTrait, isStraight, traitOf, type Trait } from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import type { ExpectedCircle, ExpectedPoints } from './point';
import type { FigureShapes } from './symmetry';

export const OPEN_REGION_FEEDBACK = 'Trace d’abord le bord de la région.';
export const COLOR_REGION_FEEDBACK = 'Colorie la région demandée.';
export const EXTERIOR_ONLY_FEEDBACK = 'Tu as colorié l’extérieur du disque.';
export const EXTERIOR_TOO_FEEDBACK = 'Tu as colorié aussi l’extérieur du disque.';
export const HOLE_ONLY_FEEDBACK =
	'Tu as colorié le petit disque : colorie seulement entre les deux cercles.';
export const HOLE_TOO_FEEDBACK =
	'Tu as colorié aussi le petit disque : colorie seulement entre les deux cercles.';
export const beyondSidesFeedback = (vertices: readonly string[], too: boolean) =>
	`Tu as colorié ${too ? 'aussi ' : ''}au-delà des côtés de ${vertices.join('')}.`;
export const MISSING_PART_FEEDBACK = 'Il en manque une partie : colorie toute la région.';

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class RegionAuthorError extends Error {}

/** Côté d'une case, en unités de la figure (1 unité = 1 cm) : un demi-millimètre */
const CELL = 0.05;
/** Au plus tant de cases : au-delà, elles grandissent (grande fenêtre) */
const MAX_CELLS = 250_000;
/** Demi-épaisseur d'un mur, en côtés de case : un trait ne laisse jamais passer la couleur */
const WALL_CELLS = 1.2;
/** Bande ignorée autour du bord attendu, en unités : ~1,5 mm */
const BAND = 0.15;
/** Un trait passe par un point (côtés du polygone) : au calcul flottant près */
const ON_TRAIT_EPSILON = 1e-6;

/** La fenêtre découpée en cases, les murs, et les zones d'un seul tenant */
export interface RegionGrid {
	xMin: number;
	yMin: number;
	step: number;
	cols: number;
	rows: number;
	/** Zone de chaque case (indice `row * cols + col`) ; -1 : un mur */
	zone: Int32Array;
	/** Zone ouverte : elle touche le bord de la fenêtre */
	open: boolean[];
}

interface Frame {
	xMin: number;
	xMax: number;
	yMin: number;
	yMax: number;
}

/** Le centre d'une case */
export function cellCenter(grid: RegionGrid, index: number): Position {
	const col = index % grid.cols;
	const row = (index - col) / grid.cols;
	return { x: grid.xMin + (col + 0.5) * grid.step, y: grid.yMin + (row + 0.5) * grid.step };
}

/** La case sous `p` ; -1 hors de la fenêtre */
function cellAt(grid: RegionGrid, p: Position): number {
	const col = Math.floor((p.x - grid.xMin) / grid.step);
	const row = Math.floor((p.y - grid.yMin) / grid.step);
	if (col < 0 || row < 0 || col >= grid.cols || row >= grid.rows) return -1;
	return row * grid.cols + col;
}

/** Les murs : traits de la figure et traits de l'élève (cercles, droites, reports) */
export function wallsOf(shapes: FigureShapes, objects: readonly DrawnObject[]): Trait[] {
	return [...shapes.traits, ...objects.flatMap((o) => traitOf(o) ?? [])];
}

/** Cases, murs et zones de la fenêtre */
export function regionGrid(frame: Frame, walls: readonly Trait[]): RegionGrid {
	const width = frame.xMax - frame.xMin;
	const height = frame.yMax - frame.yMin;
	const step = Math.max(CELL, Math.sqrt((width * height) / MAX_CELLS));
	const cols = Math.max(1, Math.ceil(width / step));
	const rows = Math.max(1, Math.ceil(height / step));
	const zone = new Int32Array(cols * rows);
	const thickness = WALL_CELLS * step;
	for (let i = 0; i < zone.length; i++) {
		const col = i % cols;
		const p = {
			x: frame.xMin + (col + 0.5) * step,
			y: frame.yMin + ((i - col) / cols + 0.5) * step
		};
		zone[i] = walls.some((w) => distanceToTrait(p, w) < thickness) ? -1 : -2;
	}
	// Zones d'un seul tenant (voisines par un côté), à la file
	const open: boolean[] = [];
	const queue = new Int32Array(zone.length);
	for (let first = 0; first < zone.length; first++) {
		if (zone[first] !== -2) continue;
		const id = open.length;
		let touches = false;
		let head = 0;
		let tail = 0;
		zone[first] = id;
		queue[tail++] = first;
		while (head < tail) {
			const i = queue[head++];
			const col = i % cols;
			const row = (i - col) / cols;
			if (col === 0 || row === 0 || col === cols - 1 || row === rows - 1) touches = true;
			const next = [
				col > 0 ? i - 1 : -1,
				col < cols - 1 ? i + 1 : -1,
				row > 0 ? i - cols : -1,
				row < rows - 1 ? i + cols : -1
			];
			for (const j of next) {
				if (j >= 0 && zone[j] === -2) {
					zone[j] = id;
					queue[tail++] = j;
				}
			}
		}
		open.push(touches);
	}
	return { xMin: frame.xMin, yMin: frame.yMin, step, cols, rows, zone, open };
}

/** Les zones coloriées : chaque toucher change la couleur de sa zone (sur un mur : rien) */
export function coloredZones(grid: RegionGrid, fills: readonly DrawnFill[]): Set<number> {
	const colored = new Set<number>();
	for (const fill of fills) {
		const cell = cellAt(grid, fill);
		const id = cell < 0 ? -1 : grid.zone[cell];
		if (id < 0) continue;
		if (colored.has(id)) colored.delete(id);
		else colored.add(id);
	}
	return colored;
}

/** Un rectangle colorié (écran de l'élève) : une suite de cases d'une même rangée */
export interface ColoredRun {
	x: number;
	y: number;
	width: number;
	height: number;
}

/** Ce que l'écran colorie : rangée par rangée, les suites de cases coloriées */
export function coloredRuns(
	frame: Frame,
	shapes: FigureShapes,
	objects: readonly DrawnObject[]
): ColoredRun[] {
	const fills = objects.filter(isDrawnFill);
	if (fills.length === 0) return [];
	const grid = regionGrid(frame, wallsOf(shapes, objects));
	const colored = coloredZones(grid, fills);
	if (colored.size === 0) return [];
	const isColored = paintedCells(grid, colored);
	const runs: ColoredRun[] = [];
	for (let row = 0; row < grid.rows; row++) {
		let start = -1;
		for (let col = 0; col <= grid.cols; col++) {
			const on = col < grid.cols && isColored(row * grid.cols + col);
			if (on && start < 0) start = col;
			if (!on && start >= 0) {
				runs.push({
					x: grid.xMin + start * grid.step,
					y: grid.yMin + row * grid.step,
					width: (col - start) * grid.step,
					height: grid.step
				});
				start = -1;
			}
		}
	}
	return runs;
}

/** Cases cherchées de part et d'autre d'un mur : un peu plus que son épaisseur */
const WALL_REACH = Math.ceil(2 * WALL_CELLS) + 1;

/**
 * Les cases peintes à l'écran : celles des zones coloriées, et chaque case de mur prend la
 * couleur de la case libre la plus proche (en ligne ou en colonne) : pas de liseré blanc
 * sous le trait, et la couleur s'arrête au milieu du mur
 */
function paintedCells(grid: RegionGrid, colored: ReadonlySet<number>): (index: number) => boolean {
	const steps = [-1, 1, -grid.cols, grid.cols];
	return (index) => {
		const id = grid.zone[index];
		if (id >= 0) return colored.has(id);
		const col = index % grid.cols;
		for (let k = 1; k <= WALL_REACH; k++) {
			for (const step of steps) {
				const horizontal = Math.abs(step) === 1;
				if (horizontal && (col + step * k < 0 || col + step * k >= grid.cols)) continue;
				const j = index + step * k;
				if (j < 0 || j >= grid.zone.length) continue;
				const other = grid.zone[j];
				if (other >= 0) return colored.has(other);
			}
		}
		return false;
	};
}

/** La région attendue : le disque, son trou, le polygone */
export interface ExpectedRegion {
	disc: ExpectedCircle;
	hole: ExpectedCircle | null;
	polygon: Position[] | null;
}

/** Où est `p` par rapport à la région, et à quelle distance de son bord */
type Place = 'inside' | 'exterior' | 'hole' | 'beyond';

function distance(p: Position, q: Position): number {
	return Math.hypot(p.x - q.x, p.y - q.y);
}

function insidePolygon(p: Position, polygon: readonly Position[]): boolean {
	let inside = false;
	for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
		const a = polygon[i];
		const b = polygon[j];
		if (a.y > p.y !== b.y > p.y && p.x < ((b.x - a.x) * (p.y - a.y)) / (b.y - a.y) + a.x) {
			inside = !inside;
		}
	}
	return inside;
}

function sidesOf(polygon: readonly Position[]): Trait[] {
	return polygon.map((a, i) => ({ kind: 'segment', a, b: polygon[(i + 1) % polygon.length] }));
}

/** La place de `p`, et s'il est dans la bande ignorée autour du bord attendu */
function placeOf(p: Position, region: ExpectedRegion, sides: readonly Trait[]): Place | null {
	const d = distance(p, region.disc.center);
	if (Math.abs(d - region.disc.radius) < BAND) return null;
	if (region.hole && Math.abs(distance(p, region.hole.center) - region.hole.radius) < BAND) {
		return null;
	}
	if (sides.some((side) => distanceToTrait(p, side) < BAND)) return null;
	if (d > region.disc.radius) return 'exterior';
	if (region.hole && distance(p, region.hole.center) < region.hole.radius) return 'hole';
	if (region.polygon && !insidePolygon(p, region.polygon)) return 'beyond';
	return 'inside';
}

/** Les cercles attendus et les sommets du polygone ; null si l'un manque */
function expectedRegionOf(
	check: RegionCheck,
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>
): ExpectedRegion | null {
	const disc = expected?.circles?.get(REGION_DISC_NAME);
	if (!disc) return null;
	const hole = check.hole ? (expected?.circles?.get(REGION_HOLE_NAME) ?? null) : null;
	if (check.hole && !hole) return null;
	if (!check.within) return { disc, hole, polygon: null };
	const polygon = check.within.map((name) => points.get(name));
	if (!polygon.every((p): p is Position => p !== undefined)) return null;
	return { disc, hole, polygon };
}

/** Le texte d'une vérification de région, pour les messages à l'auteur */
function regionLabel(check: RegionCheck): string {
	const disc = (expression: string) => expression.replace(/^cercle/, 'disque');
	const hole = check.hole ? ` sauf ${disc(check.hole.expression)}` : '';
	const within = check.within ? ` dans polygone(${check.within.join(', ')})` : '';
	return `verifier: colorier ${disc(check.disc.expression)}${hole}${within}`;
}

/** Un message du juge des cercles, dit avec la région (les noms internes ne se montrent pas) */
function renamed(message: string, check: RegionCheck): string {
	const label = regionLabel(check);
	return message
		.replace(new RegExp(`verifier: cercle ${REGION_DISC_NAME}( = [^:]*)?`), `${label} (disque)`)
		.replace(new RegExp(`verifier: cercle ${REGION_HOLE_NAME}( = [^:]*)?`), `${label} (sauf)`)
		.replace(
			`les cercles ${REGION_DISC_NAME} et ${REGION_HOLE_NAME} sont le même cercle`,
			`${label} : les deux disques sont les mêmes`
		);
}

/**
 * La région est-elle faisable ? Erreur d'AUTEUR sinon : les cercles (comme `cercle(O, …)`),
 * fenêtre écrite, petit disque plus petit que le disque, sommets du polygone dans la figure
 * et ses côtés tracés, région vide ou qui touche le bord de la fenêtre.
 */
export function assertRegion(
	check: RegionCheck,
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	const label = regionLabel(check);
	try {
		assertCircles(regionCircles(check), expected, points, shapes);
	} catch (error) {
		if (error instanceof CircleAuthorError) {
			throw new RegionAuthorError(renamed(error.message, check));
		}
		throw error;
	}
	if (!shapes) {
		throw new RegionAuthorError(
			'Case « figure » : traits de la figure non fournis au juge (colorier)'
		);
	}
	const { window } = shapes;
	if (!window) {
		throw new RegionAuthorError(`${label} : écrire la fenêtre (fenetre:) : on colorie dedans`);
	}
	const missing = check.within?.find((name) => !points.has(name));
	if (missing) {
		throw new RegionAuthorError(`${label} : le point ${missing} n’existe pas dans la figure`);
	}
	const region = expectedRegionOf(check, expected, points);
	if (!region) throw new RegionAuthorError(`${label} : la région ne se calcule pas`);
	if (region.hole && region.hole.radius >= region.disc.radius) {
		throw new RegionAuthorError(
			`${label} : le disque retiré (sauf) doit être plus petit que le disque`
		);
	}
	if (region.polygon) {
		const straight = shapes.traits.filter(isStraight);
		const names = check.within ?? [];
		region.polygon.forEach((a, i) => {
			const b = region.polygon?.[(i + 1) % names.length] as Position;
			const scale = Math.max(1, Math.abs(a.x), Math.abs(a.y), Math.abs(b.x), Math.abs(b.y));
			const drawn = [0.1, 0.3, 0.5, 0.7, 0.9].every((t) => {
				const p = { x: a.x + t * (b.x - a.x), y: a.y + t * (b.y - a.y) };
				return straight.some((trait) => distanceToTrait(p, trait) <= ON_TRAIT_EPSILON * scale);
			});
			if (!drawn) {
				const side = `[${names[i]}${names[(i + 1) % names.length]}]`;
				throw new RegionAuthorError(
					`${label} : le côté ${side} n’est pas tracé dans la figure (il borne la région)`
				);
			}
		});
	}
	// Les zones avec les bons cercles : la région doit être fermée, et pas vide
	const grid = regionGrid(window, [
		...shapes.traits,
		...regionCircles(check).flatMap((c) => {
			const circle = expected?.circles?.get(c.name);
			return circle ? [{ kind: 'circle' as const, ...circle }] : [];
		})
	]);
	const sides = region.polygon ? sidesOf(region.polygon) : [];
	let inside = 0;
	for (let i = 0; i < grid.zone.length; i++) {
		const id = grid.zone[i];
		if (id < 0 || placeOf(cellCenter(grid, i), region, sides) !== 'inside') continue;
		if (grid.open[id]) {
			throw new RegionAuthorError(
				`${label} : la région touche le bord de la fenêtre : agrandir la fenêtre`
			);
		}
		inside++;
	}
	if (inside === 0) throw new RegionAuthorError(`${label} : la région est vide`);
}

/**
 * Verdict : les cercles d'abord (juge des cercles, sans les touchers du pot de peinture),
 * puis la zone coloriée (voir l'en-tête pour l'ordre des messages)
 */
export function judgeRegion(
	check: RegionCheck,
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const region = expectedRegionOf(check, expected, points);
	if (!shapes?.window || !region) {
		throw new RegionAuthorError(`${regionLabel(check)} : la région ne se calcule pas`);
	}
	const fills = objects.filter(isDrawnFill);
	const drawn = objects.filter((o) => !isDrawnFill(o));
	const grid = regionGrid(shapes.window, wallsOf(shapes, drawn));
	const colored = coloredZones(grid, fills);
	const sides = region.polygon ? sidesOf(region.polygon) : [];
	const count = { inside: 0, exterior: 0, hole: 0, beyond: 0, missing: 0, open: false };
	for (let i = 0; i < grid.zone.length; i++) {
		const id = grid.zone[i];
		if (id < 0) continue;
		const place = placeOf(cellCenter(grid, i), region, sides);
		if (place === null) continue;
		if (!colored.has(id)) {
			if (place === 'inside') count.missing++;
			continue;
		}
		count[place]++;
		if (place === 'inside' && grid.open[id]) count.open = true;
	}
	// Zone ouverte : « trace le bord » seulement sans aucun cercle ; un cercle tracé mais faux (trop
	// grand, mal centré, qui sort de la fenêtre) ouvre la zone aussi, son message dit mieux l'erreur
	const circleDrawn = drawn.some((o) => o.kind === 'cercle');
	if (count.open && !circleDrawn) return { status: 'incorrect', feedback: OPEN_REGION_FEEDBACK };
	const circles = judgeCircles(regionCircles(check), expected, points, shapes, drawn);
	if (circles.status !== 'correct') return circles;
	if (colored.size === 0) return { status: 'incorrect', feedback: COLOR_REGION_FEEDBACK };
	const too = count.inside > 0;
	if (count.exterior > 0) {
		return { status: 'incorrect', feedback: too ? EXTERIOR_TOO_FEEDBACK : EXTERIOR_ONLY_FEEDBACK };
	}
	if (count.hole > 0) {
		return { status: 'incorrect', feedback: too ? HOLE_TOO_FEEDBACK : HOLE_ONLY_FEEDBACK };
	}
	if (count.beyond > 0) {
		return { status: 'incorrect', feedback: beyondSidesFeedback(check.within ?? [], too) };
	}
	if (count.missing > 0) {
		// Colorié seulement dans la bande du bord (ou sur un mur) : rien de la région
		return { status: 'incorrect', feedback: too ? MISSING_PART_FEEDBACK : COLOR_REGION_FEEDBACK };
	}
	return { status: 'correct' };
}

/** La correction : la région attendue, hachurée par l'écran ; null si elle ne se calcule pas */
export function regionSolution(
	check: RegionCheck,
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>
): ExpectedRegion | null {
	return expectedRegionOf(check, expected, points);
}
