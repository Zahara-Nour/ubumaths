/**
 * Course aux nombres : « Recommencer » proposé hors évaluation (la page tire de
 * nouvelles questions, cf. memes-nombres.svelte.test.ts) ;
 * pendant une évaluation, jamais (une tentative de plus ne passe que par
 * « Mes évaluations », où date limite et tentatives sont vérifiées).
 */
import { describe, it, expect, vi } from 'vitest';
import type { ComponentProps } from 'svelte';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import TestCourse from '../TestCourse.svelte';
import type { TestResult, TestSession } from '#lib/types/test.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';

function session(): TestSession {
	return {
		mode: 'course',
		items: [],
		instances: [],
		userAnswers: new Map(),
		startTime: Date.now(),
		timeLimit: 420,
		currentQuestionIndex: 0,
		isPaused: false
	};
}

type CourseProps = ComponentProps<typeof TestCourse>;

/**
 * Monte la course ; en entraînement libre, passe la page d'attente
 * (« C'est parti ! ») sauf `start: false`
 */
async function renderCourse(props: CourseProps, { start = true } = {}) {
	const screen = await render(TestCourse, props);
	if (!props.inEvaluation && start) {
		await page.getByRole('button', { name: "C'est parti !" }).click();
	}
	return screen;
}

/** Lien « Quitter » de l'en-tête (un vrai lien : la destination est écrite dedans) */
function quitLink(container: HTMLElement): HTMLAnchorElement | undefined {
	return [...container.querySelectorAll<HTMLAnchorElement>('a')].find(
		(link) => link.textContent?.trim() === 'Quitter'
	);
}

async function finish(inEvaluation: boolean) {
	const screen = await renderCourse({
		session: session(),
		onComplete: vi.fn(),
		onBack: vi.fn(),
		inEvaluation
	});
	await page.getByRole('button', { name: 'Terminer' }).click();
	await expect.element(page.getByText(/bonnes réponses/)).toBeInTheDocument();
	return screen;
}

/** Clique le lien « Quitter » ; rend true si le lien a annulé la navigation */
function clickQuit(container: HTMLElement): boolean {
	const link = quitLink(container);
	if (!link) throw new Error('lien « Quitter » introuvable');
	let cancelledByLink = false;
	// Écouteur posé après celui du lien : relève sa décision, puis bloque la vraie navigation
	link.ownerDocument.addEventListener(
		'click',
		(event) => {
			cancelledByLink = event.defaultPrevented;
			event.preventDefault();
		},
		{ once: true }
	);
	link.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
	return cancelledByLink;
}

describe('TestCourse — fin de la course', () => {
	it('hors évaluation : « Recommencer » est proposé', async () => {
		const { container } = await finish(false);
		expect(container.textContent).toContain('Recommencer');
		expect(container.textContent).toContain('Retour à ma série');
	});

	it('évaluation : ni « Recommencer » ni « Retour à ma série », mais « Mes évaluations »', async () => {
		const { container } = await finish(true);
		expect(container.textContent).not.toContain('Recommencer');
		expect(container.textContent).not.toContain('Retour à ma série');
		expect(container.querySelector('a[href="/dashboard/student/assessments"]')).not.toBeNull();
	});

	it('évaluation : « Quitter » dans l’en-tête mène à « Mes contrôles », pas au panier', async () => {
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true
		});
		expect(quitLink(container)?.getAttribute('href')).toBe('/dashboard/student/assessments');
	});

	it('hors évaluation : « Quitter » dans l’en-tête mène au panier', async () => {
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: false
		});
		expect(quitLink(container)?.getAttribute('href')).toBe('/automaths/panier');
	});

	it('en contrôle, une origine « Mes séries » ne change rien : « Mes contrôles »', async () => {
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true,
			practice: { href: '/dashboard/teacher/series', label: 'Retour à mes séries' }
		});
		expect(quitLink(container)?.getAttribute('href')).toBe('/dashboard/student/assessments');
	});

	it('lancée depuis « Mes séries » : « Quitter » y ramène', async () => {
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: false,
			practice: { href: '/dashboard/teacher/series', label: 'Retour à mes séries' }
		});
		expect(quitLink(container)?.getAttribute('href')).toBe('/dashboard/teacher/series');
	});
});

/**
 * Évaluation (collectOnly) : une réponse cochée ou tapée sans « Valider » part
 * quand même à la fin ; la confirmation ne doit donc pas la compter comme « non
 * répondue ».
 */
