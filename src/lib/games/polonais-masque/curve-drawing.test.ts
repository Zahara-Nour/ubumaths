import { describe, expect, it } from 'vitest';

import { CURVE_DRAWING_SIZE, curveDrawing, curveGridLines } from './curve-drawing.ts';
import { CURVE_CARDS, evaluateCurve, type Curve } from './curves.ts';

/** Les points « x,y » d'une `<polyline>`, ramenés au repère de la fenêtre [−4 ; 4]. */
function toWindow(polyline: string): [number, number][] {
	return polyline.split(' ').map((pair) => {
		const [sx, sy] = pair.split(',').map(Number);
		return [(sx / CURVE_DRAWING_SIZE) * 8 - 4, 4 - (sy / CURVE_DRAWING_SIZE) * 8];
	});
}

describe('le dessin d’une courbe (lot 7b, D46)', () => {
	it('chaque point du tracé est sur la courbe (au centième de l’écran près)', () => {
		for (const curve of CURVE_CARDS) {
			for (const piece of curveDrawing(curve)) {
				for (const [x, y] of toWindow(piece)) {
					const exact = evaluateCurve(curve, x);
					// tolérance : l'arrondi au centième d'unité d'écran, et la pente (x arrondi aussi)
					const slope = Math.abs(evaluateCurve(curve, x + 0.001) - exact) / 0.001;
					expect(Math.abs(exact - y), JSON.stringify(curve)).toBeLessThan(0.002 + slope * 0.002);
				}
			}
		}
	});

	it('une droite, un carré, une valeur absolue : un seul morceau, de bord à bord', () => {
		const line = curveDrawing({ family: 'affine', a: 1, b: 0 });
		expect(line).toHaveLength(1);
		const points = toWindow(line[0]);
		expect(points[0][0]).toBeCloseTo(-4, 1);
		expect(points.at(-1)?.[0]).toBeCloseTo(4, 1);
		expect(curveDrawing({ family: 'abs', a: 1, h: 1, k: 0 })).toHaveLength(1);
	});

	it('l’inverse : deux morceaux, de part et d’autre du trou', () => {
		const pieces = curveDrawing({ family: 'inverse', a: 1, h: 1, k: 0 });
		expect(pieces).toHaveLength(2);
		const left = toWindow(pieces[0]);
		const right = toWindow(pieces[1]);
		expect(left.every(([x]) => x < 1)).toBe(true);
		expect(right.every(([x]) => x > 1)).toBe(true);
		// chaque morceau sort de la fenêtre près du trou : il monte (ou descend) jusqu'au bord
		expect(Math.min(...left.map(([, y]) => y))).toBeLessThan(-4);
		expect(Math.max(...right.map(([, y]) => y))).toBeGreaterThan(4);
	});

	it('la racine commence à son origine, pas avant', () => {
		const curve: Curve = { family: 'sqrt', a: 1, h: 1, k: 0 };
		const pieces = curveDrawing(curve);
		expect(pieces).toHaveLength(1);
		const [first] = toWindow(pieces[0]);
		expect(first[0]).toBeCloseTo(1, 2);
		expect(first[1]).toBeCloseTo(0, 2);
	});

	it('le quadrillage : une ligne par unité, les axes à part', () => {
		const { grid, axes } = curveGridLines();
		// x et y de −3 à 3, sans 0 (les axes) : 6 verticales et 6 horizontales
		expect(grid).toHaveLength(12);
		expect(axes).toHaveLength(2);
		const middle = CURVE_DRAWING_SIZE / 2;
		expect(axes).toContainEqual({ x1: middle, y1: 0, x2: middle, y2: CURVE_DRAWING_SIZE });
		expect(axes).toContainEqual({ x1: 0, y1: middle, x2: CURVE_DRAWING_SIZE, y2: middle });
	});
});
