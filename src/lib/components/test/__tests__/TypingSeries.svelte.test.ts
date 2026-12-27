/**
 * Forme « Saisie » d'une série (chantier `formes-de-serie`, N2, N3, PR 5) :
 * l'élève tape, « Valider » retourne la carte d'elle-même, « Suivante » passe à
 * la question d'après. Carte de cours : comme en Flash-cards. Sans chrono ;
 * bilan « k questions réussies sur n » et « Revoir » comme en Flash-cards.
 */

import { describe, it, expect, vi, beforeAll, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import { flushSync, tick } from 'svelte';
import type { MathfieldElement } from 'mathlive';
import TypingSeries from '../TypingSeries.svelte';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { TestResult } from '#lib/types/test.ts';
import type { SeriesTraceBody } from '#lib/questions/series-trace.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';

// Constantes
const MODELES = [
	'11111111-1111-4111-8111-111111111111',
	'22222222-2222-4222-8222-222222222222',
	'33333333-3333-4333-8333-333333333333'
];
const REVIEW = "Revoir celles que je n'avais pas réussies";

// Functions
function question(index: number, expected = '4'): QuestionInstance {
	return {
		templateId: MODELES[index],
		statement: resolvedMarkdown(`Question ${index + 1} : $\\placeholder[0]{}$`),
		blanks: [{ expectedAnswer: expected, type: 'math' }],
		grades: ['6'],
		level: 1,
		seed: 100 + index,
		generatedAt: new Date().toISOString(),
		correction: { steps: [resolvedMarkdown(`Correction ${index + 1}`)] }
	} as QuestionInstance;
}

function courseCard(index: number): QuestionInstance {
	return {
		templateId: MODELES[index],
		statement: resolvedMarkdown(`Carte ${index + 1}`),
		grades: ['6'],
		level: 1,
		seed: 100 + index,
		generatedAt: new Date().toISOString(),
		correction: { steps: [resolvedMarkdown(`Verso ${index + 1}`)] },
		options: { courseCard: true }
	} as QuestionInstance;
}

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const main of mains) main.remove();
	mains = [];
});

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

async function open(
	instances: QuestionInstance[],
	isLoggedIn = true,
	practice?: { href: string; label: string }
) {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	const onComplete = vi.fn<(result: TestResult) => void>();
	const onRestart = vi.fn();
	const onReviewed = vi.fn();
	const onBack = vi.fn();
	const record = vi.fn<(trace: SeriesTraceBody) => void>();
	const result = await render(TypingSeries, {
		target: main,
		props: {
			instances,
			isLoggedIn,
			onComplete,
			onRestart,
			onReviewed,
			onBack,
			...(practice ? { practice } : {}),
			traceRecorder: { record, settle: async () => ({ failed: 0 }) }
		}
	});
	flushSync();
	await tick();
	return { ...result, onComplete, onRestart, onReviewed, onBack, record };
}

function findButton(container: HTMLElement, label: string): HTMLButtonElement | undefined {
	return [...container.querySelectorAll<HTMLButtonElement>('button')].find(
		(candidate) =>
			candidate.getAttribute('aria-label') === label || candidate.textContent?.trim() === label
	);
}

async function click(container: HTMLElement, label: string) {
	const found = findButton(container, label);
	if (!found) throw new Error(`Bouton « ${label} » introuvable`);
	found.click();
	flushSync();
	await tick();
}

function card(container: HTMLElement): HTMLElement {
	return container.querySelector('[data-testid="typing-card"]') as HTMLElement;
}

function isFlipped(container: HTMLElement): boolean {
	return card(container).querySelector('.flip-card.flipped, .flipped') !== null;
}

/** Tape `keys` dans la première case de la carte affichée */
async function type(container: HTMLElement, keys: string) {
	const front = () => card(container).querySelector('.flip-card-front') as HTMLElement;
	await expect.poll(() => front().querySelector('math-field')).toBeTruthy();
	const field = front().querySelector('math-field') as MathfieldElement;
	await expect
		.poll(() => {
			field.focus();
			return document.activeElement === field;
		})
		.toBe(true);
	await userEvent.keyboard(keys);
	await expect.poll(() => field.getPromptValue('0')).not.toBe('');
}

/** Valide la question affichée (réponse tapée ou vide) puis passe à la suivante */
async function answerAndNext(container: HTMLElement, keys?: string) {
	if (keys) await type(container, keys);
	await click(container, 'Valider');
	const next = findButton(container, 'Suivante') ?? findButton(container, 'Terminer');
	if (!next) throw new Error('Ni « Suivante » ni « Terminer »');
	next.click();
	flushSync();
	await tick();
}

