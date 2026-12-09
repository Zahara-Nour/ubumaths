/**
 * `.centrer` et `.tirer` (chantier lois-post-bac, PR L3h ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot3.md` § 8, Q-L3-8 (c), Q-L3-9 (a)).
 *
 * - `.centrer L` crée la liste `Z` (ou le nom libre suivant) : z = (x − x̄) / σ ;
 *   `avec s` divise par s (n − 1). Le texte dit la moyenne et l'écart type.
 * - `.tirer L 5` crée une liste de 5 individus tirés sans remise ; `avec remise`
 *   pour l'autre. Graine dans la première ligne, comme `.échantillons`.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { isList } from '../types';

// =============================================================================
// Helpers
// =============================================================================

/** Moyenne 5, écart type σ = 2 tout rond */
const ROUND = '2 ; 4 ; 4 ; 4 ; 5 ; 5 ; 7 ; 9';

function session(lists: Record<string, string> = {}, seed = 42): CalcSession {
	const atelier = new Atelier();
	const all = {
		L: ROUND,
		C: 'fille ; garçon ; fille ; fille',
		...lists
	};
	for (const [name, definition] of Object.entries(all)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return { atelier, engine: new WebReplEngine(), seed: () => seed };
}

function screenless(s: CalcSession): CalcSession {
	Object.defineProperty(s.atelier, 'screen', { value: undefined });
	return s;
}

/** Le texte d'une ligne réussie */
function answer(s: CalcSession, input: string): string {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.output ?? '';
}

function refusal(input: string, lists: Record<string, string> = {}): string {
	const result = runInput(session(lists), input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

function definitionOf(s: CalcSession, name: string): string {
	const object = s.atelier.get(name);
	if (object === undefined || !isList(object)) throw new Error(`${name} n’est pas une liste`);
	return object.definition;
}

function valuesOf(s: CalcSession, name: string): readonly number[] {
	const object = s.atelier.get(name);
	if (object === undefined || !isList(object)) throw new Error(`${name} n’est pas une liste`);
	return object.values;
}

// =============================================================================
// .centrer
// =============================================================================

describe('.centrer L', () => {
	it('crée Z : z = (x − x̄) / σ, et dit la moyenne et l’écart type σ', () => {
		const s = session();
		const lines = answer(s, '.centrer L').split('\n');
		expect(lines[0]).toBe('L centrée réduite → Z : z = (x − x̄) / σ, au millième');
		expect(lines[1]).toBe('moyenne x̄ = 5 ; écart type σ = 2 (division par n)');
		expect(definitionOf(s, 'Z')).toBe('-1,5 ; -0,5 ; -0,5 ; -0,5 ; 0 ; 0 ; 1 ; 2');
	});

	it('avec s : division par n − 1, écrite ≈', () => {
		const s = session();
		const lines = answer(s, '.centrer L avec s').split('\n');
		expect(lines[0]).toBe('L centrée réduite → Z : z = (x − x̄) / s, au millième');
		// s² = 32 / 7
		expect(lines[1]).toBe('moyenne x̄ = 5 ; écart type s ≈ 2,138 (division par n − 1)');
		expect(valuesOf(s, 'Z')).toEqual([-1.403, -0.468, -0.468, -0.468, 0, 0, 0.935, 1.871]);
	});

	it('la liste centrée réduite a une moyenne nulle et un écart type 1 (au millième près)', () => {
		const s = session({ T: '12 ; 15 ; 9 ; 14 ; 1/3' });
		answer(s, '.centrer T');
		const z = valuesOf(s, 'Z');
		const mean = z.reduce((a, b) => a + b, 0) / z.length;
		const sigma = Math.sqrt(z.reduce((a, b) => a + (b - mean) ** 2, 0) / z.length);
		expect(Math.abs(mean)).toBeLessThan(0.002);
		expect(Math.abs(sigma - 1)).toBeLessThan(0.002);
	});

	it('Z déjà pris : le nom libre suivant', () => {
		const s = session({ Z: '1 ; 2' });
		expect(answer(s, '.centrer L').split('\n')[0]).toBe(
			'L centrée réduite → M : z = (x − x̄) / σ, au millième'
		);
		expect(definitionOf(s, 'Z')).toBe('1 ; 2');
	});

	it('une case vide garde sa ligne : Z reste appariée à L', () => {
		const s = session({ T: '2 ; ; 4 ; 4 ; 4 ; 5 ; 5 ; 7 ; 9' });
		answer(s, '.centrer T');
		expect(definitionOf(s, 'Z')).toBe('-1,5 ;  ; -0,5 ; -0,5 ; -0,5 ; 0 ; 0 ; 1 ; 2');
	});

	it('sans écran (pnpm math) : les valeurs de Z sous le texte', () => {
		const lines = answer(screenless(session()), '.centrer L').split('\n');
		expect(lines[2]).toBe('Z = −1,5 ; −0,5 ; −0,5 ; −0,5 ; 0 ; 0 ; 1 ; 2');
	});

	it('au catalogue, section statistiques', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'centrer');
		expect(entry?.section).toBe('statistiques');
	});
});

describe('.centrer : refus', () => {
	it('écart type nul', () => {
		expect(refusal('.centrer K', { K: '3 ; 3 ; 3' })).toBe(
			'Toutes les valeurs de K sont égales : son écart type est nul, on ne peut pas réduire.'
		);
	});

	it('avec s et une seule valeur', () => {
		expect(refusal('.centrer K avec s', { K: '3' })).toBe(
			's demande au moins deux valeurs (division par n − 1) : K n’en a qu’une.'
		);
	});

	it('une liste de mots', () => {
		expect(refusal('.centrer C')).toBe(
			'C contient des mots : centrer et réduire demande des nombres.'
		);
	});

	it('pas une liste', () => {
		expect(refusal('.centrer P')).toBe('« P » n’est pas une liste de l’atelier.');
	});

	it('mal écrite', () => {
		const usage = 'Écris la commande ainsi : .centrer L (écart type σ), ou .centrer L avec s.';
		expect(refusal('.centrer')).toBe(usage);
		expect(refusal('.centrer L avec t')).toBe(usage);
	});
});

// =============================================================================
// .tirer
// =============================================================================

describe('.tirer L 5', () => {
	const DISTINCT = { T: '1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 ; 9 ; 10' };

	it('5 individus sans remise : une nouvelle liste, la graine dans la première ligne', () => {
		const s = session(DISTINCT);
		const lines = answer(s, '.tirer T 5').split('\n');
		expect(lines[0]).toBe('5 individus tirés au hasard sans remise dans T (graine 42) → M');
		const drawn = valuesOf(s, 'M');
		expect(drawn).toHaveLength(5);
		expect(new Set(drawn).size).toBe(5);
		for (const value of drawn) expect(value).toBeGreaterThanOrEqual(1);
	});

	it('sans remise, autant que l’effectif : chaque individu une fois', () => {
		const s = session(DISTINCT);
		answer(s, '.tirer T 10');
		expect([...valuesOf(s, 'M')].sort((a, b) => a - b)).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
	});

	it('avec remise : plus que l’effectif, des individus repris', () => {
		const s = session({ T: '1 ; 2 ; 3' });
		const lines = answer(s, '.tirer T 30 avec remise').split('\n');
		expect(lines[0]).toBe('30 individus tirés au hasard avec remise dans T (graine 42) → M');
		const drawn = valuesOf(s, 'M');
		expect(drawn).toHaveLength(30);
		expect(new Set(drawn).size).toBeLessThan(30);
	});

	it('même graine, même tirage ; autre graine, autre tirage', () => {
		const run = (seed: number) => {
			const s = session(DISTINCT, seed);
			answer(s, '.tirer T 5');
			return definitionOf(s, 'M');
		};
		expect(run(42)).toBe(run(42));
		expect(run(42)).not.toBe(run(43));
	});

	it('les entrées telles que tapées : 1/3 reste 1/3', () => {
		const s = session({ T: '1/3' });
		answer(s, '.tirer T 1');
		expect(definitionOf(s, 'M')).toBe('1/3');
	});

	it('une liste de mots', () => {
		const s = session();
		expect(answer(s, '.tirer C 2').split('\n')[0]).toBe(
			'2 individus tirés au hasard sans remise dans C (graine 42) → M'
		);
		const drawn = definitionOf(s, 'M').split(' ; ');
		expect(drawn).toHaveLength(2);
		for (const word of drawn) expect(['fille', 'garçon']).toContain(word);
	});

	it('un seul individu : au singulier', () => {
		expect(answer(session(DISTINCT), '.tirer T 1').split('\n')[0]).toBe(
			'1 individu tiré au hasard sans remise dans T (graine 42) → M'
		);
	});

	it('sans écran (pnpm math) : les individus tirés sous le texte', () => {
		const lines = answer(screenless(session({ T: '7' })), '.tirer T 1').split('\n');
		expect(lines[1]).toBe('M = 7');
	});

	it('sans écran : les entrées telles que tapées, 1/3 et non 0,333', () => {
		const lines = answer(screenless(session({ T: '1/3' })), '.tirer T 1').split('\n');
		expect(lines[1]).toBe('M = 1/3');
	});

	it('au catalogue, section statistiques', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'tirer');
		expect(entry?.section).toBe('statistiques');
	});
});

