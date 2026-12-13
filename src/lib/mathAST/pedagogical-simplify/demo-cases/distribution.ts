/**
 * Pedagogical Simplify — Distribution demo cases.
 */

import type { DemoCategory } from '../demo-helpers';

export const DISTRIBUTION: DemoCategory = {
	name: 'distribution',
	cases: [
		{ label: '(x+1)²', latex: '(x+1)^2', toward: 'expanded' },
		{ label: '(x-1)²', latex: '(x-1)^2', toward: 'expanded' },
		{ label: '(x+1)(x-1)', latex: '(x+1)(x-1)', toward: 'expanded' },
		{ label: '(2x+3)(x-1)', latex: '(2x+3)(x-1)', toward: 'expanded' }
	]
};