describe('TestCourse — évaluation, réponses non validées', () => {
	/** Questions réduites à une case choix, comme les livre `toDisplayInstance` */
	function qcmSession(): TestSession {
		const instance = (statement: string): QuestionInstance => ({
			templateId: '',
			statement: resolvedMarkdown(`${statement}\n\n\`\`\`choix\ncase: 0\n- $$3$$\n- $$4$$\n\`\`\``),
			grades: [],
			level: 0,
			generatedAt: '',
			blanks: [
				{
					expectedAnswer: '',
					type: 'choice',
					choice: { choices: ['$$3$$', '$$4$$'], order: [0, 1], multiple: false }
				}
			]
		});
		return { ...session(), instances: [instance('Q1 ?'), instance('Q2 ?')] };
	}

	it('cochée sans « Valider » : pas comptée non répondue, et envoyée à la fin', async () => {
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);
		const onComplete = vi.fn<(result: TestResult) => void>();
		const { container } = await renderCourse({
			session: qcmSession(),
			onComplete,
			onBack: vi.fn(),
			inEvaluation: true,
			collectOnly: true,
			showResults: false
		});
		const cards = container.querySelectorAll('.question-card-wrapper');
		// Q1 : cochée, jamais validée ; Q2 : validée
		cards[0].querySelectorAll<HTMLButtonElement>('.choice-button')[1].click();
		cards[1].querySelectorAll<HTMLButtonElement>('.choice-button')[0].click();
		await vi.waitFor(() => {
			const validate = [...cards[1].querySelectorAll('button')].find((b) =>
				b.textContent?.includes('Valider')
			);
			expect(validate?.disabled).toBe(false);
			validate!.click();
		});

		await page.getByRole('button', { name: 'Terminer' }).click();

		expect(confirmSpy).not.toHaveBeenCalled();
		await vi.waitFor(() => expect(onComplete).toHaveBeenCalledTimes(1));
		const result = onComplete.mock.calls[0][0];
		expect(result.answers[0].userAnswer?.value).toEqual(['1']);
		expect(result.answers[1].userAnswer?.value).toEqual(['0']);
		// PR 4 bis : laissée par « Terminer » → aucune fin ; validée → validated
		expect(result.answers.map((a) => a.endReason)).toEqual([undefined, 'validated']);
		confirmSpy.mockRestore();
	});

	it('rien du tout sur une question : la confirmation le dit (1 non répondue)', async () => {
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);
		const { container } = await renderCourse({
			session: qcmSession(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true,
			collectOnly: true,
			showResults: false
		});
		const cards = container.querySelectorAll('.question-card-wrapper');
		cards[0].querySelectorAll<HTMLButtonElement>('.choice-button')[1].click();

		await page.getByRole('button', { name: 'Terminer' }).click();

		expect(confirmSpy).toHaveBeenCalledTimes(1);
		expect(confirmSpy.mock.calls[0][0]).toMatch(/Il reste 1 question non répondue/);
		confirmSpy.mockRestore();
	});
});

describe('TestCourse — quitter en cours de route', () => {
	it('contrôle : « Quitter » demande confirmation, un refus garde l’élève sur la course', async () => {
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true,
			collectOnly: true
		});
		expect(clickQuit(container)).toBe(true);
		expect(confirmSpy).toHaveBeenCalledWith(expect.stringContaining('le temps continue de courir'));
		confirmSpy.mockRestore();
	});

	it('entraînement : « Quitter » part sans question', async () => {
		const confirmSpy = vi.spyOn(window, 'confirm');
		const { container } = await renderCourse({
			session: session(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: false
		});
		expect(clickQuit(container)).toBe(false);
		expect(confirmSpy).not.toHaveBeenCalled();
		confirmSpy.mockRestore();
	});
});

