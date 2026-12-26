import { describe, it, expect } from 'vitest';
import {
	branchLengthFor,
	estimateProbabilityWidth,
	MIN_BRANCH_LENGTH,
	MIN_PROB_OFFSET,
	probabilityOffset
} from '../probtree-layout';

describe('arbre pondéré : place des probabilités à l’écran (V416)', () => {
	it('probabilités courtes : branche et écart inchangés', () => {
		expect(branchLengthFor(['0.3', '1/2', '0.25', '\\frac{1}{3}', '...'])).toBe(MIN_BRANCH_LENGTH);
		expect(probabilityOffset('0.3', 80, 50)).toBe(MIN_PROB_OFFSET);
		expect(probabilityOffset('0.25', 80, 25)).toBe(MIN_PROB_OFFSET);
	});

	it('probabilité longue : branche allongée, nombre écarté du trait', () => {
		expect(branchLengthFor(['0.5', '0.999999'])).toBeGreaterThan(MIN_BRANCH_LENGTH);
		expect(probabilityOffset('0.0001', 80, 50)).toBeGreaterThan(MIN_PROB_OFFSET);
	});

	it('même écart pour une branche montante et une branche descendante', () => {
		expect(probabilityOffset('0.0001', 80, -50)).toBe(probabilityOffset('0.0001', 80, 50));
	});

	it('une fraction compte pour sa ligne la plus longue', () => {
		expect(estimateProbabilityWidth('\\frac{1}{100}')).toBe(estimateProbabilityWidth('100'));
	});

	it('arbre sans probabilité : longueur minimale', () => {
		expect(branchLengthFor([])).toBe(MIN_BRANCH_LENGTH);
	});
});
