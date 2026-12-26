/**
 * D28 — polygones et vecteurs tracés à la règle (phase 0 de
 * `docs/wip/ecarts-constructions-2-progress.md`).
 *
 * - `polygone(A, B, C, D)` : un pas de frise par côté (AB, BC, CD, DA), règle
 *   + crayon, chacun à la vitesse d'un `segment` ; un côté déjà tracé par un
 *   segment visible entre ces deux points est sauté ; le polygone est entier
 *   et visible à la fin du dernier côté.
 * - `vecteur(A, B)` : tracé comme le segment [AB], la pointe à l'arrivée.
 * - Courbes, textes, angles : inchangés (un pas, sans instrument).
 */

import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import { runDsl } from '#lib/geometry-core/dsl/index.ts';
import {
	MIN_STEP_DURATION,
	MAX_STEP_DURATION,
	MS_PER_PIXEL,
	PIXELS_PER_UNIT
} from '../../constants';

const POINTS = ['A = point(0, 0)', 'B = point(4, 0)', 'C = point(4, 3)', 'D = point(0, 3)'];

function load(lines: string[]): ConstructionExecutor {
	const exec = new ConstructionExecutor();
	exec.load(lines.join('\n'));
	expect(exec.loadError).toBeNull();
	return exec;
}

function idOf(exec: ConstructionExecutor, name: string): string {
	const id = exec.symbols.get(name)?.figureId;
	if (!id) throw new Error(`${name} absent`);
	return id;
}

/** Durée de tracé attendue d'un trait de longueur `len` (même règle que `segment`). */
function expectedDrawMs(len: number): number {
	return Math.max(
		MIN_STEP_DURATION,
		Math.min(MAX_STEP_DURATION, Math.round(len * PIXELS_PER_UNIT * MS_PER_PIXEL))
	);
}

/** Durée de la phase de tracé du pas courant. */
function drawMs(exec: ConstructionExecutor): number {
	const total = exec.stepDurations[exec.currentStepIndex];
	return Math.round((exec.drawPhaseEnd - exec.drawPhaseStart) * total);
}

