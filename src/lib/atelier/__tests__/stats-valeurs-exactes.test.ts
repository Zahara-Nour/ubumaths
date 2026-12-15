/**
 * `.stats` : valeurs exactes et tableau rangé (registre-reference, PR C8a bis).
 *
 * Phase 0 validée par David le 2026-12-03 (« je valide », Q-C8a bis-1 (a), Q-C8a
 * bis-2 (a)), demande de la calculatrice pour K11a : chaque grandeur rationnelle
 * porte sa `fraction` ; le tableau valeur / effectif / fréquence / effectif
 * cumulé est rangé (`frequencyRows`), le texte `output` ne change pas.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { AnswerQuantity, ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';

function alone(line: string): ReplExecutionResult {
	return new WebReplEngine().executeTyped(line);
}

/** Le registre, avec le contexte de l'Atelier où `a = 1/3`, `r = sqrt(2)`. */
function withContext(line: string): ReplExecutionResult {
	const atelier = new Atelier();
	const made: CalcSession = { atelier, engine: new WebReplEngine(), seed: () => 1 };
	for (const step of ['a = 1/3', 'r = sqrt(2)']) runInput(made, step);
	return made.engine.executeTyped(resolveCommand(line), calculationContextOf(atelier.memory));
}

function quantity(result: ReplExecutionResult, id: string): AnswerQuantity {
	const found = result.quantities?.find((q) => q.id === id);
	if (found === undefined) throw new Error(`pas de grandeur ${id} : ${result.output}`);
	return found;
}

/** Les fractions rangées, `—` quand il n'y en a pas. */
function fractions(result: ReplExecutionResult, ids: string[]): string[] {
	return ids.map((id) => quantity(result, id).fraction ?? '—');
}

/** Une ligne du tableau : `valeur : effectif, fréquence, cumulé`. */
function rows(result: ReplExecutionResult): string[] {
	return (result.frequencyRows ?? []).map(
		(row) =>
			`${row.value.text} : ${row.count.text}, ${row.frequency.text}, ${row.cumulativeCount.text}`
	);
}

describe('chaque grandeur rationnelle porte sa fraction (C8a bis-N1)', () => {
	it('83/7 : la moyenne dit sa valeur pleine', () => {
		const result = alone('.stats 12 ; 15 ; 9 ; 10 ; 13 ; 12 ; 12');
		const mean = quantity(result, 'mean');
		expect(mean.fraction).toBe('83/7');
		expect(mean.exact).toBe(false);
		expect(mean.text).toBe('11,86');
		expect(fractions(result, ['count', 'median', 'q1', 'q3', 'iqr', 'min', 'max'])).toEqual([
			'7',
			'12',
			'10',
			'13',
			'3',
			'9',
			'15'
		]);
		expect(quantity(result, 'variance').fraction).toBe('160/49');
	});

	it('valeurs et effectifs : toutes les grandeurs', () => {
		const result = alone('.stats 1 ; 2 ; 3 : 4 ; 5 ; 1');
		expect(
			fractions(result, [
				'count',
				'mean',
				'median',
				'q1',
				'q3',
				'iqr',
				'd1',
				'd9',
				'min',
				'max',
				'range',
				'variance'
			])
		).toEqual(['10', '17/10', '2', '1', '2', '1', '1', '2', '1', '3', '2', '41/100']);
	});

	it('médiane entre deux valeurs, décimaux écrits', () => {
		const result = alone('.stats 0,1 ; 0,2');
		expect(fractions(result, ['mean', 'median', 'variance', 'deviation'])).toEqual([
			'3/20',
			'3/20',
			'1/400',
			'1/20'
		]);
	});

	it('le texte de la réponse ne change pas (Q-C8a bis-1 (a))', () => {
		const result = alone('.stats 1 ; 2 ; 3 : 4 ; 5 ; 1');
		expect(result.output).toBe(
			[
				'Effectif : 10',
				'Moyenne = 1,7',
				'Médiane = 2',
				// Mode (lois-post-bac, L3a, D8)
				'Mode : 2 (effectif 5)',
				'Q1 = 1',
				'Q3 = 2',
				'Écart interquartile = 1',
				'D1 = 1',
				'D9 = 2',
				'Minimum = 1',
				'Maximum = 3',
				'Étendue = 2',
				'Variance = 0,41',
				'Écart type σ ≈ 0,64 (division par n)',
				// s, après σ (lois-post-bac, L2b, Q-L2-8) : √(4,1/9)
				'Écart type d’échantillon s ≈ 0,67 (division par n − 1)',
				// Coefficient de variation (lois-post-bac, L3a, D8)
				'Coefficient de variation ≈ 37,67\u00a0% (σ / moyenne)'
			].join('\n')
		);
	});
});

