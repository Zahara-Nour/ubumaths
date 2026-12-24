/**
 * Erreurs prévues sur une case choix écrite par l'auteur (outil 124)
 * ==================================================================
 *
 * Phase 0 (David, 2026-12-23 : « oui ») :
 * - un message par mauvaise option (`answer` = indice d'origine) ; la note ne change pas ;
 * - `plusieurs: oui` : le message de CHAQUE mauvaise option cochée, rien pour un oubli ;
 * - bonne réponse calculée qui tombe sur l'option : message ignoré sur ce tirage ;
 * - refus : option inexistante, deux messages pour une option, message sur une bonne
 *   réponse écrite en dur.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionInstance, QuestionTemplate, TemplateBlank, TestSpec } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { buildSimpleCorrection, type SimpleCorrection } from '../../simple-correction';
import { checkTemplate } from '../../review/check-template';
import { answerErrorKinds } from '../../error-kinds';
import { mayBeChoice } from '../../choice-from-errors';
import { toPublicQuestion } from '../../public-question';
import { validateAnswerDetailed } from '#lib/utils/answer-validator.ts';

// Types
type Variables = QuestionTemplate['variations'][number]['variables'];

// Constantes
const TROIS = '```choix\n- bon\n- faux un\n- faux deux\n```';
const PREMIERS = 'Nombres premiers ?\n\n```choix\nplusieurs: oui\n- 2\n- 9\n- 11\n- 15\n```';
const NEUF = '9 est divisible par 3.';
const QUINZE = '15 est divisible par 5.';

// Functions
function makeTemplate(
	statement: string,
	blanks: TemplateBlank[],
	variables?: Variables
): QuestionTemplate {
	return {
		id: 'test-case-choix-erreurs',
		title: 'Case choix à erreurs prévues',
		status: 'draft',
		variations: [
			{ statement: templateMarkdown(statement), blanks, ...(variables && { variables }) }
		],
		grades: ['6'],
		level: 1
	};
}

function generate(template: QuestionTemplate, seed = 42): QuestionInstance {
	const result = generateInstance(template, seed);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function failure(template: QuestionTemplate): string {
	const result = generateInstance(template, 42);
	expect(result.success).toBe(false);
	return result.success ? '' : result.errors.join(' ');
}

const remarksOf = (r: SimpleCorrection) =>
	r.lines.flatMap((l) => (l.kind === 'remark' ? [l.text] : []));

/** Ce que l'élève lit après avoir répondu `values` */
function remarks(instance: QuestionInstance, ...values: string[]): string[] {
	const answer = { values, latex: values };
	return remarksOf(buildSimpleCorrection(instance, answer));
}

const error = (answer: string, message: string, label?: string) => ({
	answer,
	message,
	...(label && { label })
});

const simple = makeTemplate(TROIS, [
	{ expectedAnswer: '0', expectedErrors: [error('2', 'Piège deux.')] }
]);
const multiple = makeTemplate(PREMIERS, [
	{ expectedAnswer: '0;2', expectedErrors: [error('1', NEUF, 'Neuf'), error('3', QUINZE)] }
]);

// Tests
describe('Case choix : message de la mauvaise option cochée', () => {
	it('le message de l’option cochée, quel que soit l’ordre affiché', () => {
		for (const seed of [1, 2, 3, 4, 5]) {
			const instance = generate(simple, seed);
			expect(remarks(instance, '2')).toEqual(['Piège deux.']);
		}
	});

	it('option sans message, bonne réponse, rien coché : aucun message', () => {
		const instance = generate(simple);
		expect(remarks(instance, '1')).toEqual([]);
		expect(remarks(instance, '0')).toEqual([]);
		expect(remarks(instance, '')).toEqual([]);
	});

	it('la note ne change pas', () => {
		const instance = generate(simple);
		const status = (value: string) =>
			validateAnswerDetailed(instance, { values: [value], latex: [value] }).blanks[0].status;
		expect(status('2')).toBe('incorrect');
		expect(status('0')).toBe('correct');
	});

	it('vrai/faux', () => {
		const instance = generate(
			makeTemplate('```choix\nmelanger: non\n- Vrai\n- Faux\n```', [
				{ expectedAnswer: '1', expectedErrors: [error('0', 'Pas toujours.')] }
			])
		);
		expect(remarks(instance, '0')).toEqual(['Pas toujours.']);
	});

	it('variables du tirage dans le message', () => {
		const instance = generate(
			makeTemplate(
				TROIS,
				[{ expectedAnswer: '0', expectedErrors: [error('1', 'Tu as oublié {{a}}.')] }],
				[{ name: 'a', expression: '7' }]
			)
		);
		expect(remarks(instance, '1')).toEqual(['Tu as oublié 7.']);
	});

	it('deux cases : chaque message sur sa case', () => {
		const instance = generate(
			makeTemplate(`${TROIS}\n\n${TROIS}`, [
				{ expectedAnswer: '0', expectedErrors: [error('1', 'Case une.')] },
				{ expectedAnswer: '0', expectedErrors: [error('1', 'Case deux.')] }
			])
		);
		expect(remarks(instance, '0', '1')).toEqual(['Case deux.']);
	});
});

