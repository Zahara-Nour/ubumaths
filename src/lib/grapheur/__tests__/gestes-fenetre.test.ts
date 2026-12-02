/**
 * Zoom à deux doigts et touche « Ajuster » (chantier calculatrice, K5).
 */

import { describe, expect, it } from 'vitest';
import { fitToCurves, pinchViewport } from '../gestes-fenetre';
import { createTransformer } from '../viewport';
import type { Viewport } from '../types';

const SQUARE: Viewport = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };
const SIZE = { width: 400, height: 400 };

describe('pinchViewport — deux doigts', () => {
	it('deux doigts qui s’écartent du double zooment de moitié, centré entre eux', () => {
		// Doigts autour du centre (200, 200) : écart 100 px → 200 px.
		const vp = pinchViewport(
			SQUARE,
			SIZE,
			[
				{ x: 150, y: 200 },
				{ x: 250, y: 200 }
			],
			[
				{ x: 100, y: 200 },
				{ x: 300, y: 200 }
			]
		);
		expect(vp.xMin).toBeCloseTo(-5);
		expect(vp.xMax).toBeCloseTo(5);
		expect(vp.yMin).toBeCloseTo(-5);
		expect(vp.yMax).toBeCloseTo(5);
	});

	it('le point mathématique sous le milieu des doigts reste sous ce milieu', () => {
		const from = [
			{ x: 40, y: 60 },
			{ x: 120, y: 100 }
		] as const;
		const to = [
			{ x: 10, y: 30 },
			{ x: 200, y: 150 }
		] as const;
		const before = createTransformer(SQUARE, SIZE.width, SIZE.height).svgToMath(80, 80);
		const vp = pinchViewport(SQUARE, SIZE, from, to);
		const after = createTransformer(vp, SIZE.width, SIZE.height).svgToMath(105, 90);
		expect(after.x).toBeCloseTo(before.x);
		expect(after.y).toBeCloseTo(before.y);
	});

	it('deux doigts qui glissent ensemble sans s’écarter déplacent la vue', () => {
		const vp = pinchViewport(
			SQUARE,
			SIZE,
			[
				{ x: 100, y: 200 },
				{ x: 200, y: 200 }
			],
			[
				{ x: 120, y: 200 },
				{ x: 220, y: 200 }
			]
		);
		// 20 px vers la droite = 1 unité : la vue part vers la gauche.
		expect(vp.xMin).toBeCloseTo(-11);
		expect(vp.xMax).toBeCloseTo(9);
		expect(vp.yMin).toBeCloseTo(-10);
		expect(vp.yMax).toBeCloseTo(10);
	});

	it('limite : deux doigts confondus au départ ne changent rien', () => {
		const p = { x: 200, y: 200 };
		const vp = pinchViewport(SQUARE, SIZE, [p, p], [p, { x: 300, y: 200 }]);
		expect(vp).toEqual(SQUARE);
	});

	it('limite : des doigts rapprochés au point de se toucher ne font pas de fenêtre vide', () => {
		const vp = pinchViewport(
			SQUARE,
			SIZE,
			[
				{ x: 0, y: 0 },
				{ x: 400, y: 400 }
			],
			[
				{ x: 200, y: 200 },
				{ x: 200, y: 200 }
			]
		);
		expect(Number.isFinite(vp.xMin)).toBe(true);
		expect(vp.xMax - vp.xMin).toBeGreaterThan(0);
		expect(vp.yMax - vp.yMin).toBeGreaterThan(0);
	});
});

describe('fitToCurves — « Ajuster »', () => {
	const square = (x: number) => x * x - 40;

	it('cadre x² − 40 : les abscisses restent, les ordonnées montrent le sommet et les bords', () => {
		const vp = fitToCurves(SQUARE, [square]);
		expect(vp).not.toBeNull();
		expect(vp!.xMin).toBe(-10);
		expect(vp!.xMax).toBe(10);
		// Sommet à −40, bords à 60 : les deux se voient, avec une marge.
		expect(vp!.yMin).toBeLessThan(-40);
		expect(vp!.yMin).toBeGreaterThan(-55);
		expect(vp!.yMax).toBeGreaterThan(60);
		expect(vp!.yMax).toBeLessThan(75);
	});

	it('une asymptote verticale n’écrase pas la courbe : 1/x reste lisible', () => {
		const vp = fitToCurves(SQUARE, [(x) => (x === 0 ? null : 1 / x)]);
		expect(vp).not.toBeNull();
		// Sans écrêtage, les échantillons les plus proches de 0 imposeraient leur hauteur.
		expect(vp!.yMax).toBeLessThan(20);
		expect(vp!.yMin).toBeGreaterThan(-20);
		expect(vp!.yMax).toBeGreaterThan(1);
	});

	it('une croissance rapide mais sans pôle est montrée en entier : eˣ', () => {
		const vp = fitToCurves(SQUARE, [Math.exp]);
		expect(vp!.yMax).toBeGreaterThan(Math.exp(10));
	});

	it('plusieurs courbes : la fenêtre les contient toutes', () => {
		const vp = fitToCurves(SQUARE, [Math.sin, (x) => x / 2 + 20]);
		expect(vp!.yMin).toBeLessThan(-1);
		expect(vp!.yMax).toBeGreaterThan(25);
	});

	it('limite : une fonction constante donne une fenêtre de hauteur non nulle autour d’elle', () => {
		const vp = fitToCurves(SQUARE, [() => 3]);
		expect(vp!.yMin).toBeLessThan(3);
		expect(vp!.yMax).toBeGreaterThan(3);
	});

	it('limite : une courbe définie seulement sur une partie de la fenêtre (ln x)', () => {
		const vp = fitToCurves(SQUARE, [(x) => (x > 0 ? Math.log(x) : null)]);
		expect(vp!.yMax).toBeGreaterThan(Math.log(10));
		expect(vp!.yMin).toBeLessThan(-2);
	});

	it('limite : les points d’un nuage comptent, ceux hors des abscisses non', () => {
		const vp = fitToCurves(
			SQUARE,
			[],
			[
				{ x: 1, y: 50 },
				{ x: 2, y: 30 },
				{ x: 40, y: -900 }
			]
		);
		expect(vp!.yMax).toBeGreaterThan(50);
		expect(vp!.yMin).toBeGreaterThan(-100);
	});

	it('limite : un point de nuage loin d’une droite plate reste dans le cadre', () => {
		const vp = fitToCurves(SQUARE, [() => 2], [{ x: 3, y: 50 }]);
		expect(vp!.yMax).toBeGreaterThan(50);
		expect(vp!.yMin).toBeLessThan(2);
	});

	it('erreur : aucune courbe définie dans la fenêtre → rien à cadrer', () => {
		expect(fitToCurves(SQUARE, [(x) => (x > 100 ? x : null)])).toBeNull();
		expect(fitToCurves(SQUARE, [])).toBeNull();
	});
});
