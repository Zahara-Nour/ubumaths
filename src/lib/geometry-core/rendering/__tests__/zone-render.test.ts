/**
 * Rendus de `zone(...)` : écran (chemin SVG), rough, export SVG, Typst, TikZ.
 * La zone n'a pas de bord (les arcs déjà tracés le dessinent) et passe SOUS
 * les traits.
 */
import { describe, it, expect } from 'vitest';
import { runDsl } from '../../dsl/index';
import { createTransformer } from '../../viewport/viewport';
import type { Viewport } from '../../viewport/types';
import { zoneToSVG } from '../svg-primitives';
import { exportToSVG } from '../export-svg';
import { exportToTypst } from '../export-typst';
import { exportToTikZ } from '../export-tikz';
import { styleToRoughOptions, zoneRoughOptions } from '../rough-geometry';
import { resolveStyle } from '../svg-primitives';
import { numeric } from '../../types/geo-value';

const viewport: Viewport = { xMin: -10, xMax: 10, yMin: -8, yMax: 8 };
const transformer = createTransformer(viewport, 800, 640);
const SQRT3 = Math.sqrt(3);

const OGIVE = [
	'A = point(-3, 0)',
	'B = point(3, 0)',
	`C = point(0, ${3 * SQRT3})`,
	'gauche = arc(A, rayon=6, debut=0, fin=60)',
	'adroite = arc(B, rayon=6, debut=120, fin=180)'
].join('\n');

function zoneId(script: string, name = 'z') {
	const { figure, symbols } = runDsl(script);
	return { figure, id: symbols.get(name)!.figureId! };
}

describe('zoneToSVG — chemin à l’écran', () => {
	it('ogive : M, L, deux A (sens trigo = drapeau 0), Z', () => {
		const { figure, id } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const svg = zoneToSVG(id, figure, transformer);
		expect(svg).not.toBeNull();
		const d = svg!.path;
		expect(d.startsWith('M ')).toBe(true);
		expect(d).toMatch(/ L /);
		const arcs = d.match(/A [^A-Z]+/g) ?? [];
		expect(arcs).toHaveLength(2);
		// rayon 6 × 40 px/unité, petit arc, sens trigo (y inversé : drapeau 0)
		for (const a of arcs) expect(a).toMatch(/^A 240 240 0 0 0 /);
		expect(d.trim().endsWith('Z')).toBe(true);
	});

	it('tour à l’envers : arcs en sens horaire (drapeau 1)', () => {
		const { figure, id } = zoneId(`${OGIVE}\nz = zone(A, adroite, C, gauche, B)`);
		const arcs = zoneToSVG(id, figure, transformer)!.path.match(/A [^A-Z]+/g) ?? [];
		for (const a of arcs) expect(a).toMatch(/^A 240 240 0 0 1 /);
	});

	it('zone indéfinie (coin hors de l’arc après un déplacement) : rien', () => {
		const { figure, id } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const symbolsC = figure.getAllElements().find((el) => el.label === 'C')!;
		figure.movePoint(symbolsC.id, numeric(0), numeric(2));
		figure.recompute();
		expect(zoneToSVG(id, figure, transformer)).toBeNull();
	});
});

describe('rough — zone sans bord', () => {
	it('options rough : pas de trait, remplissage = couleur de remplissage ou de l’objet', () => {
		const { figure, id } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const sty = resolveStyle(figure.getElementById(id)!, figure.defaults);
		const opts = zoneRoughOptions(styleToRoughOptions(sty, 1), sty);
		expect(opts.stroke).toBe('none');
		expect(opts.fill).toBe('bleu');
	});
});

