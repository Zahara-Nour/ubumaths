/**
 * Bloc ```figure — `deplacer(…)` : la pièce découpée qui glisse puis tourne jusqu'à sa place
 * (outil n° 70, corrigé animé d'un découpage-recollement, CM2-071).
 *
 * Règles (phase 0 validée par David le 2026-11-30) :
 * - la place de départ reste en pointillés, la pièce est dessinée à l'arrivée (image finale :
 *   PDF, « réduire les animations ») ;
 * - l'écran rejoue le déplacement : glissement, puis rotation si besoin ;
 * - pièces non superposables, ou qu'il faudrait retourner : erreur d'auteur.
 */
import { describe, it, expect } from 'vitest';
import { parseFigureContent } from '../../parser/figure-parser';
import { buildFigureScene } from '../../utils/figure-scene';
import { figureToSvg } from '../../utils/figure-svg';
import { generateFigureTypst } from '../../generators/figure-typst';
import { moveTransform, type FigureMoveSvg } from '../../utils/figure-moves';

/** Triangle qui dépasse en bas (D) recollé dans l'encoche du haut (H) : translation pure */
const TRANSLATION = [
	'D1 = point(1, 0, visible=faux)',
	'D2 = point(2, -1, visible=faux)',
	'D3 = point(3, 0, visible=faux)',
	'H1 = point(2, 4, visible=faux)',
	'H2 = point(3, 3, visible=faux)',
	'H3 = point(4, 4, visible=faux)'
].join('\n');

const content = (body: string) => parseFigureContent(`fenetre: -2 ; 8 ; -2 ; 6\n---\n${body}`);

function build(body: string) {
	return buildFigureScene(content(body));
}

/** Point (x, y) d'une chaîne `points` de polygone SVG */
function parsePoints(points: string): { x: number; y: number }[] {
	return points.split(' ').map((p) => {
		const [x, y] = p.split(',').map(Number);
		return { x, y };
	});
}

/** Appliquer une transformation SVG `translate(a, b) rotate(φ) translate(c, d)` à un point */
function applyTransform(t: string, p: { x: number; y: number }): { x: number; y: number } {
	const nums = [...t.matchAll(/-?\d+(?:\.\d+)?(?:e-?\d+)?/g)].map((m) => Number(m[0]));
	const [a, b, phi, c, d] = nums;
	const x0 = p.x + c;
	const y0 = p.y + d;
	const r = (phi * Math.PI) / 180;
	return {
		x: a + x0 * Math.cos(r) - y0 * Math.sin(r),
		y: b + x0 * Math.sin(r) + y0 * Math.cos(r)
	};
}

