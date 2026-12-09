import { describe, it, expect } from 'vitest';
import { ConstructionExecutor } from '../executor';
import { scriptWantsRepere } from '../repere';

describe('scriptWantsRepere', () => {
	it('sans @repere : pas de repère', () => {
		expect(scriptWantsRepere('A = point(0, 0)\nB = point(4, 0)\nsegment(A, B)')).toBe(false);
	});

	it('avec @repere en tête : repère demandé', () => {
		expect(scriptWantsRepere('@repere\nA = point(1, 2)')).toBe(true);
	});

	it('@repere plus loin dans le script compte aussi', () => {
		expect(scriptWantsRepere('A = point(1, 2)\n@pause(500)\n@repere')).toBe(true);
	});

	it("une autre directive n'en est pas une", () => {
		expect(scriptWantsRepere('@vitesse(2)\n@instruction("Trace")\nA = point(1, 2)')).toBe(false);
	});

	it('le mot dans un texte ne compte pas', () => {
		expect(scriptWantsRepere('@instruction("@repere")\nA = point(1, 2)')).toBe(false);
	});

	it('script invalide : pas de repère, sans exception', () => {
		expect(scriptWantsRepere('A = point(1,')).toBe(false);
	});
});

describe('@repere dans le lecteur', () => {
	it("la directive ne casse pas l'exécution et la figure est construite", () => {
		const executor = new ConstructionExecutor();
		executor.load('@repere\nA = point(1, 2)\nB = point(4, 0)\nsegment(A, B)');
		expect(executor.loadError).toBeNull();
		executor.executeAll();
		expect(executor.figure.size).toBeGreaterThanOrEqual(3);
	});
});
