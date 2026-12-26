/**
 * Ce que l'élève a sous les yeux quand il ouvre « Un souci ? » (chantier `un-souci`, partie 2) :
 * la question ou l'exercice, et la réponse commencée.
 */

import { beforeEach, describe, expect, it, vi } from 'vitest';
import { flushSync } from 'svelte';
import { page as screen } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

const { pageState } = vi.hoisted(() => ({
	pageState: {
		data: { user: { id: 'u1' } },
		url: new URL('http://localhost/automaths'),
		status: 200,
		route: { id: '/(public)/automaths' }
	}
}));
vi.mock('$app/state', () => ({ page: pageState }));
vi.mock('$app/navigation', () => ({ refreshAll: vi.fn() }));

import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
import FlashCard from '#lib/components/questions/FlashCard.svelte';
import ExerciseDisplay from '#lib/components/exercises/ExerciseDisplay.svelte';
import type { Exercise } from '#lib/exercises/types.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { writePythonAnswer } from '#lib/questions/python/python-answer.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';
import ReportProblemButton from '../ReportProblemButton.svelte';
import { openProblemReport, problemReport } from '../problem-report.svelte.ts';
import { workListSchema } from '#lib/server/validation/bug-reports.ts';
import { toDisplayInstance, type PublicQuestion } from '#lib/questions/public-question.ts';
import { MAX_WORK_ANSWER_CHARS } from '#lib/types/bug-reports.ts';
import { questionWork } from '../question-work.ts';
import { currentWork } from '../work-in-progress.svelte.ts';

