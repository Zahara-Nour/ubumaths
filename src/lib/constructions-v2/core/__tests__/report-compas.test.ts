/**
 * G3 — report au compas : `point(A, longueur=distance(B, C), direction=D)
 * @euclide`. Le compas prend l'écartement [BC], se pique en A, trace un
 * arc qui coupe [AD) ; le point apparaît.
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import type { SubStep } from '../choreographies/types';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isArcByAngles } from '#lib/geometry-core/types/elements.ts';

function load(lines: string[]): { exec: ConstructionExecutor; steps: SubStep[] } {
	const exec = new ConstructionExecutor();
	exec.load(lines.join('\n'));
	expect(exec.loadError).toBeNull();
	const steps = exec.plan.flatMap((e) => (e.subStep ? [e.subStep] : []));
	return { exec, steps };
}

function figureId(exec: ConstructionExecutor, name: string): string {
	const id = exec.symbols.get(name)?.figureId;
	if (!id) throw new Error(`symbole ${name} introuvable`);
	return id;
}

describe('point(A, longueur=distance(B, C), direction=D) @euclide', () => {
	const script = [
		'A = point(0, 0)',
		'B = point(1, 3)',
		'C = point(5, 6)',
		'D = point(9, 0)',
		'E = point(A, longueur=distance(B, C), direction=D) @euclide'
	];

	it('trois sous-étapes : mesure sur [BC], arc en A, point', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual(['compass-measure', 'compass-draw', 'point-fade-in']);
	});

	it('le compas se pique en B, mine sur C (ouverture BC = 5)', () => {
		const { steps } = load(script);
		const m = steps[0];
		expect(m.instrument).toBe('compass');
		expect(m.instrumentTarget?.x).toBeCloseTo(1);
		expect(m.instrumentTarget?.y).toBeCloseTo(3);
		expect(m.instrumentTarget?.rotation).toBeCloseTo((Math.atan2(3, 4) * 180) / Math.PI);
		expect(m.compassRadius).toBeCloseTo(5);
	});

	it('piqué en A, même ouverture, arc centré sur [AD)', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		const d = steps[1];
		expect(d.instrument).toBe('compass');
		expect(d.instrumentTarget?.x).toBeCloseTo(0);
		expect(d.instrumentTarget?.y).toBeCloseTo(0);
		expect(d.compassRadius).toBeCloseTo(5);
		expect(d.animateDrawableIds).toHaveLength(1);
		const arc = exec.figure.getElementById(d.animateDrawableIds[0]);
		if (!arc || !isArcByAngles(arc)) throw new Error('pas un arc');
		// L'arc commence avant la direction de [AD) (0°) et finit après
		expect(d.instrumentTarget?.rotation ?? 0).toBeLessThan(0);
		expect(d.geometricDistance).toBeGreaterThan(0);
	});

	it('E apparaît à la dernière sous-étape, à 5 de A sur [AD)', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		const E = figureId(exec, 'E');
		expect(steps[2].animatePointIds).toEqual([E]);
		const p = exec.figure.getPosition(E);
		expect(p ? geoToNumber(p.x) : NaN).toBeCloseTo(5);
		expect(p ? geoToNumber(p.y) : NaN).toBeCloseTo(0);
	});

	it('consignes', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On prend l’écartement BC au compas',
			'Pointe en A, même écartement, on trace un arc qui coupe [AD)',
			'L’arc coupe [AD) en E'
		]);
	});

	it('l’arc est une trace de compas (visible en @complet)', () => {
		const lines = [
			...script.slice(0, 4),
			'E = point(A, longueur=distance(B, C), direction=D) @euclide @complet'
		];
		const { exec, steps } = load(lines);
		exec.executeAll();
		exec.step();
		const arcId = steps[1].animateDrawableIds[0];
		expect(exec.lastChoreographyResult?.produced.traceTags?.get(arcId)).toBe('arc');
		expect(exec.figure.getElementById(arcId)?.visible).not.toBe(false);
	});
});

describe('G3 — B ou C confondu avec A (carré)', () => {
	it('point(A, longueur=distance(A, B), direction=E) : compas piqué en A, mesure jusqu’à B', () => {
		const { exec, steps } = load([
			'A = point(0, 0)',
			'B = point(4, 0)',
			'E = point(0, 7)',
			'D = point(A, longueur=distance(A, B), direction=E) @euclide'
		]);
		expect(steps.map((s) => s.kind)).toEqual(['compass-measure', 'compass-draw', 'point-fade-in']);
		expect(steps[0].instrumentTarget).toEqual({ x: 0, y: 0, rotation: 0 });
		expect(steps[0].compassRadius).toBeCloseTo(4);
		expect(steps[1].instrumentTarget?.x).toBeCloseTo(0);
		expect(steps[1].instrumentTarget?.y).toBeCloseTo(0);
		exec.executeAll();
		const p = exec.figure.getPosition(figureId(exec, 'D'));
		expect(p ? geoToNumber(p.y) : NaN).toBeCloseTo(4);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On prend l’écartement AB au compas',
			'Pointe en A, même écartement, on trace un arc qui coupe [AE)',
			'L’arc coupe [AE) en D'
		]);
	});
});

describe('G3 — formes hors voie et erreurs', () => {
	it('point(A, longueur=5, direction=D) @euclide : pas de voie, sans erreur', () => {
		const exec = new ConstructionExecutor();
		exec.load(
			['A = point(0, 0)', 'D = point(9, 0)', 'E = point(A, longueur=5, direction=D) @euclide'].join(
				'\n'
			)
		);
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
	});

	it('B et C confondus : erreur claire', () => {
		const exec = new ConstructionExecutor();
		exec.load(
			[
				'A = point(0, 0)',
				'B = point(1, 1)',
				'C = point(1, 1)',
				'D = point(9, 0)',
				'E = point(A, longueur=distance(B, C), direction=D) @euclide'
			].join('\n')
		);
		expect(exec.loadError?.message).toMatch(/B et C sont confondus/);
	});
});

describe('G3 — point déclaré caché (premier arc d’un croisement)', () => {
	const script = [
		'A = point(0, 0)',
		'B = point(1, 3)',
		'C = point(5, 6)',
		'D = point(9, 0)',
		'E = point(A, longueur=distance(B, C), direction=D, visible=faux) @euclide +arcs'
	];

	it('deux sous-étapes : mesure et arc, pas de point marqué', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual(['compass-measure', 'compass-draw']);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On prend l’écartement BC au compas',
			'Pointe en A, même écartement, on trace un arc qui coupe [AD)'
		]);
	});

	it('le point reste caché, l’arc reste (+arcs)', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		expect(exec.figure.getElementById(figureId(exec, 'E'))?.visible).toBe(false);
		const arcId = steps[1].animateDrawableIds[0];
		expect(exec.figure.getElementById(arcId)?.visible).not.toBe(false);
	});
});
