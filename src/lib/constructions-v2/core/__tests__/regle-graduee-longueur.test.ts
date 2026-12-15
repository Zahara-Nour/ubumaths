/**
 * G1 — règle graduée : `segment(A, longueur=L, direction=B) @mesure` et
 * `point(A, longueur=L, direction=B) @mesure`. La règle se pose, son 0 sur
 * A, le long de la direction ; le crayon va à la graduation L ; le point
 * apparaît ; (segment) le trait se trace.
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import type { SubStep } from '../choreographies/types';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { isSegment } from '#lib/geometry-core/types/elements.ts';

function load(lines: string[]): { exec: ConstructionExecutor; steps: SubStep[] } {
	const exec = new ConstructionExecutor();
	exec.load(lines.join('\n'));
	expect(exec.loadError).toBeNull();
	const steps = exec.plan.flatMap((e) => (e.subStep ? [e.subStep] : []));
	return { exec, steps };
}

function loadError(lines: string[]): string | undefined {
	const exec = new ConstructionExecutor();
	exec.load(lines.join('\n'));
	return exec.loadError?.message;
}

function figureId(exec: ConstructionExecutor, name: string): string {
	const id = exec.symbols.get(name)?.figureId;
	if (!id) throw new Error(`symbole ${name} introuvable`);
	return id;
}

describe('segment(A, longueur=5, direction=B) @mesure', () => {
	const script = [
		'A = point(1, 2)',
		'B = point(9, 2)',
		's = segment(A, longueur=5, direction=B) @mesure'
	];

	it('quatre sous-étapes : règle, crayon, point, trait', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'instrument-move',
			'point-fade-in',
			'ruler-trace'
		]);
	});

	it('la règle se pose, son 0 sur A, le long de [AB)', () => {
		const { steps } = load(script);
		expect(steps[0].instrument).toBe('ruler');
		expect(steps[0].instrumentTarget).toEqual({ x: 1, y: 2, rotation: 0 });
	});

	it('le crayon va à la graduation 5, la règle reste', () => {
		const { steps } = load(script);
		expect(steps[1].instrument).toBe('pencil');
		expect(steps[1].secondaryInstrument).toBe('ruler');
		expect(steps[1].instrumentTarget?.x).toBeCloseTo(6);
		expect(steps[1].instrumentTarget?.y).toBeCloseTo(2);
	});

	it('l’extrémité apparaît, puis le segment se trace à la règle', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		const s = exec.figure.getElementById(figureId(exec, 's'));
		if (!s || !isSegment(s)) throw new Error('pas un segment');
		expect(steps[2].animatePointIds).toEqual([s.endId]);
		expect(steps[3].instrument).toBe('ruler');
		expect(steps[3].secondaryInstrument).toBe('pencil');
		expect(steps[3].animateDrawableIds).toEqual([s.id]);
		expect(steps[3].geometricDistance).toBeCloseTo(5);
		// Avant sa sous-étape, rien n'est animé du segment
		expect(steps[0].animateDrawableIds).toEqual([]);
		expect(steps[1].animateDrawableIds).toEqual([]);
	});

	it('consignes, avec les noms du script', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On place le 0 de la règle sur A',
			'On marque la graduation 5 cm',
			'Ce point est à 5 cm de A',
			'On trace le segment à la règle'
		]);
	});

	it('segment et extrémité visibles en fin de lecture, au bon endroit', () => {
		const { exec } = load(script);
		exec.executeAll();
		exec.step();
		const s = exec.figure.getElementById(figureId(exec, 's'));
		if (!s || !isSegment(s)) throw new Error('pas un segment');
		expect(s.visible).not.toBe(false);
		expect(exec.figure.getElementById(s.endId)?.visible).not.toBe(false);
		const end = exec.figure.getPosition(s.endId);
		expect(end ? geoToNumber(end.x) : NaN).toBeCloseTo(6);
	});

	it('direction vers la gauche : la règle tourne de 180°, son 0 toujours sur A', () => {
		const { steps } = load([
			'A = point(1, 2)',
			'B = point(-5, 2)',
			's = segment(A, longueur=5, direction=B) @mesure'
		]);
		expect(steps[0].instrumentTarget?.x).toBeCloseTo(1);
		expect(Math.abs(steps[0].instrumentTarget?.rotation ?? 0)).toBeCloseTo(180);
		expect(steps[1].instrumentTarget?.x).toBeCloseTo(-4);
	});

	it('longueur non entière : lue au millimètre, écrite à la française', () => {
		const { steps } = load([
			'A = point(0, 0)',
			'B = point(0, 9)',
			's = segment(A, longueur=3.5, direction=B) @mesure'
		]);
		expect(steps[0].instrumentTarget?.rotation).toBeCloseTo(90);
		expect(steps[1].instruction).toBe('On marque la graduation 3,5 cm');
		expect(steps[2].instruction).toBe('Ce point est à 3,5 cm de A');
	});

	it('forme angle= : même geste', () => {
		const { steps } = load(['A = point(0, 0)', 's = segment(A, longueur=4, angle=30) @mesure']);
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'instrument-move',
			'point-fade-in',
			'ruler-trace'
		]);
		expect(steps[0].instrumentTarget?.rotation).toBeCloseTo(30);
	});
});

describe('point(A, longueur=L, direction=B) @mesure', () => {
	const script = [
		'A = point(0, 0)',
		'B = point(8, 0)',
		'M = point(A, longueur=6, direction=B) @mesure'
	];

	it('trois sous-étapes, sans trait', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'instrument-move',
			'point-fade-in'
		]);
	});

	it('M apparaît à la dernière sous-étape, nommé dans la consigne', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		expect(steps[2].animatePointIds).toEqual([figureId(exec, 'M')]);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On place le 0 de la règle sur A',
			'On marque la graduation 6 cm',
			'M est à 6 cm de A'
		]);
	});

	it('M caché avant sa sous-étape', () => {
		const { exec } = load(script);
		exec.step(); // A
		exec.step(); // B
		exec.step(); // règle
		expect(exec.figure.getElementById(figureId(exec, 'M'))?.visible).toBe(false);
	});
});

describe('G1 — limites et formes hors voie', () => {
	it('longueur plus grande que la règle : erreur claire', () => {
		expect(
			loadError([
				'A = point(0, 0)',
				'B = point(1, 0)',
				's = segment(A, longueur=16, direction=B) @mesure'
			])
		).toMatch(/16 cm : trop long pour la règle de 15 cm/);
	});

	it('15 cm : accepté', () => {
		expect(
			loadError([
				'A = point(0, 0)',
				'B = point(1, 0)',
				's = segment(A, longueur=15, direction=B) @mesure'
			])
		).toBeUndefined();
	});

	it('longueur nulle : erreur claire', () => {
		expect(
			loadError([
				'A = point(0, 0)',
				'B = point(1, 0)',
				'M = point(A, longueur=0, direction=B) @mesure'
			])
		).toMatch(/longueur nulle/);
	});

	it('segment(A, B) @mesure : pas de voie, tracé ordinaire, sans erreur', () => {
		const exec = new ConstructionExecutor();
		exec.load(['A = point(0, 0)', 'B = point(4, 0)', 's = segment(A, B) @mesure'].join('\n'));
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
		exec.executeAll();
		exec.step();
		expect(exec.figure.getElementById(figureId(exec, 's'))?.visible).not.toBe(false);
	});

	it('point(x, y) @mesure : pas de voie, sans erreur', () => {
		const exec = new ConstructionExecutor();
		exec.load(['M = point(2, 3) @mesure'].join('\n'));
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
	});
});
