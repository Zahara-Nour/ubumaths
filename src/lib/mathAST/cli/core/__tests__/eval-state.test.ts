/**
 * L'état d'évaluation d'une ligne : ce qui reste après le retrait du sac
 * (PR C9b du chantier `registre-reference`) — la fabrique, la conversion des
 * valeurs, le mode, les fonctions que lit le parseur.
 */

import { describe, it, expect, beforeEach } from 'vitest';
import {
	createEvalState,
	bindingsToRecord,
	setMode,
	createFunctionBinding,
	getFunction
} from '../eval-state';
import type { EvalState } from '../eval-state';
import { variable, number, add, multiply, superscript } from '../../../factory';

describe('EvalState', () => {
	let state: EvalState;

	beforeEach(() => {
		state = createEvalState();
	});

	describe('createEvalState', () => {
		it('un état vide, en mode exact', () => {
			expect(state.bindings.size).toBe(0);
			expect(Object.keys(state.functions)).toHaveLength(0);
			expect(state.functionNames.size).toBe(0);
			expect(state.recurrences.size).toBe(0);
			expect(state.mode).toBe('exact');
		});
	});

	describe('bindingsToRecord', () => {
		it('les valeurs, en objet pour evaluate()', () => {
			state.bindings.set('x', number('1'));
			state.bindings.set('y', number('2'));
			const record = bindingsToRecord(state.bindings);
			expect(record['x']).toEqual(number('1'));
			expect(record['y']).toEqual(number('2'));
		});
	});

	describe('setMode', () => {
		it('règle le mode', () => {
			setMode(state, 'decimal');
			expect(state.mode).toBe('decimal');
			setMode(state, 'exact');
			expect(state.mode).toBe('exact');
		});
	});

	describe('createFunctionBinding', () => {
		it('range la formule, les paramètres, et le nom pour le parseur', () => {
			const expr = superscript(variable('x'), number('2'));
			createFunctionBinding(state, 'f', ['x'], expr);

			expect(getFunction(state, 'f')?.expression).toBe(expr);
			expect(getFunction(state, 'f')?.parameters).toEqual(['x']);
			expect(state.functionNames.has('f')).toBe(true);
		});

		it('plusieurs paramètres', () => {
			createFunctionBinding(state, 'h', ['x', 'y'], add(variable('x'), variable('y')));
			expect(getFunction(state, 'h')?.parameters).toEqual(['x', 'y']);
		});

		it('la dérivée et la réciproque données', () => {
			const expr = superscript(variable('x'), number('2'));
			const derivative = multiply(number('2'), variable('x'), 'implicit');
			const inverse = variable('x');
			createFunctionBinding(state, 'f', ['x'], expr, derivative, inverse);

			expect(getFunction(state, 'f')?.derivative).toBe(derivative);
			expect(getFunction(state, 'f')?.inverse).toBe(inverse);
		});

		it('un même nom remplace la fonction', () => {
			createFunctionBinding(state, 'f', ['x'], number('1'));
			createFunctionBinding(state, 'f', ['x'], number('2'));
			expect(getFunction(state, 'f')?.expression).toEqual(number('2'));
			expect(Object.keys(state.functions)).toHaveLength(1);
		});
	});

	describe('getFunction', () => {
		it('undefined pour une fonction absente', () => {
			expect(getFunction(state, 'nonexistent')).toBeUndefined();
		});
	});
});
