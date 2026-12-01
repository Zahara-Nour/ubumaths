/**
 * Bloc ```figure — papier pointé (outil 30, 2026-11-30)
 *
 * `papier: pointé` avec `grille:` : un point à chaque nœud au lieu des lignes, à
 * l'écran comme au PDF ; tout le reste (nœuds, aimantation, jugement) est celui du
 * quadrillage. `papier: quadrillé` = le défaut. Journal : `docs/wip/outil-figure-rendu-progress.md` § 30.
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureToSvg } from '../../utils/figure-svg';
import { generateFigureTypst } from '../../generators/figure-typst';

function header(lines: string, script = 'A = point(1, 1)'): string {
	return `${lines}\n---\n${script}`;
}

const POINTE = header('fenetre: -2 ; 6 ; -1 ; 5\ngrille: oui\npapier: pointé');

function sceneOf(source: string) {
	const node = parseFigureContent(source);
	expect(node.errors).toEqual([]);
	const result = buildFigureScene(node);
	expect(result.errors).toEqual([]);
	return { node, scene: result.scene! };
}

describe('papier pointé — en-tête', () => {
	it('sans `papier:` : quadrillé', () => {
		expect(parseFigureContent(header('fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1')).header.paper).toBe(
			'quadrille'
		);
	});

	it('`papier: pointé` (avec ou sans accent, majuscules permises) ; `papier: quadrillé`', () => {
		const paper = (v: string) =>
			parseFigureContent(header(`fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1\npapier: ${v}`)).header;
		for (const v of ['pointé', 'pointe', 'Pointé']) {
			expect(paper(v).paper, v).toBe('pointe');
			expect(paper(v).grid, v).toEqual({ x: 1, y: 1 });
		}
		for (const v of ['quadrillé', 'quadrille']) expect(paper(v).paper, v).toBe('quadrille');
	});

	it('valeur inconnue → erreur située, avec les valeurs permises', () => {
		const node = parseFigureContent(
			header('fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1\npapier: millimétré')
		);
		expect(node.errors).toHaveLength(1);
		expect(node.errors[0].line).toBe(3);
		expect(node.errors[0].message).toMatch(/pointé/);
		expect(node.errors[0].message).toMatch(/quadrillé/);
	});

	it('`papier: pointé` sans `grille:` → erreur située qui dit la ligne à ajouter', () => {
		for (const grille of ['', '\ngrille: non']) {
			const node = parseFigureContent(header(`fenetre: 0 ; 4 ; 0 ; 3${grille}\npapier: pointé`));
			expect(node.errors, grille).toHaveLength(1);
			expect(node.errors[0].message).toMatch(/grille: 1/);
		}
	});

	it('figure à compléter : `papier:` permis', () => {
		const node = parseFigureContent(header('fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1\npapier: pointé'), {
			construction: 'a-completer'
		});
		expect(node.errors).toEqual([]);
		expect(node.header.paper).toBe('pointe');
	});

	it('plus de 40 points par axe → erreur située sur `papier:` ; 40 permis', () => {
		const node = parseFigureContent(header('fenetre: 0 ; 41 ; 0 ; 20\ngrille: 1\npapier: pointé'));
		expect(node.errors).toHaveLength(1);
		expect(node.errors[0].line).toBe(3);
		expect(node.errors[0].message).toMatch(/au plus 40 points/);
		expect(
			parseFigureContent(header('fenetre: 0 ; 40 ; 0 ; 20\ngrille: 1\npapier: pointé')).errors
		).toEqual([]);
		// Quadrillé : la borne reste celle des lignes
		expect(parseFigureContent(header('fenetre: 0 ; 41 ; 0 ; 20\ngrille: 1')).errors).toEqual([]);
	});

	it('le message de clé inconnue cite `papier`', () => {
		const node = parseFigureContent(header('fenetre: 0 ; 4 ; 0 ; 3\nfeuille: pointé'));
		expect(node.errors[0].message).toMatch(/papier/);
	});
});

describe('papier pointé — scène et écran', () => {
	it('mêmes nœuds que le quadrillage, marqués pointés', () => {
		const { scene } = sceneOf(POINTE);
		expect(scene.frame?.grid?.xs).toEqual([-2, -1, 0, 1, 2, 3, 4, 5, 6]);
		expect(scene.frame?.grid?.ys).toEqual([-1, 0, 1, 2, 3, 4, 5]);
		expect(scene.frame?.grid?.dotted).toBe(true);
	});

	it('écran : un point par nœud (9 × 7), aucune ligne de grille', () => {
		const { node, scene } = sceneOf(POINTE);
		const svg = figureToSvg(scene, node.header.size);
		const frame = svg.frame!;
		expect(frame.gridLines).toEqual([]);
		expect(frame.gridDots).toHaveLength(9 * 7);
		// Les points des coins sont aux coins de la fenêtre
		const xs = frame.gridDots.map((d) => d.cx);
		const ys = frame.gridDots.map((d) => d.cy);
		expect(Math.min(...xs)).toBeCloseTo(0);
		expect(Math.max(...xs)).toBeCloseTo(svg.width - 2 * (svg.margin ?? 0));
		expect(Math.min(...ys)).toBeCloseTo(0);
		expect(Math.max(...ys)).toBeCloseTo(svg.height);
	});

	it('quadrillé : des lignes, aucun point', () => {
		const { node, scene } = sceneOf(header('fenetre: -2 ; 6 ; -1 ; 5\ngrille: oui'));
		const frame = figureToSvg(scene, node.header.size).frame!;
		expect(frame.gridLines).toHaveLength(9 + 7);
		expect(frame.gridDots).toEqual([]);
	});

	it('axes par-dessus les points, graduations au pas de la grille', () => {
		const { node, scene } = sceneOf(
			header('fenetre: -2 ; 6 ; -1 ; 5\ngrille: 2\npapier: pointé\naxes: oui')
		);
		const frame = figureToSvg(scene, node.header.size).frame!;
		expect(frame.gridDots).toHaveLength(5 * 3); // x : −2, 0, 2, 4, 6 ; y : 0, 2, 4
		expect(frame.axisLines).toHaveLength(2);
		expect(scene.frame?.axes?.ticks.x.map((t) => t.value)).toEqual([-2, 2, 4, 6]);
	});
});

describe('papier pointé — PDF', () => {
	it('un point par nœud, aucune ligne de grille, sous les objets', () => {
		const typst = generateFigureTypst(parseFigureContent(POINTE));
		const lines = typst.split('\n');
		expect(lines.filter((l) => l.includes('luma(205)') && l.includes('line('))).toEqual([]);
		const dots = lines.filter((l) => l.includes('circle(') && l.includes('luma(150)'));
		expect(dots).toHaveLength(9 * 7);
		expect(typst.indexOf('// element')).toBeGreaterThan(-1);
		expect(typst.lastIndexOf('luma(150)')).toBeLessThan(typst.indexOf('// element'));
	});
});