describe('écart type (C8a bis-L2, Q-C8a bis-2 (a))', () => {
	it('variance carrée : sa racine', () => {
		expect(quantity(alone('.stats 1 ; 3'), 'deviation').fraction).toBe('1');
	});

	it('variance non carrée : rien, valeur pleine', () => {
		const deviation = quantity(alone('.stats 1 ; 2 ; 3'), 'deviation');
		expect(deviation.fraction).toBeUndefined();
		expect(deviation.value).toBeCloseTo(Math.sqrt(2 / 3), 14);
	});
});

describe('une fraction reste exacte dans une série (C8a bis-N2)', () => {
	it('1/3 écrit', () => {
		const result = alone('.stats 1/3 ; 1');
		expect(fractions(result, ['mean', 'min', 'variance', 'deviation'])).toEqual([
			'2/3',
			'1/3',
			'1/9',
			'1/3'
		]);
		expect(quantity(result, 'mean').value).toBe(2 / 3);
		expect(result.output.split('\n')[1]).toBe('Moyenne ≈ 0,67');
	});

	it('a = 1/3, lue dans le contexte', () => {
		const result = withContext('.stats a ; 1');
		expect(fractions(result, ['mean', 'min'])).toEqual(['2/3', '1/3']);
	});
});

describe('valeur seulement approchée (C8a bis-L1)', () => {
	it.each(['.stats sqrt(2) ; 1 : 1 ; 3', '.stats r ; 1 : 1 ; 3'])('%s', (line) => {
		const result = line.includes(' r ') ? withContext(line) : alone(line);
		// La médiane et le minimum tombent sur 1, écrit : exacts ; le reste cite √2
		expect(
			fractions(result, ['count', 'mean', 'median', 'min', 'max', 'd9', 'range', 'variance'])
		).toEqual(['4', '—', '1', '1', '—', '—', '—', '—']);
		expect(result.frequencyRows?.map((row) => row.frequency.fraction)).toEqual(['3/4', '1/4']);
		expect(result.frequencyRows?.map((row) => row.value.fraction)).toEqual(['1', undefined]);
	});
});

describe('le tableau rangé (C8a bis-N3)', () => {
	it('valeurs et effectifs', () => {
		const result = alone('.stats 1 ; 2 ; 3 : 4 ; 5 ; 1');
		expect(rows(result)).toEqual(['1 : 4, 40 %, 4', '2 : 5, 50 %, 9', '3 : 1, 10 %, 10']);
		const first = result.frequencyRows?.[0];
		expect(first?.frequency).toEqual({
			id: 'frequency',
			label: 'Fréquence',
			value: 0.4,
			text: '40 %',
			exact: true,
			fraction: '2/5'
		});
		expect(first?.cumulativeCount.fraction).toBe('4');
	});

	it('liste simple : triée, valeurs égales réunies', () => {
		expect(rows(alone('.stats 12 ; 9 ; 12'))).toEqual(['9 : 1, 33,33 %, 1', '12 : 2, 66,67 %, 3']);
		const frequency = alone('.stats 12 ; 9 ; 12').frequencyRows?.[0].frequency;
		expect(frequency?.exact).toBe(false);
		expect(frequency?.fraction).toBe('1/3');
	});

	it('valeur décimale à la virgule', () => {
		expect(rows(alone('.stats 1,5 ; 2,5 : 1 ; 3'))).toEqual([
			'1,5 : 1, 25 %, 1',
			'2,5 : 3, 75 %, 4'
		]);
	});
});

describe('refus inchangés (C8a bis-E1)', () => {
	it.each([
		['.stats 1 ; 2 : 0 ; 0', 'Effectif total nul'],
		['.stats 1 ; 2 : 1 ; -1', "L'effectif n° 2"],
		['.stats 1 ; 2 : 1', '2 valeur(s) pour 1 effectif(s)']
	])('%s', (line, start) => {
		const result = alone(line);
		expect(result.success).toBe(false);
		expect(result.output).toContain(start);
		expect(result.frequencyRows).toBeUndefined();
	});
});

describe('revue de C8a bis', () => {
	// La médiane à la tolérance de describe ne se voit plus : un effectif presque
	// entier est refusé (V186, David, 2026-12-04)
	it('un effectif presque entier (0,99999999999999) est refusé', () => {
		expect(alone('.stats 1 ; 2 ; 3 : 1 ; 0,99999999999999 ; 2').output).toBe(
			"Un effectif est un nombre entier : l'effectif n° 2 n'en est pas un."
		);
	});

	it('fractions géantes : ni NaN, ni fraction illisible', () => {
		const primes: number[] = [];
		for (let n = 101; primes.length < 100; n++) {
			if (Array.from({ length: n - 2 }, (_, i) => i + 2).every((d) => n % d !== 0)) primes.push(n);
		}
		const result = alone(`.stats ${primes.map((p) => `1/${p}`).join(' ; ')}`);
		for (const q of result.quantities ?? []) {
			expect(Number.isFinite(q.value), q.id).toBe(true);
			expect((q.fraction ?? '').length, q.id).toBeLessThanOrEqual(40);
		}
	});

	it('ancienne forme à virgules : une fraction reste refusée', () => {
		expect(alone('.stats 1/2, 3').success).toBe(false);
	});
});
