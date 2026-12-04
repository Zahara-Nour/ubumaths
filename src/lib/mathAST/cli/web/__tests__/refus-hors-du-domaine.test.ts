/**
 * V192 (PR C10c du chantier `registre-reference`, Q-C10c-2 (a)) : un calcul hors
 * de l'ensemble de définition est refusé d'une phrase, celle que disait la
 * grille de l'Atelier — au lieu de recopier l'expression (`ln(0)` → `ln(0)`).
 * Une seule réponse : Calcul et la grille disent la même chose.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/atelier/calcul.ts';

const LOG = 'Le logarithme n’est défini que pour un nombre strictement positif.';
const NOT_REAL = 'Le résultat n’est pas un nombre réel.';

function refusal(line: string): string {
	const result = new WebReplEngine().executeTyped(line);
	expect(result.success).toBe(false);
	return result.output;
}

describe('V192 : le registre refuse un calcul hors du domaine', () => {
	it.each([
		['ln(0)', LOG],
		['ln(-1)', LOG],
		['log(0)', LOG],
		['ln(1-1)', LOG],
		['sqrt(-1)', NOT_REAL],
		['sqrt(-4)+1', NOT_REAL],
		['(-8)^(1/2)', NOT_REAL],
		['arcsin(2)', 'arcsin n’est défini que pour un nombre entre -1 et 1.'],
		['arccos(-3)', 'arccos n’est défini que pour un nombre entre -1 et 1.'],
		['tan(\\pi/2)', 'tan n’est pas définie en cette valeur (division par zéro).']
	])('%s', (line, phrase) => {
		expect(refusal(line)).toBe(phrase);
	});

	it('Calcul de l’Atelier refuse aussi ln(0)', () => {
		const outcome = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, 'ln(0)');
		expect(outcome.kind).toBe('refus');
		if (outcome.kind === 'refus') expect(outcome.message).toBe(LOG);
	});

	it.each(['ln(2)', 'sqrt(2)', 'arcsin(1)', '100!', '(-1)^(1/3)', 'cos(1)'])(
		'%s reste un calcul',
		(line) => {
			expect(new WebReplEngine().executeTyped(line).success).toBe(true);
		}
	);

	// Les nombres complexes restent des calculs (revue de `defauts-calcul-grille`)
	// … même avec une racine d'un négatif : le `i` du résultat en fait un calcul de
	// complexes, quel que soit l'ordre (revue de C10c)
	it.each(['2i', '(1+i)^2', '(2+3i)(1-i)', 'sqrt(-1)*i', 'sqrt(-1)+i', '2i+sqrt(-1)'])(
		'%s : un nombre complexe, pas un refus',
		(line) => {
			expect(new WebReplEngine().executeTyped(line).success).toBe(true);
		}
	);

	it('une expression à lettres n’est pas refusée : ln(x)', () => {
		expect(new WebReplEngine().executeTyped('ln(x)').success).toBe(true);
	});
});
