/**
 * `zone(...)` dans une construction animée (outil n° 120, décision 2 du
 * journal `outil-remplir-arcs-progress.md`) : la zone apparaît d'un coup, en
 * un pas, sans instrument ni tracé progressif, comme un remplissage.
 */
import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';

const OGIVE = [
	'A = point(-3, 0)',
	'B = point(3, 0)',
	`C = point(0, ${3 * Math.sqrt(3)})`,
	'gauche = arc(A, rayon=6, debut=0, fin=60)',
	'adroite = arc(B, rayon=6, debut=120, fin=180)'
];

describe('zone() dans une construction', () => {
	it('un pas, sans instrument, la zone visible dès ce pas', () => {
		const exec = new ConstructionExecutor();
		exec.load([...OGIVE, 'z = zone(A, B, gauche, C, adroite, remplissage="bleu")'].join('\n'));
		expect(exec.loadError).toBeNull();
		expect(exec.totalSteps).toBe(OGIVE.length + 1);
		for (let i = 0; i < OGIVE.length; i++) exec.step();
		exec.step();
		const id = exec.symbols.get('z')!.figureId!;
		// Pas d'animation de tracé : la zone n'est pas un « trait »
		expect(exec.lastStepNewElementIds).not.toContain(id);
		expect(exec.autoInstruments.has('ruler')).toBe(false);
		expect(exec.autoInstruments.has('compass')).toBe(false);
		const el = exec.figure.getElementById(id)!;
		expect(el.visible).toBe(true);
		expect(exec.figure.getZoneContour(id)).not.toBeNull();
	});
});
