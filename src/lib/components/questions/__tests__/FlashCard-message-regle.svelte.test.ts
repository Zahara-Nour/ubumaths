/**
 * FlashCard — message d'une règle de validation écrit par l'auteur
 * ================================================================
 *
 * Case `rulesSuffice` (modèle `logique-1spe/B-02`, « donne un contre-exemple ») :
 * une réponse refusée par une règle `custom` décrite affiche la `description`
 * au VERSO, en remarque, et jamais la réponse tirée. Le recto n'a plus de bandeau
 * « Juste / Faux » ni de compteur de tentatives (David, 2026-12-15) : la carte se
 * retourne après « Valider », le statut est la pastille du verso.
 */
import { describe, it, expect, beforeAll, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import { flushSync, tick } from 'svelte';
import FlashCard from '../FlashCard.svelte';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';
import type { MathfieldElement } from 'mathlive';

const NOT_A_COUNTER_EXAMPLE = "Ce nombre n'est pas un contre-exemple : il vérifie l'inégalité.";

const counterExample = {
	templateId: 'b02',
	statement: resolvedMarkdown(
		'Donne un contre-exemple à $x^2\\geqslant 5x$ : $x=\\placeholder[0]{}$'
	),
	blanks: [
		{
			expectedAnswer: '3',
			expectedAnswerLatex: '3',
			type: 'math',
			rulesSuffice: true,
			validationRules: [
				{
					type: 'custom',
					expression: 'answer^2 < (5)*answer',
					description: NOT_A_COUNTER_EXAMPLE
				}
			]
		}
	],
	correction: { steps: [resolvedMarkdown('Tout réel de $]0;5[$ convient.')] },
	grades: ['1_SPE'],
	level: 2,
	generatedAt: new Date().toISOString()
} as QuestionInstance;

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

const front = (c: HTMLElement) => c.querySelector('.flip-card-front') as HTMLElement;
const back = (c: HTMLElement) => c.querySelector('.flip-card-back') as HTMLElement;
const remarks = (c: HTMLElement) =>
	[...back(c).querySelectorAll<HTMLElement>('[data-kind="remark"]')]
		.map((r) => r.textContent ?? '')
		.join('\n');

async function show(instance: QuestionInstance = counterExample) {
	// Dans <main>, comme en vrai (cf. `main p { font-size … }`)
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return await render(FlashCard, {
		target: main,
		props: { instance, interactive: true } as never
	});
}

async function answer(container: HTMLElement, keys: string) {
	await expect.poll(() => front(container).querySelector('math-field')).toBeTruthy();
	const field = front(container).querySelector('math-field') as MathfieldElement;
	await expect
		.poll(() => {
			field.focus();
			return document.activeElement === field;
		})
		.toBe(true);
	await userEvent.keyboard(keys);
	await expect.poll(() => field.getPromptValue('0')).toBe(keys);
	const button = [...front(container).querySelectorAll('button')].find(
		(b) => b.textContent?.trim() === 'Valider'
	);
	button!.click();
	flushSync();
	await tick();
}

describe('FlashCard — message d’une règle décrite', () => {
	it('réponse refusée : la description en remarque au verso, sans la réponse tirée', async () => {
		const { container } = await show();
		await answer(container, '7');
		await expect.poll(() => remarks(container)).toContain(NOT_A_COUNTER_EXAMPLE);
		expect(remarks(container)).not.toContain('3');
		const verdict = back(container).querySelector('[data-testid="global-verdict"]');
		expect(verdict?.getAttribute('data-kind')).toBe('incorrect');
	});

	it('recto après « Valider » : ni bandeau de statut, ni compteur de tentatives', async () => {
		const { container } = await show();
		await answer(container, '7');
		await expect.poll(() => remarks(container)).toContain(NOT_A_COUNTER_EXAMPLE);
		expect(front(container).querySelector('[data-testid="front-verdict"]')).toBeNull();
		expect(front(container).textContent).not.toContain('Tentative');
		expect(front(container).textContent).not.toContain(NOT_A_COUNTER_EXAMPLE);
	});

	it('arrondi au centième raté : le message d’arrondi en remarque au verso', async () => {
		const rounding = {
			...counterExample,
			statement: resolvedMarkdown('Arrondis $\\pi$ au centième : $\\placeholder[0]{}$'),
			blanks: [
				{
					expectedAnswer: '3.14',
					expectedAnswerLatex: '3{,}14',
					type: 'math',
					precision: { type: 'decimal', digits: 2 }
				}
			]
		} as QuestionInstance;
		const { container } = await show(rounding);
		await answer(container, '3.1416');
		await expect.poll(() => remarks(container).toLowerCase()).toContain('centième');
		expect(front(container).querySelector('[data-testid="front-verdict"]')).toBeNull();
	});

	it('autre contre-exemple juste : pas de message de règle', async () => {
		const { container } = await show();
		await answer(container, '2');
		await expect
			.poll(() =>
				back(container).querySelector('[data-testid="global-verdict"]')?.getAttribute('data-kind')
			)
			.toBe('correct');
		expect(remarks(container)).not.toContain(NOT_A_COUNTER_EXAMPLE);
	});

	it('description avec une formule (`$x>0$`) : rendue en formule, pas en texte brut', async () => {
		const withMath = {
			...counterExample,
			blanks: [
				{
					...counterExample.blanks![0],
					validationRules: [
						{
							type: 'custom',
							expression: 'answer > 0',
							description: 'Choisis $x>0$.'
						}
					]
				}
			]
		} as QuestionInstance;
		const { container } = await show(withMath);
		await answer(container, '-1');
		await expect.poll(() => remarks(container)).toContain('Choisis');
		expect(remarks(container)).not.toContain('$');
		const remark = back(container).querySelector('[data-kind="remark"]');
		expect(remark?.querySelector('math-span')?.textContent).toContain('x>0');
	});
});
