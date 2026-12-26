/**
 * Un bug réemballé avec sa case reste un bug du générateur (écart L257)
 * =====================================================================
 *
 * Les catch intermédiaires (tirage des variables, `{{…}}`, bloc choix, erreurs prévues) situent
 * l'erreur (« Case 1, erreur prévue 2 : … ») dans une `Error` neuve : la `TypeError` d'origine
 * y était perdue, et le bug passait pour une raison d'auteur. Elle est gardée dans `cause`.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import type { QuestionTemplate } from '../../types';

const { failure } = vi.hoisted(() => ({
	failure: { error: undefined as unknown, remaining: Infinity }
}));

vi.mock('$app/env', () => ({ dev: false, browser: false, building: false }));

/** Lance la panne demandée si le texte porte la marque 77, pour viser une case précise */
const { failOn } = vi.hoisted(() => ({
	failOn: (input: unknown) => {
		if (failure.error === undefined || failure.remaining <= 0) return;
		const text = JSON.stringify(input, (_key, value: unknown) =>
			typeof value === 'bigint' ? String(value) : value
		);
		if (!text.includes('77')) return;
		failure.remaining--;
		throw failure.error;
	}
}));

// La panne vient du fond du moteur : elle traverse tous les réemballages
vi.mock('#lib/ubumark/parameterization/resolver/random-generator.ts', async (original) => {
	const actual =
		await original<typeof import('#lib/ubumark/parameterization/resolver/random-generator.ts')>();
	const generateRandomNumber: typeof actual.generateRandomNumber = (...args) => {
		failOn(args[0]);
		return actual.generateRandomNumber(...args);
	};
	return { ...actual, generateRandomNumber };
});
vi.mock('#lib/mathAST/eval/index.ts', async (original) => {
	const actual = await original<typeof import('#lib/mathAST/eval/index.ts')>();
	const evaluateAstWithModifiers: typeof actual.evaluateAstWithModifiers = (...args) => {
		failOn(args[0]);
		return actual.evaluateAstWithModifiers(...args);
	};
	return { ...actual, evaluateAstWithModifiers };
});
vi.mock('../condition-evaluator', async (original) => {
	const actual = await original<typeof import('../condition-evaluator')>();
	const evaluateConditionStrict: typeof actual.evaluateConditionStrict = (...args) => {
		failOn(args[0]);
		return actual.evaluateConditionStrict(...args);
	};
	return { ...actual, evaluateConditionStrict };
});

import { generateInstance } from '../instance-generator';

// Constantes
const PANNE = '{{random:77..78}}';
const INTERNAL = {
	success: false,
	errors: ['Erreur interne du générateur de questions'],
	internal: true
};

// Functions
function makeTemplate(variation: Record<string, unknown>): QuestionTemplate {
	return {
		id: 'modele-1',
		type: 'fill_in_blanks',
		level: 1,
		grades: ['2'],
		title: 't',
		variations: [variation]
	} as unknown as QuestionTemplate;
}

const VARIABLE = makeTemplate({
	variables: [{ name: 'a', expression: PANNE }],
	statement: '$2 + 3 =$ [_]',
	blanks: [{ expectedAnswer: '5' }]
});

const CASES: [string, QuestionTemplate, string][] = [
	['tirage des variables', VARIABLE, 'Failed to resolve variable'],
	[
		'calcul de l’énoncé',
		makeTemplate({
			statement: '$1 + {{eval:77+1}} =$ [_]',
			blanks: [{ expectedAnswer: '5' }]
		}),
		'' // Essai à blanc avant le tirage retenu : son message ne dit pas le lieu
	],
	[
		'case de calcul',
		makeTemplate({
			statement: '$2 + 3 =$ [_]',
			blanks: [
				{
					expectedAnswer: '5',
					expectedErrors: [
						{ answer: '6', message: 'm1' },
						{ answer: PANNE, message: 'm2' }
					]
				}
			]
		}),
		'Case 1, erreur prévue 2'
	],
	[
		'case texte',
		makeTemplate({
			statement: 'Capitale : [_]',
			blanks: [
				{
					type: 'text',
					expectedAnswer: 'Paris',
					expectedErrors: [{ answer: PANNE, message: 'm' }]
				}
			]
		}),
		'Case 1, erreur prévue 1'
	],
	[
		'bloc choix',
		makeTemplate({
			statement: '```choix\n- bon\n- faux un\n- faux deux\n```',
			blanks: [{ expectedAnswer: '0', expectedErrors: [{ answer: PANNE, message: 'm' }] }]
		}),
		'Case 1 (bloc choix), erreur prévue 1'
	],
	[
		'condition d’un {{if}}',
		makeTemplate({
			variables: [
				{ name: 'a', expression: '2' },
				{ name: 'b', expression: '{{if:a=77|2|3}}' }
			],
			statement: '$2 + 3 =$ [_]',
			blanks: [{ expectedAnswer: '5' }]
		}),
		'Failed to resolve variable'
	]
];

describe('L257 : bug réemballé par un catch intermédiaire', () => {
	const consoleError = vi.spyOn(console, 'error');

	beforeEach(() => {
		consoleError.mockReset();
		consoleError.mockImplementation(() => {});
		failure.remaining = Infinity;
	});
	afterEach(() => {
		failure.error = undefined;
	});

	it.each(CASES)('témoin, %s : sans panne, le modèle se génère', (_name, template) => {
		const result = generateInstance(template, 1);
		// Bloc choix : 77 n'est pas un indice, refus ordinaire de l'auteur
		if (!result.success) expect(result.errors[0]).toMatch(/hors des choix/);
		expect(consoleError).not.toHaveBeenCalled();
	});

	it.each(CASES)('%s : panne interne, lieu et bug au journal', (_name, template, place) => {
		failure.error = new TypeError('valeur absente');

		expect(generateInstance(template, 1)).toEqual(INTERNAL);
		expect(consoleError).toHaveBeenCalledTimes(1);
		const logged = JSON.stringify(consoleError.mock.calls[0]);
		expect(logged).toContain(place);
		expect(logged).toContain('TypeError');
		expect(logged).toContain('valeur absente');
	});

	it.each(CASES)('%s : une raison d’auteur garde sa case, sans journal', (_n, template, place) => {
		failure.error = new Error('échantillon vide');

		const result = generateInstance(template, 1);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.internal).toBeUndefined();
		expect(result.errors[0]).toContain(place);
		expect(result.errors[0]).toContain('échantillon vide');
		expect(consoleError).not.toHaveBeenCalled();
	});

	it('panne sur un seul tirage : le tirage est refait, l’élève a sa question', () => {
		failure.error = new TypeError('valeur absente');
		failure.remaining = 1;
		expect(generateInstance(VARIABLE, 1).success).toBe(true);
	});
});
