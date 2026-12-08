/**
 * Le nuage aux points qu'on déplace, sous `.ajustement` (chantier lois-post-bac,
 * L3e ; phase 0 du lot 3 § 6, Q-L3-5 (a)) : le dessin, le glisser aimanté, la
 * droite, G et r qui suivent, « Écrire ». La ligne et les listes ne changent pas.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import type { CalcSession } from '../calcul';
import type { ScatterScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import {
	NO_LINE_TEXT,
	draggedScatter,
	hasMoved,
	movePoint,
	pointSpoken,
	scatterDragScene,
	startValues,
	stepPoint,
	writtenLine
} from '../scatter-drag';

// =============================================================================
// Helpers
// =============================================================================

/** 8 points presque alignés : r ≈ 0,99 */
const X = '1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8';
const Y = '2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 15';

function session(lists: Record<string, string>): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return { atelier, engine: new WebReplEngine() };
}

function drawn(s: CalcSession, input: string): ScatterScene {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	expect(result.chart?.kind).toBe('nuage');
	return result.chart as ScatterScene;
}

/** r lu dans les textes sous le dessin */
function rOf(lines: readonly string[]): number {
	const line = lines.find((l) => l.startsWith('Coefficient de corrélation'));
	const match = /r [=≈] (−?[\d,]+)/.exec(line ?? '');
	return Number(match![1].replace('−', '-').replace(',', '.'));
}

// =============================================================================
// Le dessin sous la ligne
// =============================================================================

describe('le dessin sous `.ajustement`', () => {
	it('L : M dans l’Atelier : le nuage, la droite, G, les axes nommés L et M', () => {
		const scene = drawn(session({ L: X, M: Y }), '.ajustement L : M');

		expect(scene.points).toHaveLength(8);
		expect(scene.line).not.toBeNull();
		expect(scene.mean).toEqual({ x: 4.5, y: 8 });
		expect(scene.axisTitles).toEqual({ x: 'L', y: 'M' });
		expect(scene.drag?.xs).toEqual(['1', '2', '3', '4', '5', '6', '7', '8']);
		// Les textes vivent sous le dessin, avec le glisser : pas en double
		expect(scene.indicators).toEqual([]);
	});

	it('valeurs tapées : axes x et y', () => {
		const scene = drawn(session({}), `.ajustement ${X} : ${Y}`);

		expect(scene.axisTitles).toEqual({ x: 'x', y: 'y' });
	});

	it('le texte de la ligne est celui d’avant (droite, G, r, covariance)', () => {
		const result = runInput(session({ L: X, M: Y }), '.ajustement L : M');

		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.output).toContain('Ajustement affine (n = 8)');
		expect(result.output).toContain('Covariance');
	});

	it('changement de variable : pas de dessin (le texte reste)', () => {
		const result = runInput(
			session({}),
			'.ajustement 0 ; 1 ; 2 ; 3 ; 4 ; 5 : 2,1 ; 3 ; 4,6 ; 6,9 ; 10,2 ; 15,4 ; z = ln(y)'
		);

		expect(result.kind).toBe('commande');
		if (result.kind === 'commande') expect(result.chart).toBeUndefined();
	});

	it('limite : 50 points dessinés, 51 non', () => {
		const values = (n: number) => Array.from({ length: n }, (_, i) => String(i + 1)).join(' ; ');
		const squares = (n: number) =>
			Array.from({ length: n }, (_, i) => String((i + 1) * 2 + (i % 3))).join(' ; ');

		const fifty = runInput(session({ L: values(50), M: squares(50) }), '.ajustement L : M');
		const more = runInput(session({ L: values(51), M: squares(51) }), '.ajustement L : M');

		expect(fifty.kind === 'commande' && fifty.chart?.kind).toBe('nuage');
		expect(more.kind).toBe('commande');
		if (more.kind === 'commande') expect(more.chart).toBeUndefined();
	});

	it('sans écran (`pnpm math`) : le texte seul', () => {
		const atelier = new Atelier();
		const holder = new Proxy(atelier, {
			get: (target, key) => (key === 'screen' ? undefined : Reflect.get(target, key, target))
		});
		const result = runInput(
			{ atelier: holder, engine: new WebReplEngine() },
			`.ajustement ${X} : ${Y}`
		);

		expect(result.kind).toBe('commande');
		if (result.kind === 'commande') expect(result.chart).toBeUndefined();
	});

	it('erreur : celles de `.ajustement` (longueurs différentes), sans dessin', () => {
		const result = runInput(session({}), '.ajustement 1 ; 2 ; 3 : 4 ; 5');

		expect(result.kind === 'commande' ? result.chart : undefined).toBeUndefined();
	});
});

