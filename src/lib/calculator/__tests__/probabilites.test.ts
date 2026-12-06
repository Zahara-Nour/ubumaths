/**
 * L'application Probabilités, lois binomiale et géométrique (K12a du chantier
 * calculatrice, décision 19, phase 0 K12 validée le 2026-12-06 ; Q-K12-1 (a) :
 * 7 chiffres significatifs).
 *
 * Les réponses viennent du registre (`.binomial`, `.geometric`) ; la
 * calculatrice ne calcule rien, elle écrit les valeurs sans arrondi du registre.
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import {
	DEFAULT_PROBABILITES,
	runLaw,
	type LawOutcome,
	type ProbabilitesSettings
} from '../probabilites';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function run(
	settings: Partial<ProbabilitesSettings>,
	memory: NameMemory = createNameMemory()
): LawOutcome {
	return runLaw({ ...DEFAULT_PROBABILITES, ...settings }, { engine, memory, angleUnit: 'rad' });
}

function law(settings: Partial<ProbabilitesSettings>): Extract<LawOutcome, { kind: 'law' }> {
	const outcome = run(settings);
	if (outcome.kind !== 'law') throw new Error(`pas une loi : ${JSON.stringify(outcome)}`);
	return outcome;
}

describe('Probabilités — nominal', () => {
	it('B(10 ; 0,3) : la phrase, E, V, σ à 7 chiffres, le tableau et les bâtons du registre', () => {
		const outcome = law({ n: '10', p: '0{,}3' });
		expect(outcome.sentence).toBe('X suit B(10 ; 0,3)');
		expect(outcome.moments).toEqual(['E(X) = 3', 'V(X) = 2,1', 'σ(X) ≈ 1,449138']);
		expect(outcome.chart.kind).toBe('loi');
		// Les lignes du dessin (arrondies à 3 décimales) ne sont pas répétées sous lui
		expect(outcome.chart.indicators).toEqual([]);
		expect(outcome.answer).toBeNull();
		expect(outcome.threshold).toBeNull();
	});

	it.each([
		['P\\left(X\\le4\\right)', 'P(X ⩽ 4) ≈ 0,8497317'],
		['P(X=5)', 'P(X = 5) ≈ 0,1029193'],
		['P(X\\ge3)', 'P(X ⩾ 3) ≈ 0,6172172'],
		['P(2\\le X\\le5)', 'P(2 ⩽ X ⩽ 5) ≈ 0,8033427'],
		// Écrite 0,000 par le dessin : sa valeur entière (Q-K12-1 (a))
		['P(X=10)', 'P(X = 10) = 5,9049 × 10⁻⁶']
	])('la question %s → %s', (question, expected) => {
		expect(law({ n: '10', p: '0{,}3', question }).answer?.text).toBe(expected);
	});

	it('la réponse se copie, valeur approchée à 7 chiffres', () => {
		const answer = law({ n: '10', p: '0{,}3', question: 'P(X\\le4)' }).answer;
		expect(answer?.choices).toEqual([
			{ kind: 'approx', label: 'Valeur approchée', latex: '0{,}8497317' }
		]);
	});

	it('le seuil 0,95 : le plus petit k tel que P(X ⩽ k) ⩾ 0,95', () => {
		const threshold = law({ n: '10', p: '0{,}3', threshold: '0{,}95' }).threshold;
		expect(threshold?.text).toBe(
			'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 5 (P(X ⩽ 5) ≈ 0,9526510)'
		);
		expect(threshold?.choices).toEqual([{ kind: 'exact', label: 'k', latex: '5' }]);
	});

	it('la loi géométrique : p seul', () => {
		const outcome = law({ law: 'geometrique', n: '', p: '0{,}2', question: 'P(X\\le3)' });
		expect(outcome.sentence).toBe('X suit G(0,2)');
		expect(outcome.moments).toEqual(['E(X) = 5', 'V(X) = 20', 'σ(X) ≈ 4,472136']);
		expect(outcome.answer?.text).toBe('P(X ⩽ 3) = 0,488');
	});

	it('p écrit en fraction, en pourcentage, ou par un nom de Calculs', () => {
		expect(law({ n: '10', p: '\\frac{1}{3}' }).sentence).toBe('X suit B(10 ; 1/3)');
		expect(law({ n: '10', p: '30\\%' }).sentence).toBe('X suit B(10 ; 3/10)');
		const memory = createNameMemory();
		runCalculsLine('q=0{,}25', { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
		const named = run({ n: '10', p: 'q' }, memory);
		expect(named.kind === 'law' && named.sentence).toBe('X suit B(10 ; 0,25)');
	});
});

describe('Probabilités — limite', () => {
	it('rien de tapé : rien à montrer, pas de refus', () => {
		expect(run({})).toEqual({ kind: 'empty' });
		expect(run({ n: '10' })).toEqual({ kind: 'empty' });
		expect(run({ law: 'geometrique', p: '' })).toEqual({ kind: 'empty' });
	});

	it.each([
		[{ n: '0', p: '0{,}3' }, 'n', 'B(n ; p) : n est un entier de 1 à 1 000'],
		[{ n: '2000', p: '0{,}3' }, 'n', 'B(n ; p) : n est un entier de 1 à 1 000'],
		[{ n: '10', p: '1{,}2' }, 'p', 'B(n ; p) : p est un nombre entre 0 et 1']
	])('%o : la case %s marquée, la phrase du registre', (settings, field, message) => {
		expect(run(settings)).toEqual({ kind: 'refusal', field, message });
	});

	it('p = 0 : la loi, sans refus', () => {
		expect(law({ n: '10', p: '0' }).moments).toEqual(['E(X) = 0', 'V(X) = 0', 'σ(X) = 0']);
	});
});

describe('Probabilités — erreur', () => {
	it('une case qui n’est pas un nombre est marquée', () => {
		expect(run({ n: '(1;2)', p: '0{,}3' })).toEqual({
			kind: 'refusal',
			field: 'n',
			message: 'Écris un nombre.'
		});
	});

	it('une question qui n’est pas une probabilité de X', () => {
		const settings = { n: '10', p: '0{,}3' };
		expect(run({ ...settings, question: '2+3' })).toEqual({
			kind: 'refusal',
			field: 'question',
			message: 'Écris une probabilité, comme P(X ⩽ 4).'
		});
		const other = run({ ...settings, question: 'P(Y\\le3)' });
		expect(other.kind === 'refusal' && other.field).toBe('question');
	});

	it('un « ; » ne glisse pas une option de plus dans la commande', () => {
		const outcome = run({ n: '10', p: '0{,}3', question: 'P(X\\le3);intervalle 0{,}95' });
		expect(outcome).toEqual({
			kind: 'refusal',
			field: 'question',
			message: 'Écris une seule probabilité, comme P(X ⩽ 4).'
		});
	});
});

describe('Probabilités — copie de la fraction courte (K12c)', () => {
	it('G(1/3), P(X = 2) = 2/9 : exacte et approchée', () => {
		const answer = law({ law: 'geometrique', p: '\\frac{1}{3}', question: 'P(X=2)' }).answer;
		expect(answer?.text).toBe('P(X = 2) ≈ 0,2222222');
		expect(answer?.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '\\frac{2}{9}' },
			{ kind: 'approx', label: 'Valeur approchée', latex: '0{,}2222222' }
		]);
	});

	it('B(10 ; 0,3), P(X = 10) : dénominateur de plus de 6 chiffres, la décimale seule', () => {
		const answer = law({ n: '10', p: '0{,}3', question: 'P(X=10)' }).answer;
		expect(answer?.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '5{,}9049 \\times 10^{-6}' }
		]);
	});

	it('G(1/2), P(X = 3) = 1/8 = 0,125 : décimale exacte, un seul bouton', () => {
		const answer = law({ law: 'geometrique', p: '\\frac{1}{2}', question: 'P(X=3)' }).answer;
		expect(answer?.choices).toEqual([{ kind: 'exact', label: 'Valeur exacte', latex: '0{,}125' }]);
	});
});
