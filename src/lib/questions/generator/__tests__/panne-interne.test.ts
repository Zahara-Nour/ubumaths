/**
 * Un bug du générateur n'est pas une erreur d'auteur (écart L254)
 * ================================================================
 *
 * Le catch global de `generateInstance` rendait le message d'une `TypeError` comme une raison
 * destinée à l'auteur du modèle, sans rien journaliser. Le canal des raisons reste ouvert :
 * seules les erreurs qu'aucun code ne lance exprès sont mises à part.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import type { QuestionTemplate } from '../../types';

const { failure } = vi.hoisted(() => ({ failure: { error: undefined as unknown } }));

// Comme en production : `createLogger` y est muet, la trace doit quand même exister
vi.mock('$app/env', () => ({ dev: false, browser: false, building: false }));

vi.mock('../correction-generator', () => ({
	generateCorrection: (instance: unknown) => {
		if (failure.error !== undefined) throw failure.error;
		return instance;
	}
}));

import { generateInstance } from '../instance-generator';

const TEMPLATE = {
	id: 'modele-1',
	type: 'fill_in_blanks',
	level: 1,
	grades: ['2'],
	title: 't',
	variations: [{ statement: '$2 + 3 =$ [_]', blanks: [{ expectedAnswer: '5' }] }]
} as unknown as QuestionTemplate;

describe('L254 : bug du générateur et raison de l’auteur', () => {
	const consoleError = vi.spyOn(console, 'error');

	beforeEach(() => {
		consoleError.mockReset();
		consoleError.mockImplementation(() => {});
	});
	afterEach(() => {
		failure.error = undefined;
	});

	it('témoin : sans panne, le modèle se génère', () => {
		expect(generateInstance(TEMPLATE, 1).success).toBe(true);
		expect(consoleError).not.toHaveBeenCalled();
	});

	it.each([
		['TypeError', new TypeError("Cannot read properties of undefined (reading 'x')")],
		['ReferenceError', new ReferenceError('y is not defined')]
	])('%s : panne interne, message fixe, détail au journal', (_name, error) => {
		failure.error = error;
		const result = generateInstance(TEMPLATE, 1);

		expect(result).toEqual({
			success: false,
			errors: ['Erreur interne du générateur de questions'],
			internal: true
		});
		expect(consoleError).toHaveBeenCalledTimes(1);
		const logged = JSON.stringify(consoleError.mock.calls[0]);
		expect(logged).toContain(error.message);
		expect(logged).toContain('panne-interne.test.ts'); // la pile
	});

	it.each([
		['Error', new Error('Case 1 : règle ensemble, borne manquante')],
		['RangeError', new RangeError('échantillon vide')],
		['SyntaxError', new SyntaxError('Cannot convert 1.5 to a BigInt')]
	])('%s : la raison reste lisible par l’auteur, sans journal', (_name, error) => {
		failure.error = error;

		expect(generateInstance(TEMPLATE, 1)).toEqual({ success: false, errors: [error.message] });
		expect(consoleError).not.toHaveBeenCalled();
	});
});