// =============================================================================
// Glisser un point
// =============================================================================

describe('glisser un point', () => {
	const base = () => drawn(session({ L: X, M: Y }), '.ajustement L : M');

	it('nominal : le point le plus haut glissé vers le bas, r chute', () => {
		const scene = base();
		const start = startValues(scene);
		const before = draggedScatter(scene, start);

		const moved = movePoint(scene, start, 7, 8, 3);
		const after = draggedScatter(scene, moved);

		expect(rOf(before.lines)).toBeGreaterThan(0.95);
		expect(rOf(after.lines)).toBeLessThan(0.8);
		expect(after.scene.points[7]).toEqual({ x: 8, y: 3 });
		// G et la droite suivent
		expect(after.scene.mean?.y).toBeCloseTo((2 + 4 + 5 + 7 + 9 + 10 + 12 + 3) / 8, 9);
		expect(after.lines[0]).toMatch(/^Droite des moindres carrés : y = /);
		expect(after.lines[1]).toBe('Point moyen : G(4,5 ; 6,5)');
	});

	it('les valeurs de la ligne ne changent pas, « Revenir » = les valeurs de départ', () => {
		const scene = base();
		const start = startValues(scene);
		const moved = movePoint(scene, start, 0, 2, 9);

		expect(hasMoved(scene, start)).toBe(false);
		expect(hasMoved(scene, moved)).toBe(true);
		expect(scene.drag?.ys).toEqual(['2', '4', '5', '7', '9', '10', '12', '15']);
		expect(startValues(scene)).toEqual(start);
	});

	it('aimanté : des notes entières restent entières', () => {
		const scene = base();

		const moved = movePoint(scene, startValues(scene), 2, 3.4, 7.62);

		expect(moved.xs[2]).toBe('3');
		expect(moved.ys[2]).toBe('8');
	});

	it('aimanté : des valeurs au dixième tombent au dixième', () => {
		const scene = drawn(session({}), '.ajustement 1,5 ; 2 ; 3,5 ; 4 : 2,2 ; 3,1 ; 4,4 ; 5');

		const moved = movePoint(scene, startValues(scene), 0, 1.73, 2.68);

		expect(moved.xs[0]).toBe('1.7');
		expect(moved.ys[0]).toBe('2.7');
	});

	it('limite : un point tiré hors du cadre reste au bord', () => {
		const scene = base();

		const moved = movePoint(scene, startValues(scene), 0, -1000, 1000);

		expect(Number(moved.xs[0])).toBeGreaterThanOrEqual(scene.xMin);
		expect(Number(moved.ys[0])).toBeLessThanOrEqual(scene.yMax);
	});

	it('la droite reste dans le cadre', () => {
		const scene = base();
		const moved = movePoint(scene, startValues(scene), 0, scene.xMin, scene.yMax);

		const line = draggedScatter(scene, moved).scene.line!;

		for (const end of line) {
			expect(end.x).toBeGreaterThanOrEqual(scene.xMin - 1e-9);
			expect(end.x).toBeLessThanOrEqual(scene.xMax + 1e-9);
			expect(end.y).toBeGreaterThanOrEqual(scene.yMin - 1e-9);
			expect(end.y).toBeLessThanOrEqual(scene.yMax + 1e-9);
		}
	});

	it('limite : abscisses toutes égales, pas de droite, la phrase le dit, les points restent', () => {
		const scene = drawn(session({}), '.ajustement 1 ; 2 : 3 ; 5');

		const moved = movePoint(scene, startValues(scene), 1, 1, 6);
		const shown = draggedScatter(scene, moved);

		expect(shown.lines).toEqual([NO_LINE_TEXT]);
		expect(shown.scene.line).toBeNull();
		expect(shown.scene.points).toHaveLength(2);
	});

	it('au clavier : un cran, dix avec Maj', () => {
		const scene = base();
		const start = startValues(scene);

		expect(stepPoint(scene, start, 0, 'up').ys[0]).toBe('3');
		expect(stepPoint(scene, start, 0, 'right').xs[0]).toBe('2');
		expect(stepPoint(scene, start, 3, 'down', true).ys[3]).toBe(String(Math.max(-3, scene.yMin)));
	});

	it('une fraction (`1/3`) se glisse et se déplace au clavier', () => {
		const scene = drawn(session({}), '.ajustement 1/3 ; 2 ; 3 : 4 ; 5 ; 7');
		const start = startValues(scene);

		const stepped = stepPoint(scene, start, 0, 'right');
		const shown = draggedScatter(scene, stepped);

		// Un cran vers la droite, puis aimanté sur la grille (jamais `NaN`)
		const unit = scene.drag!.units.x;
		expect(Number(stepped.xs[0])).toBeGreaterThan(1 / 3);
		expect(Number(stepped.xs[0])).toBeLessThanOrEqual(1 / 3 + unit + 1e-9);
		expect(
			Math.abs(Number(stepped.xs[0]) / unit - Math.round(Number(stepped.xs[0]) / unit))
		).toBeLessThan(1e-6);
		expect(shown.lines[0]).toMatch(/^Droite des moindres carrés/);
		expect(hasMoved(scene, start)).toBe(false);
		expect(writtenLine(scene, start)).toBe('.ajustement 1/3 ; 2 ; 3 : 4 ; 5 ; 7');
	});

	it('petites valeurs : jamais d’écriture `1e-7`, la ligne écrite se relit', () => {
		const s = session({});
		const scene = drawn(s, '.ajustement 0,0000001 ; 0,0000002 ; 0,0000004 : 1 ; 2 ; 4');
		const moved = movePoint(scene, startValues(scene), 0, 0.0000001, 1.5);

		expect(moved.xs.join(' ')).not.toMatch(/e/);
		expect(runInput(s, writtenLine(scene, moved)).kind).toBe('commande');
	});

	it('une valeur écrite autrement (`2,0`) ramenée sur elle-même n’a pas bougé', () => {
		const scene = drawn(session({}), '.ajustement 1 ; 2,0 ; 3 : 4 ; 5 ; 7');
		const back = movePoint(scene, startValues(scene), 1, 2, 5);

		expect(hasMoved(scene, back)).toBe(false);
	});

	it('le lecteur d’écran lit le point', () => {
		const scene = drawn(session({}), '.ajustement 1,5 ; 2 : -2,5 ; 3');

		expect(pointSpoken(startValues(scene), 0)).toBe('Point 1 : (1,5 ; −2,5)');
	});
});

