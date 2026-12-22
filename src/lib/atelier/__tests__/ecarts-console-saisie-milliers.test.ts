/**
 * Lot d'écarts `console-saisie-milliers` (V353) : un nombre tapé avec des
 * espaces de milliers se lit comme un seul nombre (phase 0 validée par David
 * le 2026-12-22, journal `docs/wip/ecarts-console-saisie-milliers-progress.md`).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { ungroupNumbers } from '#lib/mathAST/digit-grouping.ts';
import { calcTextOf } from '../natural-input';
import { type CalcSession } from '../calcul';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of setup) runInput(s, line);
	return s;
}

/** La réponse, ses espaces fines écrites en espaces simples. */
function answer(line: string, setup: readonly string[] = []): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output.replaceAll('\u202f', ' ');
}

describe('V353 — un calcul', () => {
	it.each([
		['123 450 + 1', '123 451'],
		['1 000 000/4', '250 000'],
		['(123 450)', '123 450'],
		['2 345', '2345'],
		['2*(1 000 + 1)', '2002'],
		['0,123 456 + 1', '1,123 456'],
		['0,123 45 + 1', '1,123 45'],
		['12 345,5*2', '24 691']
	])('%s → %s', (line, expected) => {
		expect(answer(line)).toBe(expected);
	});

	it.each([
		['espace fine insécable (la réponse affichée)', '123\u202f450 + 1'],
		['espace insécable', '123\u00a0450 + 1'],
		['espace du LaTeX', '123\\,450 + 1']
	])('%s', (_, line) => {
		expect(answer(line)).toBe('123 451');
	});

	it('la ligne garde l’écriture tapée', () => {
		expect(runInput(atelier(), '123 450 + 1')).toMatchObject({ input: '123 450 + 1' });
	});

	it.each(['2 3', '12 34', '1 2345', '1 2 345', '12 345 6', '0,123 4', 'x^2 345'])(
		'%s : toujours refusé',
		(line) => {
			expect(answer(line)).toMatch(/écrit après un facteur/);
		}
	);
});

describe('V353 — le champ mathématique met le dernier groupe en fraction', () => {
	it('1 000 000/4', () => {
		const converted = calcTextOf('1\\,000\\,\\frac{000}{4}', []);
		expect(converted.ok && answer(converted.text)).toBe('250 000');
	});
	it('2 × 360/4 reste un produit', () => {
		const converted = calcTextOf('2\\,\\frac{360}{4}', []);
		expect(converted.ok && answer(converted.text)).toBe('180');
	});
});

describe('V353 — les commandes', () => {
	it.each([
		['.résoudre x + 1 000 = 2 500', '.résoudre x + 1000 = 2500'],
		['.évaluer x + 1 en x = 1 000', '.évaluer x + 1 en x = 1000'],
		['.intégrer x de 0 à 1 000', '.intégrer x de 0 à 1000'],
		['.stats 1 000 ; 2 000', '.stats 1000 ; 2000'],
		['.test p > 0,5 ; 580 sur 1 000', '.test p > 0,5 ; 580 sur 1000']
	])('%s', (typed, plain) => {
		expect(answer(plain)).not.toMatch(/REFUS|Erreur/);
		expect(answer(typed)).toBe(answer(plain));
	});

	// Revue : ces commandes se tapent aussi sans mots, un nombre après l'autre
	it.each([
		['.intégrer x 1 100', '.intégrer x de 1 à 100'],
		['.taylor x^2 2 100', '.taylor x^2 ordre 2 en 100'],
		['.taylor x^2 ordre 2 en 1 000', '.taylor x^2 ordre 2 en 1000'],
		['.équivalent 1 000 et 1000', '.équivalent 1000 et 1000']
	])('%s se lit %s', (typed, words) => {
		expect(answer(words)).not.toMatch(/REFUS|Erreur/);
		expect(answer(typed)).toBe(answer(words));
	});

	it('une loi : l’espace sépare les paramètres', () => {
		expect(answer('.uniforme X 1 600')).toBe('X suit la loi uniforme sur {1, …, 600}');
	});
});

describe('V353 — les définitions gardent ce qui a été tapé', () => {
	it('a = 123 450', () => {
		const s = atelier(['a = 123 450']);
		expect(s.atelier.objects[0].definition).toBe('123 450');
	});
	it('une valeur décimale groupée se lit', () => {
		expect(answer('a + 1', ['a = 0,123 456'])).toBe('1,123 456');
	});
	it('une liste groupée se lit', () => {
		expect(answer('.stats L', ['L = 1 000 ; 2 000'])).toBe(answer('.stats L', ['L = 1000 ; 2000']));
	});
});

describe('ungroupNumbers', () => {
	it.each([
		['-1 000 km', '-1000 km'],
		['12 345{,}123\\,45', '12345{,}12345'],
		['58 sur 1 000', '58 sur 1000'],
		['f(1 000 ; 2 000)', 'f(1000 ; 2000)'],
		['10^{1 000}', '10^{1000}']
	])('%s → %s', (typed, read) => {
		expect(ungroupNumbers(typed)).toBe(read);
	});
	it.each(['u_1 000', 'x2 345', '1 2 345', '12 345 67', '0,123 4', '1, 234', '10 0,5', '2 3'])(
		'%s : inchangé',
		(typed) => {
			expect(ungroupNumbers(typed)).toBe(typed);
		}
	);
});
