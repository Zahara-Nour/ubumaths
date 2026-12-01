/**
 * Bloc ```figure → Typst (cetz 0.3.0)
 * ===================================
 *
 * Dessine la MÊME scène que l'écran (`buildFigureScene`) avec l'exporteur de
 * geometry-core (`exportToTypst`, aligné sur cetz 0.3.0 comme les blocs
 * `courbe`, `trig`, `line`). Chaque élément est précédé d'un repère
 * `// element <id>` : les tests vérifient que l'écran et le PDF montrent les
 * mêmes objets.
 *
 * ⚠️ En production, le PDF est compilé dans le navigateur par typst.ts
 * 0.6.1-rc5 : une seule erreur fait échouer TOUTE la fiche. D'où :
 * - noms et textes d'auteur en CHAÎNES Typst (jamais en mode math) ;
 * - bloc en erreur → cadre neutre « Figure indisponible », sans cetz.
 *
 * Repère ISOTROPE : une unité vaut `largeur / (xmax − xmin)` cm ; les tailles
 * fixes (points, codages, angles) sont compensées (`markScale`) pour garder la
 * même taille sur la page quelle que soit la fenêtre.
 *
 * @module ubumark/generators/figure-typst
 */

import type { FigureNode, FigureWindow } from '../types/figure';
import { FIGURE_WIDTH_CM } from '../types/figure';
import { buildFigureScene, withLabelPositions, type FigureFrame } from '../utils/figure-scene';
import { exportToTypst } from '#lib/geometry-core/rendering/export-typst.ts';
import { localizeFigureText } from '../utils/figure-text-locale';
import { FIGURE_TYPST_UNAVAILABLE, type FigureTypstOptions } from './figure-typst-registry';
import { protractorTypst } from './protractor-typst';
import { figureCorrectionTypst } from './figure-correction-typst';
import { posedProtractorOf } from '#lib/questions/construction/measure.ts';
import { codesNamePositions, isCodesCheck } from '#lib/questions/construction/codes.ts';
import {
	allNamedPointPositions,
	figureShapes
} from '#lib/questions/construction/positions-setup.ts';
import type { FigureScene } from '../utils/figure-scene';

/**
 * Mesures du repère sur la page, en cm : celles de `courbe-typst.ts` (traits
 * 0,6 pt, graduations ± 0,06 cm, étiquettes 6,5 pt à 0,1 cm de l'axe, grille
 * 0,3 pt gris clair). La pointe de flèche est un triangle plein (pas une
 * `mark` cetz, que l'échelle du repère agrandirait ou réduirait).
 */
const FRAME_CM = {
	axisOvershoot: 0.15,
	arrowTip: 0.27,
	arrowBase: 0.12,
	arrowHalfWidth: 0.07,
	tickHalf: 0.06,
	labelGap: 0.1,
	/** Papier pointé (outil 30) */
	gridDotRadius: 0.025
} as const;

function num(n: number): string {
	const s = (Math.round(n * 1000) / 1000).toString();
	return s === '-0' ? '0' : s;
}

/** Lignes cetz du repère (sous les objets), en unités du repère ; `cm` : 1 cm en unités. */
function frameToTypst(frame: FigureFrame, w: FigureWindow, cm: number): string[] {
	const p = (x: number, y: number) => `(${num(x)}, ${num(y)})`;
	const out: string[] = [];
	if (frame.grid?.dotted) {
		// Papier pointé (outil 30) : un point par nœud, 0,5 mm de diamètre ; triangulaire ou
		// hexagonal (outil 111) : les points du réseau
		out.push('  // grille pointée');
		const { xs, ys } = frame.grid;
		const nodes = frame.grid.nodes ?? xs.flatMap((x) => ys.map((y) => ({ x, y })));
		for (const n of nodes) {
			out.push(
				`  circle(${p(n.x, n.y)}, radius: ${num(FRAME_CM.gridDotRadius * cm)}, fill: luma(150), stroke: none)`
			);
		}
	} else if (frame.grid) {
		out.push('  // grille');
		for (const x of frame.grid.xs) {
			out.push(`  line(${p(x, w.yMin)}, ${p(x, w.yMax)}, stroke: 0.3pt + luma(205))`);
		}
		for (const y of frame.grid.ys) {
			out.push(`  line(${p(w.xMin, y)}, ${p(w.xMax, y)}, stroke: 0.3pt + luma(205))`);
		}
	}
	const axes = frame.axes;
	if (!axes) return out;
	const ax = axes.xAxisY;
	const ay = axes.yAxisX;
	const f = FRAME_CM;
	out.push('  // axes');
	out.push(`  line(${p(w.xMin, ax)}, ${p(w.xMax + f.axisOvershoot * cm, ax)}, stroke: 0.6pt)`);
	out.push(`  line(${p(ay, w.yMin)}, ${p(ay, w.yMax + f.axisOvershoot * cm)}, stroke: 0.6pt)`);
	const xBase = w.xMax + f.arrowBase * cm;
	const yBase = w.yMax + f.arrowBase * cm;
	const half = f.arrowHalfWidth * cm;
	out.push(
		`  line(${p(w.xMax + f.arrowTip * cm, ax)}, ${p(xBase, ax + half)}, ${p(xBase, ax - half)}, close: true, fill: black, stroke: none)`
	);
	out.push(
		`  line(${p(ay, w.yMax + f.arrowTip * cm)}, ${p(ay - half, yBase)}, ${p(ay + half, yBase)}, close: true, fill: black, stroke: none)`
	);
	const tick = f.tickHalf * cm;
	const gap = f.labelGap * cm;
	if (axes.ticks.x.length + axes.ticks.y.length > 0) out.push('  // graduations');
	for (const t of axes.ticks.x) {
		out.push(`  line(${p(t.value, ax - tick)}, ${p(t.value, ax + tick)}, stroke: 0.5pt)`);
		if (t.label !== null) {
			out.push(
				`  content(${p(t.value, ax - gap)}, anchor: "north", text(size: 6.5pt)[${t.label}])`
			);
		}
	}
	for (const t of axes.ticks.y) {
		out.push(`  line(${p(ay - tick, t.value)}, ${p(ay + tick, t.value)}, stroke: 0.5pt)`);
		if (t.label !== null) {
			out.push(`  content(${p(ay - gap, t.value)}, anchor: "east", text(size: 6.5pt)[${t.label}])`);
		}
	}
	if (axes.originLabel) {
		out.push(`  content(${p(ay - gap, ax - gap)}, anchor: "north-east", text(size: 6.5pt)[O])`);
	}
	return out;
}

