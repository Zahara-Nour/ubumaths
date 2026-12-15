/**
 * Multivue (chantier `multivue`) : les versions B et C d'une question, même
 * modèle et même variation, autres nombres ; jamais deux fois la même ;
 * graines tirées de celle de A. Avec le vrai générateur.
 */
import { describe, it, expect } from 'vitest';
import { drawOtherViews } from '#lib/questions/series-views.ts';
import { drawLineQuestions, emptySeen, questionFingerprints } from '#lib/questions/series-draw.ts';
import { buildSeriesItems } from '#lib/questions/series-items.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate, QuestionVariation } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

const generate = (template: QuestionTemplate, seed: number) => generateInstance(template, seed);

function variation(statement: string, variables: QuestionVariation['variables'] = []) {
	return {
		statement: templateMarkdown(statement),
		variables,
		blanks: [{ expectedAnswer: '0' }]
	} as QuestionVariation;
}

function model(
	id: string,
	variations: QuestionVariation[],
	options?: QuestionTemplate['options']
): QuestionTemplate {
	return { id, title: id, status: 'draft', variations, grades: ['6'], level: 1, options };
}

/** Deux variations à beaucoup de nombres possibles */
const MULTIPLIER = model('multiplier', [
	variation('X : ${{a}} \\times 7 = ?$', [{ name: 'a', expression: '{{random:1..500}}' }]),
	variation('Y : ${{a}} \\times 9 = ?$', [{ name: 'a', expression: '{{random:1..500}}' }])
]);

/** Deux questions possibles en tout */
const DEUX = model('deux', [
	variation('Calcule ${{a}} + 1 = ?$', [{ name: 'a', expression: '{{random:1..2}}' }])
]);

/** Une seule question, sans hasard */
const FIXE = model('fixe', [variation('Aire du disque : $\\mathcal{A} = ?$')]);

const CARTE = model(
	'carte',
	[variation('Définition ${{a}}$', [{ name: 'a', expression: '{{random:1..500}}' }])],
	{ courseCard: true }
);

function first(template: QuestionTemplate, lineSeed = 11) {
	return drawLineQuestions(template, 1, lineSeed, emptySeen(), generate)[0];
}

function statementOf(instance: { statement: unknown }): string {
	return JSON.stringify(instance.statement);
}

describe('drawOtherViews : versions B et C d une question', () => {
	it('rend B et C, même variation que A, autres nombres, toutes différentes', () => {
		for (let lineSeed = 0; lineSeed < 20; lineSeed++) {
			const question = first(MULTIPLIER, lineSeed);
			const views = drawOtherViews(MULTIPLIER, question, 2, generate);
			expect(views).toHaveLength(2);
			const all = [question.instance, ...views];
			for (const view of views) {
				expect(view.selectedVariationIndex).toBe(question.instance.selectedVariationIndex);
			}
			const displays = all.map((instance) => questionFingerprints(MULTIPLIER, instance).display);
			expect(new Set(displays).size).toBe(3);
		}
	});

	it('même graine de A, mêmes versions (« Mêmes nombres pour tous »)', () => {
		const question = first(MULTIPLIER);
		const once = drawOtherViews(MULTIPLIER, question, 2, generate).map(statementOf);
		const again = drawOtherViews(MULTIPLIER, question, 2, generate).map(statementOf);
		expect(again).toEqual(once);
	});

	it('autre question A, autres versions (« Recommencer »)', () => {
		const a = drawOtherViews(MULTIPLIER, first(MULTIPLIER, 1), 2, generate).map(statementOf);
		const b = drawOtherViews(MULTIPLIER, first(MULTIPLIER, 2), 2, generate).map(statementOf);
		expect(b).not.toEqual(a);
	});

	it('modèle à deux questions possibles : une seule autre version', () => {
		const question = first(DEUX);
		const views = drawOtherViews(DEUX, question, 2, generate);
		expect(views).toHaveLength(1);
		expect(statementOf(views[0])).not.toBe(statementOf(question.instance));
	});

	it('question sans tirage : aucune autre version', () => {
		expect(drawOtherViews(FIXE, first(FIXE), 2, generate)).toEqual([]);
	});

	it('carte de cours : aucune autre version, même avec des nombres', () => {
		expect(drawOtherViews(CARTE, first(CARTE), 2, generate)).toEqual([]);
	});

	it('question A en QCM : B et C aussi en QCM', () => {
		const QCM = model('qcm', [
			{
				statement: templateMarkdown('${{a}} + 3 = ?$'),
				variables: [{ name: 'a', expression: '{{random:10..400}}' }],
				blanks: [
					{
						expectedAnswer: '{{eval:{{a}}+3}}',
						expectedErrors: [{ answer: '{{eval:{{a}}-3}}', message: 'Tu as soustrait.' }]
					}
				]
			} as QuestionVariation
		]);
		const isChoice = (instance: { blanks?: { type: string }[] }) =>
			instance.blanks?.[0]?.type === 'choice';
		const [question] = drawLineQuestions(QCM, 1, 7, emptySeen(), generate, undefined, [0], [0]);
		expect(isChoice(question.instance)).toBe(true);
		const views = drawOtherViews(QCM, question, 2, generate);
		expect(views).toHaveLength(2);
		expect(views.every(isChoice)).toBe(true);
	});

	it('question sans tirage : peu de générations avant d abandonner', () => {
		let calls = 0;
		const counting = (template: QuestionTemplate, seed: number) => {
			calls++;
			return generate(template, seed);
		};
		const question = first(FIXE);
		expect(drawOtherViews(FIXE, question, 2, counting)).toEqual([]);
		expect(calls).toBeLessThanOrEqual(10);
	});

	it('génération en échec : on s arrête là', () => {
		const question = first(MULTIPLIER);
		const failing = () => ({ success: false as const, errors: ['panne'] });
		expect(drawOtherViews(MULTIPLIER, question, 2, failing)).toEqual([]);
	});
});

describe('buildSeriesItems : option otherViews', () => {
	const series = [
		{ templateId: 'multiplier', quantity: 2, delay: 10 },
		{ templateId: 'fixe', quantity: 1, delay: 10 }
	];

	it('chaque question porte ses autres versions', () => {
		const items = buildSeriesItems(series, [MULTIPLIER, FIXE], { otherViews: 2 });
		expect(items.map((item) => item.otherViews?.length)).toEqual([2, 2, 0]);
	});

	it('sans l option : aucune autre version, questions inchangées', () => {
		const seeds = [5, 6];
		let i = 0;
		const nextSeed = () => seeds[i++ % 2];
		const plain = buildSeriesItems(series, [MULTIPLIER, FIXE], { nextSeed });
		i = 0;
		const withViews = buildSeriesItems(series, [MULTIPLIER, FIXE], { nextSeed, otherViews: 2 });
		expect(plain.every((item) => item.otherViews === undefined)).toBe(true);
		expect(withViews.map((item) => statementOf(item.instance))).toEqual(
			plain.map((item) => statementOf(item.instance))
		);
	});
});
