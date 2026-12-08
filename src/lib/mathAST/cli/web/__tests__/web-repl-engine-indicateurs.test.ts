/**
 * `.stats` : mode, quartiles des deux moitiés, coefficient de variation ;
 * `.ajustement` : covariance (lois-post-bac, L3a ; phase 0 du lot 3 § 1 et § 2).
 *
 * `output` est au point (ADR 0046) ; la porte rend la virgule à l'élève.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { writeTyped } from '../../core/door';

// =============================================================================
// Fonctions
// =============================================================================

/** Les lignes que lit l'élève. */
function typedLines(command: string): string[] {
	const result = new WebReplEngine().execute(command);
	expect(result.success).toBe(true);
	return writeTyped(result).output.split('\n');
}

// =============================================================================
// Tests
// =============================================================================

describe('.stats : le mode, juste après la médiane', () => {
	it('une valeur', () => {
		const lines = typedLines('.stats 12 ; 15 ; 9 ; 15 ; 20 ; 15 ; 9');
		expect(lines[lines.indexOf('Médiane = 15') + 1]).toBe('Mode : 15 (3 fois)');
	});

	it('des ex aequo, nommés', () => {
		expect(typedLines('.stats 15 ; 9 ; 15 ; 9 ; 12 ; 12 ; 1')).toContain(
			'Modes : 9 ; 12 et 15 (2 fois chacune)'
		);
	});

	it('plus de cinq ex aequo : leur nombre', () => {
		expect(typedLines('.stats 1 ; 1 ; 2 ; 2 ; 3 ; 3 ; 4 ; 4 ; 5 ; 5 ; 6 ; 6')).toContain(
			'Modes : 6 valeurs reviennent 2 fois'
		);
	});

	it('toutes différentes', () => {
		expect(typedLines('.stats 3 ; 1 ; 2')).toContain('Mode : aucune valeur ne revient');
	});

	it('avec des effectifs', () => {
		expect(typedLines('.stats 1 ; 2 ; 3 : 5 ; 8 ; 5')).toContain('Mode : 2 (effectif 8)');
		expect(typedLines('.stats 1 ; 2 : 5 ; 5')).toContain('Modes : 1 et 2 (effectif 5 chacune)');
	});
});

describe('.stats : les quartiles des deux moitiés, après Q3', () => {
	it('écrits quand ils diffèrent de ceux du programme', () => {
		const lines = typedLines('.stats 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8');
		expect(lines[lines.indexOf('Q3 = 6') + 1]).toBe(
			'(méthode des deux moitiés, celle de certaines calculatrices : Q1 = 2,5 ; Q3 = 6,5)'
		);
		// Les quartiles du programme restent ceux de l'Atelier
		expect(lines).toContain('Q1 = 2');
	});

	it('tus quand ils sont les mêmes', () => {
		const lines = typedLines('.stats 12 ; 15 ; 9 ; 15 ; 20 ; 15 ; 9');
		expect(lines.some((line) => line.includes('deux moitiés'))).toBe(false);
	});

	it('une seule valeur : rien', () => {
		expect(typedLines('.stats 4').some((line) => line.includes('deux moitiés'))).toBe(false);
	});
});

describe('.stats : le coefficient de variation, en dernier', () => {
	it('σ / moyenne en pourcentage', () => {
		const lines = typedLines('.stats 12 ; 15 ; 9 ; 15 ; 20 ; 15 ; 9');
		expect(lines.at(-1)).toBe('Coefficient de variation ≈ 26,67\u00a0% (σ / moyenne)');
	});

	it('moyenne nulle ou négative : pas de ligne (Q-L3-2)', () => {
		// 0,1 ; 0,2 ; −0,3 : moyenne flottante 1,85 × 10⁻¹⁷, écrite « 0 » (revue de L3a)
		for (const command of ['.stats -3 ; 2 ; 1', '.stats -1 ; 1', '.stats 0.1 ; 0.2 ; -0.3']) {
			expect(typedLines(command).some((line) => line.includes('variation'))).toBe(false);
		}
	});
});

describe('.linreg (`.ajustement`) : la covariance, après r', () => {
	it('division par n', () => {
		const lines = typedLines('.linreg 1 ; 2 ; 3 ; 4 ; 5 ; 6 : 12 ; 15 ; 19 ; 22 ; 27 ; 30');
		const r = lines.findIndex((line) => line.includes('Coefficient de corrélation'));
		expect(lines[r + 1]).toBe('  Covariance cov(x ; y) = 10,75 (division par n)');
	});

	it('ordonnées toutes égales : covariance nulle, sans r', () => {
		const lines = typedLines('.linreg 1 ; 2 ; 3 : 5 ; 5 ; 5');
		expect(lines.some((line) => line.includes('corrélation'))).toBe(false);
		expect(lines).toContain('  Covariance cov(x ; y) = 0 (division par n)');
	});
});
