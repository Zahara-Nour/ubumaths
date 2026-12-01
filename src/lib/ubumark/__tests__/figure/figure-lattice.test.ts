/**
 * Réseau des nœuds de la figure (outil 111, 2026-12-01)
 *
 * Quadrillé et pointé : nœuds en carré (`x = i·pas`, `y = j·pas`). Triangulaire :
 * chaque point à distance `pas` de ses six voisins, rangées horizontales décalées d'un
 * demi-pas une rangée sur deux (`x = pas·(i + j/2)`, `y = pas·j·√3/2`). Hexagonal : le
 * même réseau sans le centre de chaque hexagone (nid d'abeille, l'origine est un point).
 * Journal : `docs/wip/outil-papier-triangulaire-progress.md`.
 */
import { describe, it, expect } from 'vitest';
import {
	isLatticeNode,
	latticeNeighbor,
	latticeNodes,
	latticeNodesNear,
	nearestLatticeNode
} from '../../utils/figure-lattice';

const H = Math.sqrt(3) / 2;
const ONE = { x: 1, y: 1 };
const W = { xMin: 0, xMax: 8, yMin: 0, yMax: 6 };
const dist = (p: { x: number; y: number }, q: { x: number; y: number }) =>
	Math.hypot(p.x - q.x, p.y - q.y);

describe('réseau carré (quadrillé, pointé) : inchangé', () => {
	it('nœuds, plus proche, appartenance', () => {
		expect(latticeNodes(ONE, 'quadrille', { xMin: 0, xMax: 2, yMin: 0, yMax: 1 })).toHaveLength(6);
		expect(nearestLatticeNode({ x: 1.4, y: 2.6 }, ONE, 'pointe')).toEqual({ x: 1, y: 3 });
		expect(isLatticeNode({ x: 2, y: 3 }, ONE, 'quadrille', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 2.5, y: 3 }, ONE, 'quadrille', 1e-9)).toBe(false);
	});

	it('voisin au clavier : un pas', () => {
		expect(latticeNeighbor({ x: 2, y: 3 }, [0, 1], ONE, 'quadrille')).toEqual({ x: 2, y: 4 });
		expect(latticeNeighbor({ x: 2, y: 3 }, [-1, 0], ONE, 'quadrille')).toEqual({ x: 1, y: 3 });
	});
});

describe('réseau triangulaire', () => {
	it('60 points dans 0..8 × 0..6 : 9 sur les rangées paires, 8 sur les impaires', () => {
		const nodes = latticeNodes(ONE, 'triangulaire', W);
		expect(nodes).toHaveLength(4 * 9 + 3 * 8);
		const row1 = nodes.filter((n) => Math.abs(n.y - H) < 1e-9).map((n) => n.x);
		expect(row1).toEqual([0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5]);
	});

	it('chaque point à distance 1 de ses six voisins', () => {
		const nodes = latticeNodes(ONE, 'triangulaire', W);
		const center = nodes.find((n) => dist(n, { x: 4, y: 2 * H }) < 1e-9)!;
		const around = nodes.filter((n) => Math.abs(dist(n, center) - 1) < 1e-9);
		expect(around).toHaveLength(6);
		expect(nodes.filter((n) => n !== center && dist(n, center) < 1 - 1e-9)).toEqual([]);
	});

	it('point le plus proche : sur la rangée décalée', () => {
		const p = nearestLatticeNode({ x: 1.4, y: 0.8 }, ONE, 'triangulaire');
		expect(p.x).toBeCloseTo(1.5, 12);
		expect(p.y).toBeCloseTo(H, 12);
		// Jamais de « -0 »
		expect(Object.is(nearestLatticeNode({ x: -0.1, y: 0.1 }, ONE, 'triangulaire').x, -0)).toBe(
			false
		);
	});

	it('point le plus proche : reste dans la fenêtre', () => {
		const p = nearestLatticeNode({ x: 0.1, y: 5.9 }, ONE, 'triangulaire', W);
		expect(p.y).toBeLessThanOrEqual(6);
		expect(p.x).toBeGreaterThanOrEqual(0);
		expect(isLatticeNode(p, ONE, 'triangulaire', 1e-9)).toBe(true);
	});

	it('pas de 2 : distances doublées', () => {
		expect(isLatticeNode({ x: 1, y: 2 * H }, { x: 2, y: 2 }, 'triangulaire', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 1, y: 0 }, { x: 2, y: 2 }, 'triangulaire', 1e-9)).toBe(false);
	});

	it('appartenance : (1,5 ; √3/2) oui, (1 ; √3/2) non, (2 ; 0) oui', () => {
		expect(isLatticeNode({ x: 1.5, y: H }, ONE, 'triangulaire', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 1, y: H }, ONE, 'triangulaire', 1e-9)).toBe(false);
		expect(isLatticeNode({ x: 2, y: 0 }, ONE, 'triangulaire', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 2, y: 1 }, ONE, 'triangulaire', 1e-9)).toBe(false);
	});

	it('points près d’un toucher (compas)', () => {
		const near = latticeNodesNear({ x: 4, y: 2 * H }, ONE, 'triangulaire', 1.01, W);
		expect(near).toHaveLength(7);
	});

	it('voisin au clavier : gauche / droite sur la rangée, haut / bas d’une rangée', () => {
		const at = { x: 4, y: 2 * H };
		const right = latticeNeighbor(at, [1, 0], ONE, 'triangulaire');
		expect(right.x).toBeCloseTo(5);
		expect(right.y).toBeCloseTo(2 * H);
		const up = latticeNeighbor(at, [0, 1], ONE, 'triangulaire');
		expect(dist(up, at)).toBeCloseTo(1);
		expect(up.y).toBeCloseTo(3 * H);
		const back = latticeNeighbor(up, [0, -1], ONE, 'triangulaire');
		expect(dist(back, at)).toBeLessThan(1e-9);
	});
});

