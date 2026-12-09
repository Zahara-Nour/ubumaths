import { describe, expect, it } from 'vitest';
import { fitCanvas } from '../fit-canvas';
import { PIXELS_PER_UNIT } from '../../constants';

describe('fitCanvas', () => {
	it('écran assez large : toile pleine, échelle inchangée', () => {
		expect(fitCanvas(1200, 800, 600)).toEqual({
			ratio: 1,
			width: 800,
			height: 600,
			pixelsPerUnit: PIXELS_PER_UNIT
		});
		expect(fitCanvas(800, 800, 600).ratio).toBe(1);
	});

	it('pas encore mesurée (0) : toile pleine', () => {
		expect(fitCanvas(0, 800, 600).width).toBe(800);
	});

	it('iPhone (324 px) : la toile tient dans la largeur, même fenêtre mathématique', () => {
		const fit = fitCanvas(324, 800, 600);
		expect(fit.ratio).toBe(0.4);
		expect(fit.width).toBeLessThanOrEqual(324);
		expect(fit.height).toBe(240);
		// même nombre d'unités en largeur qu'à taille pleine
		expect(fit.width / fit.pixelsPerUnit).toBeCloseTo(800 / PIXELS_PER_UNIT);
	});

	it('ratio arrondi vers le bas : jamais plus large que la place', () => {
		for (const available of [301, 333, 399, 512, 799]) {
			expect(fitCanvas(available, 800, 600).width).toBeLessThanOrEqual(available);
		}
	});

	it('ratio exact au centième (calcul en entiers, pas en flottants)', () => {
		// 456 / 800 × 100 = 56,999… en flottants
		expect(fitCanvas(456, 800, 600).ratio).toBe(0.57);
	});

	it('largeur de quelques pixels : plancher, jamais une échelle nulle', () => {
		const fit = fitCanvas(7, 800, 600);
		expect(fit.ratio).toBe(0.1);
		expect(fit.width).toBeGreaterThan(0);
		expect(fit.pixelsPerUnit).toBeGreaterThan(0);
	});
});
