/**
 * La loi d'un tableau de Probabilités (K12b du chantier calculatrice, phase 0
 * K12 validée le 2026-12-06 ; Q-K12-1 (a) : 7 chiffres ; Q-K12-2 (a) : la
 * commande `.distribution` au registre).
 *
 * La grille Valeur | Probabilité fabrique la ligne `.distribution …` ; le
 * registre répond, la calculatrice écrit ses valeurs sans arrondi.
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine } from '../calculs';
import { createNameMemory } from '../names';
import { runTableLaw, type TableLawOutcome } from '../probabilites';
import type { StatRow } from '../statistiques';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function run(rows: readonly (readonly [string, string])[], question = ''): TableLawOutcome {
	const statRows: StatRow[] = rows.map(([value, count]) => ({ value, count }));
	return runTableLaw(statRows, { engine, memory: createNameMemory(), angleUnit: 'rad' }, question);
}

function law(rows: readonly (readonly [string, string])[], question = '') {
	const outcome = run(rows, question);
	if (outcome.kind !== 'law') throw new Error(`pas une loi : ${JSON.stringify(outcome)}`);
	return outcome;
}

describe('la loi d’un tableau — nominal', () => {
	it('E, V, σ exactes quand elles le sont (`E(X) = 21/10 = 2,1`)', () => {
		const outcome = law([
			['1', '0{,}2'],
			['2', '0{,}5'],
			['3', '0{,}3']
		]);
		expect(outcome.sentence).toBe(
			'X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3'
		);
		expect(outcome.moments.map((moment) => moment.text)).toEqual([
			'E(X) = 21/10 = 2,1',
			'V(X) = 49/100 = 0,49',
			'σ(X) = 7/10 = 0,7'
		]);
	});

	it('des fractions et un négatif : les valeurs à 7 chiffres, copiables', () => {
		const outcome = law([
			['-2', '\\frac{1}{3}'],
			['5', '\\frac{2}{3}']
		]);
		expect(outcome.moments.map((moment) => moment.text)).toEqual([
			'E(X) = 8/3 ≈ 2,666667',
			'V(X) = 98/9 ≈ 10,88889',
			'σ(X) ≈ 3,299832'
		]);
		// K12c : la fraction courte se copie aussi (dénominateur de 6 chiffres au plus)
		expect(outcome.moments[0].choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '\\frac{8}{3}' },
			{ kind: 'approx', label: 'Valeur approchée', latex: '2{,}666667' }
		]);
		expect(outcome.moments[2].choices[0].kind).toBe('approx');
	});

	it('une ligne vide au milieu est sautée', () => {
		const outcome = law([
			['0', '0{,}5'],
			['', ''],
			['1', '0{,}5']
		]);
		expect(outcome.moments[0].text).toBe('E(X) = 1/2 = 0,5');
	});
});

describe('la loi d’un tableau — limites et erreurs', () => {
	it('rien d’écrit : la phrase qui dit quoi faire', () => {
		expect(run([['', '']])).toEqual({
			kind: 'refusal',
			message: 'Entre au moins une valeur et sa probabilité.'
		});
	});

	it('une valeur sans probabilité : la case vide marquée', () => {
		expect(
			run([
				['1', '0{,}5'],
				['2', '']
			])
		).toEqual({ kind: 'refusal', row: 1, column: 'count', message: 'Écris un nombre.' });
	});

	it('une case qui n’est pas un nombre : marquée', () => {
		expect(run([['x', '1']])).toEqual({
			kind: 'refusal',
			row: 0,
			column: 'value',
			message: 'Écris un nombre.'
		});
	});

	it('somme ≠ 1 : la phrase du registre, aucune case marquée', () => {
		expect(
			run([
				['1', '0{,}2'],
				['2', '0{,}5'],
				['3', '0{,}4']
			])
		).toEqual({ kind: 'refusal', message: 'La somme des probabilités fait 11/10, pas 1.' });
	});

	it('une valeur en double : la phrase du registre', () => {
		const outcome = run([
			['1', '0{,}5'],
			['1', '0{,}5']
		]);
		expect(outcome).toMatchObject({
			kind: 'refusal',
			message: expect.stringContaining('deux fois')
		});
	});
});

describe('la loi d’un tableau — revue', () => {
	it('des probabilités en pourcentage, comme la commande', () => {
		expect(
			law([
				['1', '25\\%'],
				['2', '75\\%']
			]).moments[0].text
		).toBe('E(X) = 7/4 = 1,75');
	});
});

const FOUR = [
	['0', '0{,}1'],
	['1', '0{,}4'],
	['2', '0{,}3'],
	['3', '0{,}2']
] as const;

describe('la loi d’un tableau — la question (K12c)', () => {
	it('sans question : aucune réponse', () => {
		expect(law(FOUR).answer).toBeNull();
	});

	it.each([
		['P\\left(X\\ge2\\right)', 'P(X ⩾ 2) = 1/2 = 0,5'],
		['P(X=1)', 'P(X = 1) = 2/5 = 0,4'],
		['P(X\\le1)', 'P(X ⩽ 1) = 1/2 = 0,5'],
		['P(1\\le X\\le2)', 'P(1 ⩽ X ⩽ 2) = 7/10 = 0,7'],
		['P(X=5)', 'P(X = 5) = 0']
	])('la question %s → %s', (question, text) => {
		expect(law(FOUR, question).answer?.text).toBe(text);
	});

	it('la réponse se copie : une décimale exacte, un seul bouton', () => {
		expect(law(FOUR, 'P(X\\ge2)').answer?.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '0{,}5' }
		]);
	});

	it('une fraction courte : exacte et approchée', () => {
		const outcome = law(
			[
				['-1', '\\frac{1}{3}'],
				['1', '\\frac{2}{3}']
			],
			'P(X>0)'
		);
		expect(outcome.answer?.text).toBe('P(X > 0) = 2/3 ≈ 0,6666667');
		expect(outcome.answer?.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '\\frac{2}{3}' },
			{ kind: 'approx', label: 'Valeur approchée', latex: '0{,}6666667' }
		]);
	});

	it('une question mal écrite : la case Question marquée', () => {
		expect(run(FOUR, 'X\\ge2')).toEqual({
			kind: 'refusal',
			field: 'question',
			message: 'Écris une probabilité, comme P(X ⩽ 4).'
		});
	});

	it('une probabilité conditionnelle : la case Question marquée, les formes dites', () => {
		expect(run(FOUR, 'P(X>1\\mid X>0)')).toEqual({
			kind: 'refusal',
			field: 'question',
			message:
				'pour une loi donnée par un tableau, écrire P(X = a), P(X ⩽ a), P(X ⩾ a) ou P(a ⩽ X ⩽ b)'
		});
	});

	it('une loi fausse avec une question : le refus porte sur la loi', () => {
		expect(
			run(
				[
					['1', '0{,}2'],
					['2', '0{,}5']
				],
				'P(X=1)'
			)
		).toEqual({ kind: 'refusal', message: 'La somme des probabilités fait 7/10, pas 1.' });
	});
});