// =============================================================================
// « Écrire »
// =============================================================================

describe('« Écrire »', () => {
	it('`.ajustement` avec les valeurs du dessin, en clair', () => {
		const scene = drawn(session({ L: X, M: Y }), '.ajustement L : M');
		const moved = movePoint(scene, startValues(scene), 7, 8, 3);

		expect(writtenLine(scene, moved)).toBe(
			'.ajustement 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 : 2 ; 4 ; 5 ; 7 ; 9 ; 10 ; 12 ; 3'
		);
	});

	it('virgule décimale et prévisions gardées ; la ligne écrite se joue', () => {
		const s = session({});
		const scene = drawn(s, '.ajustement 1,5 ; 2 ; 3,5 ; 4 : 2,2 ; 3,1 ; 4,4 ; 5 en x = 6');
		const moved = movePoint(scene, startValues(scene), 0, 1.5, 2.5);
		const line = writtenLine(scene, moved);

		expect(line).toBe('.ajustement 1,5 ; 2 ; 3,5 ; 4 : 2,5 ; 3,1 ; 4,4 ; 5 en x = 6');
		const replayed = runInput(s, line);
		expect(replayed.kind).toBe('commande');
		if (replayed.kind === 'commande') {
			expect(replayed.output).toContain('Pour x = 6');
			// Le dessin de la ligne écrite part des valeurs écrites
			expect((replayed.chart as ScatterScene).drag?.ys[0]).toBe('2.5');
		}
	});

	it('le r écrit sous le dessin est celui de la ligne écrite', () => {
		const s = session({ L: X, M: Y });
		const scene = drawn(s, '.ajustement L : M');
		const moved = movePoint(scene, startValues(scene), 7, 8, 3);
		const replayed = runInput(s, writtenLine(scene, moved));

		expect(replayed.kind).toBe('commande');
		if (replayed.kind !== 'commande') return;
		const r = draggedScatter(scene, moved).lines.find((l) => l.startsWith('Coefficient'))!;
		expect(replayed.output).toContain(r.replace('Coefficient de corrélation : ', ''));
	});

	it('scatterDragScene seule : null au-delà de 50 points', () => {
		const xs = Array.from({ length: 51 }, (_, i) => String(i));

		expect(scatterDragScene({ xs, ys: xs, predictions: [] })).toBeNull();
	});
});
