/**
 * G2 — compas ouvert sur la règle : `cercle(O, rayon=3) @mesure` et
 * `arc(O, rayon=3, debut=…, fin=…) @mesure`. La règle se pose à part
 * (sous le cercle) ; pointe du compas sur le 0, mine sur 3 ; compas piqué
 * en O ; tracé.
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import type { SubStep } from '../choreographies/types';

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

describe('cercle(O, rayon=3) @mesure', () => {
	const script = ['O = point(2, 1)', 'c = cercle(O, rayon=3) @mesure'];

	it('trois sous-étapes : règle à part, compas sur la règle, tracé en O', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'compass-measure',
			'compass-draw'
		]);
	});

	it('la règle se pose à l’horizontale, sous le cercle, hors de la figure', () => {
		const { steps } = load(script);
		const ruler = steps[0];
		expect(ruler.instrument).toBe('ruler');
		expect(ruler.instrumentTarget?.rotation).toBe(0);
		// Bord gradué sous le cercle (y < O.y − r), graduations 0 à 3 centrées sous O
		expect(ruler.instrumentTarget?.y ?? 0).toBeLessThan(1 - 3);
		expect(ruler.instrumentTarget?.x).toBeCloseTo(2 - 1.5);
	});

	it('pointe du compas sur le 0, mine sur la graduation 3, la règle reste', () => {
		const { steps } = load(script);
		const measure = steps[1];
		expect(measure.instrument).toBe('compass');
		expect(measure.secondaryInstrument).toBe('ruler');
		expect(measure.instrumentTarget?.x).toBeCloseTo(steps[0].instrumentTarget?.x ?? NaN);
		expect(measure.instrumentTarget?.y).toBeCloseTo(steps[0].instrumentTarget?.y ?? NaN);
		expect(measure.instrumentTarget?.rotation).toBe(0);
		expect(measure.compassRadius).toBeCloseTo(3);
	});

	it('compas piqué en O, même ouverture, trace le cercle', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		const draw = steps[2];
		expect(draw.instrument).toBe('compass');
		expect(draw.instrumentTarget).toEqual({ x: 2, y: 1, rotation: 0 });
		expect(draw.compassRadius).toBeCloseTo(3);
		expect(draw.animateDrawableIds).toEqual([figureId(exec, 'c')]);
		expect(draw.geometricDistance).toBeCloseTo(2 * Math.PI * 3);
	});

	it('consignes', () => {
		const { steps } = load(script);
		expect(steps.map((s) => s.instruction)).toEqual([
			'On pose la règle graduée à côté de la figure',
			'On ouvre le compas : pointe sur le 0, mine sur la graduation 3 cm',
			'Pointe en O, on trace le cercle de rayon 3 cm'
		]);
	});

	it('le cercle reste caché jusqu’à son tracé, visible à la fin', () => {
		const { exec } = load(script);
		exec.step(); // O
		exec.step(); // règle
		expect(exec.figure.getElementById(figureId(exec, 'c'))?.visible).toBe(false);
		exec.executeAll();
		exec.step();
		expect(exec.figure.getElementById(figureId(exec, 'c'))?.visible).not.toBe(false);
	});

	it('rayon non entier : 2,5 cm', () => {
		const { steps } = load(['O = point(0, 0)', 'c = cercle(O, rayon=2.5) @mesure']);
		expect(steps[1].instruction).toBe(
			'On ouvre le compas : pointe sur le 0, mine sur la graduation 2,5 cm'
		);
		expect(steps[1].compassRadius).toBeCloseTo(2.5);
	});
});

describe('arc(O, rayon=3, debut=…, fin=…) @mesure', () => {
	const script = ['O = point(0, 0)', 'a = arc(O, rayon=3, debut=20, fin=80) @mesure'];

	it('même geste ; le compas part de l’angle de début et balaie l’arc', () => {
		const { exec, steps } = load(script);
		exec.executeAll();
		expect(steps.map((s) => s.kind)).toEqual([
			'instrument-move',
			'compass-measure',
			'compass-draw'
		]);
		expect(steps[2].instrumentTarget?.rotation).toBeCloseTo(20);
		expect(steps[2].geometricDistance).toBeCloseTo((3 * 60 * Math.PI) / 180);
		expect(steps[2].animateDrawableIds).toEqual([figureId(exec, 'a')]);
		expect(steps[2].instruction).toBe('Pointe en O, on trace l’arc de rayon 3 cm');
	});
});

describe('arc « à l’envers » (debut > fin)', () => {
	it('le compas balaie l’arc tracé, dans le sens trigonométrique (300°, pas 60°)', () => {
		const { exec, steps } = load([
			'O = point(0, 0)',
			'a = arc(O, rayon=3, debut=80, fin=20) @mesure'
		]);
		exec.executeAll();
		expect(steps[2].instrumentTarget?.rotation).toBeCloseTo(80);
		expect(steps[2].geometricDistance).toBeCloseTo((3 * 300 * Math.PI) / 180);
	});
});

describe('G2 — limites et formes hors voie', () => {
	it('rayon négatif : erreur claire', () => {
		expect(loadError(['O = point(0, 0)', 'c = cercle(O, rayon=-3) @mesure'])).toMatch(
			/un rayon se prend positif/
		);
	});

	it('rayon plus grand que la règle : erreur claire', () => {
		expect(loadError(['O = point(0, 0)', 'c = cercle(O, rayon=17) @mesure'])).toMatch(
			/17 cm : trop grand pour la règle de 15 cm/
		);
	});

	it('cercle(O, passant=A) @mesure : pas de voie, tracé ordinaire, sans erreur', () => {
		const exec = new ConstructionExecutor();
		exec.load(
			['O = point(0, 0)', 'A = point(2, 0)', 'c = cercle(O, passant=A) @mesure'].join('\n')
		);
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
	});

	it('cercle(O, rayon=distance(A, B)) @mesure : rayon non numérique, pas de voie', () => {
		const exec = new ConstructionExecutor();
		exec.load(
			[
				'O = point(0, 0)',
				'A = point(2, 0)',
				'B = point(5, 0)',
				'c = cercle(O, rayon=distance(A, B)) @mesure'
			].join('\n')
		);
		expect(exec.loadError).toBeNull();
		expect(exec.plan.some((e) => e.subStep !== null)).toBe(false);
	});
});
