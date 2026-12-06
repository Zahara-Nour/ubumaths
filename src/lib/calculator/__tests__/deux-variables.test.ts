/**
 * Statistiques à deux variables (K11b du chantier calculatrice, décision 16,
 * phase 0 K11b-N1 à E1, Q-K11b-1 (b), Q-K11b-2 (a)).
 *
 * La grille « x | y » fabrique la ligne `.ajustement …`, le registre répond
 * (prévisions rangées depuis V188), la calculatrice habille : décimale seule,
 * 7 chiffres significatifs, `=` si elle tombe juste, `≈` sinon.
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine } from '../calculs';
import { MAX_PAIRS, fitLineOf, runFit, type FitOutcome, type Prediction } from '../deux-variables';
import type { StatRow } from '../statistiques';

const engine = createCalculsEngine();

/** Ventes y selon l'année x : y = 129/35 x + 119/15 */
const SALES = pairs(['1', '12'], ['2', '15'], ['3', '19'], ['4', '22'], ['5', '27'], ['6', '30']);

function pairs(...entries: [string, string][]): StatRow[] {
	return entries.map(([value, count]) => ({ value, count }));
}

function fit(rows: StatRow[], prediction: Prediction | null = null) {
	const outcome = runFit(rows, { engine }, prediction);
	if (outcome.kind !== 'fit') throw new Error(`refus inattendu : ${outcome.message}`);
	return outcome;
}

function refusal(rows: StatRow[]): Extract<FitOutcome, { kind: 'refusal' }> {
	const outcome = runFit(rows, { engine }, null);
	if (outcome.kind !== 'refusal') throw new Error('refus attendu');
	return outcome;
}

describe('K11b-N2 — la grille fabrique la ligne .ajustement', () => {
	it('x puis y', () => {
		expect(fitLineOf(pairs(['1', '2'], ['2', '4'], ['3', '7']), engine.allWords)).toEqual({
			ok: true,
			line: '.linreg 1 ; 2 ; 3 : 2 ; 4 ; 7'
		});
	});

	it('une ligne vide est sautée', () => {
		const rows = pairs(['1', '2'], ['', ''], ['3', '7']);
		expect(fitLineOf(rows, engine.allWords)).toEqual({
			ok: true,
			line: '.linreg 1 ; 3 : 2 ; 7'
		});
	});

	it('décimaux et fractions, tels que le champ les écrit', () => {
		const built = fitLineOf(pairs(['8{,}5', '\\frac{1}{3}'], ['2', '3']), engine.allWords);
		expect(built.ok).toBe(true);
		expect(fit(pairs(['8{,}5', '\\frac{1}{3}'], ['2', '3'], ['1', '1'])).lines.length).toBe(5);
	});

	it('au plus 100 points', () => {
		expect(MAX_PAIRS).toBe(100);
	});
});

describe('K11b-N3 — le Résumé, Q-K11b-2 (a)', () => {
	it('équation, a, b, G, r en décimale seule, 7 chiffres', () => {
		const outcome = fit(SALES);

		expect(outcome.equation).toMatchObject({
			relation: '≈',
			latex: 'y\\approx3{,}685714x+7{,}933333'
		});
		expect(outcome.lines.map((entry) => [entry.label, entry.relation, entry.latex])).toEqual([
			['Coefficient directeur a', '≈', '3{,}685714'],
			['Ordonnée à l’origine b', '≈', '7{,}933333'],
			['Abscisse du point moyen G', '=', '3{,}5'],
			['Ordonnée du point moyen G', '≈', '20{,}83333'],
			['Coefficient de corrélation r', '≈', expect.stringMatching(/^0\{,\}99/)]
		]);
	});

	it('exacte : « = » partout, l’équation simplifiée', () => {
		const outcome = fit(pairs(['1', '2'], ['2', '4'], ['3', '6']));

		expect(outcome.equation).toMatchObject({ relation: '=', latex: 'y=2x' });
		expect(outcome.lines[0]).toMatchObject({ relation: '=', latex: '2' });
	});

	it('pente négative, ordonnée négative', () => {
		expect(fit(pairs(['0', '-1'], ['1', '-3'], ['2', '-5'])).equation.latex).toBe('y=-2x-1');
		expect(fit(pairs(['0', '3'], ['1', '2'], ['2', '1'])).equation.latex).toBe('y=-x+3');
	});

	it('pente nulle : la droite horizontale, sans r', () => {
		const outcome = fit(pairs(['1', '5'], ['2', '5'], ['3', '5']));

		expect(outcome.equation.latex).toBe('y=5');
		expect(outcome.lines.map((entry) => entry.id)).not.toContain('correlation');
	});

	it('chaque ligne et l’équation se copient (décision 7)', () => {
		const outcome = fit(SALES);

		expect(outcome.equation.choices).toEqual([
			{ kind: 'approx', label: 'Valeur approchée', latex: 'y=3{,}685714x+7{,}933333' }
		]);
		expect(outcome.lines[0].choices).toEqual([
			{ kind: 'approx', label: 'Valeur approchée', latex: '3{,}685714' }
		]);
	});

	it('le nuage, la droite et G, dessinés', () => {
		const outcome = fit(SALES);

		expect(outcome.chart?.spec).not.toBeNull();
		expect(outcome.chart?.kind).toBe('nuage');
		expect(outcome.chart?.spec?.scatter?.fit).toBe(true);
	});
});

