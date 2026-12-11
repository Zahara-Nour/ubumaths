/**
 * D27 — `triangle_equilateral(A, B) @euclide` : construction au compas
 * (phase 0 de `docs/wip/ecarts-constructions-2-progress.md`).
 *
 * Compas écarté de A à B, arc autour de l'endroit où sera C, même arc depuis
 * B, C au croisement, puis [AB] (sauté s'il est déjà tracé), [AC], [BC] à la
 * règle. C du même côté que sans décorateur (rotation de +60° autour de A).
 * Visibilité finale comme la médiatrice.
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import type { GeoElement } from '#lib/geometry-core/types/elements.ts';
import { isArcByAngles, isPolygon } from '#lib/geometry-core/types/elements.ts';
import type { Figure } from '#lib/geometry-core/graph/figure.ts';
import type { ScalarParam } from '#lib/geometry-core/types/geo-value.ts';
import { isInfinityParam, isScalarRef } from '#lib/geometry-core/types/geo-value.ts';

const BASE = ['A = point(0, 0)', 'B = point(4, 0)'];

function load(lines: string[]): ConstructionExecutor {
	const exec = new ConstructionExecutor();
	exec.load(lines.join('\n'));
	return exec;
}

function idOf(exec: ConstructionExecutor, name: string): string {
	const id = exec.symbols.get(name)?.figureId;
	if (!id) throw new Error(`${name} absent`);
	return id;
}

function num(p: ScalarParam, fig: Figure): number {
	if (isInfinityParam(p)) return NaN;
	return isScalarRef(p) ? (fig.getScalarValue(p.scalarRef) ?? NaN) : geoToNumber(p);
}

/** Troisième sommet du triangle `t`. */
function thirdVertex(exec: ConstructionExecutor): string {
	const t = exec.figure.getElementById(idOf(exec, 't'));
	if (!t || !isPolygon(t)) throw new Error('t n’est pas un polygone');
	return t.dependsOn[2];
}

function position(exec: ConstructionExecutor, id: string): { x: number; y: number } {
	const p = exec.figure.getPosition(id)!;
	return { x: geoToNumber(p.x), y: geoToNumber(p.y) };
}

function instructions(exec: ConstructionExecutor): (string | undefined)[] {
	return exec.plan.filter((e) => e.subStep).map((e) => e.subStep!.instruction);
}

function arcs(exec: ConstructionExecutor): GeoElement[] {
	return exec.figure.getAllElements().filter(isArcByAngles);
}

