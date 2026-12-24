/**
 * Tableur — ECARTYPE ne calcule la moyenne qu'une fois (écart T57).
 *
 * Recopiée ou recalculée dans chaque carré, la moyenne coûtait n² (750 ms à chaque
 * saisie pour 200 cases). On COMPTE les calculs et la taille de l'arbre rendu, au
 * lieu de chronométrer : une durée dépend de la charge de la machine (446 ms en CI
 * pour un plafond de 400 ms).
 */

import { beforeEach, describe, expect, it, vi } from 'vitest';
import { evaluate } from '#lib/mathAST/eval/evaluate.ts';
import { computeFunction, type ArgumentValue } from '../grid-functions';
import { astOf } from '../parse';

// Espion sur le vrai module : les calculs restent les vrais
vi.mock('#lib/mathAST/eval/evaluate.ts', { spy: true });

/** 1/7, 2/7, …, n/7. */
function sevenths(n: number): ArgumentValue[] {
	return Array.from({ length: n }, (_, i) => {
		const node = astOf(`${i + 1}/7`, 'text');
		if (node === null) throw new Error(`${i + 1}/7 ne se lit pas`);
		return { node, value: (i + 1) / 7 };
	});
}

/** Le nombre de nœuds d'un arbre (un sous-arbre partagé compte à chaque passage, comme au calcul). */
function sizeOf(value: unknown): number {
	if (typeof value !== 'object' || value === null) return 0;
	const inside = Object.values(value).reduce((total: number, child) => total + sizeOf(child), 0);
	return 'type' in value ? inside + 1 : inside;
}

describe('ECARTYPE : la moyenne n’est calculée qu’une fois', () => {
	beforeEach(() => {
		vi.mocked(evaluate).mockClear();
	});

	for (const name of ['ECARTYPE', 'ECARTYPEP'] as const) {
		it(`${name} de 200 valeurs : un seul calcul, et un arbre qui grandit comme n`, () => {
			const small = computeFunction(name, sevenths(50), 'A1:A50');
			vi.mocked(evaluate).mockClear();
			const large = computeFunction(name, sevenths(200), 'A1:A200');

			expect(evaluate).toHaveBeenCalledTimes(1);
			if (!small.ok || !large.ok) throw new Error('un écart type était attendu');
			// Quatre fois plus de valeurs : ~4 fois plus de nœuds ; la moyenne recopiée
			// dans chaque carré en donnerait ~16 fois plus
			expect(sizeOf(large.node) / sizeOf(small.node)).toBeLessThan(5);
		});
	}
});
