/**
 * Bloc ```figure — graduations lisibles sur téléphone (suite de l'outil n° 37).
 * Une figure réduite (téléphone) agrandit ses nombres de graduation d'autant que
 * ses noms : ~10 px à l'écran. Leurs écarts à l'axe et la marge des axes suivent ;
 * quand ils se touchent, un nombre sur deux (sur trois…) seulement.
 *
 * Chantier `docs/wip/outil-figure-rendu-progress.md` (2026-11-30).
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene, withScreenScale } from '../../utils/figure-scene';
import { figureLabelScale, figureToSvg } from '../../utils/figure-svg';
import { FIGURE_AXES_MARGIN_PX } from '../../types/figure';

const SOURCE = 'fenetre: 0 ; 12 ; 0 ; 4\ntaille: grande\naxes: oui\n---\nA = point(6, 3)';

function sceneOf(labelScale?: number) {
	const node = parseFigureContent(SOURCE);
	expect(node.errors).toEqual([]);
	const result = buildFigureScene(node, labelScale === undefined ? {} : { labelScale });
	expect(result.errors).toEqual([]);
	return result.scene!;
}

function xLabels(labelScale?: number): (string | null)[] {
	return sceneOf(labelScale).frame!.axes!.ticks.x.map((t) => t.label);
}

describe('figureLabelScale — marge des axes', () => {
	it('la marge garde 26 px à l’écran : seule la fenêtre est réduite', () => {
		// 560 / (340 − 52) ≈ 1,94
		expect(figureLabelScale(560, 340, FIGURE_AXES_MARGIN_PX)).toBe(1.95);
	});

	it('figure et marge affichées en entier : rien ne change', () => {
		expect(figureLabelScale(560, 612, FIGURE_AXES_MARGIN_PX)).toBe(1);
	});

	it('place plus petite que la marge : plafonné', () => {
		expect(figureLabelScale(560, 40, FIGURE_AXES_MARGIN_PX)).toBe(2.5);
	});
});

describe('buildFigureScene — espacement des nombres', () => {
	it('fenêtre 0 ; 12, grande, sans réduction : tous les nombres', () => {
		expect(xLabels()).toEqual(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']);
		expect(xLabels(1)).toEqual(xLabels());
	});

	it('réduction 2,5 : les nombres se toucheraient, un sur deux', () => {
		expect(xLabels(2.5)).toEqual([
			null,
			'2',
			null,
			'4',
			null,
			'6',
			null,
			'8',
			null,
			'10',
			null,
			'12'
		]);
	});
});

describe('withScreenScale — repère refait sans réinterpréter la figure', () => {
	it('même repère que la scène construite à cette échelle', () => {
		const node = parseFigureContent(SOURCE);
		const rescaled = withScreenScale(sceneOf(), node.header, 2.5);
		expect(rescaled.frame).toEqual(sceneOf(2.5).frame);
	});
});

describe('figureToSvg — graduations agrandies', () => {
	it('sans réduction : marge de 26, nombres à 13 sous l’axe, comme avant', () => {
		const svg = figureToSvg(sceneOf(), 'grande');
		expect(svg.margin).toBe(FIGURE_AXES_MARGIN_PX);
		const ax = svg.frame!.axisLines[0].y1;
		const two = svg.frame!.tickLabels.find((l) => l.text === '2')!;
		expect(two.y - ax).toBe(13);
	});

	it('réduction 2 : marge et écart à l’axe doublés', () => {
		const svg = figureToSvg(sceneOf(2), 'grande', 2);
		expect(svg.margin).toBe(2 * FIGURE_AXES_MARGIN_PX);
		const ax = svg.frame!.axisLines[0].y1;
		const two = svg.frame!.tickLabels.find((l) => l.text === '2')!;
		expect(two.y - ax).toBe(26);
	});
});
