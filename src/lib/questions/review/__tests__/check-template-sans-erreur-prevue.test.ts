/**
 * Avertissement : case qui pourrait porter une erreur prévue et n'en a aucune (2026-12-13)
 *
 * Demande de David : `checkTemplate` (donc `pnpm question:specs` et le contrôle des lots)
 * signale les cases à écriture mathématique ordinaire sans erreur prévue. Un avertissement,
 * jamais un refus : le verdict ne change pas.
 */
import { describe, it, expect } from 'vitest';
import { checkTemplate } from '../check-template';
import type { QuestionTemplate } from '#lib/questions/types.ts';

const ERREUR = { answer: '{{eval:a-b}}', message: 'Tu as soustrait au lieu d’additionner.' };

function modele(
	variations: Record<string, unknown>[],
	extra: Record<string, unknown> = {}
): QuestionTemplate {
	return {
		id: 't',
		title: 't',
		grades: ['6'],
		level: 1,
		status: 'draft',
		variations: variations.map((variation) => ({
			variables: [
				{ name: 'a', expression: '5..9' },
				{ name: 'b', expression: '1..4' }
			],
			...variation
		})),
		...extra
	} as unknown as QuestionTemplate;
}

const SOMME = 'Calcule ${{a}}+{{b}}=?$';

const avertissements = (template: QuestionTemplate) =>
	checkTemplate(template, { instances: 5 }).warnings.filter((warning) =>
		warning.includes('erreur prévue')
	);

describe('avertissement « case sans erreur prévue »', () => {
	it('signale une case mathématique sans erreur prévue', () => {
		const [warning, ...rest] = avertissements(
			modele([{ statement: SOMME, blanks: [{ expectedAnswer: '{{eval:a+b}}' }] }])
		);
		expect(rest).toEqual([]);
		expect(warning).toContain('variation 1 (case 1)');
	});

	it('ne dit rien quand la case porte une erreur prévue', () => {
		expect(
			avertissements(
				modele([
					{
						statement: SOMME,
						blanks: [{ expectedAnswer: '{{eval:a+b}}', expectedErrors: [ERREUR] }]
					}
				])
			)
		).toEqual([]);
	});

	it('une seule ligne par modèle, qui nomme les variations et les cases en cause', () => {
		const warnings = avertissements(
			modele([
				{
					statement: SOMME,
					blanks: [{ expectedAnswer: '{{eval:a+b}}', expectedErrors: [ERREUR] }]
				},
				{
					statement: 'Calcule ${{a}}+{{b}}=?$ et ${{a}}-{{b}}=?$',
					blanks: [{ expectedAnswer: '{{eval:a+b}}' }, { expectedAnswer: '{{eval:a-b}}' }]
				}
			])
		);
		expect(warnings).toHaveLength(1);
		expect(warnings[0]).toContain('variation 2 (cases 1, 2)');
		expect(warnings[0]).not.toContain('variation 1');
	});

	it('ne dit rien pour une case à choix (elle ne peut pas porter d’erreur prévue)', () => {
		expect(
			avertissements(
				modele([
					{
						statement: 'Vrai ?\n\n```choix\n- oui\n- non\n```',
						blanks: [{ expectedAnswer: '0' }]
					}
				])
			)
		).toEqual([]);
	});

	it('ne dit rien pour une case jugée par ses règles seules', () => {
		expect(
			avertissements(
				modele([
					{
						statement: SOMME,
						blanks: [{ expectedAnswer: '{{eval:a+b}}', rulesSuffice: true }]
					}
				])
			)
		).toEqual([]);
	});

	it('case portée par un bloc omise de `blanks` : la case suivante garde ses erreurs prévues', () => {
		// `blanks` n'a qu'une entrée (la case mathématique) : son rang n'est pas celui de l'énoncé
		const template = modele([
			{
				statement: '```operation\ncalcul: 45 + 37\n```\n\n' + SOMME,
				blanks: [{ expectedAnswer: '{{eval:a+b}}', expectedErrors: [ERREUR] }]
			}
		]);
		expect(checkTemplate(template, { instances: 5 }).generation.failures).toEqual([]);
		expect(avertissements(template)).toEqual([]);
	});

	it('ne change pas le verdict', () => {
		const avec = checkTemplate(
			modele([{ statement: SOMME, blanks: [{ expectedAnswer: '{{eval:a+b}}' }] }]),
			{ instances: 5 }
		);
		const sans = checkTemplate(
			modele([
				{ statement: SOMME, blanks: [{ expectedAnswer: '{{eval:a+b}}', expectedErrors: [ERREUR] }] }
			]),
			{ instances: 5 }
		);
		expect(avec.generation.failures).toEqual([]);
		expect(avec.passed).toBe(sans.passed);
		expect(avec.reasons.filter((reason) => reason.includes('erreur prévue'))).toEqual([]);
	});
});
