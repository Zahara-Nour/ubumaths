/**
 * Nœuds du papier de la figure (outil 111, 2026-12-01)
 * ====================================================
 *
 * Quadrillé et pointé : nœuds en carré, `x = i·pas.x`, `y = j·pas.y`.
 * Triangulaire : chaque point à distance `pas` de ses six voisins, rangées
 * horizontales décalées d'un demi-pas une rangée sur deux :
 * `x = pas·(i + j/2)`, `y = pas·j·√3/2`.
 * Hexagonal (nid d'abeille) : le réseau triangulaire sans le centre de chaque
 * hexagone, les nœuds où `i − j ≡ 1 (mod 3)` ; l'origine est un point.
 *
 * Ce module fait foi pour le dessin (`figure-scene.ts`), l'aimantation des
 * touchers et le jugement « sur un nœud » (`questions/construction/`).
 * Journal : `docs/wip/outil-papier-triangulaire-progress.md`.
 *
 * @module ubumark/utils/figure-lattice
 */

import type { FigurePaper, FigureStep, FigureWindow } from '../types/figure';

interface Point {
	x: number;
	y: number;
}

const ROW_HEIGHT = Math.sqrt(3) / 2;
const EDGE = 1e-9;

/** Papier triangulaire ou hexagonal (réseau en triangles) */
export function isTriangularPaper(paper: FigurePaper | undefined): boolean {
	return paper === 'triangulaire' || paper === 'hexagonal';
}

/** Nom du papier dans les messages (« papier triangulaire ») */
export function paperName(paper: FigurePaper | undefined): string {
	if (paper === 'hexagonal') return 'papier hexagonal';
	if (paper === 'triangulaire') return 'papier triangulaire';
	return paper === 'pointe' ? 'papier pointé' : 'quadrillage';
}

/** `+ 0` : jamais de « -0 » dans une réponse */
const clean = (n: number) => n + 0;

const mod3 = (n: number) => ((n % 3) + 3) % 3;

/** Le nœud (i, j) du réseau triangulaire est-il un centre d'hexagone ? */
const isHexCenter = (i: number, j: number) => mod3(i - j) === 1;

function triangularNode(i: number, j: number, step: number): Point {
	return { x: clean(step * (i + j / 2)), y: clean(step * j * ROW_HEIGHT) };
}

/** Nœuds du réseau triangulaire (ou hexagonal) dans un rectangle, rangée par rangée */
function triangularNodesIn(step: number, paper: FigurePaper, w: FigureWindow): Point[] {
	const rowStep = step * ROW_HEIGHT;
	const j0 = Math.ceil(w.yMin / rowStep - EDGE);
	const j1 = Math.floor(w.yMax / rowStep + EDGE);
	const nodes: Point[] = [];
	for (let j = j0; j <= j1; j++) {
		const i0 = Math.ceil(w.xMin / step - j / 2 - EDGE);
		const i1 = Math.floor(w.xMax / step - j / 2 + EDGE);
		for (let i = i0; i <= i1; i++) {
			if (paper === 'hexagonal' && isHexCenter(i, j)) continue;
			nodes.push(triangularNode(i, j, step));
		}
	}
	return nodes;
}

/** Tous les nœuds de la fenêtre */
export function latticeNodes(grid: FigureStep, paper: FigurePaper, w: FigureWindow): Point[] {
	if (isTriangularPaper(paper)) return triangularNodesIn(grid.x, paper, w);
	const nodes: Point[] = [];
	const i0 = Math.ceil(w.xMin / grid.x - EDGE);
	const i1 = Math.floor(w.xMax / grid.x + EDGE);
	const j0 = Math.ceil(w.yMin / grid.y - EDGE);
	const j1 = Math.floor(w.yMax / grid.y + EDGE);
	for (let i = i0; i <= i1; i++) {
		for (let j = j0; j <= j1; j++) nodes.push({ x: clean(i * grid.x), y: clean(j * grid.y) });
	}
	return nodes;
}

/** Nœuds à moins de `radius` d'un toucher (et dans la fenêtre si elle est donnée) */
export function latticeNodesNear(
	tap: Point,
	grid: FigureStep,
	paper: FigurePaper,
	radius: number,
	w?: FigureWindow
): Point[] {
	const box = {
		xMin: Math.max(tap.x - radius, w?.xMin ?? -Infinity),
		xMax: Math.min(tap.x + radius, w?.xMax ?? Infinity),
		yMin: Math.max(tap.y - radius, w?.yMin ?? -Infinity),
		yMax: Math.min(tap.y + radius, w?.yMax ?? Infinity)
	};
	if (box.xMin > box.xMax || box.yMin > box.yMax) return [];
	return latticeNodes(grid, paper, box).filter(
		(p) => Math.hypot(p.x - tap.x, p.y - tap.y) <= radius
	);
}