describe('TypingSeries — une question à la fois (N2)', () => {
	it('affiche la première question, au recto, avec sa position et « Valider »', async () => {
		const { container } = await open([question(0), question(1)]);
		expect(container.querySelector('[data-testid="typing-position"]')?.textContent).toContain(
			'Question 1 / 2'
		);
		expect(card(container).textContent).toContain('Question 1');
		expect(findButton(container, 'Valider')).toBeDefined();
		expect(isFlipped(container)).toBe(false);
	});

	it('avant « Valider » : la carte ne se retourne pas (pas de bouton)', async () => {
		const { container } = await open([question(0)]);
		expect(findButton(container, 'Voir la correction')).toBeUndefined();
	});

	it('« Valider » retourne la carte d’elle-même et propose « Suivante »', async () => {
		const { container } = await open([question(0), question(1)]);
		await click(container, 'Valider');
		await expect.poll(() => isFlipped(container)).toBe(true);
		expect(findButton(container, 'Suivante')).toBeDefined();
		// La carte peut ensuite être retournée à la main (revoir sa réponse)
		expect(findButton(container, 'Retour à la question')).toBeDefined();
	});

	it('« Suivante » montre la question suivante, au recto et vide', async () => {
		const { container } = await open([question(0), question(1)]);
		await answerAndNext(container);
		expect(card(container).textContent).toContain('Question 2');
		expect(isFlipped(container)).toBe(false);
		expect(findButton(container, 'Valider')).toBeDefined();
	});

	it('dernière question : le bouton dit « Terminer »', async () => {
		const { container } = await open([question(0)]);
		await click(container, 'Valider');
		expect(findButton(container, 'Terminer')).toBeDefined();
		expect(findButton(container, 'Suivante')).toBeUndefined();
	});

	it('pas de chrono affiché', async () => {
		const { container } = await open([question(0)]);
		expect(container.textContent).not.toMatch(/\d+\s*s\b|Temps/);
	});
});

describe('TypingSeries — carte de cours (N3)', () => {
	it('comme en Flash-cards : retourner, puis « Pas réussi / Réussi »', async () => {
		const { container, record } = await open([courseCard(0), question(1)]);
		expect(findButton(container, 'Valider')).toBeUndefined();
		expect(findButton(container, 'Réussi')).toBeUndefined();
		await click(container, 'Voir la correction');
		await click(container, 'Réussi');
		expect(card(container).textContent).toContain('Question 2');
		expect(record.mock.calls[0][0]).toEqual({
			template_id: MODELES[0],
			success: true,
			place: 'typing',
			seed: 100
		});
	});

	it('visiteur non connecté : un seul bouton « Suivante », la carte ne revient pas dans « Revoir »', async () => {
		const { container } = await open([courseCard(0), question(1)], false);
		await click(container, 'Voir la correction');
		expect(findButton(container, 'Réussi')).toBeUndefined();
		expect(findButton(container, 'Pas réussi')).toBeUndefined();
		await click(container, 'Suivante');
		expect(card(container).textContent).toContain('Question 2');
		await type(container, '4');
		await click(container, 'Valider');
		await click(container, 'Terminer');
		const summary = container.querySelector('[data-testid="typing-summary"]');
		expect(summary?.textContent).toContain('1 carte de cours révisée');
		expect(findButton(container, REVIEW)).toBeUndefined();
	});
});

describe('TypingSeries — traces (N9, N10, N11)', () => {
	it('« Valider » envoie la trace aussitôt : lieu typing, réponse et verdict par case, sans durée', async () => {
		const { container, record } = await open([question(0), question(1)]);
		await type(container, '4');
		await click(container, 'Valider');
		expect(record).toHaveBeenCalledTimes(1);
		expect(record.mock.calls[0][0]).toEqual({
			template_id: MODELES[0],
			success: true,
			place: 'typing',
			seed: 100,
			answer_parts: ['4'],
			part_verdicts: [true]
		});
	});

	it('validée à vide : ratée, sans case (NULL, jamais [])', async () => {
		const { container, record } = await open([question(0)]);
		await click(container, 'Valider');
		expect(record.mock.calls[0][0]).toEqual({
			template_id: MODELES[0],
			success: false,
			place: 'typing',
			seed: 100
		});
	});

	it('« Revoir » les ratées : une trace par question, comme au premier tour (ADR 0060)', async () => {
		const { container, record, onReviewed } = await open([question(0), question(1)]);
		await answerAndNext(container);
		await answerAndNext(container);
		expect(record).toHaveBeenCalledTimes(2);
		expect(onReviewed).not.toHaveBeenCalled();
		await click(container, REVIEW);
		await answerAndNext(container, '4');
		expect(record).toHaveBeenCalledTimes(3);
		expect(record.mock.calls[2][0]).toEqual({
			template_id: MODELES[0],
			success: true,
			place: 'typing',
			seed: 100,
			answer_parts: ['4'],
			part_verdicts: [true]
		});
		await answerAndNext(container);
		expect(record).toHaveBeenCalledTimes(4);
		// La page peut alors dire si une trace s'est perdue
		expect(onReviewed).toHaveBeenCalledTimes(1);
	});
});

