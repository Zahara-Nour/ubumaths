/**
 * Bloc ```figure — un remplissage s'affiche pareil à l'écran et au PDF.
 *
 * Avant : l'écran ignorait `opacite_fond` (toujours 25 %), le PDF remplissait
 * les polygones en OPAQUE et ne remplissait jamais les cercles.
 * Règle : sans `opacite_fond`, 25 % (on voit les traits dessous) ; sinon la
 * valeur de l'auteur ; cercles et polygones traités pareil.
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureToSvg } from '../../utils/figure-svg';
import { generateFigureTypst } from '../../generators/figure-typst';

const content = (body: string) =>
	parseFigureContent(
		`fenetre: -1 ; 8 ; -1 ; 6\n---\nA = point(0, 0)\nB = point(4, 0)\nC = point(0, 3)\n${body}`
	);

/** Opacité de remplissage de la première forme remplie, à l'écran */
function screenOpacity(body: string): number | undefined {
	const result = buildFigureScene(content(body));
	expect(result.errors).toEqual([]);
	const shape = figureToSvg(result.scene!, 'moyenne').shapes.find((s) => 'fill' in s && s.fill) as
		{ fillOpacity?: number } | undefined;
	return shape?.fillOpacity;
}

/** Les lignes Typst qui portent un remplissage */
const filledLines = (body: string) =>
	generateFigureTypst(content(body))
		.split('\n')
		.filter((l) => /fill: rgb/.test(l));

describe('remplissage — écran', () => {
	it('sans opacite_fond : 25 %', () => {
		expect(screenOpacity('p = polygone(A, B, C, remplissage="vert")')).toBe(0.25);
	});

	it('avec opacite_fond : la valeur de l’auteur', () => {
		expect(screenOpacity('p = polygone(A, B, C, remplissage="vert", opacite_fond=0.6)')).toBe(0.6);
	});
});

describe('remplissage — PDF', () => {
	it('polygone sans opacite_fond : 25 %, comme à l’écran', () => {
		expect(filledLines('p = polygone(A, B, C, remplissage="vert")')[0]).toContain(
			'transparentize(75%)'
		);
	});

	it('polygone avec opacite_fond : la valeur de l’auteur', () => {
		expect(filledLines('p = polygone(A, B, C, remplissage="vert", opacite_fond=0.6)')[0]).toContain(
			'transparentize(40%)'
		);
	});

	/** La ligne du cercle de rayon 2 (pas les ronds des points, remplis eux aussi) */
	const circleLine = (body: string) =>
		generateFigureTypst(content(body))
			.split('\n')
			.find((l) => l.includes('circle(') && l.includes('radius: 2,'));

	it('cercle sans opacite_fond : 25 %, comme à l’écran', () => {
		expect(circleLine('c = cercle(A, rayon=2, remplissage="bleu")')).toMatch(
			/fill: rgb\("[^"]+"\)\.transparentize\(75%\)/
		);
	});

	it('cercle avec opacite_fond=1 : plein', () => {
		const line = circleLine('c = cercle(A, rayon=2, remplissage="bleu", opacite_fond=1)');
		expect(line).toMatch(/fill: rgb\("[^"]+"\)\)/);
	});

	it('cercle sans remplissage : vide', () => {
		expect(circleLine('c = cercle(A, rayon=2)')).toContain('fill: none');
	});

	it.each([
		['disque sur polygone', 'polygon', 'circle'],
		['polygone sur disque', 'circle', 'polygon']
	])('%s : l’ordre du script, à l’écran et au PDF', (_nom, first, second) => {
		const script: Record<string, string> = {
			circle: 'c = cercle(A, rayon=2, remplissage="bleu", opacite_fond=1)',
			polygon: 'p = polygone(A, B, C, remplissage="vert", opacite_fond=1)'
		};
		const body = `${script[first]}\n${script[second]}`;

		const kinds = figureToSvg(buildFigureScene(content(body)).scene!, 'moyenne')
			.shapes.map((s) => s.kind as string)
			.filter((k) => k === 'circle' || k === 'polygon');
		expect(kinds).toEqual([first, second]);

		const typst = generateFigureTypst(content(body));
		const at: Record<string, number> = {
			circle: typst.indexOf('radius: 2,'),
			polygon: typst.indexOf('close: true')
		};
		expect(at.circle).toBeGreaterThan(-1);
		expect(at.polygon).toBeGreaterThan(-1);
		expect(at[first]).toBeLessThan(at[second]);
	});
});