function choiceQuestion(id: string, over: Partial<QuestionInstance> = {}): QuestionInstance {
	return {
		templateId: id,
		title: `Titre ${id}`,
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

function choose(container: HTMLElement, index: number) {
	container.querySelectorAll<HTMLButtonElement>('.choice-button')[index].click();
	flushSync();
}

beforeEach(() => {
	problemReport.open = false;
	problemReport.work = [];
	window.scrollTo(0, 0);
});

describe('la question en cours', () => {
	it.each([
		['Contrôle blanc, course, Grand Prix', QuestionCard],
		['Saisie, révision', FlashCard]
	])('%s : la question, puis la réponse choisie sans « Valider »', async (_forme, card) => {
		const { container } = await render(card, { instance: choiceQuestion('q1'), interactive: true });
		const identity = { kind: 'question', id: 'q1', title: 'Titre q1', seed: 7, variation: 1 };
		expect(currentWork()).toEqual([identity]);

		choose(container, 1);
		expect(currentWork()).toEqual([{ ...identity, answer: ['4'], values: ['1'] }]);
	});

	it('carte quittée : plus rien', async () => {
		const card = await render(QuestionCard, { instance: choiceQuestion('q1'), interactive: true });
		await card.unmount();
		expect(currentWork()).toEqual([]);
	});

	it('valeur déjà dans la case, rien de tapé : pas de réponse', async () => {
		const instance = choiceQuestion('q1', {
			statement: resolvedMarkdown('$$2 \\times 7 = {{blank:0}}$$'),
			blanks: [{ expectedAnswer: '14', type: 'math', prefilled: '10' }]
		} as Partial<QuestionInstance>);
		await render(QuestionCard, { instance, interactive: true });
		expect(currentWork()[0]).not.toHaveProperty('answer');
	});

	it('plusieurs questions à l’écran : toutes, puis celle que l’élève a touchée', async () => {
		await render(QuestionCard, { instance: choiceQuestion('q1'), interactive: true });
		const second = await render(QuestionCard, {
			instance: choiceQuestion('q2'),
			interactive: true
		});
		expect(
			currentWork()
				.map((w) => w.id)
				.sort()
		).toEqual(['q1', 'q2']);

		second.container
			.querySelector('.choice-button')!
			.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
		expect(currentWork().map((w) => w.id)).toEqual(['q2']);
	});

	it('plus de questions que la borne : les plus centrées, pas les premières montées', async () => {
		for (let i = 0; i < 6; i += 1) {
			const card = await render(QuestionCard, {
				instance: choiceQuestion(`q${i}`),
				interactive: true
			});
			// Empilées du haut vers le centre : la dernière montée est la plus centrée
			Object.assign(card.container.style, {
				position: 'fixed',
				top: `${i * 10}px`,
				height: `${window.innerHeight - 100}px`,
				width: '100%'
			});
			const wrapper = card.container.querySelector<HTMLElement>('.question-card-wrapper')!;
			wrapper.style.height = '100%';
			wrapper.style.overflow = 'hidden';
		}
		expect(currentWork()[0].id).toBe('q5');
		expect(currentWork()).toHaveLength(4);
	});

	it('question cachée ou hors de l’écran : ignorée', async () => {
		const hidden = await render(QuestionCard, {
			instance: choiceQuestion('q1'),
			interactive: true
		});
		hidden.container.style.display = 'none';
		const below = await render(QuestionCard, {
			instance: choiceQuestion('q2'),
			interactive: true
		});
		below.container.style.marginTop = '5000px';
		expect(currentWork()).toEqual([]);
	});
});

describe('questionWork', () => {
	it('contrôle, Grand Prix, Czar : sans modèle, le début de l’énoncé, accepté par le serveur', () => {
		const instance = toDisplayInstance({
			statement: `Combien font 2 + 2 ? ${'a'.repeat(900)}`,
			blanks: [{ type: 'math' }]
		} as unknown as PublicQuestion);
		const work = questionWork(instance, ['14']);
		expect(work).not.toHaveProperty('id');
		expect(work.statement).toMatch(/^Combien font 2 \+ 2/);
		expect(workListSchema.parse([work])).toEqual([work]);
	});

	it('programme Python : le code, pas son emballage', () => {
		const value = writePythonAnswer({ code: 'def f(x):\n    return x', verdict: null });
		const instance = choiceQuestion('q1', {
			blanks: [{ expectedAnswer: '', type: 'text', construire: 'python' }]
		} as Partial<QuestionInstance>);
		expect(questionWork(instance, [value]).answer).toEqual(['def f(x):\n    return x']);
	});

	it('réponse très longue : coupée à la borne du serveur, toutes cases comprises', () => {
		const { answer } = questionWork(choiceQuestion('q1'), ['a'.repeat(9000), 'b'.repeat(9000)]);
		expect(answer?.join('')).toHaveLength(MAX_WORK_ANSWER_CHARS);
	});
});

describe('l’exercice en cours', () => {
	const exercise: Exercise = {
		id: '550e8400-e29b-41d4-a716-446655440003',
		title: 'Sommes',
		category: 'technique',
		tags: [],
		created_at: '2026-10-01T08:00:00Z',
		updated_at: '2026-10-01T08:00:00Z',
		created_by: '550e8400-e29b-41d4-a716-446655440001',
		distribution_mode: 'on_demand',
		variations: [{ label: 'default', statement_md: 'Calcule 2 + 1.', solution_md: 'R' }]
	};

	it('l’exercice et son tirage', async () => {
		await render(ExerciseDisplay, { exercise, mode: 'instance', seed: 12, variationIndex: 0 });
		await vi.waitFor(() =>
			expect(currentWork()).toEqual([
				{ kind: 'exercise', id: exercise.id, title: 'Sommes', seed: 12, variation: 0 }
			])
		);
	});
});

describe('le panneau s’ouvre toujours', () => {
	it('navigateur sans `checkVisibility` (iOS 16) : la question part quand même', async () => {
		await render(QuestionCard, { instance: choiceQuestion('q1'), interactive: true });
		const original = Element.prototype.checkVisibility;
		Object.defineProperty(Element.prototype, 'checkVisibility', {
			value: undefined,
			configurable: true,
			writable: true
		});
		try {
			openProblemReport();
		} finally {
			Element.prototype.checkVisibility = original;
		}
		expect(problemReport.open).toBe(true);
		expect(problemReport.work.map((w) => w.id)).toEqual(['q1']);
	});

	it('relevé en panne : panneau ouvert, sans la question', async () => {
		const instance = choiceQuestion('q1');
		Object.defineProperty(instance, 'title', {
			get() {
				throw new Error('panne');
			}
		});
		await render(QuestionCard, { instance, interactive: true });
		openProblemReport();
		expect(problemReport.open).toBe(true);
		expect(problemReport.work).toEqual([]);
	});
});

describe('le moment du relevé', () => {
	it('à l’ouverture : la question suivante, arrivée pendant ce temps, ne la remplace pas', async () => {
		const card = await render(QuestionCard, { instance: choiceQuestion('q1'), interactive: true });
		await render(ReportProblemButton, { place: 'page' });
		await screen.getByRole('button', { name: 'Un souci ?' }).click();
		await card.rerender({ instance: choiceQuestion('q2') });
		expect(problemReport.open).toBe(true);
		expect(problemReport.work.map((w) => w.id)).toEqual(['q1']);
	});
});
