/**
 * Message « Fonction inconnue » d'un modèle de questions (écart V272)
 * ====================================================================
 *
 * Le message citait les fonctions d'un élève seulement : ni `factorial`, ni `binom`, ni
 * `gcd`, ni `mod`, que les `{{eval:…}}` d'un modèle savent calculer. Décision de David du
 * 2026-12-18 : les citer en plus dans le message des modèles ; le message de l'élève et la
 * complétion de l'Atelier (`SHOWN_FUNCTIONS`) ne changent pas.
 */
import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { SHOWN_FUNCTIONS, unknownFunctionMessage } from '#lib/mathAST/parser/custom/tokenizer.ts';
import type { QuestionTemplate } from '../../types';

// Fixtures

function template(statement: string, variables: { name: string; expression: string }[] = []) {
	return {
		id: 't',
		type: 'fill_in_blanks',
		level: 1,
		grades: ['2'],
		title: 't',
		variations: [{ statement: `${statement} [_]`, blanks: [{ expectedAnswer: '1' }], variables }]
	} as unknown as QuestionTemplate;
}

function errorsOf(t: QuestionTemplate): string {
	const result = generateInstance(t, 1);
	if (result.success) throw new Error('génération réussie, échec attendu');
	return result.errors.join(' ; ');
}

const TEMPLATE_FUNCTIONS = ['factorial', 'binom', 'gcd', 'mod'];

describe('V272 — fonction inconnue dans un modèle', () => {
	it.each([
		['dans l’énoncé', template('$x = {{eval:fact(3)}}$')],
		['dans une variable', template('$x = {{a}}$', [{ name: 'a', expression: '{{eval:fact(3)}}' }])]
	])('%s : les fonctions des modèles sont citées', (_where, t) => {
		const message = errorsOf(t);
		expect(message).toContain('Fonction inconnue : fact.');
		for (const name of TEMPLATE_FUNCTIONS) expect(message).toContain(name);
	});

	it('elles se calculent bien dans un modèle', () => {
		const result = generateInstance(
			template(
				'$x = {{eval:factorial(3)}}+{{eval:binom(4,2)}}+{{eval:gcd(4,6)}}+{{eval:mod(7,3)}}$'
			),
			1
		);
		expect(result.success && String(result.instance.statement)).toContain('6 + 6 + 2 + 1');
	});

	it('le message d’un élève et la liste de l’Atelier ne changent pas', () => {
		for (const name of TEMPLATE_FUNCTIONS) {
			expect(unknownFunctionMessage('fact')).not.toContain(name);
			expect(SHOWN_FUNCTIONS).not.toContain(name);
		}
	});
});
