/**
 * « Un souci ? » sur une correction (chantier `un-souci`, partie 4) : le modèle, le tirage, la
 * réponse validée case par case, l'attendu et le verdict affiché.
 */

import { beforeEach, describe, expect, it, vi } from 'vitest';
import { flushSync } from 'svelte';
import { render } from 'vitest-browser-svelte';

const { pageState } = vi.hoisted(() => ({
	pageState: {
		data: { user: { id: 'u1' } as { id: string } | null },
		url: new URL('http://localhost/automaths/test'),
		status: 200,
		route: { id: '/(public)/automaths/test' }
	}
}));
vi.mock('$app/state', () => ({ page: pageState }));
vi.mock('$app/navigation', () => ({ refreshAll: vi.fn() }));
vi.mock('../page-capture.ts', () => ({ canCapturePage: () => false, capturePage: vi.fn() }));

import CorrectionCard from '#lib/components/questions/CorrectionCard.svelte';
import FlashCard from '#lib/components/questions/FlashCard.svelte';
import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
import EvaluationResults from '#lib/components/test/EvaluationResults.svelte';
import TestResults from '#lib/components/test/TestResults.svelte';
import type { EvaluationSubmitResponse } from '#lib/types/evaluation-attempt.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { TestAnswerResult, TestResult } from '#lib/types/test.ts';
import { workListSchema } from '#lib/server/validation/bug-reports.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';
import { problemReport } from '../problem-report.svelte.ts';
import { questionWork } from '../question-work.ts';
import { currentWork } from '../work-in-progress.svelte.ts';

const ATTEMPT = '550e8400-e29b-41d4-a716-446655440010';
const LINK = 'Un souci avec cette correction ?';

function choiceQuestion(id: string, over: Partial<QuestionInstance> = {}): QuestionInstance {
	return {
		templateId: id,
		seed: 7,
		selectedVariationIndex: 1,
		statement: resolvedMarkdown('Combien font 2 + 2 ?\n\n```choix\ncase: 0\n- 3\n- 4\n```'),
		grades: ['6'],
		level: 1,
		generatedAt: '2026-12-23T08:00:00.000Z',
		blanks: [
			{
				expectedAnswer: '1',
				type: 'choice',
				choice: { choices: ['3', '4'], order: [0, 1], multiple: false }
			}
		],
		...over
	} as QuestionInstance;
}

function mathQuestion(id: string): QuestionInstance {
	return choiceQuestion(id, {
		statement: resolvedMarkdown('$2 \\times 7 = \\placeholder[0]{}$'),
		blanks: [{ expectedAnswer: '14', type: 'math' }]
	} as Partial<QuestionInstance>);
}

function answered(instance: QuestionInstance, value: string[], isCorrect = false) {
	return {
		index: 0,
		instance,
		isCorrect,
		userAnswer: { value, isCorrect, timeSpent: 0, attempts: 1, submittedAt: '' }
	} as TestAnswerResult;
}

function linkIn(container: HTMLElement): HTMLButtonElement[] {
	return [...container.querySelectorAll('button')].filter((b) => b.textContent?.includes(LINK));
}

beforeEach(() => {
	pageState.data.user = { id: 'u1' };
	problemReport.open = false;
	problemReport.work = [];
	window.scrollTo(0, 0);
});

describe('carte de correction de l’élève', () => {
	it('modèle, tirage, réponse, attendu et verdict ; accepté tel quel par le serveur', async () => {
		await render(CorrectionCard, {
			answerResult: answered(mathQuestion('q1'), ['15']),
			own: true
		});
		const work = currentWork();
		expect(work).toEqual([
			{
				kind: 'question',
				id: 'q1',
				seed: 7,
				variation: 1,
				answer: ['15'],
				values: ['15'],
				correction: { expected: ['14'], verdict: 'incorrect', cases: ['incorrect'] }
			}
		]);
		expect(workListSchema.parse(work)).toEqual(work);
	});

	it('QCM : textes lisibles, et réponse brute pour rejouer', async () => {
		await render(CorrectionCard, {
			answerResult: answered(choiceQuestion('q1'), ['0']),
			own: true
		});
		expect(currentWork()[0]).toMatchObject({
			answer: ['3'],
			values: ['0'],
			correction: { expected: ['4'], verdict: 'incorrect' }
		});
	});

	it('sans réponse : la correction part quand même', async () => {
		const answerResult = { ...answered(mathQuestion('q1'), []), userAnswer: undefined };
		await render(CorrectionCard, { answerResult, own: true });
		const [work] = currentWork();
		expect(work).not.toHaveProperty('answer');
		expect(work.correction).toMatchObject({ expected: ['14'], verdict: 'incorrect' });
	});

	it('copie d’un élève regardée par le prof : la question, jamais la réponse, aucun lien', async () => {
		const { container } = await render(CorrectionCard, {
			answerResult: answered(mathQuestion('q1'), ['15'])
		});
		// Carte haute de zéro tant que ses faces ne sont pas mesurées
		await expect.poll(() => currentWork()[0]).toMatchObject({ id: 'q1' });
		expect(JSON.stringify(currentWork())).not.toContain('15');
		expect(linkIn(container)).toHaveLength(0);
	});
});