describe('.tirer : refus', () => {
	it('sans remise, plus que l’effectif', () => {
		expect(refusal('.tirer K 5', { K: '1 ; 2 ; 3' })).toBe(
			'K n’a que 3 individus : on ne peut pas en tirer 5 sans remise. Tire-en au plus 3, ou écris .tirer K 5 avec remise.'
		);
	});

	it('plus de 200 individus', () => {
		expect(refusal('.tirer L 201 avec remise')).toBe(
			'Une liste ne peut pas dépasser 200 valeurs : tire au plus 200 individus.'
		);
	});

	it('une case vide : un individu manque', () => {
		expect(refusal('.tirer K 1', { K: '1 ; ; 3' })).toBe(
			"L'entrée n° 2 de K est vide ou illisible : il faut une entrée par individu, dans le même ordre que les autres listes."
		);
	});

	it('pas une liste', () => {
		expect(refusal('.tirer P 2')).toBe('« P » n’est pas une liste de l’atelier.');
	});

	it('mal écrite', () => {
		const usage = 'Écris la commande ainsi : .tirer L 5 (sans remise), ou .tirer L 5 avec remise.';
		expect(refusal('.tirer L')).toBe(usage);
		expect(refusal('.tirer L 0')).toBe(usage);
		expect(refusal('.tirer L 2,5')).toBe(usage);
		expect(refusal('.tirer L 2 avec')).toBe(usage);
	});
});