describe('voisin au clavier au bord de la fenêtre', () => {
	it('haut au bout droit d’une rangée paire : l’autre voisin de la rangée', () => {
		const up = latticeNeighbor({ x: 8, y: 0 }, [0, 1], ONE, 'triangulaire', W);
		expect(up.x).toBeCloseTo(7.5);
		expect(up.y).toBeCloseTo(H);
	});

	it('bas au bout gauche : l’autre voisin', () => {
		const down = latticeNeighbor({ x: 0, y: 2 * H }, [0, -1], ONE, 'triangulaire', W);
		expect(down.x).toBeCloseTo(0.5);
		expect(down.y).toBeCloseTo(H);
	});

	it('aucun voisin dans la fenêtre : le curseur ne bouge pas', () => {
		const at = { x: 8, y: 6 * H };
		expect(latticeNeighbor(at, [0, 1], ONE, 'triangulaire', W)).toEqual(at);
		expect(latticeNeighbor({ x: 8, y: 0 }, [1, 0], ONE, 'quadrille', W)).toEqual({ x: 8, y: 0 });
	});

	it('fenêtre qui commence en négatif, bord hors des points', () => {
		const w = { xMin: -2.3, xMax: 6, yMin: -2, yMax: 4 };
		const nodes = latticeNodes(ONE, 'triangulaire', w);
		expect(nodes.every((n) => n.x >= -2.3 && n.y >= -2)).toBe(true);
		// Rangées −2 à 4 : j de −2 à 4 (−2 × 0,866 = −1,73 ; 4 × 0,866 = 3,46)
		expect(new Set(nodes.map((n) => Math.round(n.y / H))).size).toBe(7);
		const p = nearestLatticeNode({ x: -2.29, y: -1.99 }, ONE, 'triangulaire', w);
		expect(p.x).toBeGreaterThanOrEqual(-2.3);
		expect(p.y).toBeGreaterThanOrEqual(-2);
		expect(isLatticeNode(p, ONE, 'triangulaire', 1e-9)).toBe(true);
	});
});

describe('réseau hexagonal (nid d’abeille)', () => {
	it('l’origine est un point, ses trois voisins aussi ; le centre (1 ; 0) n’en est pas un', () => {
		expect(isLatticeNode({ x: 0, y: 0 }, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 1, y: 0 }, ONE, 'hexagonal', 1e-9)).toBe(false);
		expect(isLatticeNode({ x: -1, y: 0 }, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 0.5, y: H }, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: 0.5, y: -H }, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(isLatticeNode({ x: -0.5, y: H }, ONE, 'hexagonal', 1e-9)).toBe(false);
	});

	it('deux points sur trois du réseau triangulaire, chacun à 3 voisins', () => {
		const tri = latticeNodes(ONE, 'triangulaire', { xMin: -10, xMax: 10, yMin: -10, yMax: 10 });
		const hex = latticeNodes(ONE, 'hexagonal', { xMin: -10, xMax: 10, yMin: -10, yMax: 10 });
		expect(hex.length / tri.length).toBeCloseTo(2 / 3, 1);
		const origin = hex.find((n) => dist(n, { x: 0, y: 0 }) < 1e-9)!;
		expect(hex.filter((n) => Math.abs(dist(n, origin) - 1) < 1e-9)).toHaveLength(3);
	});

	it('toucher sur un centre : un point voisin, jamais le centre', () => {
		const p = nearestLatticeNode({ x: 1, y: 0.05 }, ONE, 'hexagonal');
		expect(isLatticeNode(p, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(dist(p, { x: 1, y: 0 })).toBeCloseTo(1);
	});

	it('voisin au clavier : saute le centre', () => {
		const next = latticeNeighbor({ x: 0, y: 0 }, [1, 0], ONE, 'hexagonal');
		expect(isLatticeNode(next, ONE, 'hexagonal', 1e-9)).toBe(true);
		expect(next.x).toBeCloseTo(2);
	});
});