describe('Case choix à plusieurs réponses', () => {
	it('le message de chaque mauvaise option cochée, rien pour la bonne oubliée', () => {
		const instance = generate(multiple);
		expect(remarks(instance, '0;1;3')).toEqual([NEUF, QUINZE]);
		expect(remarks(instance, '0;1;2')).toEqual([NEUF]);
		expect(remarks(instance, '0')).toEqual([]);
	});

	it('panneau du prof : une erreur par mauvaise option, sous son nom', () => {
		const instance = generate(multiple);
		const values = ['0;1;3'];
		const detail = validateAnswerDetailed(instance, { values, latex: values });
		expect(answerErrorKinds(instance, detail, values, 'incorrect')).toEqual({
			kinds: [
				{ blank: 1, expected: 'Neuf' },
				{ blank: 1, expected: QUINZE }
			],
			unrecognized: 0
		});
	});
});

describe('Deux options au même message', () => {
	it('dit une fois à l’élève et au prof (clé de liste unique)', () => {
		const instance = generate(
			makeTemplate(PREMIERS, [
				{ expectedAnswer: '0;2', expectedErrors: [error('1', 'M', 'N'), error('3', 'M', 'N')] }
			])
		);
		const values = ['1;3'];
		const detail = validateAnswerDetailed(instance, { values, latex: values });
		expect(remarks(instance, '1;3')).toEqual(['M']);
		expect(answerErrorKinds(instance, detail, values, 'incorrect').kinds).toEqual([
			{ blank: 1, expected: 'N' }
		]);
	});
});

describe('Case choix : bonne réponse calculée', () => {
	const at = (k: string, expectedAnswer: string, statement: string) =>
		generate(
			makeTemplate(
				statement,
				[{ expectedAnswer, expectedErrors: [error('0', 'M0.'), error('1', 'M1.')] }],
				[{ name: 'k', expression: k }]
			)
		);

	it('message de l’option juste sur ce tirage : ignoré', () => {
		const instance = at('1', '{{k}}', TROIS);
		expect(remarks(instance, '0')).toEqual(['M0.']);
		expect(instance.blanks?.[0].expectedErrors?.map((e) => e.message)).toEqual(['M0.']);
	});

	it('plusieurs réponses : une bonne option cochée seule ne reçoit pas de message', () => {
		const instance = at('1', '{{k}};2', PREMIERS);
		expect(remarks(instance, '1')).toEqual([]);
		expect(remarks(instance, '0;1')).toEqual(['M0.']);
	});

	it('tous les messages ignorés : le modèle se génère', () => {
		const t = makeTemplate(
			TROIS,
			[{ expectedAnswer: '{{k}}', expectedErrors: [error('1', 'M1.')] }],
			[{ name: 'k', expression: '1' }]
		);
		expect(generate(t).blanks?.[0].expectedErrors).toBeUndefined();
	});

	it('numéro d’option calculé ; deux calculés égaux : le premier écrit', () => {
		const t = makeTemplate(
			TROIS,
			[
				{
					expectedAnswer: '0',
					expectedErrors: [error('{{k}}', 'Premier.'), error('{{eval:k+0}}', 'Second.')]
				}
			],
			[{ name: 'k', expression: '1' }]
		);
		expect(remarks(generate(t), '1')).toEqual(['Premier.']);
	});
});

describe('Case choix : refus à l’auteur', () => {
	const refused = (expectedErrors: TemplateBlank['expectedErrors'], expectedAnswer = '0') =>
		failure(makeTemplate(TROIS, [{ expectedAnswer, expectedErrors }]));

	it('option inexistante ou illisible', () => {
		expect(refused([error('3', 'M')])).toMatch(/erreur prévue 1.*hors des choix \(0 à 2\)/);
		expect(refused([error('faux un', 'M')])).toMatch(/erreur prévue 1.*indice/);
		expect(refused([error('1;2', 'M')])).toMatch(/erreur prévue 1.*indice/);
	});

	it('deux messages pour la même option', () => {
		expect(refused([error('1', 'M'), error('1', 'N')])).toMatch(/erreur prévue 2.*déjà/);
	});

	it('message sur la bonne réponse écrite en dur', () => {
		expect(refused([error('0', 'M')])).toMatch(/erreur prévue 1.*bonne réponse/);
	});
});

describe('Case choix : ce qui ne bouge pas', () => {
	it('même graine, même ordre affiché avec ou sans messages', () => {
		const bare = makeTemplate(TROIS, [{ expectedAnswer: '0' }]);
		for (const seed of [1, 2, 3]) {
			expect(generate(simple, seed).blanks?.[0].choice).toEqual(
				generate(bare, seed).blanks?.[0].choice
			);
		}
	});

	it('la publication accepte le modèle, simple et plusieurs réponses', () => {
		const spec = (answer: string, expectedErrorMessage?: string): TestSpec => ({
			description: answer,
			variationIndex: 0,
			variables: {},
			answers: [answer],
			expected: expectedErrorMessage
				? { status: 'incorrect', expectedErrorMessage }
				: { status: 'correct' }
		});
		const reasons = (template: QuestionTemplate, testSpecs: TestSpec[]) =>
			checkTemplate({ ...template, testSpecs }).reasons;
		expect(reasons(simple, [spec('0'), spec('2', 'Piège deux.')])).toEqual([]);
		// Une spec peut nommer le message de n'importe quelle option cochée
		expect(reasons(multiple, [spec('0;2'), spec('0;1;3', QUINZE)])).toEqual([]);
	});

	it('évaluation notée : aucun message envoyé à l’élève', () => {
		expect(
			JSON.stringify(toPublicQuestion(generate(simple), { position: 0, delaySeconds: 30 }))
		).not.toContain('Piège');
	});

	it('jamais proposée « en QCM » : elle l’est déjà', () => {
		expect(mayBeChoice(simple.variations[0])).toBe(false);
		// Énoncé partagé par les variations
		const { statement, ...inherited } = simple.variations[0];
		expect(mayBeChoice(inherited, statement)).toBe(false);
	});
});
