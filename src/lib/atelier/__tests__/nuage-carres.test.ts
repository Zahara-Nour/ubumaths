/**
 * Carrés des écarts et droite à la main, sous le nuage de `.ajustement` (chantier
 * lois-post-bac, L3f ; phase 0 du lot 3 § 6, Q-L3-6 (a)) : le carré de chaque
 * écart vertical, leur somme ; une droite à deux poignées, sa somme à côté de
 * celle des moindres carrés, qui reste la plus petite. Puis l'ordre des arrêts
 * du clavier (points, puis poignées), d'un seul arrêt de Tab.
 *
 * Données de référence : x = 1…8, y = 2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15.
 * x̄ = 4,5 ; ȳ = 8 ; Sxx = 42 ; Sxy = 74 ; Syy = 132 ; a = 37/21 ; b = 1/14 ;
 * somme des carrés des moindres carrés = Syy − Sxy²/Sxx = 34/21 ≈ 1,619 ;
 * droite horizontale y = 8 : somme = Syy = 132.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import type { CalcSession } from '../calcul';
import type { ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import {
	draggedScatter,
	handAbscissas,
	moveHandle,
	movePoint,
	nextTarget,
	startHandLine,
	startValues,
	stepHandle,
	targetSpoken,
	writtenLine
} from '../scatter-drag';

// =============================================================================
// Helpers
// =============================================================================

const X = '1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8';
const Y = '2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15';

function session(lists: Record<string, string>): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return { atelier, engine: new WebReplEngine() };
}

function drawn(input: string, lists: Record<string, string> = {}): ScatterScene {
	const result = runInput(session(lists), input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.chart as ScatterScene;
}

const base = () => drawn('.ajustement L : M', { L: X, M: Y });

// =============================================================================
// Carrés des écarts
// =============================================================================

describe('carrés des écarts', () => {
	it('sans le bouton : ni carré ni somme (le dessin de L3e)', () => {
		const scene = base();

		const shown = draggedScatter(scene, startValues(scene));

		expect(shown.scene.squares).toBeUndefined();
		expect(shown.lines.some((l) => l.startsWith('Somme'))).toBe(false);
	});

	it('nominal : un carré par point, côté = écart vertical à la droite, et leur somme', () => {
		const scene = base();

		const shown = draggedScatter(scene, startValues(scene), { squares: true, hand: null });

		const squares = shown.scene.squares!;
		expect(squares).toHaveLength(8);
		// Le point (8 ; 15) et sa valeur sur la droite y = 37/21 x + 1/14
		expect(squares[7].x).toBe(8);
		expect(squares[7].y).toBe(15);
		expect(squares[7].fitted).toBeCloseTo((37 / 21) * 8 + 1 / 14, 9);
		expect(shown.lines).toContain('Somme des carrés des écarts : S ≈ 1,619');
	});

	it('la somme suit le glisser d’un point', () => {
		const scene = base();
		const moved = movePoint(scene, startValues(scene), 7, 8, 3);

		const shown = draggedScatter(scene, moved, { squares: true, hand: null });

		const sum = shown.lines.find((l) => l.startsWith('Somme des carrés des écarts'))!;
		expect(Number(/S [=≈] ([\d,]+)/.exec(sum)![1].replace(',', '.'))).toBeGreaterThan(50);
		expect(shown.scene.squares![7].y).toBe(3);
	});

	it('points alignés : S = 0, des carrés vides', () => {
		const scene = drawn('.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 6');

		const shown = draggedScatter(scene, startValues(scene), { squares: true, hand: null });

		expect(shown.lines).toContain('Somme des carrés des écarts : S = 0');
		for (const square of shown.scene.squares!) expect(square.fitted).toBeCloseTo(square.y, 9);
	});

	it('somme exacte : (0 ; 0), (1 ; 1), (2 ; 0) → S = 2/3 ≈ 0,667', () => {
		const scene = drawn('.ajustement 0 ; 1 ; 2 : 0 ; 1 ; 0');

		const shown = draggedScatter(scene, startValues(scene), { squares: true, hand: null });

		expect(shown.lines).toContain('Somme des carrés des écarts : S ≈ 0,667');
	});

	it('limite : abscisses toutes égales, pas de droite, ni carré ni somme', () => {
		const scene = drawn('.ajustement 1 ; 2 : 3 ; 5');
		const moved = movePoint(scene, startValues(scene), 1, 1, 6);

		const shown = draggedScatter(scene, moved, { squares: true, hand: null });

		expect(shown.scene.squares).toBeUndefined();
		expect(shown.lines.some((l) => l.startsWith('Somme'))).toBe(false);
	});
});

// =============================================================================
// Droite à la main
// =============================================================================

describe('droite à la main', () => {
	it('départ : horizontale à la hauteur de G, deux poignées dans le cadre', () => {
		const scene = base();
		const values = startValues(scene);

		const hand = startHandLine(scene, values);
		const [x1, x2] = handAbscissas(scene).map(Number);

		expect(hand.ys).toEqual(['8', '8']);
		expect(x1).toBeGreaterThan(scene.xMin);
		expect(x2).toBeLessThan(scene.xMax);
		expect(x1).toBeLessThan(x2);
	});

	it('nominal : sa somme à côté de celle des moindres carrés, la plus petite', () => {
		const scene = base();
		const values = startValues(scene);

		const shown = draggedScatter(scene, values, {
			squares: false,
			hand: startHandLine(scene, values)
		});

		expect(shown.lines).toContain('Ta droite : y = 8');
		expect(shown.lines).toContain('Somme des carrés, ta droite : S = 132');
		expect(shown.lines).toContain(
			'Somme des carrés, droite des moindres carrés : S ≈ 1,619 (la plus petite)'
		);
		// Une seule somme par droite : pas celle du bouton « Carrés des écarts » en plus
		expect(shown.lines.some((l) => l.startsWith('Somme des carrés des écarts'))).toBe(false);
		const { line, handles } = shown.scene.hand!;
		expect(line).not.toBeNull();
		expect(handles.map((h) => h.y)).toEqual([8, 8]);
	});

	it('les carrés dessinés sont ceux de la droite à la main', () => {
		const scene = base();
		const values = startValues(scene);

		const shown = draggedScatter(scene, values, {
			squares: true,
			hand: startHandLine(scene, values)
		});

		expect(shown.scene.squares!.map((s) => s.fitted)).toEqual(Array(8).fill(8));
	});

	it('une poignée au clavier : un cran vers le haut, dix avec Maj ; gauche et droite sans effet', () => {
		const scene = base();
		const hand = startHandLine(scene, startValues(scene));

		expect(stepHandle(scene, hand, 0, 'up').ys).toEqual(['9', '8']);
		expect(stepHandle(scene, hand, 1, 'down', true).ys).toEqual([
			'8',
			String(Math.max(-2, scene.yMin))
		]);
		expect(stepHandle(scene, hand, 1, 'left')).toEqual(hand);
	});

	it('une poignée glissée : aimantée, gardée dans le cadre', () => {
		const scene = base();
		const hand = startHandLine(scene, startValues(scene));

		expect(moveHandle(scene, hand, 1, 11.3).ys).toEqual(['8', '11']);
		expect(Number(moveHandle(scene, hand, 0, 1e6).ys[0])).toBeLessThanOrEqual(scene.yMax);
		expect(moveHandle(scene, hand, 0, Number.NaN)).toEqual(hand);
	});

	it('posée sur la droite des moindres carrés : les deux sommes sont égales, la phrase le dit', () => {
		// y = 2x exactement : la droite des moindres carrés passe par les points
		const scene = drawn('.ajustement 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 6 ; 8');
		const [x1, x2] = handAbscissas(scene).map(Number);
		let hand = startHandLine(scene, startValues(scene));
		hand = moveHandle(scene, hand, 0, 2 * x1);
		hand = moveHandle(scene, hand, 1, 2 * x2);

		const shown = draggedScatter(scene, startValues(scene), { squares: false, hand });

		expect(shown.lines).toContain('Ta droite : y = 2x');
		expect(shown.lines).toContain('Somme des carrés, ta droite : S = 0');
		expect(shown.lines).toContain(
			'Somme des carrés, droite des moindres carrés : S = 0 (la plus petite : ta droite est celle-ci)'
		);
	});

	it('quelle que soit la droite à la main, sa somme n’est jamais plus petite', () => {
		const scene = base();
		const values = startValues(scene);
		const sumOf = (lines: readonly string[], start: string) => {
			const line = lines.find((l) => l.startsWith(start))!;
			return Number(/S [=≈] (−?[\d,  ]+)/.exec(line)![1].replace(/[  ]/g, '').replace(',', '.'));
		};
		for (const [y1, y2] of [
			[3, 13],
			[4, 12],
			[0, 20],
			[5, 14]
		]) {
			let hand = startHandLine(scene, values);
			hand = moveHandle(scene, hand, 0, y1);
			hand = moveHandle(scene, hand, 1, y2);
			const { lines } = draggedScatter(scene, values, { squares: false, hand });
			expect(sumOf(lines, 'Somme des carrés, ta droite')).toBeGreaterThanOrEqual(
				sumOf(lines, 'Somme des carrés, droite des moindres carrés')
			);
		}
	});

	it('limite : abscisses toutes égales, la droite à la main garde sa somme', () => {
		const scene = drawn('.ajustement 1 ; 2 : 3 ; 5');
		const moved = movePoint(scene, startValues(scene), 1, 1, 6);
		const hand = startHandLine(scene, moved);

		const shown = draggedScatter(scene, moved, { squares: true, hand });

		expect(shown.lines[0]).toBe(
			'Les abscisses sont toutes égales : pas de droite des moindres carrés.'
		);
		expect(shown.lines.some((l) => l.startsWith('Somme des carrés, ta droite : S'))).toBe(true);
		expect(shown.lines.some((l) => l.includes('moindres carrés : S'))).toBe(false);
		expect(shown.scene.squares).toHaveLength(2);
	});

	it('« Écrire » n’écrit que les points : la droite à la main reste au dessin', () => {
		const scene = base();
		const values = startValues(scene);

		expect(writtenLine(scene, values)).toBe(`.ajustement ${X} : ${Y}`);
	});
});

// =============================================================================
// Le clavier : un seul arrêt, Tab d'un point à l'autre
// =============================================================================

describe('les arrêts du clavier', () => {
	it('Tab : point suivant, du dernier au premier', () => {
		expect(nextTarget(3, false, { kind: 'point', index: 0 }, 1)).toEqual({
			kind: 'point',
			index: 1
		});
		expect(nextTarget(3, false, { kind: 'point', index: 2 }, 1)).toEqual({
			kind: 'point',
			index: 0
		});
	});

	it('Maj + Tab : point précédent, du premier au dernier', () => {
		expect(nextTarget(3, false, { kind: 'point', index: 0 }, -1)).toEqual({
			kind: 'point',
			index: 2
		});
	});

	it('avec la droite à la main : ses deux poignées après les points', () => {
		const after = (target: Parameters<typeof nextTarget>[2]) => nextTarget(2, true, target, 1);

		expect(after({ kind: 'point', index: 1 })).toEqual({ kind: 'hand', index: 0 });
		expect(after({ kind: 'hand', index: 0 })).toEqual({ kind: 'hand', index: 1 });
		expect(after({ kind: 'hand', index: 1 })).toEqual({ kind: 'point', index: 0 });
		expect(nextTarget(2, true, { kind: 'point', index: 0 }, -1)).toEqual({
			kind: 'hand',
			index: 1
		});
	});

	it('une poignée quand la droite à la main n’est plus là : on revient au premier point', () => {
		expect(nextTarget(3, false, { kind: 'hand', index: 0 }, 1)).toEqual({
			kind: 'point',
			index: 0
		});
	});

	it('ce que lit le lecteur d’écran : le point, ou la poignée', () => {
		const scene = base();
		const values = startValues(scene);
		const hand = startHandLine(scene, values);
		const [x1] = handAbscissas(scene);

		expect(targetSpoken(scene, values, hand, { kind: 'point', index: 2 })).toBe(
			'Point 3 : (3 ; 5)'
		);
		expect(targetSpoken(scene, values, hand, { kind: 'hand', index: 0 })).toBe(
			`Poignée 1 de ta droite : (${x1.replace('.', ',')} ; 8)`
		);
	});
});
