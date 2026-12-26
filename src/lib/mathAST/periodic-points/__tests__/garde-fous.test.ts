/**
 * Garde-fous de la brique relevés par la revue de la PR 1 (ADR 0047) :
 * ce que l'ancien code du domaine et du solveur rendait doit rester rendu.
 */

import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser/index';
import { periodicExclusion } from '../../domain/factory';
import { commonPeriodicPoints } from '../../domain/periodic-families';
import { mergePeriodicFamilies } from '../../solve/periodic';
import type { PeriodicSolutionFamily } from '../../solve/types';

function family(bases: readonly string[], period: string): PeriodicSolutionFamily {
	const node = parseLatex(period);
	return {
		baseSolutions: bases.map((b) => ({ value: parseLatex(b), exact: true })),
		period: node,
		periodNumeric: period === '2\\pi' ? 2 * Math.PI : Math.PI / 200
	};
}

describe('periodic-points — garde-fous de la revue', () => {
	it('domaine : parties rationnelles différentes = aucun point commun, même sous une période très courte', () => {
		const short = periodicExclusion(parseLatex('\\frac{1}{2}'), parseLatex('\\frac{\\pi}{300}'));
		const long = periodicExclusion(parseLatex('\\frac{\\pi}{3}'), parseLatex('2\\pi'));

		expect(commonPeriodicPoints(short, long)).toBe('none');
	});

	it('solveur : pas de plafond de points, seule la borne du multiple commun', () => {
		const merged = mergePeriodicFamilies([
			family(['0', '\\frac{\\pi}{600}'], '\\frac{\\pi}{200}'),
			family(['\\frac{\\pi}{2}'], '2\\pi')
		]);

		expect(merged).not.toBeNull();
		expect(merged?.baseSolutions.length).toBe(50);
	});
});
