/**
 * Le Polonais masqué : le dessin codé d'une figure (D30 du journal docs/archive/wip/qui-est-ce-progress.md).
 * Petit carré sur chaque angle droit, traits sur les côtés de même longueur, rien d'autre.
 */
import { describe, expect, it } from 'vitest';

import { figureDrawing, DRAWING_SIZE } from './figure-drawing.ts';
import { figureProperties, rightAngleVertices, sideMarks, type Point } from './figure-geometry.ts';
import { FIGURE_CARDS } from './figures.ts';

const SQUARE: Point[] = [
	[0, 0],
	[6, 0],
	[6, 6],
	[0, 6]
];
const RECTANGLE: Point[] = [
	[0, 0],
	[9, 0],
	[9, 5],
	[0, 5]
];
const SCALENE: Point[] = [
	[0, 0],
	[8, 0],
	[3, 5]
];
const KITE: Point[] = [
	[3, 0],
	[6, 4],
	[3, 9],
	[0, 4]
];
const OCTAGON: Point[] = [
	[3, 0],
	[5, 0],
	[5, 6],
	[8, 6],
	[8, 8],
	[0, 8],
	[0, 6],
	[3, 6]
];

function vertices(outline: string): Point[] {
	return outline.split(' ').map((pair): Point => {
		const [x, y] = pair.split(',').map(Number);
		return [x, y];
	});
}

describe('les traits des côtés de même longueur', () => {
	it('un trait par famille de côtés égaux, deux pour la suivante ; rien pour un côté seul', () => {
		expect(sideMarks(SQUARE)).toEqual([1, 1, 1, 1]);
		expect(sideMarks(RECTANGLE)).toEqual([1, 2, 1, 2]);
		expect(sideMarks(SCALENE)).toEqual([0, 0, 0]);
		expect(sideMarks(KITE)).toEqual([1, 2, 2, 1]);
		// 2, 6, 3, 2, 8, 2, 3, 6 : le côté de 8 est seul
		expect(sideMarks(OCTAGON)).toEqual([1, 2, 3, 1, 0, 1, 3, 2]);
	});

	it('les traits disent la même chose que les réponses, sur tout le catalogue', () => {
		for (const figure of FIGURE_CARDS) {
			const marks = sideMarks(figure.points);
			const p = figureProperties(figure.points);
			expect(
				marks.some((m) => m > 0),
				figure.name
			).toBe(p.twoSidesEqual);
			expect(
				marks.every((m) => m === 1),
				figure.name
			).toBe(p.allSidesEqual);
		}
	});
});

describe('le dessin', () => {
	it('tient dans le carré du dessin, en le remplissant, y vers le bas', () => {
		const drawing = figureDrawing(SCALENE);
		const points = vertices(drawing.outline);
		expect(points).toHaveLength(3);
		for (const [x, y] of points) {
			expect(x).toBeGreaterThanOrEqual(0);
			expect(x).toBeLessThanOrEqual(DRAWING_SIZE);
			expect(y).toBeGreaterThanOrEqual(0);
			expect(y).toBeLessThanOrEqual(DRAWING_SIZE);
		}
		// la figure est plus large que haute : elle touche les deux bords marges comprises
		const xs = points.map(([x]) => x);
		expect(Math.max(...xs) - Math.min(...xs)).toBeGreaterThan(DRAWING_SIZE * 0.6);
		// le sommet (3, 5) est en haut de l'écran : le plus petit y
		const [apex] = points.slice(2);
		expect(apex[1]).toBe(Math.min(...points.map(([, y]) => y)));
	});

	it('garde les proportions : un carré reste un carré', () => {
		const [a, b, c] = vertices(figureDrawing(SQUARE).outline);
		expect(Math.hypot(b[0] - a[0], b[1] - a[1])).toBeCloseTo(Math.hypot(c[0] - b[0], c[1] - b[1]));
	});

	it('un petit carré par angle droit saillant, sur tout le catalogue', () => {
		for (const figure of FIGURE_CARDS) {
			const drawing = figureDrawing(figure.points);
			expect(drawing.rightAngles, figure.name).toHaveLength(
				rightAngleVertices(figure.points).length
			);
		}
		expect(figureDrawing(SQUARE).rightAngles).toHaveLength(4);
		expect(figureDrawing(SCALENE).rightAngles).toHaveLength(0);
	});

	it('autant de traits que la somme des marques des côtés', () => {
		expect(figureDrawing(SQUARE).ticks).toHaveLength(4);
		expect(figureDrawing(RECTANGLE).ticks).toHaveLength(6);
		expect(figureDrawing(SCALENE).ticks).toHaveLength(0);
		expect(figureDrawing(OCTAGON).ticks).toHaveLength(13);
	});

	it('un trait coupe son côté en travers, en son milieu', () => {
		// carré : le premier côté est en bas, horizontal ; son trait est vertical
		const drawing = figureDrawing(SQUARE);
		const [a, b] = vertices(drawing.outline);
		const tick = drawing.ticks[0];
		expect(tick.x1).toBeCloseTo(tick.x2);
		expect((tick.x1 + tick.x2) / 2).toBeCloseTo((a[0] + b[0]) / 2);
		expect((tick.y1 + tick.y2) / 2).toBeCloseTo((a[1] + b[1]) / 2);
	});
});