describe('K11b-N4 — prévoir dans les deux sens (Q-K11b-1 (b))', () => {
	it('un x donne y, avec extrapolation', () => {
		const outcome = fit(SALES, { axis: 'x', given: '8' });

		expect(outcome.prediction).toMatchObject({
			kind: 'value',
			label: 'y',
			relation: '≈',
			latex: '37{,}41905',
			interpolation: false
		});
	});

	it('un y donne x, avec interpolation', () => {
		const outcome = fit(pairs(['1', '2'], ['2', '4'], ['3', '6']), { axis: 'y', given: '5' });

		expect(outcome.prediction).toMatchObject({
			kind: 'value',
			label: 'x',
			relation: '=',
			latex: '2{,}5',
			interpolation: true
		});
		if (outcome.prediction?.kind !== 'value') throw new Error('valeur attendue');
		expect(outcome.prediction.choices).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '2{,}5' }
		]);
	});

	it('la case lit une fraction ou un décimal tapé', () => {
		const outcome = fit(pairs(['1', '2'], ['2', '4'], ['3', '6']), {
			axis: 'x',
			given: '\\frac{1}{2}'
		});
		expect(outcome.prediction).toMatchObject({ kind: 'value', latex: '1', relation: '=' });
	});

	it('K11b-L1 — pente nulle : la phrase du registre', () => {
		const flat = pairs(['1', '5'], ['2', '5'], ['3', '5']);

		expect(fit(flat, { axis: 'y', given: '5' }).prediction).toEqual({
			kind: 'sentence',
			sentence: 'Pour y = 5 : tout x convient (pente nulle)'
		});
		expect(fit(flat, { axis: 'y', given: '7' }).prediction).toMatchObject({ kind: 'sentence' });
	});

	it('case vide : pas de prévision', () => {
		expect(fit(SALES, { axis: 'x', given: '' }).prediction).toBeNull();
	});

	it('case illisible : refusée, le Résumé reste', () => {
		const outcome = fit(SALES, { axis: 'x', given: 'a+' });

		expect(outcome.prediction).toEqual({ kind: 'refusal', message: 'Écris un nombre.' });
		expect(outcome.lines.length).toBe(5);
	});

	it('le point prévu se place sur le nuage', () => {
		const outcome = fit(SALES, { axis: 'x', given: '8' });
		expect(outcome.chart?.spec?.scatter?.predictions).toEqual([{ axis: 'x', value: '8' }]);
	});
});

describe('K11b-E1 — les refus', () => {
	it('aucune donnée', () => {
		expect(refusal(pairs(['', '']))).toEqual({
			kind: 'refusal',
			message: 'Entre au moins deux points.'
		});
	});

	it('x sans y : la case vide marquée', () => {
		expect(refusal(pairs(['1', '2'], ['2', '']))).toMatchObject({
			row: 1,
			column: 'count',
			message: 'Il manque y sur cette ligne.'
		});
		expect(refusal(pairs(['', '2'], ['2', '3']))).toMatchObject({
			row: 0,
			column: 'value',
			message: 'Il manque x sur cette ligne.'
		});
	});

	it('case non numérique : marquée', () => {
		expect(refusal(pairs(['1', '2'], ['2', 'a']))).toMatchObject({
			row: 1,
			column: 'count',
			message: 'Écris un nombre.'
		});
	});

	it('abscisses toutes égales : le refus du registre, mot pour mot', () => {
		expect(refusal(pairs(['1', '2'], ['1', '3'])).message).toContain(
			'les valeurs X sont toutes identiques'
		);
	});

	it('un seul point', () => {
		expect(refusal(pairs(['1', '2'])).message).toBe('Entre au moins deux points.');
	});
});