/**
 * Rapporteur déjà posé d'une figure à compléter (`verifier: mesure AOB,
 * rapporteur posé`) : la pose de l'écran (`posedProtractorOf`) ; aucune ligne
 * sans pose ou si l'angle ne se mesure pas
 */
function posedProtractorLines(node: FigureNode, scene: FigureScene, unitCm: number): string[] {
	const check = node.construction?.checks.find((c) => c.kind === 'mesure');
	if (!check?.posed) return [];
	const posed = posedProtractorOf(
		check,
		allNamedPointPositions(scene),
		figureShapes(scene, node.header)
	);
	return posed ? protractorTypst(posed, unitCm) : [];
}

export function generateFigureTypst(node: FigureNode, options: FigureTypstOptions = {}): string {
	const built = buildFigureScene(node, {
		locale: options.language === 'en' ? 'en' : 'fr'
	}).scene;
	if (!built) return FIGURE_TYPST_UNAVAILABLE;
	const scene = withCodesNames(node, built);

	const v = scene.viewport;
	const unitCm = Math.round((FIGURE_WIDTH_CM[node.header.size] / (v.xMax - v.xMin)) * 1e4) / 1e4;
	const canvasAt = (unit: number): string => {
		// Rapporteur posé AU-DESSUS des objets, translucide, comme l'écran : le nombre à
		// lire n'est jamais caché par un côté de l'angle
		const overlay = posedProtractorLines(node, scene, unit);
		// Corrigé d'une série (`solution: oui`, outil 112) : la construction attendue, en vert
		const correction = figureCorrectionTypst(node, scene, unit);
		return exportToTypst(scene.figure, scene.viewport, {
			...(scene.frame ? { underlay: frameToTypst(scene.frame, v, 1 / unit) } : {}),
			...(overlay.length > 0 ? { overlay } : {}),
			...(correction.length > 0 ? { clippedOverlay: correction } : {}),
			scale: unit,
			markScale: 1 / unit,
			includeImport: false,
			includeViewportBounds: true,
			// Objets découpés à la fenêtre comme à l'écran ; repère, noms et textes entiers
			clipToViewport: true,
			annotate: true,
			// Outil n° 86 : l'élève pose les noms des sommets au crayon
			...(node.construction?.tools.includes('noms') && { hidePointLabels: true }),
			// Nombres des textes : virgule en français, point en anglais (comme l'écran)
			formatText: (text) => localizeFigureText(text, scene.locale)
		});
	};
	// Figure à mesurer, ou figure d'une série d'automatismes (`vraie-grandeur: oui`) : l'élève
	// y mesure ou construit avec ses instruments
	const body =
		measuresSegment(node) || node.construction?.realSize
			? atRealScale(canvasAt(1), canvasAt(unitCm))
			: canvasAt(unitCm);
	return `#import "@preview/cetz:0.3.0"\n\n#align(center)[\n${body}\n]`;
}

/**
 * Figure à coder sans l'outil Noms : les noms des sommets hors des coins, là où l'élève code au
 * crayon (chantier `etiquettes-codes`, même règle qu'à l'écran)
 */
function withCodesNames(node: FigureNode, scene: FigureScene): FigureScene {
	const check = node.construction?.checks.find(isCodesCheck);
	if (!check || node.construction?.tools.includes('noms')) return scene;
	return withLabelPositions(scene, codesNamePositions(check, figureShapes(scene, node.header)));
}

/** `verifier: mesure AB` : l'élève mesure le segment à la règle */
function measuresSegment(node: FigureNode): boolean {
	return node.construction?.checks.some((c) => c.kind === 'mesure_segment') ?? false;
}

/**
 * Figure à mesurer à la règle (`mesure AB`, n° 26, Q4 a) : à l'échelle
 * 1 unité = 1 cm si elle tient dans la place disponible (`layout` la donne à la
 * compilation : colonne de fiche ou page), sinon réduite comme les autres
 * figures (décision de David du 2026-11-12). Jamais de débordement. De même
 * une figure à compléter ou de travail d'une série d'automatismes
 * (`vraie-grandeur: oui`, outil 112, décision A de David du 2026-12-01).
 */
function atRealScale(realCanvas: string, reducedCanvas: string): string {
	const asLet = (name: string, canvas: string) =>
		canvas.replace(/^#cetz\.canvas/, `let ${name} = cetz.canvas`);
	return [
		'#layout(size => {',
		asLet('figure-cm', realCanvas),
		'if measure(figure-cm).width <= size.width { figure-cm } else {',
		asLet('figure-reduite', reducedCanvas),
		'figure-reduite',
		'}',
		'})'
	].join('\n');
}