describe('D27 — triangle_equilateral @euclide : déroulé', () => {
	it('se charge sans erreur : 7 sous-étapes (compas, 2 arcs, C, 3 côtés)', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide']);
		expect(exec.loadError).toBeNull();
		expect(exec.totalSteps).toBe(2 + 7);
		expect(exec.plan.slice(2).map((e) => e.subStep?.kind)).toEqual([
			'compass-measure',
			'compass-draw',
			'compass-draw',
			'point-fade-in',
			'ruler-trace',
			'ruler-trace',
			'ruler-trace'
		]);
	});

	it('consignes : écartement, deux arcs, croisement en C, puis les côtés', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide']);
		expect(instructions(exec)).toEqual([
			"On prend l'écartement AB au compas",
			'Pointe en A, on trace un arc de rayon AB',
			'Pointe en B, même écartement, on trace un arc',
			'Les deux arcs se coupent en C',
			'On trace [AB] à la règle',
			'On trace [AC] à la règle',
			'On trace [BC] à la règle'
		]);
	});

	it('[AB] déjà tracé : sauté, 6 sous-étapes', () => {
		const exec = load([...BASE, 's = segment(A, B)', 't = triangle_equilateral(A, B) @euclide']);
		expect(exec.loadError).toBeNull();
		expect(exec.totalSteps).toBe(3 + 6);
		expect(instructions(exec).slice(-2)).toEqual([
			'On trace [AC] à la règle',
			'On trace [BC] à la règle'
		]);
	});

	it('compas : ouvert de A à B (rayon AB), puis pointe en A, puis en B', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide']);
		const [measure, arcA, arcB] = exec.plan.slice(2, 5).map((e) => e.subStep!);
		expect(measure.instrumentTarget).toMatchObject({ x: 0, y: 0 });
		expect(measure.instrumentTarget!.rotation).toBeCloseTo(0);
		expect(measure.compassRadius).toBeCloseTo(4);
		expect(arcA.instrumentTarget).toMatchObject({ x: 0, y: 0 });
		expect(arcA.compassRadius).toBeCloseTo(4);
		expect(arcB.instrumentTarget).toMatchObject({ x: 4, y: 0 });
		expect(arcB.compassRadius).toBeCloseTo(4);
	});

	it('C du même côté que sans décorateur (rotation de +60° autour de A)', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide']);
		exec.executeAll();
		const C = position(exec, thirdVertex(exec));
		expect(C.x).toBeCloseTo(2);
		expect(C.y).toBeCloseTo(2 * Math.sqrt(3));

		const direct = load([...BASE, 't = triangle_equilateral(A, B)']);
		direct.executeAll();
		const Cd = position(direct, thirdVertex(direct));
		expect(C.x).toBeCloseTo(Cd.x);
		expect(C.y).toBeCloseTo(Cd.y);
	});

	it('les deux petits arcs passent exactement par C', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide']);
		exec.executeAll();
		const fig = exec.figure;
		const C = position(exec, thirdVertex(exec));
		const found = arcs(exec);
		expect(found).toHaveLength(2);
		for (const arc of found) {
			if (!isArcByAngles(arc)) continue;
			const O = position(exec, arc.centerId);
			const r = num(arc.radius, fig);
			const mid = (num(arc.startAngle, fig) + num(arc.endAngle, fig)) / 2;
			expect(O.x + r * Math.cos(mid)).toBeCloseTo(C.x);
			expect(O.y + r * Math.sin(mid)).toBeCloseTo(C.y);
		}
	});

	it('C reçoit la lettre de la consigne ; C′ si C est déjà pris', () => {
		const exec = load([...BASE, 'C = point(9, 9)', 't = triangle_equilateral(A, B) @euclide']);
		expect(instructions(exec)).toContain('Les deux arcs se coupent en C′');
		exec.executeAll();
		expect(exec.figure.getElementById(thirdVertex(exec))?.label).toBe('C′');
	});

	it('même résultat final : un polygone, `sommet(t, 3)` marche', () => {
		const exec = load([...BASE, 't = triangle_equilateral(A, B) @euclide', 'S = sommet(t, 3)']);
		expect(exec.loadError).toBeNull();
		exec.executeAll();
		const S = position(exec, idOf(exec, 'S'));
		expect(S.x).toBeCloseTo(2);
		expect(S.y).toBeCloseTo(2 * Math.sqrt(3));
		expect(isPolygon(exec.figure.getElementById(idOf(exec, 't'))!)).toBe(true);
	});
});

describe('D27 — triangle_equilateral @euclide : visibilité finale', () => {
	function finalState(visibility: string) {
		const exec = load([...BASE, `t = triangle_equilateral(A, B) @euclide ${visibility}`.trim()]);
		exec.executeAll();
		exec.step(); // visibilité en attente
		const fig = exec.figure;
		return {
			triangle: fig.getElementById(idOf(exec, 't'))?.visible !== false,
			C: fig.getElementById(thirdVertex(exec))?.visible !== false,
			arcs: arcs(exec).map((a) => ({ visible: a.visible !== false, dash: a.style?.dash })),
			segments: fig.getAllElements().filter((el) => el.type === 'segment' && el.visible !== false)
				.length
		};
	}

	it('défaut (@squelette) : triangle et C, arcs masqués', () => {
		const s = finalState('');
		expect(s.triangle).toBe(true);
		expect(s.C).toBe(true);
		expect(s.arcs.every((a) => !a.visible)).toBe(true);
		expect(s.segments).toBe(0);
	});

	it('@complet : arcs en pointillé', () => {
		const s = finalState('@complet');
		expect(s.triangle).toBe(true);
		expect(s.arcs.every((a) => a.visible && a.dash === 'dashed')).toBe(true);
	});

	it('@epure : triangle seul', () => {
		const s = finalState('@epure');
		expect(s.triangle).toBe(true);
		expect(s.C).toBe(false);
		expect(s.arcs.every((a) => !a.visible)).toBe(true);
		expect(s.segments).toBe(0);
	});
});

describe('D27 — hors du lot', () => {
	it('cercle(O, 3) @euclide reste une erreur', () => {
		const exec = load(['O = point(0, 0)', 'c = cercle(O, 3) @euclide']);
		// `cercle` a une voie `@mesure` (compas ouvert sur la règle), pas `@euclide`.
		expect(exec.loadError?.message).toMatch(/@euclide. non disponible pour .cercle/i);
	});
});
