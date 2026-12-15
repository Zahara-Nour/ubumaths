/**
 * G4 — rapporteur : `demidroite(O, A, angle=50) @mesure`. Rapporteur
 * centré en O, 0 sur [OA) ; crayon à la graduation 50 ; repère marqué ;
 * demi-droite tracée à la règle.
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import type { SubStep } from '../choreographies/types';
import { PROTRACTOR_RADIUS } from '../../constants';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';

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

/** Position numérique d'un élément de la figure. */
function position(exec: ConstructionExecutor, id: string): { x: number; y: number } {
	const p = exec.figure.getPosition(id);
	if (!p) throw new Error(`pas de position pour ${id}`);
	return { x: geoToNumber(p.x), y: geoToNumber(p.y) };
}

const deg = (d: number) => (d * Math.PI) / 180;

describe('demidroite(O, A, angle=50) @mesure', () => {
	const script = ['O = point(1, 1)', 'A = point(6, 1)', 'x = demidroite(O, A, angle=50) @mesure'];

	it('quatre sous-étapes : rapporteur, crayon, repère, règle', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'instrument-move',
			'point-fade-in',
			'ruler-trace'
		]);
	});

	it('rapporteur centré en O, 0 sur [OA)', () => {
		const { steps } = load(script);
		expect(steps[0].instrument).toBe('protractor');
		expect(steps[0].instrumentTarget).toEqual({ x: 1, y: 1, rotation: 0 });
	});

	it('crayon à la graduation 50, juste hors du rapporteur', () => {
		const { steps } = load(script);
		expect(steps[1].instrument).toBe('pencil');
		expect(steps[1].secondaryInstrument).toBe('protractor');
		const t = steps[1].instrumentTarget;
		const r = Math.hypot((t?.x ?? 0) - 1, (t?.y ?? 0) - 1);
		expect(r).toBeGreaterThan(PROTRACTOR_RADIUS);
		expect(Math.atan2((t?.y ?? 0) - 1, (t?.x ?? 0) - 1)).toBeCloseTo(deg(50));
	});

	it('le repère apparaît sur la demi-droite, puis la règle trace depuis O', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		expect(steps[2].animatePointIds).toHaveLength(1);
		const P = position(exec, steps[2].animatePointIds[0]);
		expect(Math.atan2(P.y - 1, P.x - 1)).toBeCloseTo(deg(50));
		const trace = steps[3];
		expect(trace.instrument).toBe('ruler');
		expect(trace.secondaryInstrument).toBe('pencil');
		expect(trace.instrumentTarget?.x).toBeCloseTo(1);
		expect(trace.instrumentTarget?.y).toBeCloseTo(1);
		expect(trace.instrumentTarget?.rotation).toBeCloseTo(50);
		expect(trace.animateDrawableIds).toHaveLength(1);
	});

	it('consignes', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On place le centre du rapporteur sur O, le 0 sur [OA)',
			'On repère la graduation 50°',
			'On marque un repère P en face de 50°',
			'Règle de O à P : on trace la demi-droite'
		]);
	});

	it('demi-droite cachée pendant le geste, visible à la fin', () => {
		const { exec } = load(script);
		exec.step(); // O
		exec.step(); // A
		exec.step(); // rapporteur
		expect(exec.figure.getElementById(figureId(exec, 'x'))?.visible).toBe(false);
		exec.executeAll();
		exec.step();
		expect(exec.figure.getElementById(figureId(exec, 'x'))?.visible).not.toBe(false);
	});

	it('angle négatif : rapporteur retourné, repère de l’autre côté', () => {
		const { exec, steps } = load([
			'O = point(0, 0)',
			'A = point(5, 0)',
			'x = demidroite(O, A, angle=-50) @mesure'
		]);
		expect(Math.abs(steps[0].instrumentTarget?.rotation ?? 0)).toBeCloseTo(180);
		exec.executeAll();
		const P = position(exec, steps[2].animatePointIds[0]);
		expect(Math.atan2(P.y, P.x)).toBeCloseTo(deg(-50));
		expect(steps[1].instruction).toBe('On repère la graduation 50°');
	});

	it('[OA) oblique : le 0 suit [OA)', () => {
		const { steps } = load([
			'O = point(0, 0)',
			'A = point(0, 5)',
			'x = demidroite(O, A, angle=30) @mesure'
		]);
		expect(steps[0].instrumentTarget?.rotation).toBeCloseTo(90);
		expect(steps[3].instrumentTarget?.rotation).toBeCloseTo(120);
	});

	it('180° : accepté (angle plat)', () => {
		expect(
			loadError(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=180) @mesure'])
		).toBeUndefined();
	});
});

describe('G4 — limites et formes hors voie', () => {
	it('angle de 0° : erreur claire', () => {
		expect(
			loadError(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=0) @mesure'])
		).toMatch(/0°/);
	});

	it('angle de plus de 180° : erreur claire', () => {
		expect(
			loadError(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=200) @mesure'])
		).toMatch(/200° : le rapporteur ne va que jusqu’à 180°/);
	});

	it('angle de moins de -180° : erreur claire', () => {
		expect(
			loadError(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=-190) @mesure'])
		).toMatch(/180°/);
	});

	it('angle de 360° : un tour complet, message à part (pas « écrivez angle=0 »)', () => {
		const message = loadError([
			'O = point(0, 0)',
			'A = point(5, 0)',
			'x = demidroite(O, A, angle=360) @mesure'
		]);
		expect(message).toMatch(/un tour complet/);
		expect(message).not.toMatch(/angle=0/);
	});

	it('demidroite(O, A) @mesure : pas de voie, tracé ordinaire, sans erreur', () => {
		const exec = new ConstructionExecutor();
		exec.load(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A) @mesure'].join('\n'));
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
	});

	it('sans décorateur : la forme neuve se trace comme une demi-droite', () => {
		const exec = new ConstructionExecutor();
		exec.load(['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=50)'].join('\n'));
		expect(exec.loadError).toBeNull();
		exec.executeAll();
		expect(exec.figure.getElementById(figureId(exec, 'x'))?.type).toBe('ray');
	});
});
