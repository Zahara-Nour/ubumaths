/**
 * Outil 118 (David, 2026-12-07) : une probabilité sans déclarer X.
 * `binomiale(10 ; 0,5 ; 3)` = P(X = 3), `binomialecumul(10 ; 0,5 ; 3)` = P(X ⩽ 3),
 * `géométrique(0,2 ; 3)`, `géométriquecumul(0,2 ; 3)` (Q118-5). Chaque appel devient
 * sa valeur dans la ligne : un nombre comme un autre (Q118-1, Q118-4).
 */

import { describe, expect, it } from 'vitest';
import { lawCallsIn } from '../law-calls';

/** La ligne, appels remplacés par leur valeur, ou le refus */
function read(line: string): string | null {
	const result = lawCallsIn(line);
	if (result === null) return null;
	return result.ok ? result.text : `REFUS ${result.message}`;
}

describe('lawCallsIn : la valeur de chaque appel', () => {
	it.each([
		['binomiale(10;0,5;3)', '(0,1171875)'],
		['binomiale(10 ; 0,5 ; 3)', '(0,1171875)'],
		['binomialecumul(10;0,5;3)', '(0,171875)'],
		['géométrique(0,2;3)', '(0,128)'],
		['geometrique(0,2;3)', '(0,128)'],
		['géométriquecumul(0,2;3)', '(0,488)'],
		['geometriquecumul(0,2;3)', '(0,488)']
	])('%s → %s', (line, expected) => {
		expect(read(line)).toBe(expected);
	});

	it('p en fraction : la valeur exacte, en fraction', () => {
		expect(read('binomiale(10;(1/3);3)')).toBe('(5120/19683)');
		expect(read('binomiale(10;1/3;3)')).toBe('(5120/19683)');
	});

	it('dans un calcul : seul l’appel change (Q118-4)', () => {
		expect(read('1-binomialecumul(10;0,5;3)')).toBe('1-(0,171875)');
		expect(read('2* binomiale (10;0,5;3)+binomiale(10;0,5;4)')).toBe(
			'2* (0,1171875)+(0,205078125)'
		);
	});

	it('le mot tapé avec son point par le champ (V233)', () => {
		expect(read('.binomiale (10;0,5;3)')).toBe('(0,1171875)');
	});

	it('k impossible : comme P(X = 11) (Q118-2)', () => {
		expect(read('binomiale(10;0,5;11)')).toBe('(0)');
		expect(read('binomiale(10;0,5;-1)')).toBe('(0)');
		expect(read('binomiale(10;0,5;2,5)')).toBe('(0)');
		expect(read('binomialecumul(10;0,5;11)')).toBe('(1)');
		expect(read('binomialecumul(10;0,5;-1)')).toBe('(0)');
		expect(read('géométrique(0,2;0)')).toBe('(0)');
	});

	it('k manquant : les deux écritures, avec les nombres tapés (Q118-3)', () => {
		expect(read('binomiale(10;0,5)')).toBe(
			'REFUS Il manque k : binomiale(10 ; 0,5 ; 3) donne P(X = 3). Pour poser la loi : X ~ B(10 ; 0,5).'
		);
		expect(read('binomialecumul(20 ; 0,3)')).toBe(
			'REFUS Il manque k : binomialecumul(20 ; 0,3 ; 3) donne P(X ⩽ 3). Pour poser la loi : X ~ B(20 ; 0,3).'
		);
		expect(read('géométrique(0,2)')).toBe(
			'REFUS Il manque k : géométrique(0,2 ; 3) donne P(X = 3). Pour poser la loi : X ~ G(0,2).'
		);
	});

	it('trop de nombres, ou pas des nombres : l’écriture attendue', () => {
		const usage =
			'REFUS Écris binomiale(n ; p ; k), par exemple binomiale(10 ; 0,5 ; 3) pour P(X = 3).';
		expect(read('binomiale(10;0,5;3;4)')).toBe(usage);
		expect(read('binomiale(10)')).toBe(usage);
		expect(read('binomiale(10;;3)')).toBe(usage);
		expect(read('binomiale(n;0,5;3)')).toBe(usage);
		expect(read('géométrique(0,2;3;4)')).toBe(
			'REFUS Écris géométrique(p ; k), par exemple géométrique(0,2 ; 3) pour P(X = 3).'
		);
	});

	it('n ou p faux : le refus de la loi', () => {
		expect(read('binomiale(10;1,5;3)')).toBe('REFUS B(n ; p) : p est un nombre entre 0 et 1');
		expect(read('binomiale(2,5;0,5;1)')).toBe('REFUS B(n ; p) : n est un entier de 1 à 1 000 000');
	});

	it('k fractionnaire : 0, et le cumul jusqu’à sa partie entière (revue)', () => {
		expect(read('binomiale(10;0,5;1/3)')).toBe('(0)');
		expect(read('binomialecumul(10;0,5;7/2)')).toBe('(0,171875)');
		expect(read('binomiale(10;1,5;2,5)')).toBe('REFUS B(n ; p) : p est un nombre entre 0 et 1');
	});

	it('une valeur exacte trop longue s’écrit en flottant (revue, B(1000 ; 0,5))', () => {
		expect(read('binomiale(100;0,5;50)')).toBe('(0,0795892373871788)');
		expect(read('binomiale(1000;0,5;3)')).toBe('(1,55077615695824*10^(-293))');
	});

	it('une fonction binomiale de l’élève reste la sienne (revue)', () => {
		expect(lawCallsIn('binomiale(2)', (name) => name === 'binomiale')).toBeNull();
	});

	it('sans appel : null', () => {
		expect(read('2+3')).toBeNull();
		expect(read('.binomiale X 10 0,5')).toBeNull();
		expect(read('X ~ binomiale(10 ; 0,5)')).toBeNull();
	});
});
