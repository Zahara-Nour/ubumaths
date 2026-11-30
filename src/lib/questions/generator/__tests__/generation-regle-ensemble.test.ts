/**
 * Règle `ensemble` (outil 90, lot `case-ensemble`) : la réponse est juste si elle
 * appartient à un ensemble écrit par le modèle, en notation de classe
 * (`]{{m}};{{M}}[ \setminus \{{{a}}\}`, `]-1;0[ \cup ]2;3[`). Exemple d'élève :
 * « donne une valeur de k telle que f(x) = k ait exactement 2 solutions ».
 * Avec `rulesSuffice`, la règle décide seule ; message neutre, ou celui de l'auteur.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionTemplate, TemplateBlank } from '../../types';
import { templateMarkdown, type Variable } from '#lib/ubumark/index.ts';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import { validationRuleSchema } from '#lib/questions/template-schema.ts';

// ============================================================================
// HELPERS
// ============================================================================

function makeTemplate(blank: TemplateBlank, variables: Variable[] = []): QuestionTemplate {
	return {
		id: 'test-regle-ensemble',
		title: 'Règle ensemble',
		status: 'draft',
		variations: [
			{
				statement: templateMarkdown('Donne une valeur de k qui convient : $k = ?$'),
				blanks: [blank],
				variables
			}
		],
		grades: ['2'],
		level: 1
	};
}

function ensembleBlank(ensemble: string, overrides?: Partial<TemplateBlank>): TemplateBlank {
	return {
		expectedAnswer: '\\frac{5}{2}',
		rulesSuffice: true,
		validationRules: [{ type: 'ensemble', ensemble }],
		...overrides
	};
}

function verdict(template: QuestionTemplate, answer: string) {
	const result = generateInstance(template, 42);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return validateAnswer([answer], result.instance, [answer]);
}

const deuxBosses = makeTemplate(ensembleBlank(']-1;0[ \\cup ]2;3['));

const avecVariables = makeTemplate(
	ensembleBlank(']{{m}};{{M}}[ \\setminus \\{{{a}}\\}', { expectedAnswer: '3' }),
	[
		{ name: 'm', expression: '-3' },
		{ name: 'M', expression: '4' },
		{ name: 'a', expression: '1' }
	]
);

// ============================================================================
// NOMINAL
// ============================================================================

describe('règle ensemble — cas nominal', () => {
	it.each(['\\frac{5}{2}', '2{,}5', '2.5', '-\\frac{1}{2}', '\\frac{9}{4}'])(
		'%s, dans ]-1;0[ ∪ ]2;3[, est juste',
		(answer) => {
			expect(verdict(deuxBosses, answer)).toMatchObject({ isCorrect: true, status: 'correct' });
		}
	);

	it.each(['1', '5', '-2'])('%s, hors de l’ensemble, est faux', (answer) => {
		expect(verdict(deuxBosses, answer).isCorrect).toBe(false);
	});

	it('lit les variables du tirage, valeur exclue comprise', () => {
		expect(verdict(avecVariables, '-2').isCorrect).toBe(true);
		expect(verdict(avecVariables, '3').isCorrect).toBe(true);
		expect(verdict(avecVariables, '1').isCorrect).toBe(false);
		expect(verdict(avecVariables, '4').isCorrect).toBe(false);
	});
});

// ============================================================================
// LIMITES
// ============================================================================

describe('règle ensemble — cas limites', () => {
	it('variable négative mise entre parenthèses : ]{{m}}^2;20[ avec m = −3 vaut ]9;20[', () => {
		const carre = makeTemplate(ensembleBlank(']{{m}}^2;20[', { expectedAnswer: '10' }), [
			{ name: 'm', expression: '-3' }
		]);
		expect(verdict(carre, '0').isCorrect).toBe(false);
		expect(verdict(carre, '10').isCorrect).toBe(true);
	});

	it('marqueur calculé {{eval:…}} : borne et valeur exclue', () => {
		const calcule = makeTemplate(
			ensembleBlank(']{{eval:m-1}};4[ \\setminus \\{{{eval:m/3}}\\}', { expectedAnswer: '1' }),
			[{ name: 'm', expression: '1' }]
		);
		// m = 1 : ]0;4[ privé de 1/3
		expect(verdict(calcule, '1').isCorrect).toBe(true);
		expect(verdict(calcule, '0').isCorrect).toBe(false);
		expect(verdict(calcule, '\\frac{1}{3}').isCorrect).toBe(false);
		expect(verdict(calcule, '-\\frac{1}{2}').isCorrect).toBe(false);
	});

	it('nombre écrit avec une espace (12\\ 000) : lu comme les autres règles', () => {
		const grand = makeTemplate(ensembleBlank(']1000;20000[', { expectedAnswer: '5000' }));
		expect(verdict(grand, '12\\ 000').status).not.toBe('incorrect');
	});

	it.each(['-1', '0', '2', '3'])('borne ouverte %s : fausse', (answer) => {
		expect(verdict(deuxBosses, answer).isCorrect).toBe(false);
	});

	it('borne fermée : juste', () => {
		const ferme = makeTemplate(ensembleBlank('[2;3]'));
		expect(verdict(ferme, '2').isCorrect).toBe(true);
		expect(verdict(ferme, '3').isCorrect).toBe(true);
	});

	it('borne fractionnaire jugée exactement (1/3 n’est pas dans ]0;1/3[)', () => {
		const tiers = makeTemplate(
			ensembleBlank(']0;\\frac{1}{3}[', { expectedAnswer: '\\frac{1}{4}' })
		);
		expect(verdict(tiers, '\\frac{1}{3}').isCorrect).toBe(false);
		expect(verdict(tiers, '\\frac{1}{4}').isCorrect).toBe(true);
	});

	it('√5 : forme refusée, comme dans toute case rulesSuffice (nombre simple ou fraction)', () => {
		expect(verdict(deuxBosses, '\\sqrt{5}').status).toBe('bad_form');
	});

	it('ensemble fini {2;5} : seules ces valeurs', () => {
		const fini = makeTemplate(ensembleBlank('\\{2;5\\}', { expectedAnswer: '2' }));
		expect(verdict(fini, '5').isCorrect).toBe(true);
		expect(verdict(fini, '3').isCorrect).toBe(false);
	});

	it('sans rulesSuffice, la règle reste une pré-condition', () => {
		const precondition = makeTemplate(
			ensembleBlank(']-1;0[ \\cup ]2;3[', { rulesSuffice: undefined })
		);
		expect(verdict(precondition, '\\frac{5}{2}').isCorrect).toBe(true);
		// Dans l'ensemble mais pas l'attendue : faux
		expect(verdict(precondition, '2{,}6').isCorrect).toBe(false);
	});
});

// ============================================================================
// MESSAGES
// ============================================================================

describe('règle ensemble — messages', () => {
	it('rulesSuffice : réponse fausse sans message qui donne les bornes', () => {
		const result = verdict(deuxBosses, '5');
		expect(result.isCorrect).toBe(false);
		expect(result.feedback ?? '').not.toMatch(/-1|3|\\cup|∪/);
	});

	it('rulesSuffice : le message de l’auteur est montré', () => {
		const auteur = makeTemplate({
			expectedAnswer: '\\frac{5}{2}',
			rulesSuffice: true,
			validationRules: [
				{
					type: 'ensemble',
					ensemble: ']-1;0[ \\cup ]2;3[',
					description: "Pour cette valeur, l'équation n'a pas exactement 2 solutions."
				}
			]
		});
		expect(verdict(auteur, '5').feedback).toBe(
			"Pour cette valeur, l'équation n'a pas exactement 2 solutions."
		);
	});

	it('pré-condition : message neutre, sans les bornes', () => {
		const precondition = makeTemplate(
			ensembleBlank(']-1;0[ \\cup ]2;3[', { rulesSuffice: undefined })
		);
		const feedback = verdict(precondition, '5').feedback ?? '';
		expect(feedback).toBe('Cette valeur ne convient pas.');
	});
});

// ============================================================================
// ERREURS
// ============================================================================

describe('règle ensemble — erreurs', () => {
	it.each(['x', ''])('saisie « %s » : fausse', (answer) => {
		expect(verdict(deuxBosses, answer).isCorrect).toBe(false);
	});

	it('ensemble illisible : tirage refusé, message situé', () => {
		const result = generateInstance(makeTemplate(ensembleBlank('abc')), 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(/Case 1.*ensemble/);
	});

	it('ensemble vide : tirage refusé', () => {
		const result = generateInstance(makeTemplate(ensembleBlank(']2;2[')), 42);
		expect(result.success).toBe(false);
		if (result.success) return;
		expect(result.errors.join(' ')).toMatch(/vide/);
	});

	it('variable inconnue dans l’ensemble : tirage refusé', () => {
		const result = generateInstance(makeTemplate(ensembleBlank(']{{m}};3[')), 42);
		expect(result.success).toBe(false);
	});

	it('schéma : ensemble vide refusé, règle bien formée acceptée', () => {
		expect(validationRuleSchema.safeParse({ type: 'ensemble', ensemble: '' }).success).toBe(false);
		expect(
			validationRuleSchema.safeParse({ type: 'ensemble', ensemble: ']-1;0[ \\cup ]2;3[' }).success
		).toBe(true);
	});
});
