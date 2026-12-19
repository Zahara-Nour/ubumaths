/**
 * Erreurs prévues sur une case texte (outil 103, lot `case-texte`)
 * ================================================================
 *
 * Phase 0 (David, 2026-11-30 : « je te suis ») :
 * - Q1 : l'erreur prévue se reconnaît avec la tolérance de la bonne réponse
 *   (casse, accents, une faute de frappe dès 5 lettres) ;
 * - Q2 : une erreur prévue que la correction jugerait juste (l'attendu, une
 *   autre réponse juste, à une faute près) fait refuser le modèle, message pour le prof ;
 * - case texte TAPÉE seulement : choix, figure, tableau restent refusés.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { buildSimpleCorrection, type SimpleCorrection } from '../../simple-correction';
import { checkTemplate } from '../../review/check-template';
import { answerErrorKinds } from '../../error-kinds';
import { validateAnswerDetailed } from '#lib/utils/answer-validator.ts';

// Constantes

const CREUSE = 'Une sphère est creuse : le solide plein est une boule.';

// Functions

function makeTemplate(
	statement: string,
	blanks: TemplateBlank[],
	variables?: QuestionTemplate['variations'][number]['variables']
): QuestionTemplate {
	return {
		id: 'test-case-texte-erreurs',
		title: 'Case texte à erreurs prévues',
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

const answer = (values: string[]) => ({ values, latex: values });
const remarks = (r: SimpleCorrection) =>
	r.lines.flatMap((l) => (l.kind === 'remark' ? [l.text] : []));

const boule = makeTemplate('Nom du solide plein : [_]', [
	{ expectedAnswer: 'boule', expectedErrors: [{ answer: 'sphère', message: CREUSE }] }
]);

describe('Case texte : message de l’erreur prévue', () => {
	it('la case porte son erreur prévue résolue', () => {
		const blank = generate(boule).blanks?.[0];
		expect(blank?.expectedErrors).toEqual([
			{ answer: 'sphère', answerLatex: 'sphère', message: CREUSE }
		]);
	});

	it('nominal : « sphère » est faux et reçoit son message', () => {
		const r = buildSimpleCorrection(generate(boule), answer(['sphère']));
		expect(r.status).toBe('incorrect');
		expect(remarks(r)).toEqual([CREUSE]);
	});

	it.each([['Sphère'], ['SPHERE'], ['sphere'], ['sphre'], ['sphère.']])(
		'Q1 : « %s » reçoit le message de « sphère »',
		(typed) => {
			const r = buildSimpleCorrection(generate(boule), answer([typed]));
			expect(r.status).toBe('incorrect');
			expect(remarks(r)).toEqual([CREUSE]);
		}
	);

	it('une autre réponse fausse ne reçoit pas le message', () => {
		const r = buildSimpleCorrection(generate(boule), answer(['cube']));
		expect(r.status).toBe('incorrect');
		expect(remarks(r)).not.toContain(CREUSE);
	});

	it('la bonne réponse ne reçoit rien', () => {
		const r = buildSimpleCorrection(generate(boule), answer(['Boule']));
		expect(r.status).toBe('correct');
		expect(remarks(r)).toEqual([]);
	});

	it('Q1 : mot court (« cône »), pas de faute de frappe permise', () => {
		const cylindre = makeTemplate('Nom du solide : [_]', [
			{
				expectedAnswer: 'cylindre',
				expectedErrors: [{ answer: 'cône', message: 'Un cône a une seule base.' }]
			}
		]);
		const instance = generate(cylindre);
		expect(remarks(buildSimpleCorrection(instance, answer(['Cone'])))).toEqual([
			'Un cône a une seule base.'
		]);
		expect(remarks(buildSimpleCorrection(instance, answer(['cine'])))).not.toContain(
			'Un cône a une seule base.'
		);
	});

	it('avec d’autres réponses justes : chacune reste juste, l’erreur garde son message', () => {
		const pave = makeTemplate('Nom du solide : [_]', [
			{
				expectedAnswer: 'pavé droit',
				alsoAccepted: ['pavé'],
				expectedErrors: [{ answer: 'cube', message: 'Ses faces ne sont pas toutes carrées.' }]
			}
		]);
		const instance = generate(pave);
		expect(buildSimpleCorrection(instance, answer(['pavé'])).status).toBe('correct');
		expect(remarks(buildSimpleCorrection(instance, answer(['cube'])))).toEqual([
			'Ses faces ne sont pas toutes carrées.'
		]);
	});

	it('l’erreur prévue compte sous son nom dans les types d’erreur du prof', () => {
		const instance = generate(boule);
		const values = ['sphère'];
		const detail = validateAnswerDetailed(instance, answer(values));
		const kinds = answerErrorKinds(instance, detail, values, 'incorrect');
		expect(kinds.kinds).toEqual([{ blank: 1, expected: CREUSE }]);
	});

	it('le rejeu de `checkTemplate` accepte le modèle', () => {
		const report = checkTemplate({
			...boule,
			testSpecs: [
				{
					description: 'juste',
					variables: {},
					answers: ['boule'],
					expected: { status: 'correct' }
				},
				{
					description: 'sphère',
					variables: {},
					answers: ['sphère'],
					expected: { status: 'incorrect', expectedErrorMessage: CREUSE }
				}
			]
		});
		expect(report.generation.failures).toEqual([]);
		expect(report.reasons).toEqual([]);
	});
});

describe('Case texte : erreurs prévues tirées', () => {
	const tire = makeTemplate(
		'Nom du solide : [_]',
		[
			{
				expectedAnswer: '{{if:s==1|boule|cône}}',
				expectedErrors: [
					{ answer: '{{if:s==1|sphère|pyramide}}', message: '{{if:s==1|Creuse.|Base ronde.}}' }
				]
			}
		],
		[{ name: 's', expression: '{{random:1..2}}' }]
	);

	it('chaque tirage porte sa propre erreur prévue', () => {
		const seen = new Set<string>();
		for (let seed = 1; seed <= 40; seed++) {
			const instance = generate(tire, seed);
			const blank = instance.blanks?.[0];
			const error = blank?.expectedAnswer === 'boule' ? 'sphère' : 'pyramide';
			expect(blank?.expectedErrors?.map((e) => e.answer)).toEqual([error]);
			const r = buildSimpleCorrection(instance, answer([error]));
			expect(remarks(r)).toEqual([error === 'sphère' ? 'Creuse.' : 'Base ronde.']);
			seen.add(error);
		}
		expect(seen.size).toBe(2);
	});
});

describe('Case texte : erreurs de l’auteur', () => {
	it('une erreur prévue vide après tirage est retirée', () => {
		const vide = makeTemplate(
			'Nom du solide : [_]',
			[
				{
					expectedAnswer: '{{if:s==1|boule|cube}}',
					expectedErrors: [{ answer: '{{if:s==1|sphère|}}', message: CREUSE }]
				}
			],
			[{ name: 's', expression: '{{random:1..2}}' }]
		);
		for (let seed = 1; seed <= 40; seed++) {
			const blank = generate(vide, seed).blanks?.[0];
			if (blank?.expectedAnswer === 'cube') expect(blank.expectedErrors).toBeUndefined();
			else expect(blank?.expectedErrors?.map((e) => e.answer)).toEqual(['sphère']);
		}
		expect(checkTemplate({ ...vide, testSpecs: [] }).generation.failures).toEqual([]);
	});

	it('une condition mal écrite est située (case, erreur prévue)', () => {
		const t = makeTemplate('Nom du solide plein : [_]', [
			{ expectedAnswer: 'boule', expectedErrors: [{ answer: '{{if:zz==1|a|b}}', message: 'Non.' }] }
		]);
		expect(failure(t)).toMatch(/Case 1, erreur prévue 1 :/);
	});

	it.each([
		['l’attendu, à la casse près', 'Boule'],
		['l’attendu, à une faute près', 'boulle'],
		['l’attendu, aux espaces près', ' boule ']
	])('Q2 : refusé quand l’erreur prévue est %s', (_, error) => {
		const t = makeTemplate('Nom du solide plein : [_]', [
			{ expectedAnswer: 'boule', expectedErrors: [{ answer: error, message: 'Non.' }] }
		]);
		expect(failure(t)).toMatch(/serait jugée juste/);
	});

	it('Q2 : refusé quand l’erreur prévue est une autre réponse juste', () => {
		const t = makeTemplate('Nom du solide : [_]', [
			{
				expectedAnswer: 'pavé droit',
				alsoAccepted: ['pavé'],
				expectedErrors: [{ answer: 'Pave', message: 'Non.' }]
			}
		]);
		expect(failure(t)).toMatch(/« Pave » serait jugée juste/);
	});

	it('refusé sur une case choix', () => {
		const blanks: TemplateBlank[] = [
			{ expectedAnswer: '0', expectedErrors: [{ answer: '1', message: 'Non.' }] }
		];
		expect(failure(makeTemplate('```choix\n- Oui\n- Non\n```', blanks))).toMatch(
			/ne va que dans une case/
		);
	});

	it('refusé sur une case d’un bloc à ranger', () => {
		const blanks: TemplateBlank[] = [
			{ expectedAnswer: '', expectedErrors: [{ answer: 'zzz', message: 'Non.' }] },
			{ expectedAnswer: '' },
			{ expectedAnswer: '' }
		];
		expect(failure(makeTemplate('```ranger\n- 1\n- 2\n- 3\n```', blanks))).toMatch(
			/ne va que dans une case/
		);
	});
});