describe('D28 — polygone tracé côté par côté', () => {
	it('polygone(A, B, C, D) : 4 pas, règle et crayon sur AB, BC, CD, DA', () => {
		const exec = load([...POINTS, 'p = polygone(A, B, C, D)']);
		expect(exec.totalSteps).toBe(4 + 4);
		for (let i = 0; i < 4; i++) exec.step();
		const expected = [
			{ x: 0, y: 0, rotation: 0, len: 4 },
			{ x: 4, y: 0, rotation: 90, len: 3 },
			{ x: 4, y: 3, rotation: 180, len: 4 },
			{ x: 0, y: 3, rotation: -90, len: 3 }
		];
		for (const side of expected) {
			exec.step();
			expect(exec.autoInstruments.has('ruler')).toBe(true);
			expect(exec.autoInstruments.has('pencil')).toBe(true);
			const ruler = exec.instrumentStates.get('ruler')!;
			expect(ruler.x).toBeCloseTo(side.x);
			expect(ruler.y).toBeCloseTo(side.y);
			expect(ruler.rotation).toBeCloseTo(side.rotation);
			// Même vitesse qu'un segment de cette longueur
			expect(Math.abs(drawMs(exec) - expectedDrawMs(side.len))).toBeLessThanOrEqual(2);
			expect(exec.lastStepNewElementIds.length).toBeGreaterThan(0);
		}
	});

	it('polygone caché pendant les premiers côtés, entier et visible au dernier', () => {
		const exec = load([...POINTS, 'p = polygone(A, B, C, D)']);
		for (let i = 0; i < 4; i++) exec.step();
		for (let k = 0; k < 3; k++) {
			exec.step();
			const p = idOf(exec, 'p');
			expect(exec.figure.getElementById(p)?.visible).toBe(false);
		}
		exec.step(); // DA : dernier côté
		const p = idOf(exec, 'p');
		expect(exec.figure.getElementById(p)?.visible).not.toBe(false);
		// La toile le masque jusqu'à la fin du tracé du côté (animatingIds)
		expect(exec.lastStepNewElementIds).toContain(p);
		// Fin de lecture : seul le polygone reste, les traits d'appui disparaissent
		exec.step();
		const visibleSegments = exec.figure
			.getAllElements()
			.filter((el) => el.type === 'segment' && el.visible !== false);
		expect(visibleSegments).toHaveLength(0);
		expect(exec.figure.getElementById(p)?.visible).not.toBe(false);
	});

	it('style du polygone gardé à la fin (couleur, remplissage)', () => {
		const script = [...POINTS, 'p = polygone(A, B, C, D, couleur="rouge", remplissage="bleu")'];
		const exec = load(script);
		exec.executeAll();
		const reference = runDsl(script.join('\n'));
		const refId = reference.symbols.get('p')?.figureId;
		const p = exec.figure.getElementById(idOf(exec, 'p'));
		expect(p?.style).toEqual(reference.figure.getElementById(refId!)?.style);
		expect(p?.visible).not.toBe(false);
	});

	it('côté déjà tracé par un segment visible : sauté', () => {
		const exec = load([...POINTS.slice(0, 3), 's = segment(B, A)', 't = polygone(A, B, C)']);
		// 3 points + 1 segment + 2 côtés (BC, CA)
		expect(exec.totalSteps).toBe(3 + 1 + 2);
		for (let i = 0; i < 5; i++) exec.step();
		const ruler = exec.instrumentStates.get('ruler')!;
		expect(ruler.x).toBeCloseTo(4); // BC part de B
		expect(ruler.y).toBeCloseTo(0);
	});

	it('segment caché entre deux sommets : le côté est tracé quand même', () => {
		const exec = load([
			...POINTS.slice(0, 3),
			's = segment(A, B, visible=faux)',
			't = polygone(A, B, C)'
		]);
		expect(exec.totalSteps).toBe(3 + 1 + 3);
	});

	it('seekTo en arrière puis en avant : même état qu’une lecture pas à pas', () => {
		const script = [...POINTS, 'p = polygone(A, B, C, D)', 'E = point(6, 6)'];
		const ref = load(script);
		const states: string[] = [];
		while (ref.step()) {
			states.push(
				JSON.stringify({
					visible: ref.figure.getAllElements().map((el) => [el.id, el.visible !== false]),
					animating: ref.lastStepNewElementIds,
					auto: [...ref.autoInstruments]
				})
			);
		}
		const exec = load(script);
		for (const target of [6, 2, 7, 5, 8]) {
			exec.seekTo(target);
			expect(
				JSON.stringify({
					visible: exec.figure.getAllElements().map((el) => [el.id, el.visible !== false]),
					animating: exec.lastStepNewElementIds,
					auto: [...exec.autoInstruments]
				})
			).toBe(states[target]);
		}
	});

	it('sommet(p, 3) marche toujours après le tracé', () => {
		const exec = load([...POINTS, 'p = polygone(A, B, C, D)', 'S = sommet(p, 3)']);
		exec.executeAll();
		const S = exec.figure.getPosition(idOf(exec, 'S'));
		expect(S).toBeDefined();
	});

	it("carre(A, B) : la marque d'angle droit attend la fin du dernier côté", () => {
		const exec = load(['A = point(0, 0)', 'B = point(4, 0)', 'q = carre(A, B)']);
		exec.step();
		exec.step();
		const marks = () =>
			exec.figure.getAllElements().filter((el) => el.type === 'angle' && el.visible !== false);
		const total = exec.totalSteps;
		// Premiers côtés : ni polygone ni marque
		while (exec.currentStepIndex < total - 2) {
			exec.step();
			expect(marks()).toHaveLength(0);
		}
		exec.step(); // dernier côté : marque révélée avec le polygone, masquée par la toile pendant le tracé
		const visibleMarks = marks();
		expect(visibleMarks.length).toBeGreaterThan(0);
		for (const m of visibleMarks) expect(exec.lastStepNewElementIds).toContain(m.id);
	});
});

describe('D28 — vecteur tracé à la règle', () => {
	it('vecteur(A, B) : un pas, règle + crayon, tracé à la vitesse d’un segment', () => {
		const exec = load([...POINTS.slice(0, 2), 'u = vecteur(A, B)']);
		expect(exec.totalSteps).toBe(3);
		exec.step();
		exec.step();
		exec.step();
		const u = idOf(exec, 'u');
		expect(exec.lastStepNewElementIds).toEqual([u]);
		expect(exec.autoInstruments.has('ruler')).toBe(true);
		expect(exec.autoInstruments.has('pencil')).toBe(true);
		const ruler = exec.instrumentStates.get('ruler')!;
		expect(ruler.x).toBeCloseTo(0);
		expect(ruler.rotation).toBeCloseTo(0);
		expect(Math.abs(drawMs(exec) - expectedDrawMs(4))).toBeLessThanOrEqual(2);
		// Crayon posé au bout du trait (en B) à la fin du geste
		expect(exec.instrumentEndPoses.get('pencil')?.x).toBeCloseTo(4);
	});
});

describe('D28 — le reste inchangé', () => {
	for (const line of ['f = courbe("y = x^2")', 'texte(1, 1, "abc")', 'al = angle(B, A, D)']) {
		it(`${line} : un pas, sans règle`, () => {
			const exec = load([...POINTS, line]);
			expect(exec.totalSteps).toBe(5);
			exec.executeAll();
			expect(exec.autoInstruments.has('ruler')).toBe(false);
		});
	}
});
