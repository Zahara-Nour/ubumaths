/**
 * Bloc ```figure — papier pointé triangulaire et hexagonal (outil 111, 2026-12-01)
 *
 * `papier: triangulaire` (ou `hexagonal`) avec `grille:` : un point à chaque nœud du
 * réseau triangulaire (ou nid d'abeille), à l'écran comme au PDF. Décisions de David
 * (« je te suis », 2026-12-01) : accents facultatifs, coordonnées habituelles.
 * Journal : `docs/wip/outil-papier-triangulaire-progress.md`.
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureToSvg } from '../../utils/figure-svg';
import { generateFigureTypst } from '../../generators/figure-typst';

const H = Math.sqrt(3) / 2;

function header(lines: string, script = 'A = point(1.5, sqrt(3)/2)'): string {
	return `${lines}\n---\n${script}`;
}

const TRI = header('fenetre: 0 ; 8 ; 0 ; 6\ngrille: 1\npapier: triangulaire');
const HEX = header('fenetre: 0 ; 8 ; 0 ; 6\ngrille: 1\npapier: hexagonal', 'A = point(0, 0)');

function sceneOf(source: string) {
	const node = parseFigureContent(source);
	expect(node.errors).toEqual([]);
	const result = buildFigureScene(node);
	expect(result.errors).toEqual([]);
	return { node, scene: result.scene! };
}

describe('papier triangulaire — en-tête', () => {
	it('`papier: triangulaire` / `hexagonal`, accents et majuscules facultatifs', () => {
		const paper = (v: string) =>
			parseFigureContent(header(`fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1\npapier: ${v}`)).header;
		for (const v of ['triangulaire', 'Triangulaire'])
			expect(paper(v).paper, v).toBe('triangulaire');
		for (const v of ['hexagonal', 'Hexagonal']) expect(paper(v).paper, v).toBe('hexagonal');
	});

	it('valeur inconnue → la liste cite triangulaire et hexagonal', () => {
		const node = parseFigureContent(
			header('fenetre: 0 ; 4 ; 0 ; 3\ngrille: 1\npapier: isométrique')
		);
		expect(node.errors).toHaveLength(1);
		expect(node.errors[0].message).toMatch(/triangulaire/);
		expect(node.errors[0].message).toMatch(/hexagonal/);
	});

	it('sans `grille:` → erreur située qui dit la ligne à ajouter', () => {
		for (const p of ['triangulaire', 'hexagonal']) {
			const node = parseFigureContent(header(`fenetre: 0 ; 4 ; 0 ; 3\npapier: ${p}`));
			expect(node.errors, p).toHaveLength(1);
			expect(node.errors[0].message).toMatch(/grille: 1/);
		}
	});

	it('deux pas différents → erreur située : un seul pas', () => {
		const node = parseFigureContent(
			header('fenetre: 0 ; 8 ; 0 ; 6\ngrille: 1 ; 2\npapier: triangulaire')
		);
		expect(node.errors).toHaveLength(1);
		expect(node.errors[0].line).toBe(3);
		expect(node.errors[0].message).toMatch(/un seul pas/);
	});

	it('plus de 40 points par rangée ou 40 rangées → erreur située sur `papier:`', () => {
		const wide = parseFigureContent(
			header('fenetre: 0 ; 41 ; 0 ; 20\ngrille: 1\npapier: triangulaire')
		);
		expect(wide.errors).toHaveLength(1);
		expect(wide.errors[0].line).toBe(3);
		expect(wide.errors[0].message).toMatch(/au plus 40 points/);
		// 40 de large, 34 de haut : 39 rangées (34 / 0,866)
		expect(
			parseFigureContent(header('fenetre: 0 ; 40 ; 0 ; 34\ngrille: 1\npapier: triangulaire')).errors
		).toEqual([]);
		// 36 de haut : 41 rangées
		expect(
			parseFigureContent(header('fenetre: 0 ; 40 ; 0 ; 36\ngrille: 1\npapier: triangulaire')).errors
		).toHaveLength(1);
	});
});

describe('papier triangulaire — scène et écran', () => {
	it('scène : 60 nœuds du réseau, pointés, aucune ligne', () => {
		const { scene } = sceneOf(TRI);
		const grid = scene.frame?.grid;
		expect(grid?.dotted).toBe(true);
		expect(grid?.nodes).toHaveLength(60);
		expect(grid?.xs).toEqual([]);
		expect(grid?.ys).toEqual([]);
	});

	it('écran : 60 points, rangée 1 décalée d’un demi-pas', () => {
		const { node, scene } = sceneOf(TRI);
		const svg = figureToSvg(scene, node.header.size);
		const frame = svg.frame!;
		expect(frame.gridLines).toEqual([]);
		expect(frame.gridDots).toHaveLength(60);
		const ppu = (svg.width - 2 * (svg.margin ?? 0)) / 8;
		const row1 = frame.gridDots.filter((d) => Math.abs(d.cy - (6 - H) * ppu) < 0.02);
		expect(row1).toHaveLength(8);
		expect(Math.min(...row1.map((d) => d.cx))).toBeCloseTo(0.5 * ppu, 1);
	});

	it('hexagonal : moins de points (les centres manquent)', () => {
		const { node, scene } = sceneOf(HEX);
		const dots = figureToSvg(scene, node.header.size).frame!.gridDots;
		expect(dots.length).toBeGreaterThan(30);
		expect(dots.length).toBeLessThan(60);
	});
});

describe('papier triangulaire — PDF', () => {
	it('un point par nœud, aucune ligne de grille', () => {
		const typst = generateFigureTypst(parseFigureContent(TRI));
		const lines = typst.split('\n');
		expect(lines.filter((l) => l.includes('luma(205)') && l.includes('line('))).toEqual([]);
		expect(lines.filter((l) => l.includes('circle(') && l.includes('luma(150)'))).toHaveLength(60);
	});
});
