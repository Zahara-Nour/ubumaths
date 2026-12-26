/**
 * Question « schéma en barres à compléter » (bloc ```schema-barres à valeurs cachées `?12`,
 * outil n° 32 ; phase 0 : `docs/wip/outil-schema-barres-progress.md` § 2)
 *
 * Une case par valeur cachée, N, N + 1… dans l'ordre de lecture du schéma, seul N posé
 * (`case: N`) ; réponse attendue = le nombre caché, jamais écrite dans le modèle ; jugée
 * comme un nombre.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import { validateTemplate } from '../../validators/template-validator';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { buildSimpleCorrection } from '../../simple-correction';
import { toPublicQuestion } from '../../public-question';
import { findUnmaskedAnswers } from '../../masked-statement';
import { parseSchemaBarresContent } from '#lib/ubumark/parser/schema-barres-parser.ts';

function template(
	variation: Omit<QuestionVariation, 'statement'> & { statement: string },
	options?: QuestionTemplate['options']
) {
	return {
		id: 'test-schema-barres',
		title: 'Schéma à compléter',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['6'],
		level: 1,
		...(options && { options })
	} as QuestionTemplate;
}

const schema = (...body: string[]) => ['```schema-barres', ...body, '```'].join('\n');
const CORPS = ['Tom : ?', 'Léa : ? ; ?12', 'total : ?84 billes'];
const ENONCE = `Léa et Tom ont 84 billes ; Léa en a 12 de plus. Complète le schéma.\n\n${schema(...CORPS)}`;

function generate(t: QuestionTemplate, seed = 42) {
	const result = generateInstance(t, seed);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function generationErrors(t: QuestionTemplate): string {
	const result = generateInstance(t, 42);
	expect(result.success).toBe(false);
	return result.success ? '' : result.errors.join(' ; ');
}

describe('assignBlankIndices — schéma à compléter', () => {
	it('une case math par valeur cachée, `case:` posée dans le bloc', () => {
		const result = assignBlankIndices(schema(...CORPS));
		expect(result.totalBlanks).toBe(2);
		expect(result.blankTypes).toEqual(['math', 'math']);
		expect(result.statement).toBe(schema('case: 0', ...CORPS));
		expect(result.buildBlanks).toEqual({
			0: { kind: 'schema-barres', source: CORPS.join('\n'), point: 0 },
			1: { kind: 'schema-barres', source: CORPS.join('\n'), point: 1 }
		});
	});

	it('après une case du texte : numérotées à la suite', () => {
		const result = assignBlankIndices(`$x = ?$\n\n${schema(...CORPS)}`);
		expect(result.totalBlanks).toBe(3);
		expect(result.statement).toContain('case: 1');
	});

	it('schéma sans valeur cachée : aucune case', () => {
		expect(assignBlankIndices(schema('Tom : ?', 'Léa : ? ; 12')).totalBlanks).toBe(0);
	});

	it('bloc dans une liste : pas de case, signalé', () => {
		const statement = ['- Complète :', '', '  ```schema-barres', '  Tom : ?3', '  ```'].join('\n');
		const result = assignBlankIndices(statement);
		expect(result.totalBlanks).toBe(0);
		expect(result.buildErrors?.join(' ')).toMatch(
			/Un schéma en barres à compléter doit être au premier niveau/
		);
	});
});

describe('schéma à compléter : les cases et leurs réponses', () => {
	it('réponses attendues tirées du bloc, jugées comme des nombres', () => {
		const instance = generate(template({ statement: ENONCE }));
		const blanks = instance.blanks!;
		expect(blanks.map((b) => [b.type, b.construire, b.expectedAnswer])).toEqual([
			['math', 'schema-barres', '12'],
			['math', 'schema-barres', '84']
		]);
		expect(isBlankValueCorrect('12', blanks[0], instance)).toBe(true);
		expect(isBlankValueCorrect('13', blanks[0], instance)).toBe(false);
		expect(validateAnswer(['12', '84'], instance, ['12', '84']).isCorrect).toBe(true);
	});

	it('décimal à virgule et milliers espacés : attendu en nombre, virgule acceptée', () => {
		const instance = generate(template({ statement: schema('A : ?2,5 ; ?1 000') }));
		const [decimal, mille] = instance.blanks!;
		expect(decimal.expectedAnswer).toBe('2.5');
		expect(mille.expectedAnswer).toBe('1000');
		expect(isBlankValueCorrect('2{,}5', decimal, instance)).toBe(true);
		expect(isBlankValueCorrect('1000', mille, instance)).toBe(true);
	});

	it('variables dans le bloc', () => {
		const t = template({
			statement: schema('Tom : ?', 'Léa : ? ; ?{{d}}', 'total : ?{{eval:d+40}}'),
			variables: [{ name: 'd', expression: '2..9' }]
		});
		for (let seed = 0; seed < 5; seed++) {
			const instance = generate(t, seed);
			const [d, s] = instance.blanks!;
			expect(Number(s.expectedAnswer) - Number(d.expectedAnswer)).toBe(40);
		}
	});

	it('bloc mal écrit : refusé au prof', () => {
		expect(generationErrors(template({ statement: schema('Tom : ?3 ; ?abc') }))).toMatch(
			/Case 1 \(schéma en barres à compléter\).*après « \? », un nombre/
		);
	});

	it('`case:` écrite par le prof : refusée', () => {
		expect(generationErrors(template({ statement: schema('case: 0', ...CORPS) }))).toMatch(
			/case: est posée automatiquement/
		);
	});

	it('réponse écrite dans blanks[] pour une case du schéma : refusée', () => {
		expect(
			generationErrors(
				template({
					statement: schema(...CORPS),
					blanks: [{ expectedAnswer: '12' }, { expectedAnswer: '' }]
				})
			)
		).toMatch(/Case 1.*nombre caché du schéma/);
	});

	it('« ordre indifférent » : refusé', () => {
		expect(
			generationErrors(template({ statement: schema(...CORPS) }, { orderIndependent: true }))
		).toMatch(/ordre indifférent/);
	});

	it('dans une case « choix » : refusé', () => {
		const option = ['- ```schema-barres', '  Tom : ?3', '  ```'];
		const result = assignBlankIndices(['````choix', ...option, '- non', '````'].join('\n'));
		expect(result.choiceErrors?.join(' ')).toMatch(
			/Un schéma en barres à compléter doit être au premier niveau/
		);
	});

	it('le validateur de modèle accepte une question sans blanks[] à schéma', () => {
		const errors = validateTemplate(template({ statement: schema(...CORPS) }));
		expect(errors.join(' ')).not.toMatch(/requires blanks/);
	});

	it('copie corrigée : une ligne pour le schéma, ses réponses rang par rang', () => {
		const instance = generate(template({ statement: ENONCE }));
		const builds = buildSimpleCorrection(instance, { values: ['12', '80'] }).lines.filter(
			(l) => l.kind === 'build'
		);
		expect(builds).toHaveLength(1);
		expect(builds[0]).toMatchObject({
			kind: 'build',
			buildKind: 'schema-barres',
			status: 'incorrect',
			answers: [
				{ answer: '12', status: 'correct' },
				{ answer: '80', status: 'incorrect' }
			]
		});
	});
});

describe('évaluation notée', () => {
	it('l’énoncé envoyé a des `??` : les nombres cachés ne partent pas', () => {
		const full = generate(template({ statement: ENONCE }));
		const { statement } = toPublicQuestion(full, { position: 0, delaySeconds: 20 });
		const body = statement.split('```schema-barres\n')[1].split('\n```')[0];
		expect(body).toBe(['case: 0', 'Tom : ?', 'Léa : ? ; ??', 'total : ?? billes'].join('\n'));
		const masked = parseSchemaBarresContent(body);
		expect(masked.errors).toEqual([]);
		expect(masked.spec?.cases).toEqual(['', '']);
		expect(findUnmaskedAnswers(statement)).toEqual([]);
	});

	it('la garde voit un schéma non masqué', () => {
		expect(findUnmaskedAnswers(ENONCE)).toEqual(['schema-barres']);
	});
});

describe('schéma à compléter — revue', () => {
	it('valeur tirée négative : refusée au prof, jamais une question sans case', () => {
		const t = template({
			statement: schema('Tom : ? ; ?{{a}}'),
			variables: [{ name: 'a', expression: '-9..-2' }]
		});
		expect(generationErrors(t)).toMatch(/après « \? », un nombre/);
	});

	it('parts en nombre variable (`?{{if:…}}`, modèle publié) : affichage seul, aucune case', () => {
		const t = template({
			statement: `Combien ? $x = ?$\n\n${schema('Tom : ? ; ?{{if:n>2| ; ?|}}')}`,
			variables: [{ name: 'n', expression: '2..4' }],
			blanks: [{ expectedAnswer: '3' }]
		});
		expect(validateTemplate(t)).toEqual([]);
		expect(generate(t).blanks).toHaveLength(1);
	});
});