describe('le lien de chaque correction', () => {
	const result = {
		mode: 'interactive',
		score: 5,
		scorePercentage: 50,
		correctCount: 1,
		totalQuestions: 2,
		answers: [
			answered(mathQuestion('q1'), ['15']),
			{ ...answered(mathQuestion('q2'), ['14'], true), index: 1 }
		]
	} as unknown as TestResult;

	it('ouvre le panneau sur CETTE correction, pas sur les autres', async () => {
		const { container } = await render(TestResults, {
			result,
			onRestart: vi.fn(),
			onBackToCart: vi.fn()
		});
		const links = linkIn(container);
		expect(links).toHaveLength(2);
		links[1].click();
		flushSync();
		expect(problemReport.open).toBe(true);
		expect(problemReport.work).toHaveLength(1);
		expect(problemReport.work[0]).toMatchObject({
			id: 'q2',
			answer: ['14'],
			correction: { verdict: 'correct' }
		});
	});

	it('visiteur sans compte : aucun lien', async () => {
		pageState.data.user = null;
		const { container } = await render(TestResults, {
			result,
			onRestart: vi.fn(),
			onBackToCart: vi.fn()
		});
		expect(linkIn(container)).toHaveLength(0);
	});
});

describe('questions dont le tirage reste au serveur', () => {
	const source = { kind: 'assessment', id: ATTEMPT, position: 3 } as const;

	it('contrôle corrigé : le repère de la question, et le verdict du serveur', async () => {
		const instance = mathQuestion('q1');
		delete instance.seed;
		const result: EvaluationSubmitResponse = {
			attemptId: ATTEMPT,
			late: false,
			grade: 10,
			pointsEarned: 0.5,
			totalQuestions: 1,
			correctCount: 0,
			questions: [
				{
					position: 3,
					instance,
					answer: { values: ['15'] },
					status: 'unoptimal_form',
					points: 0.5,
					isCorrect: false,
					partial: false,
					detail: { unavailable: true, status: 'unoptimal_form' }
				}
			]
		};
		await render(EvaluationResults, { result });
		expect(currentWork()[0]).toMatchObject({
			answer: ['15'],
			source,
			correction: { expected: ['14'], verdict: 'half' }
		});
		expect(workListSchema.parse(currentWork())).toEqual(currentWork());
	});

	it('pendant le contrôle : le repère, sans modèle ni correction', async () => {
		await render(QuestionCard, {
			instance: choiceQuestion('', { seed: undefined }),
			interactive: true,
			collectOnly: true,
			reportSource: source
		});
		const [work] = currentWork();
		expect(work).toMatchObject({ source });
		expect(work).not.toHaveProperty('id');
		expect(work).not.toHaveProperty('correction');
	});

	it('Grand Prix ou Czar, question ratée : la réponse jugée par le serveur', async () => {
		await render(FlashCard, {
			instance: mathQuestion('q1'),
			interactive: false,
			startFlipped: true,
			reportSource: { kind: 'czar', id: ATTEMPT, position: 2 },
			ownAnswer: { values: ['15'], detail: { unavailable: true, status: 'incorrect' } }
		});
		expect(currentWork()[0]).toMatchObject({
			answer: ['15'],
			source: { kind: 'czar', position: 2 },
			correction: { expected: ['14'], verdict: 'incorrect' }
		});
	});
});

describe('carte retournable', () => {
	it('Saisie : après « Valider », la réponse et le verdict', async () => {
		const { container } = await render(FlashCard, {
			instance: choiceQuestion('q1'),
			interactive: true,
			flipOnSubmit: true
		});
		container.querySelectorAll<HTMLButtonElement>('.choice-button')[0].click();
		flushSync();
		expect(currentWork()[0]).not.toHaveProperty('correction');
		[...container.querySelectorAll('button')]
			.find((b) => b.textContent?.trim() === 'Valider')!
			.click();
		await expect
			.poll(() => currentWork()[0])
			.toMatchObject({
				answer: ['3'],
				correction: { expected: ['4'], verdict: 'incorrect', cases: ['incorrect'] }
			});
	});

	it('Flash-card : au verso, la correction sans réponse', async () => {
		await render(FlashCard, { instance: mathQuestion('q1'), startFlipped: true });
		const [work] = currentWork();
		expect(work.correction).toEqual({ expected: ['14'] });
		expect(work).not.toHaveProperty('answer');
	});

	it('réponse enregistrée d’un autre : jamais jointe', async () => {
		await render(FlashCard, {
			instance: mathQuestion('q1'),
			answer: { values: ['15'], latex: ['15'] }
		});
		expect(JSON.stringify(currentWork())).not.toContain('15');
	});
});

it('réponse brute trop longue : écartée seule, la version lisible part coupée', () => {
	const long = '9'.repeat(20_000);
	const work = questionWork(mathQuestion('q1'), [long]);
	expect(work.answer?.[0]).toHaveLength(10_000);
	expect(work).not.toHaveProperty('values');
	expect(workListSchema.parse([work])).toEqual([work]);
});
