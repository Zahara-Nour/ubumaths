/**
 * K6 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « K6 — phase 0
 * détaillée », validée par David le 2026-12-03) : la division euclidienne et la
 * décomposition en facteurs premiers, deux commandes du registre sans mémoire.
 * Les lignes passent par la porte du registre (`executeTyped`, virgule décimale).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '../../web/web-repl-engine';

const engine = new WebReplEngine();

function run(line: string) {
	return engine.executeTyped(line);
}

/** Le message d'un refus, ou `null` si la ligne a répondu. */
function refusalOf(line: string): string | null {
	const result = run(line);
	return result.success ? null : (result.error?.message ?? result.output);
}

describe('K6-N1 — diviser a par b', () => {
	it.each([
		['17 par 5', '17 = 5 \\times 3 + 2', 'quotient 3, reste 2'],
		['15 par 5', '15 = 5 \\times 3 + 0', 'quotient 3, reste 0'],
		['3 par 5', '3 = 5 \\times 0 + 3', 'quotient 0, reste 3'],
		['0 par 5', '0 = 5 \\times 0 + 0', 'quotient 0, reste 0'],
		['1000 par 7', '1000 = 7 \\times 142 + 6', 'quotient 142, reste 6']
	])('diviser %s', (args, answer, note) => {
		const result = run(`.divide ${args}`);
		expect(result.success).toBe(true);
		expect(result.answer).toBe(answer);
		expect(result.note).toBe(note);
	});

	it('K6-N3 : un calcul qui vaut un entier, montré par sa valeur', () => {
		expect(run('.divide 2^5 par 3').answer).toBe('32 = 3 \\times 10 + 2');
		expect(run('.divide 2*3*60 par sqrt(49)').answer).toBe('360 = 7 \\times 51 + 3');
	});

	it('la borne 10¹² est comprise', () => {
		expect(run('.divide 10^12 par 7').answer).toBe('1000000000000 = 7 \\times 142857142857 + 1');
	});
});

describe('K6-E1 — diviser : refus d’une phrase', () => {
	it('par 0', () => {
		expect(refusalOf('.divide 17 par 0')).toBe('On ne divise pas par 0.');
	});

	it.each(['17,5 par 2', '-17 par 5', '17 par -5', '7/2 par 1', '17 par 2,5'])(
		'%s : pas deux entiers positifs',
		(args) => {
			expect(refusalOf(`.divide ${args}`)).toBe(
				'La division euclidienne se fait entre deux nombres entiers positifs.'
			);
		}
	);

	// Une lettre sans valeur : la forme attendue (revue de K6)
	it.each(['', '17', '17 5', '17 par', 'par 5', 'x par 2'])(
		'« %s » : la forme attendue',
		(args) => {
			expect(refusalOf(`.divide ${args}`)).toBe('Écris deux nombres entiers : diviser 17 par 5.');
		}
	);

	it('au-delà de 10¹²', () => {
		expect(refusalOf('.divide 10^12+1 par 7')).toBe(
			'Nombre trop grand : 1 000 000 000 000 au plus.'
		);
		expect(refusalOf('.divide 17 par 10^13')).toBe(
			'Nombre trop grand : 1 000 000 000 000 au plus.'
		);
	});

	// Revue de K6 : trop grand pour un flottant, ce n'est pas « pas un entier »
	it.each(['2^(10^9) par 3', '2^1100 par 3', '17 par 20!'])('%s : trop grand', (args) => {
		expect(refusalOf(`.divide ${args}`)).toBe('Nombre trop grand : 1 000 000 000 000 au plus.');
	});
});

describe('K6-N2 — décomposer n', () => {
	it.each([
		['360', '2^{3} \\times 3^{2} \\times 5'],
		['2^10', '2^{10}'],
		['2*3*60', '2^{3} \\times 3^{2} \\times 5'],
		['10^12', '2^{12} \\times 5^{12}'],
		['84', '2^{2} \\times 3 \\times 7']
	])('décomposer %s', (args, answer) => {
		const result = run(`.decompose ${args}`);
		expect(result.success).toBe(true);
		expect(result.answer).toBe(answer);
		expect(result.note).toBeUndefined();
	});

	it('un nombre premier le dit', () => {
		const result = run('.decompose 17');
		expect(result.answer).toBe('17');
		expect(result.note).toBe('17 est un nombre premier.');
	});

	it('un grand nombre premier, sans attendre', () => {
		const start = performance.now();
		// 999 999 999 989 : le plus grand nombre premier sous 10¹²
		expect(run('.decompose 999999999989').note).toBe('999999999989 est un nombre premier.');
		expect(performance.now() - start).toBeLessThan(1000);
	});

	it('1 n’a pas de facteur premier : une phrase, pas un refus', () => {
		const result = run('.decompose 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBeUndefined();
		expect(result.output).toBe('1 n’a pas de facteur premier.');
	});
});

describe('K6-E1 — décomposer : refus d’une phrase', () => {
	it.each(['0', '-12', '2/3', '12,5', '-(10^13)'])('%s', (args) => {
		expect(refusalOf(`.decompose ${args}`)).toBe(
			'Seul un nombre entier positif, 1 ou plus, se décompose en facteurs premiers.'
		);
	});

	it.each(['', 'x'])('« %s » : la forme attendue', (args) => {
		expect(refusalOf(`.decompose ${args}`)).toBe('Écris un nombre entier : décomposer 360.');
	});

	it.each(['10^13', '2^(10^9)', '20!'])('%s : au-delà de 10¹²', (args) => {
		expect(refusalOf(`.decompose ${args}`)).toBe('Nombre trop grand : 1 000 000 000 000 au plus.');
	});
});