/**
 * Le nœud le plus proche d'un toucher ; avec une fenêtre, le plus proche DANS la
 * fenêtre (bord de fenêtre hors des nœuds)
 */
export function nearestLatticeNode(
	tap: Point,
	grid: FigureStep,
	paper: FigurePaper,
	w?: FigureWindow
): Point {
	if (!isTriangularPaper(paper)) {
		const node = (value: number, step: number, min: number, max: number) => {
			let n = Math.round(value / step) * step;
			if (n < min - EDGE) n += step;
			else if (n > max + EDGE) n -= step;
			return clean(n);
		};
		return {
			x: node(tap.x, grid.x, w?.xMin ?? -Infinity, w?.xMax ?? Infinity),
			y: node(tap.y, grid.y, w?.yMin ?? -Infinity, w?.yMax ?? Infinity)
		};
	}
	// Les nœuds d'un voisinage (deux pas suffisent, même un centre d'hexagone écarté),
	// élargi tant qu'il n'en reste aucun dans la fenêtre
	for (let reach = 2 * grid.x; ; reach *= 2) {
		const near = latticeNodesNear(tap, grid, paper, reach, w);
		if (near.length > 0) {
			return near.reduce((best, p) =>
				Math.hypot(p.x - tap.x, p.y - tap.y) < Math.hypot(best.x - tap.x, best.y - tap.y) ? p : best
			);
		}
		// Fenêtre sans aucun nœud (garde : le parseur exige un pas plus petit que la fenêtre)
		if (reach > 1e6 * grid.x) return { x: clean(tap.x), y: clean(tap.y) };
	}
}

/** `p` est-il un nœud du papier, à `eps` près ? */
export function isLatticeNode(
	p: Point,
	grid: FigureStep,
	paper: FigurePaper,
	eps: number
): boolean {
	const q = nearestLatticeNode(p, grid, paper);
	return Math.hypot(p.x - q.x, p.y - q.y) <= eps;
}

/**
 * Voisin au clavier : gauche / droite = un pas sur la rangée ; haut / bas = une
 * rangée (vers la droite en montant, vers la gauche en descendant, pour revenir
 * au même point ; au bord de la fenêtre, l'autre voisin de la rangée). Hexagonal :
 * un centre se saute (un pas de plus). Sans voisin dans la fenêtre : `at`.
 */
export function latticeNeighbor(
	at: Point,
	move: readonly [number, number],
	grid: FigureStep,
	paper: FigurePaper,
	w?: FigureWindow
): Point {
	const inside = (p: Point) =>
		!w ||
		(p.x >= w.xMin - EDGE && p.x <= w.xMax + EDGE && p.y >= w.yMin - EDGE && p.y <= w.yMax + EDGE);
	if (!isTriangularPaper(paper)) {
		const next = { x: clean(at.x + move[0] * grid.x), y: clean(at.y + move[1] * grid.y) };
		return inside(next) ? next : at;
	}
	const s = grid.x;
	const step = (dx: number) => {
		const delta = { x: dx, y: move[1] * s * ROW_HEIGHT };
		let next = nearestLatticeNode({ x: at.x + delta.x, y: at.y + delta.y }, grid, 'triangulaire');
		if (paper === 'hexagonal' && !isLatticeNode(next, grid, paper, EDGE * Math.max(1, s))) {
			next = nearestLatticeNode({ x: next.x + delta.x, y: next.y + delta.y }, grid, 'triangulaire');
		}
		return next;
	};
	const first = step(move[0] * s + (move[1] * s) / 2);
	if (inside(first)) return first;
	// Haut / bas au bord : l'autre voisin de la rangée
	if (move[1] !== 0) {
		const other = step(move[0] * s - (move[1] * s) / 2);
		if (inside(other)) return other;
	}
	return at;
}

/**
 * Nombre d'écarts du papier sur la fenêtre (largeur et hauteur), pour la borne des
 * points dessinés : en carré, `largeur / pas` et `hauteur / pas` ; en triangles, la
 * hauteur compte les rangées
 */
export function latticeSpans(
	grid: FigureStep,
	paper: FigurePaper,
	w: FigureWindow
): { x: number; y: number } {
	const rowStep = isTriangularPaper(paper) ? grid.x * ROW_HEIGHT : grid.y;
	return { x: (w.xMax - w.xMin) / grid.x, y: (w.yMax - w.yMin) / rowStep };
}