describe('TypingSeries — coup de pouce (idée 5)', () => {
	it('indice ouvert : la trace dit « avec indice » ; la question suivante repart sans', async () => {
		const withHint = (index: number) => ({
			...question(index),
			hint: resolvedMarkdown(`Indice ${index + 1}`)
		});
		const { container, record } = await open([withHint(0), withHint(1)]);
		await click(container, 'Coup de pouce');
		expect(container.querySelector('[data-testid="hint"]')?.textContent).toContain('Indice 1');
		await answerAndNext(container, '4');
		expect(record.mock.calls[0][0]).toMatchObject({ success: true, with_help: true });

		// Question suivante : indice fermé, trace sans indice
		expect(container.querySelector('[data-testid="hint"]')).toBeNull();
		await answerAndNext(container, '4');
		expect(record.mock.calls[1][0]).not.toHaveProperty('with_help');
	});

	it('« Me tester » d’un objectif (`allowHint` faux) : aucun coup de pouce proposé', async () => {
		const main = document.body.appendChild(document.createElement('main'));
		mains.push(main);
		const { container } = await render(TypingSeries, {
			target: main,
			props: {
				instances: [{ ...question(0), hint: resolvedMarkdown('Indice 1') }],
				isLoggedIn: true,
				allowHint: false,
				onComplete: vi.fn(),
				onRestart: vi.fn(),
				onBack: vi.fn()
			}
		});
		flushSync();
		await tick();
		expect(container.textContent).toContain('Question 1');
		expect(findButton(container, 'Coup de pouce')).toBeUndefined();
	});
});

describe('TypingSeries — fin de série', () => {
	it('bilan « k questions réussies sur n », onComplete appelé une fois, forme typing', async () => {
		const { container, onComplete } = await open([question(0), question(1), courseCard(2)]);
		await answerAndNext(container, '4');
		await answerAndNext(container);
		await click(container, 'Voir la correction');
		await click(container, 'Pas réussi');
		const summary = container.querySelector('[data-testid="typing-summary"]');
		expect(summary?.textContent).toContain('1 question réussie sur 2');
		expect(summary?.textContent).toContain('1 carte de cours révisée');
		expect(onComplete).toHaveBeenCalledTimes(1);
		const result = onComplete.mock.calls[0][0];
		expect(result.mode).toBe('typing');
		expect(result.correctAnswers).toBe(1);
		expect(result.totalQuestions).toBe(3);
	});

	it('« Revoir » ne rejoue que les ratées, sans nouvel onComplete', async () => {
		const { container, onComplete } = await open([question(0), question(1)]);
		await answerAndNext(container, '4');
		await answerAndNext(container);
		await click(container, REVIEW);
		expect(container.querySelector('[data-testid="typing-position"]')?.textContent).toContain(
			'Question 1 / 1'
		);
		expect(card(container).textContent).toContain('Question 2');
		await answerAndNext(container);
		expect(onComplete).toHaveBeenCalledTimes(1);
	});

	it('« Recommencer » et « Retour à ma série »', async () => {
		const { container, onRestart, onBack } = await open([question(0)]);
		await answerAndNext(container);
		await click(container, 'Recommencer avec de nouvelles questions');
		await click(container, 'Retour à ma série');
		expect(onRestart).toHaveBeenCalledTimes(1);
		expect(onBack).toHaveBeenCalledTimes(1);
	});

	it('lancée par le travail libre : « Quitter » mène à /automaths, retour « Choisir un autre thème »', async () => {
		const { container, onBack } = await open([question(0)], true, {
			href: '/automaths',
			label: 'Choisir un autre thème'
		});
		const quit = [...container.querySelectorAll('a')].find((a) =>
			a.textContent?.includes('Quitter')
		);
		expect(quit?.getAttribute('href')).toBe('/automaths');
		await answerAndNext(container);
		await click(container, 'Choisir un autre thème');
		expect(onBack).toHaveBeenCalledTimes(1);
	});
});

describe('TypingSeries — visiteur et série vide', () => {
	it('visiteur : le message « Connecte-toi… », la série reste jouable', async () => {
		const { container } = await open([question(0)], false);
		expect(container.textContent).toContain('Connecte-toi');
		await click(container, 'Valider');
		expect(findButton(container, 'Terminer')).toBeDefined();
	});

	it('série vide : un message et le retour au panier', async () => {
		const { container, onBack } = await open([]);
		expect(container.textContent).toContain('Aucune question à afficher');
		await click(container, 'Retour à ma série');
		expect(onBack).toHaveBeenCalledTimes(1);
	});
});
