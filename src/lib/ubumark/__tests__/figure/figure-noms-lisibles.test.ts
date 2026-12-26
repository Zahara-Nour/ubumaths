/**
 * Bloc ```figure — outil n° 37 : les noms des points et les textes gardent la même
 * taille à l'écran quand la figure est réduite (téléphone). La vue mesure la
 * réduction (`figureLabelScale`) ; le dessin (`figureToSvg`) en tient compte.
 * Les graduations cachées par un nom n'en dépendent pas : elles se jugent aussi
 * aux tailles du PDF, au moins aussi grandes que des noms agrandis 2,5 fois.
 *
 * Chantier `docs/wip/outil-figure-rendu-progress.md` (2026-11-30).
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureLabelScale, figureToSvg, type FigureShape } from '../../utils/figure-svg';
import { FIGURE_LABEL_FONT_PX } from '../../types/figure';

type LabelShape = Extract<FigureShape, { kind: 'label' }>;
type DotShape = Extract<FigureShape, { kind: 'dot' }>;

function sceneOf(source: string) {
	const node = parseFigureContent(source);
	expect(node.errors).toEqual([]);
	const result = buildFigureScene(node);
	expect(result.errors).toEqual([]);
	return { node, scene: result.scene! };
}

function labelOf(shapes: FigureShape[], text: string): LabelShape {
	const s = shapes.find((x): x is LabelShape => x.kind === 'label' && x.text === text);
	if (!s) throw new Error(`étiquette ${text} absente`);
	return s;
}

function dotOf(shapes: FigureShape[], elementId: string): DotShape {
	const s = shapes.find((x): x is DotShape => x.kind === 'dot' && x.elementId === elementId);
	if (!s) throw new Error(`point ${elementId} absent`);
	return s;
}

describe('figureLabelScale — réduction de la figure à l’écran', () => {
	it('figure grande (560) sur téléphone (340 px) : noms agrandis de ~1,65', () => {
		expect(figureLabelScale(560, 340)).toBeCloseTo(1.65);
	});

	it('figure affichée en entier : rien ne change', () => {
		expect(figureLabelScale(400, 400)).toBe(1);
		expect(figureLabelScale(280, 700)).toBe(1);
	});

	it('largeur inconnue (rendu serveur, 0) : rien ne change', () => {
		expect(figureLabelScale(560, 0)).toBe(1);
		expect(figureLabelScale(560, Number.NaN)).toBe(1);
	});

	it('arrondi au vingtième (pas de recalcul à chaque pixel), plafonné', () => {
		expect(figureLabelScale(400, 333)).toBe(1.2);
		expect(figureLabelScale(560, 100)).toBe(2.5);
	});
});

describe('figureToSvg — taille des noms', () => {
	const src = 'fenetre: -1 ; 8 ; -1 ; 6\ntaille: grande\n---\nA = point(2, 2, etiquette="bas")';

	it('sans réduction : 13 px, comme avant', () => {
		const { scene } = sceneOf(src);
		expect(figureToSvg(scene, 'grande').labelFontPx).toBe(FIGURE_LABEL_FONT_PX);
	});

	it('réduction 2 : noms à 26 unités, posés sous le point sans le toucher', () => {
		const { scene } = sceneOf(src);
		const svg = figureToSvg(scene, 'grande', 2);
		expect(svg.labelFontPx).toBe(2 * FIGURE_LABEL_FONT_PX);
		const A = labelOf(svg.shapes, 'A');
		const dot = dotOf(svg.shapes, A.elementId);
		// Ligne de base sous le point d'au moins la hauteur d'une capitale à 26
		const top = A.y - 0.7 * 26;
		expect(top).toBeGreaterThan(dot.cy + dot.r);
	});
});