describe('deplacer — nominal', () => {
	it('translation : la place de départ en pointillés, la pièce remplie à l’arrivée', () => {
		const result = build(
			`${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2, H3), couleur="orange", remplissage="orange")`
		);
		expect(result.errors).toEqual([]);
		const svg = figureToSvg(result.scene!, 'moyenne');
		const polygons = svg.shapes.filter((s) => s.kind === 'polygon');
		expect(polygons).toHaveLength(2);
		const [ghost, piece] = polygons;
		expect(ghost.kind === 'polygon' && ghost.dash).not.toBe('');
		expect(ghost.kind === 'polygon' && ghost.fill).toBeNull();
		expect(piece.kind === 'polygon' && piece.fill).not.toBeNull();
		expect(svg.moves).toHaveLength(1);
		expect(svg.moves![0].elementId).toBe(piece.elementId);
		expect(svg.moves![0].angle).toBeCloseTo(0, 6);
	});

	it('au début du déplacement, la pièce est à sa place de départ ; à la fin, à l’arrivée', () => {
		const result = build(`${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2, H3))`);
		expect(result.errors).toEqual([]);
		const svg = figureToSvg(result.scene!, 'moyenne');
		const [ghost, piece] = svg.shapes.filter((s) => s.kind === 'polygon');
		if (ghost.kind !== 'polygon' || piece.kind !== 'polygon') throw new Error('polygones');
		const move = svg.moves![0];
		const start = parsePoints(piece.points).map((p) => applyTransform(moveTransform(move, 0), p));
		parsePoints(ghost.points).forEach((g, i) => {
			expect(start[i].x).toBeCloseTo(g.x, 1);
			expect(start[i].y).toBeCloseTo(g.y, 1);
		});
		const end = parsePoints(piece.points).map((p) => applyTransform(moveTransform(move, 1), p));
		parsePoints(piece.points).forEach((q, i) => {
			expect(end[i].x).toBeCloseTo(q.x, 1);
			expect(end[i].y).toBeCloseTo(q.y, 1);
		});
	});

	it('rotation : un quart de tour, la pièce tourne aussi', () => {
		// (0,0)(2,0)(0,1) → quart de tour direct autour de (5,0) : (5,0)(5,2)(4,0)
		const result = build(
			[
				'A = point(0, 0, visible=faux)',
				'B = point(2, 0, visible=faux)',
				'C = point(0, 1, visible=faux)',
				'E = point(5, 0, visible=faux)',
				'F = point(5, 2, visible=faux)',
				'G = point(4, 0, visible=faux)',
				'deplacer(A, B, C, vers=(E, F, G))'
			].join('\n')
		);
		expect(result.errors).toEqual([]);
		const svg = figureToSvg(result.scene!, 'moyenne');
		const move = svg.moves![0];
		// Quart de tour direct en maths = −90° à l'écran (axe des y vers le bas)
		expect(move.angle).toBeCloseTo(-90, 6);
		const [ghost, piece] = svg.shapes.filter((s) => s.kind === 'polygon');
		if (ghost.kind !== 'polygon' || piece.kind !== 'polygon') throw new Error('polygones');
		const start = parsePoints(piece.points).map((p) => applyTransform(moveTransform(move, 0), p));
		parsePoints(ghost.points).forEach((g, i) => {
			expect(start[i].x).toBeCloseTo(g.x, 1);
			expect(start[i].y).toBeCloseTo(g.y, 1);
		});
	});

	it('le PDF montre l’image finale : la place de départ en tirets et la pièce', () => {
		const typst = generateFigureTypst(
			content(`${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2, H3), remplissage="orange")`)
		);
		const lines = typst.split('\n').filter((l) => l.includes('line(') && l.includes('close: true'));
		expect(lines.length).toBeGreaterThanOrEqual(2);
		expect(lines.some((l) => l.includes('dash'))).toBe(true);
	});
});

describe('deplacer — limites', () => {
	it('le glissement vient avant la rotation', () => {
		const move: FigureMoveSvg = {
			elementId: 'p',
			fromX: 0,
			fromY: 0,
			toX: 100,
			toY: 0,
			angle: 90
		};
		// À mi-parcours du glissement, la pièce n'a pas encore tourné
		expect(moveTransform(move, 0.25)).toMatch(/rotate\(-90(\.0+)?\)/);
		expect(moveTransform(move, 1)).toMatch(/rotate\(0(\.0+)?\)/);
	});

	it('demi-tour possible (pièce superposable sans la retourner)', () => {
		const result = build(
			[
				'A = point(0, 0, visible=faux)',
				'B = point(2, 0, visible=faux)',
				'C = point(0, 1, visible=faux)',
				'E = point(6, 1, visible=faux)',
				'F = point(4, 1, visible=faux)',
				'G = point(6, 0, visible=faux)',
				'deplacer(A, B, C, vers=(E, F, G))'
			].join('\n')
		);
		expect(result.errors).toEqual([]);
		const move = figureToSvg(result.scene!, 'moyenne').moves![0];
		expect(Math.abs(move.angle)).toBeCloseTo(180, 6);
	});
});

