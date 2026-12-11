/**
 * Bloc ```figure — `zone(...)` (outil n° 120) : acceptée, dessinée à l'écran
 * et au PDF, remplie (bleu à 30 % par défaut, même dans un bloc dont la
 * couleur par défaut est le noir), sans bord, sous les traits.
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureToSvg } from '../../utils/figure-svg';
import { generateFigureTypst } from '../../generators/figure-typst';

const SQRT3 = Math.sqrt(3);

const ogive = (zoneArgs = '') =>
	parseFigureContent(
		[
			'fenetre: -4 ; 4 ; -1 ; 6',
			'---',
			'A = point(-3, 0)',
			'B = point(3, 0)',
			`C = point(0, ${3 * SQRT3})`,
			'segment(A, B)',
			'gauche = arc(A, rayon=6, debut=0, fin=60)',
			'adroite = arc(B, rayon=6, debut=120, fin=180)',
			`z = zone(A, B, gauche, C, adroite${zoneArgs})`
		].join('\n')
	);

describe('```figure — zone() acceptée', () => {
	it('aucune erreur, la zone est dans la scène', () => {
		const result = buildFigureScene(ogive());
		expect(result.errors).toEqual([]);
		expect(result.scene!.elements.some((el) => el.type === 'zone')).toBe(true);
	});
});

describe('```figure — zone() à l’écran', () => {
	it('une forme zone : chemin avec deux arcs, bleu à 30 %, avant tous les traits', () => {
		const { scene } = buildFigureScene(ogive());
		const shapes = figureToSvg(scene!, 'moyenne').shapes;
		const index = shapes.findIndex((s) => s.kind === 'zone');
		expect(index).toBe(0);
		const zone = shapes[index];
		if (zone.kind !== 'zone') return;
		expect((zone.d.match(/A /g) ?? []).length).toBe(2);
		expect(zone.fillOpacity).toBe(0.3);
		// Bleu de la palette (jeton du thème), pas le noir par défaut du bloc
		expect(zone.fill).toMatch(/bleu/);
	});

	it('remplissage= et opacite_fond= de l’auteur', () => {
		const { scene } = buildFigureScene(ogive(', remplissage="rouge", opacite_fond=0.5'));
		const zone = figureToSvg(scene!, 'moyenne').shapes.find((s) => s.kind === 'zone');
		expect(zone && zone.kind === 'zone' && zone.fillOpacity).toBe(0.5);
		expect(zone && zone.kind === 'zone' && zone.fill).toMatch(/rouge/);
	});
});

describe('```figure — zone() au PDF', () => {
	it('un tracé fermé, sans trait, bleu à 30 %, avant le segment', () => {
		const typst = generateFigureTypst(ogive());
		const zoneLine = typst
			.split('\n')
			.find((l) => l.includes('close: true') && l.includes('stroke: none'));
		expect(zoneLine).toBeDefined();
		expect(zoneLine).toContain('fill: rgb("#2563eb").transparentize(70%)');
		const segmentIndex = typst.indexOf('  line((-3, 0), (3, 0)');
		expect(segmentIndex).toBeGreaterThan(-1);
		expect(typst.indexOf(zoneLine!)).toBeLessThan(segmentIndex);
	});
});
