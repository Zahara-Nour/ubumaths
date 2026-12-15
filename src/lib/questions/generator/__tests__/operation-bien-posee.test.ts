/**
 * QCM « Quelle addition est bien posée ? » : trois blocs ```operation `cases: termes`
 * dans un bloc choix (phase 0 : `docs/wip/operation-alignement-progress.md`).
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';

const option = (...settings: string[]) => [
	'- ```operation',
	'  calcul: {{a}} + {{b}}',
	'  cases: termes',
	...settings.map((s) => `  ${s}`),
	'  ```'
];

const STATEMENT = [
	'Quelle addition est bien posée ?',
	'',
	'````choix',
	...option(),
	...option('alignement: gauche'),
	...option('alignement: droite'),
	'````'
].join('\n');

function template(statement: string): QuestionTemplate {
	return {
		id: 't',
		title: 'Quelle addition est bien posée ?',
		status: 'draft',
		grades: ['CM1'],
		level: 1,
		variations: [
			{
				statement: templateMarkdown(statement),
				variables: [
					{ name: 'a', expression: '125,4' },
					{ name: 'b', expression: '3,75' }
				],
				blanks: [{ expectedAnswer: '0' }]
			}
		]
	} as QuestionTemplate;
}

describe('QCM d’opérations bien ou mal posées', () => {
	it('une seule case, le choix ; les opérations n’en portent pas', () => {
		const result = generateInstance(template(STATEMENT), 42);
		if (!result.success) throw new Error(result.errors.join(' ; '));
		expect(result.instance.blanks).toHaveLength(1);
		// Seul le bloc choix reçoit `case: 0`
		expect(String(result.instance.statement).match(/case:\s*\d/g)).toEqual(['case: 0']);
		expect(String(result.instance.statement)).toContain('alignement: gauche');
	});

	it('le modèle est valide', () => {
		const t = template(STATEMENT);
		expect(validateTemplate(t)).toEqual([]);
	});
});
