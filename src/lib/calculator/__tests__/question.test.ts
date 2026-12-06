/**
 * La calculatrice dans un modèle de question (K3) : réglage du prof, lecture
 * indulgente côté élève, valeurs à copier dans la réponse.
 */

import { describe, expect, it } from 'vitest';
import {
	applyCalculatorOption,
	calculatorOptionSchema,
	copyChoices,
	defaultCalculatorOption,
	proposedPreset,
	questionApps,
	readCalculatorOption,
	toggleApp,
	withPreset
} from '../question';
import { optionsSchema } from '#lib/questions/template-schema.ts';

describe('réglage du prof (K3-N1)', () => {
	it('propose Lycée si tous les niveaux du modèle sont au lycée, Collège sinon', () => {
		expect(proposedPreset(['2', '1_SPE'])).toBe('lycee');
		expect(proposedPreset(['4', '3'])).toBe('college');
		expect(proposedPreset(['3', '2'])).toBe('college');
		expect(proposedPreset([])).toBe('college');
	});

	it('case cochée : toutes les applications du préréglage proposé', () => {
		expect(defaultCalculatorOption(['T_SPE'])).toEqual({
			preset: 'lycee',
			apps: ['calculs', 'fonctions', 'suites', 'statistiques', 'probabilites', 'resoudre']
		});
		expect(defaultCalculatorOption(['5'])).toEqual({
			preset: 'college',
			apps: ['calculs', 'fonctions', 'statistiques', 'hasard']
		});
	});

	it('changer de préréglage recoche toutes ses applications', () => {
		expect(withPreset('college').apps).toEqual(['calculs', 'fonctions', 'statistiques', 'hasard']);
	});

	it("cocher / décocher garde l'ordre de l'accueil ; la dernière reste cochée", () => {
		const only = { preset: 'lycee' as const, apps: ['suites' as const] };
		expect(toggleApp(only, 'suites')).toBe(only);
		expect(toggleApp(only, 'calculs').apps).toEqual(['calculs', 'suites']);
		expect(toggleApp(only, 'hasard')).toBe(only);
	});

	it('écrit `calculator` seulement si la case est cochée', () => {
		const options: Parameters<typeof applyCalculatorOption>[0] = {};
		applyCalculatorOption(options, null);
		expect('calculator' in options).toBe(false);
		applyCalculatorOption(options, { preset: 'college', apps: ['calculs'] });
		expect(options.calculator).toEqual({ preset: 'college', apps: ['calculs'] });
	});
});

describe('validation à l’enregistrement (K3-E1)', () => {
	it('accepte un réglage juste', () => {
		expect(calculatorOptionSchema.safeParse({ preset: 'lycee', apps: ['calculs'] }).success).toBe(
			true
		);
	});

	it.each([
		['préréglage inconnu', { preset: 'prepa', apps: ['calculs'] }],
		['application hors du préréglage', { preset: 'college', apps: ['suites'] }],
		['application inconnue', { preset: 'lycee', apps: ['tableur'] }],
		['aucune application', { preset: 'lycee', apps: [] }],
		['doublon', { preset: 'lycee', apps: ['calculs', 'calculs'] }],
		['clé de plus', { preset: 'lycee', apps: ['calculs'], touches: ['ln'] }],
		['tableau trop long', { preset: 'lycee', apps: Array(40).fill('calculs') }]
	])('refuse : %s', (_label, value) => {
		expect(calculatorOptionSchema.safeParse(value).success).toBe(false);
	});

	it('le schéma des options du modèle garde `calculator` et refuse une valeur fausse', () => {
		const kept = optionsSchema.safeParse({ calculator: { preset: 'college', apps: ['calculs'] } });
		expect(kept.success && kept.data.calculator).toEqual({ preset: 'college', apps: ['calculs'] });
		expect(optionsSchema.safeParse({ calculator: { preset: 'college', apps: [] } }).success).toBe(
			false
		);
	});
});

describe('lecture côté élève (K3-L2, K3-L3, K3-E1)', () => {
	it('sans réglage : pas de calculatrice', () => {
		expect(readCalculatorOption(undefined)).toBeNull();
		expect(readCalculatorOption({ courseQuestion: true })).toBeNull();
		expect(questionApps(null)).toEqual([]);
	});

	it('une valeur fausse en base : pas de calculatrice, sans exception', () => {
		for (const calculator of [null, 'lycee', 42, { preset: 'prepa', apps: ['calculs'] }, {}]) {
			expect(readCalculatorOption({ calculator })).toBeNull();
		}
	});

	it('une application retirée ou inconnue est ignorée, les autres restent', () => {
		expect(
			readCalculatorOption({ calculator: { preset: 'college', apps: ['tableur', 'calculs', 3] } })
		).toEqual({ preset: 'college', apps: ['calculs'] });
		expect(
			readCalculatorOption({ calculator: { preset: 'college', apps: ['tableur'] } })
		).toBeNull();
	});

	it("l'élève voit les applications cochées, toutes construites depuis Suites (K10a)", () => {
		expect(questionApps({ preset: 'lycee', apps: ['calculs', 'suites'] })).toEqual([
			'calculs',
			'suites'
		]);
		expect(questionApps({ preset: 'lycee', apps: ['suites'] })).toEqual(['suites']);
	});
});

describe('copie dans le champ réponse (décision 7)', () => {
	it('exacte et approchée : deux choix', () => {
		expect(
			copyChoices({ kind: 'answer', exact: '\\sqrt{34}', relation: '≈', approx: '5{,}830952' })
		).toEqual([
			{ kind: 'exact', label: 'Valeur exacte', latex: '\\sqrt{34}' },
			{ kind: 'approx', label: 'Valeur approchée', latex: '5{,}830952' }
		]);
	});

	it('fraction égale à un décimal : « Écriture décimale »', () => {
		expect(
			copyChoices({ kind: 'answer', exact: '\\frac{3}{4}', relation: '=', approx: '0{,}75' }).map(
				(choice) => choice.kind
			)
		).toEqual(['exact', 'decimal']);
	});

	it('une seule valeur : un seul choix', () => {
		expect(copyChoices({ kind: 'answer', exact: '5' })).toHaveLength(1);
		expect(copyChoices({ kind: 'answer', relation: '≈', approx: '0{,}5' })).toEqual([
			{ kind: 'approx', label: 'Valeur approchée', latex: '0{,}5' }
		]);
	});

	it('refus, aide, réponse en texte : rien à copier', () => {
		expect(copyChoices({ kind: 'refusal', message: 'Division par zéro' })).toEqual([]);
		expect(copyChoices({ kind: 'help', lines: ['aide'] })).toEqual([]);
		expect(copyChoices({ kind: 'answer', text: 'vrai' })).toEqual([]);
	});
});