describe('deplacer — cas relevés à la revue', () => {
	const pts = (list: Array<[string, number, number]>) =>
		list.map(([n, x, y]) => `${n} = point(${x}, ${y}, visible=faux)`).join('\n');

	it('un polygone(H1, H2, H3) de l’auteur écrit après : c’est la pièce qui bouge', () => {
		const result = build(
			`${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2, H3), remplissage="orange")\nq = polygone(H1, H2, H3)`
		);
		expect(result.errors).toEqual([]);
		const svg = figureToSvg(result.scene!, 'moyenne');
		const polygons = svg.shapes.filter((s) => s.kind === 'polygon');
		expect(polygons).toHaveLength(3);
		expect(svg.moves![0].elementId).toBe(polygons[1].elementId);
	});

	it('le nom réservé de la pièce ne s’écrit nulle part (écran, PDF)', () => {
		const body = `${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2, H3))`;
		const result = build(body);
		expect(JSON.stringify(figureToSvg(result.scene!, 'moyenne').shapes)).not.toMatch(/deplacer/);
		expect(result.scene!.ariaLabel).not.toMatch(/deplacer/);
		expect(generateFigureTypst(content(body))).not.toMatch(/deplacer/);
	});

	it('pièce plate (sommets alignés) : erreur d’auteur', () => {
		const result = build(
			`${pts([
				['A', 0, 0],
				['B', 1, 0],
				['C', 2, 0],
				['E', 0, 3],
				['F', 1, 3],
				['G', 2, 3]
			])}\ndeplacer(A, B, C, vers=(E, F, G))`
		);
		expect(result.errors.map((e) => e.message).join(' | ')).toMatch(/plate/);
	});

	it('pièce longue et fine déformée sur sa petite dimension : pas superposable', () => {
		const result = build(
			`${pts([
				['A', 0, 0],
				['B', 6, 0],
				['C', 0, 0.1],
				['E', 0, 3],
				['F', 6, 3],
				['G', 0, 3.125]
			])}\ndeplacer(A, B, C, vers=(E, F, G))`
		);
		expect(result.errors.map((e) => e.message).join(' | ')).toMatch(/pas superposables/);
	});

	it('polygone croisé (en 8) vu dans un miroir : refusé, même d’aire signée nulle', () => {
		const result = build(
			`${pts([
				['A', 0, 0],
				['B', 2, 2],
				['C', 2, 0],
				['D', 0, 2],
				['E', 6, 0],
				['F', 4, 2],
				['G', 4, 0],
				['H', 6, 2]
			])}\ndeplacer(A, B, C, D, vers=(E, F, G, H))`
		);
		expect(result.errors.map((e) => e.message).join(' | ')).toMatch(/retourner/);
	});

	it('premier sommet au centre de la pièce : l’angle reste juste', () => {
		// A est le centre de A, B, C, D ; quart de tour direct puis translation
		const result = build(
			`${pts([
				['A', 1, 1],
				['B', 0, 0],
				['C', 3, 0],
				['D', 0, 3],
				['E', 5, 1],
				['F', 6, 0],
				['G', 6, 3],
				['H', 3, 0]
			])}\ndeplacer(A, B, C, D, vers=(E, F, G, H))`
		);
		expect(result.errors).toEqual([]);
		expect(figureToSvg(result.scene!, 'moyenne').moves![0].angle).toBeCloseTo(-90, 6);
	});
});

describe('deplacer — erreurs d’auteur', () => {
	const issue = (body: string) =>
		build(body)
			.errors.map((e) => e.message)
			.join(' | ');

	it('pièces de formes différentes', () => {
		expect(
			issue(
				[
					'A = point(0, 0)',
					'B = point(2, 0)',
					'C = point(0, 1)',
					'E = point(4, 0)',
					'F = point(7, 0)',
					'G = point(4, 1)',
					'deplacer(A, B, C, vers=(E, F, G))'
				].join('\n')
			)
		).toMatch(/pas superposables/);
	});

	it('pièce qu’il faudrait retourner (image dans un miroir)', () => {
		expect(
			issue(
				[
					'A = point(0, 0)',
					'B = point(2, 0)',
					'C = point(0, 1)',
					'E = point(4, 0)',
					'F = point(6, 0)',
					'G = point(4, -1)',
					'deplacer(A, B, C, vers=(E, F, G))'
				].join('\n')
			)
		).toMatch(/retourner/);
	});

	it('pas autant de sommets', () => {
		expect(issue(`${TRANSLATION}\ndeplacer(D1, D2, D3, vers=(H1, H2))`)).toMatch(
			/autant de sommets/
		);
	});

	it('sans vers=', () => {
		expect(issue(`${TRANSLATION}\ndeplacer(D1, D2, D3)`)).toMatch(/vers=/);
	});

	it('moins de 3 sommets', () => {
		expect(issue(`${TRANSLATION}\ndeplacer(D1, D2, vers=(H1, H2))`)).toMatch(/3 sommets/);
	});

	it('sommet donné par un calcul, pas par son nom', () => {
		expect(issue(`${TRANSLATION}\ndeplacer(point(0, 0), D2, D3, vers=(H1, H2, H3))`)).toMatch(
			/nom/
		);
	});

	it('nom inconnu', () => {
		expect(issue(`${TRANSLATION}\ndeplacer(Z1, D2, D3, vers=(H1, H2, H3))`)).not.toBe('');
	});

	it('dans une boucle ou une affectation : refusé', () => {
		expect(issue(`${TRANSLATION}\np = deplacer(D1, D2, D3, vers=(H1, H2, H3))`)).toMatch(
			/seul sur sa ligne/
		);
	});
});
