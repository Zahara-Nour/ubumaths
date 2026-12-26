/**
 * V139 — un point dont le nom commence par `_` se dessine sans étiquette,
 * partout : l'interpréteur lui pose `labelHidden` (comme `etiquette="aucune"`),
 * que lisent l'écran (`GeometryCanvas`), les exports SVG, TikZ, Typst et les
 * consignes des constructions. Le rond du point reste dessiné.
 */
import { describe, it, expect } from 'vitest';
import { runDsl, serializeDsl } from '../index';
import type { GeoElement } from '../../types/elements';
import { exportToSVG } from '../../rendering/export-svg';
import { exportToTikZ } from '../../rendering/export-tikz';
import { exportToTypst } from '../../rendering/export-typst';
import type { Viewport } from '../../viewport/types';

const viewport: Viewport = { xMin: -5, xMax: 5, yMin: -5, yMax: 5 };

function byLabel(elements: GeoElement[], label: string): GeoElement {
	const el = elements.find((e) => e.label === label);
	if (!el) throw new Error(`élément ${label} absent`);
	return el;
}

describe('point nommé `_…` : nom masqué', () => {
	it('`_p4 = point(3, 0)` : point visible, nom gardé mais masqué', () => {
		const p = byLabel(runDsl('_p4 = point(3, 0)').figure.getAllElements(), '_p4');
		expect(p.visible).toBe(true);
		expect(p.labelHidden).toBe(true);
	});

	it('point construit (`milieu`, `intersection`) nommé `_…` : masqué aussi', () => {
		const els = runDsl(
			[
				'A = point(0, 0)',
				'B = point(4, 0)',
				'_m = milieu(A, B)',
				'd1 = droite(A, B)',
				'd2 = droite(point(1, 1), point(1, -1))',
				'_k = intersection(d1, d2)'
			].join('\n')
		).figure.getAllElements();
		expect(byLabel(els, '_m').labelHidden).toBe(true);
		expect(byLabel(els, '_k').labelHidden).toBe(true);
		expect(byLabel(els, 'A').labelHidden).toBeFalsy();
	});

	it('témoin : un nom sans `_` reste affiché', () => {
		const A = byLabel(runDsl('A = point(1, 2)').figure.getAllElements(), 'A');
		expect(A.labelHidden).toBeFalsy();
	});

	it('alias `_q = A` : le nom de A n’est pas masqué', () => {
		const els = runDsl('A = point(1, 2)\n_q = A').figure.getAllElements();
		expect(byLabel(els, 'A').labelHidden).toBeFalsy();
	});

	it('un segment nommé `_s` n’est pas touché (règle des points seulement)', () => {
		const els = runDsl(
			'A = point(0, 0)\nB = point(1, 0)\n_s = segment(A, B)'
		).figure.getAllElements();
		expect(byLabel(els, '_s').labelHidden).toBeUndefined();
	});

	it('exports SVG, TikZ, Typst : le point est dessiné, aucun nom écrit', () => {
		const figure = runDsl('_p4 = point(3, 0)').figure;
		const svg = exportToSVG(figure, viewport);
		expect(svg).toMatch(/<circle/);
		expect(svg).not.toMatch(/<text/);
		const tikz = exportToTikZ(figure, viewport);
		expect(tikz).toContain('circle (2pt)');
		expect(tikz).not.toMatch(/p4|p_4|p_\{4\}/);
		const typst = exportToTypst(figure, viewport);
		expect(typst).not.toMatch(/p4|p_4/);
	});

	it('aller-retour du serializer : pas d’`etiquette="aucune"` parasite, toujours masqué', () => {
		const first = runDsl('_p4 = point(3, 0)');
		const text = serializeDsl(first.figure, first.symbols);
		expect(text).not.toContain('aucune');
		const again = byLabel(runDsl(text).figure.getAllElements(), '_p4');
		expect(again.labelHidden).toBe(true);
	});
});