describe('exportToSVG — zone', () => {
	it('un path rempli, sans trait, opacité 0,3 par défaut, AVANT les arcs', () => {
		const { figure } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)\narc(A, B, C)`);
		const out = exportToSVG(figure, viewport);
		const zoneLine = out
			.split('\n')
			.find((l) => l.includes('stroke="none"') && l.includes('<path'));
		expect(zoneLine).toBeDefined();
		expect(zoneLine).toContain('fill-opacity="0.3"');
		expect(zoneLine).toMatch(/fill="#[0-9a-f]{6}"/i);
		const arcIndex = out.indexOf('fill="none"');
		expect(out.indexOf(zoneLine!)).toBeLessThan(arcIndex);
	});
});

describe('exportToTypst — zone', () => {
	it('un tracé fermé rempli, sans trait, translucide (70 %)', () => {
		const { figure } = zoneId(
			`${OGIVE}\nz = zone(A, B, gauche, C, adroite, remplissage="#2563eb")`
		);
		const out = exportToTypst(figure, viewport, { annotate: true });
		const line = out
			.split('\n')
			.find((l) => l.includes('close: true') && l.includes('stroke: none'));
		expect(line).toBeDefined();
		expect(line).toContain('fill: rgb("#2563eb").transparentize(70%)');
		expect(line).not.toMatch(/NaN|Infinity/);
		// Les arcs suivis : bien plus de points que les trois coins
		expect((line!.match(/\(/g) ?? []).length).toBeGreaterThan(20);
	});

	it('la zone passe sous les traits (avant le premier arc)', () => {
		const { figure } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)\narc(A, B, C)`);
		const out = exportToTypst(figure, viewport);
		expect(out.indexOf('close: true')).toBeGreaterThan(-1);
		expect(out.indexOf('close: true')).toBeLessThan(out.indexOf('  arc('));
	});

	it('zone indéfinie : aucune ligne, document valide', () => {
		const { figure, id } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const c = figure.getAllElements().find((el) => el.label === 'C')!;
		figure.movePoint(c.id, numeric(0), numeric(2));
		figure.recompute();
		const out = exportToTypst(figure, viewport, { annotate: true });
		expect(out).not.toContain(`// element ${id}`);
	});
});

describe('exportToTikZ — zone', () => {
	it('\\fill sans trait, avec les arcs (delta angle), opacité 0,3', () => {
		const { figure } = zoneId(`${OGIVE}\nz = zone(A, B, gauche, C, adroite)`);
		const out = exportToTikZ(figure, viewport);
		const line = out.split('\n').find((l) => l.includes('\\fill['));
		expect(line).toBeDefined();
		expect(line).toContain('fill opacity=0.3');
		expect(line).toContain('arc[start angle=');
		expect(line).toContain('delta angle=60');
		expect(line!.trim().endsWith('-- cycle;')).toBe(true);
		// La couleur de remplissage est définie dans l'en-tête
		const colorName = /\\fill\[(c[0-9a-f]{6})/i.exec(line!)?.[1];
		expect(colorName).toBeDefined();
		expect(out).toContain(`\\definecolor{${colorName}}`);
	});
});

describe('zoneToSVG — morceau de plus de 180°', () => {
	const base = [
		'O = point(0, 0)',
		`P = point(1, ${SQRT3})`,
		`Q = point(1, ${-SQRT3})`,
		'ar = arc(O, rayon=2, debut=420, fin=300)'
	].join('\n');

	it('balayage 240° en sens trigo : grand arc (1), drapeau de sens 0', () => {
		const { figure, id } = zoneId(`${base}\nz = zone(O, P, ar, Q)`);
		const arcs = zoneToSVG(id, figure, transformer)!.path.match(/A [^A-Z]+/g) ?? [];
		expect(arcs).toHaveLength(1);
		// rayon 2 × 40 px/unité
		expect(arcs[0]).toMatch(/^A 80 80 0 1 0 /);
	});

	it('le même morceau parcouru à l’envers : grand arc (1), drapeau de sens 1', () => {
		const { figure, id } = zoneId(`${base}\nz = zone(O, Q, ar, P)`);
		const arcs = zoneToSVG(id, figure, transformer)!.path.match(/A [^A-Z]+/g) ?? [];
		expect(arcs).toHaveLength(1);
		expect(arcs[0]).toMatch(/^A 80 80 0 1 1 /);
	});
});