// Une trace par question (ADR 0038) ; question jamais validée : décision du 2026-11-11
describe('TestCourse — traces de la Course aux nombres', () => {
	const MODELES = ['22222222-2222-4222-8222-222222222222', '33333333-3333-4333-8333-333333333333'];

	function tracedSession(timeLimit = 420): TestSession {
		const instance = (statement: string, templateId: string): QuestionInstance => ({
			templateId,
			statement: resolvedMarkdown(`${statement}\n\n\`\`\`choix\ncase: 0\n- 3\n- 4\n\`\`\``),
			grades: ['6'],
			level: 1,
			generatedAt: '',
			seed: 5,
			blanks: [
				{
					expectedAnswer: '1',
					type: 'choice',
					choice: { choices: ['3', '4'], order: [0, 1], multiple: false }
				}
			]
		});
		return {
			...session(),
			timeLimit,
			instances: [instance('Q1 ?', MODELES[0]), instance('Q2 ?', MODELES[1])]
		};
	}

	async function openTraced(timeLimit?: number) {
		const record = vi.fn();
		const screen = await renderCourse({
			session: tracedSession(timeLimit),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			traceRecorder: { record, settle: async () => ({ failed: 0 }) }
		});
		return { ...screen, record };
	}

	async function validate(card: Element, choiceIndex: number) {
		card.querySelectorAll<HTMLButtonElement>('.choice-button')[choiceIndex].click();
		await vi.waitFor(() => {
			const button = [...card.querySelectorAll('button')].find((b) =>
				b.textContent?.includes('Valider')
			);
			expect(button?.disabled).toBe(false);
			button!.click();
		});
	}

	it('question validée : trace aussitôt, durée depuis le début, durée allouée = la course', async () => {
		const { container, record } = await openTraced();
		const cards = container.querySelectorAll('.question-card-wrapper');
		await validate(cards[1], 1);
		await vi.waitFor(() => expect(record).toHaveBeenCalledTimes(1));
		expect(record.mock.calls[0][0]).toMatchObject({
			template_id: MODELES[1],
			success: true,
			place: 'number_race',
			seed: 5,
			allotted_ms: 420000,
			end_reason: 'validated',
			answer_parts: ['1'],
			part_verdicts: [true]
		});
	});

	it('« Terminer » : la question jamais validée est ratée, sans durée ni fin', async () => {
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);
		const { container, record } = await openTraced();
		const cards = container.querySelectorAll('.question-card-wrapper');
		await validate(cards[1], 0);
		await page.getByRole('button', { name: 'Terminer' }).click();
		await vi.waitFor(() => expect(record).toHaveBeenCalledTimes(2));
		expect(record.mock.calls[1][0]).toEqual({
			template_id: MODELES[0],
			success: false,
			place: 'number_race',
			seed: 5
		});
		confirmSpy.mockRestore();
	});

	it('contrôle (copie collectée) : aucune trace, ni à « Valider », ni en fin de course', async () => {
		const record = vi.fn();
		const { container } = await renderCourse({
			session: tracedSession(),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true,
			collectOnly: true,
			showResults: false,
			traceRecorder: { record, settle: async () => ({ failed: 0 }) }
		});
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);
		const cards = container.querySelectorAll('.question-card-wrapper');
		await validate(cards[1], 1);
		await page.getByRole('button', { name: 'Terminer' }).click();
		await vi.waitFor(() => expect(container.textContent).toContain('Envoi de ta copie'));
		expect(record).not.toHaveBeenCalled();
		confirmSpy.mockRestore();
	});

	it('chrono écoulé : la question jamais validée est ratée, fin « temps écoulé »', async () => {
		const { record } = await openTraced(1);
		await vi.waitFor(() => expect(record).toHaveBeenCalledTimes(2), { timeout: 4000 });
		for (const call of record.mock.calls) {
			expect(call[0]).toMatchObject({
				success: false,
				end_reason: 'timeout',
				allotted_ms: 1000,
				response_ms: 1000
			});
		}
	});

	it('contrôle, chrono écoulé : chaque question non validée part avec la fin « temps écoulé »', async () => {
		const onComplete = vi.fn<(result: TestResult) => void>();
		await renderCourse({
			session: tracedSession(1),
			onComplete,
			onBack: vi.fn(),
			inEvaluation: true,
			collectOnly: true,
			showResults: false
		});
		await vi.waitFor(() => expect(onComplete).toHaveBeenCalledTimes(1), { timeout: 4000 });
		const { answers } = onComplete.mock.calls[0][0];
		expect(answers.length).toBeGreaterThan(0);
		expect(answers.every((a) => a.endReason === 'timeout')).toBe(true);
	});
});

describe('TestCourse — page d’attente (chantier diaporama-reglages, PR 2a)', () => {
	function sessionOf(count: number, timeLimit: number): TestSession {
		const instance = (statement: string): QuestionInstance => ({
			templateId: '',
			statement: resolvedMarkdown(statement),
			grades: [],
			level: 0,
			generatedAt: ''
		});
		return {
			...session(),
			timeLimit,
			instances: Array.from({ length: count }, (_, index) => instance(`Énoncé ${index + 1}`))
		};
	}

	it('entraînement : résumé avec le temps imparti, ni questions ni chrono avant le clic', async () => {
		const onComplete = vi.fn();
		const { container } = await renderCourse(
			{ session: sessionOf(3, 1), onComplete, onBack: vi.fn() },
			{ start: false }
		);

		await expect
			.element(page.getByTestId('series-start-summary'))
			.toHaveTextContent('3 questions · 1 s');
		expect(container.querySelector('.question-card-wrapper')).toBeNull();
		expect(container.textContent).not.toContain('Terminer');

		// Une course d'1 s n'expire pas tant qu'elle n'a pas commencé
		await new Promise((resolve) => setTimeout(resolve, 1500));
		expect(onComplete).not.toHaveBeenCalled();

		await page.getByRole('button', { name: "C'est parti !" }).click();
		await vi.waitFor(() =>
			expect(container.querySelectorAll('.question-card-wrapper')).toHaveLength(3)
		);
		await vi.waitFor(() => expect(onComplete).toHaveBeenCalledTimes(1), { timeout: 4000 });
	});

	it('temps imparti en minutes : annoncé tel quel, sans « environ »', async () => {
		await renderCourse(
			{ session: sessionOf(20, 300), onComplete: vi.fn(), onBack: vi.fn() },
			{ start: false }
		);
		await expect
			.element(page.getByTestId('series-start-summary'))
			.toHaveTextContent('20 questions · 5 min');
	});

	it('la durée tracée part de « C’est parti ! », pas de l’ouverture', async () => {
		const record = vi.fn();
		const base = sessionOf(1, 420);
		const instance: QuestionInstance = {
			...base.instances[0],
			templateId: '22222222-2222-4222-8222-222222222222',
			statement: resolvedMarkdown('Q ?\n\n```choix\ncase: 0\n- 3\n- 4\n```'),
			blanks: [
				{
					expectedAnswer: '1',
					type: 'choice',
					choice: { choices: ['3', '4'], order: [0, 1], multiple: false }
				}
			]
		};
		// Course préparée 10 s avant le clic (session créée par la page au chargement)
		const { container } = await renderCourse({
			session: { ...base, instances: [instance], startTime: Date.now() - 10_000 },
			onComplete: vi.fn(),
			onBack: vi.fn(),
			traceRecorder: { record, settle: async () => ({ failed: 0 }) }
		});
		const card = container.querySelector('.question-card-wrapper')!;
		card.querySelectorAll<HTMLButtonElement>('.choice-button')[1].click();
		await vi.waitFor(() => {
			const button = [...card.querySelectorAll('button')].find((b) =>
				b.textContent?.includes('Valider')
			);
			expect(button?.disabled).toBe(false);
			button!.click();
		});
		await vi.waitFor(() => expect(record).toHaveBeenCalledTimes(1));
		expect(record.mock.calls[0][0].response_ms).toBeLessThan(5000);
	});

	it('« Recommencer » sur place (sans onRestart) : retour à la page d’attente', async () => {
		const onStart = vi.fn();
		const { container } = await renderCourse(
			{ session: sessionOf(1, 300), onComplete: vi.fn(), onBack: vi.fn(), onStart },
			{ start: false }
		);
		expect(onStart).not.toHaveBeenCalled();
		await page.getByRole('button', { name: "C'est parti !" }).click();
		expect(onStart).toHaveBeenCalledTimes(1);

		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);
		await page.getByRole('button', { name: 'Terminer' }).click();
		confirmSpy.mockRestore();
		await page.getByRole('button', { name: /Recommencer/ }).click();

		await expect.element(page.getByRole('button', { name: "C'est parti !" })).toBeInTheDocument();
		expect(container.querySelector('.question-card-wrapper')).toBeNull();
		await page.getByRole('button', { name: "C'est parti !" }).click();
		expect(onStart).toHaveBeenCalledTimes(2);
		await vi.waitFor(() =>
			expect(container.querySelectorAll('.question-card-wrapper')).toHaveLength(1)
		);
	});

	it('contrôle assigné : pas de page d’attente (PR 2b)', async () => {
		const { container } = await renderCourse({
			session: sessionOf(2, 300),
			onComplete: vi.fn(),
			onBack: vi.fn(),
			inEvaluation: true
		});
		expect(container.textContent).not.toContain("C'est parti");
		expect(container.querySelectorAll('.question-card-wrapper')).toHaveLength(2);
	});
});
