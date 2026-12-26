/**
 * K3 du chantier calculatrice : la calculatrice dans une question.
 *
 * K3-N2 bouton sous l'énoncé, une application → ouverte dedans ; K3-N3
 * téléphone : plein écran, « ▾ Question », barre repliée, copie exacte /
 * approchée ; K3-N4 ordinateur : panneau à droite, Ctrl + K, copie depuis
 * l'historique ; K3-L1 sans champ réponse, pas de copie ; K3-L3 sans réglage,
 * pas de bouton ; K3-E1 valeur fausse, la question s'affiche sans bouton ;
 * K3-E2 le verso ne la montre pas.
 */

import { afterEach, beforeAll, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
import FlashCard from '#lib/components/questions/FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { resolvedMarkdown, templateMarkdown } from '#lib/ubumark/index.ts';

// Masquée en production (Q2) : ouverte ici

// Fixtures
const CALCULS_ONLY = { preset: 'college', apps: ['calculs'] };

function question(calculator?: unknown): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-calculatrice',
			title: 'Calculatrice',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [
				{
					statement: templateMarkdown('Calcule $\\dfrac{3}{4}=?$.'),
					blanks: [{ expectedAnswer: '0,75' }]
				}
			],
			options: calculator === undefined ? undefined : { calculator },
			grades: ['4'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

function courseCard(): QuestionInstance {
	return {
		templateId: 'carte',
		statement: resolvedMarkdown('Combien vaut $\\pi$ à peu près ?'),
		correction: { steps: [resolvedMarkdown('Environ 3,14.')] },
		options: { courseCard: true, calculator: CALCULS_ONLY },
		grades: ['5'],
		level: 1,
		generatedAt: new Date().toISOString()
	} as unknown as QuestionInstance;
}

function buttonByText(root: ParentNode, text: string): HTMLButtonElement | undefined {
	return [...root.querySelectorAll<HTMLButtonElement>('button')].find((b) =>
		b.textContent?.replace(/\s+/g, ' ').includes(text)
	);
}

async function waitFor<T>(read: () => T | null | undefined | false): Promise<T> {
	for (let i = 0; i < 150; i++) {
		const value = read();
		if (value !== null && value !== undefined && value !== false) return value;
		await new Promise((resolve) => setTimeout(resolve, 20));
	}
	throw new Error('attente trop longue');
}

function panel(): HTMLElement | null {
	return document.querySelector<HTMLElement>('[data-testid="calculatrice-question"]');
}

function isShown(element: HTMLElement | null): boolean {
	return element !== null && !element.classList.contains('hidden');
}

/** Le champ de la calculatrice (pas celui de la réponse) */
async function calculatorField(): Promise<MathfieldElement> {
	return waitFor(() => panel()?.querySelector<MathfieldElement>('math-field'));
}

async function typeInCalculator(keys: string) {
	const field = await calculatorField();
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	await userEvent.keyboard(keys);
}

/** La case de la question : le champ réponse de la carte */
function answerField(container: HTMLElement): MathfieldElement {
	const field = container.querySelector<MathfieldElement>('math-field');
	if (!field) throw new Error('pas de champ réponse');
	return field;
}

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

afterEach(() => {
	document.body.classList.remove('calculatrice-panneau', 'calculatrice-barre');
});

describe('le bouton suit le modèle', () => {
	it('K3-L3 : un modèle sans réglage n’a pas de bouton', async () => {
		const { container } = await render(QuestionCard, {
			instance: question(),
			interactive: true,
			showCalculator: true
		});
		await waitFor(() => container.querySelector('math-field'));
		expect(container.querySelector('[data-testid="calculator-button"]')).toBeNull();
	});

	it('K3-E1 : une valeur fausse en base, la question s’affiche sans bouton', async () => {
		const { container } = await render(QuestionCard, {
			instance: question({ preset: 'prepa', apps: ['calculs'] }),
			interactive: true,
			showCalculator: true
		});
		await waitFor(() => container.querySelector('math-field'));
		expect(container.textContent).toContain('Calcule');
		expect(container.querySelector('[data-testid="calculator-button"]')).toBeNull();
	});

	it('une forme qui ne la permet pas (catalogue) n’a pas de bouton', async () => {
		const { container } = await render(FlashCard, { instance: question(CALCULS_ONLY) });
		await waitFor(() => container.querySelector('.face'));
		await new Promise((resolve) => setTimeout(resolve, 100));
		expect(container.querySelector('[data-testid="calculator-button"]')).toBeNull();
	});

	it('K3-E2 : le verso ne la montre pas', async () => {
		const { container } = await render(FlashCard, {
			instance: question(CALCULS_ONLY),
			startFlipped: true,
			showCalculator: true
		});
		await waitFor(() => container.querySelector('.face'));
		expect(container.querySelector('[data-testid="calculator-button"]')).toBeNull();
	});
});

describe('ordinateur : panneau à droite (K3-N2, K3-N4)', () => {
	it('une application : ouverte dedans ; copie depuis l’historique ; Ctrl + K ferme', async () => {
		await page.viewport(1280, 900);
		const { container } = await render(QuestionCard, {
			instance: question(CALCULS_ONLY),
			interactive: true,
			showCalculator: true
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);

		// Directement dans Calculs, sans accueil
		await calculatorField();
		expect(panel()?.getAttribute('role')).toBe('complementary');
		expect(panel()?.querySelector('ul[aria-label="Applications"]')).toBeNull();
		// La page laisse la place : jamais par-dessus
		expect(document.body.classList.contains('calculatrice-panneau')).toBe(true);

		await typeInCalculator('3/4{Enter}');
		const decimal = await waitFor(() =>
			panel()?.querySelector<HTMLButtonElement>(
				'button[aria-label="Copier l\'écriture décimale dans la réponse"]'
			)
		);
		expect(
			panel()?.querySelector('button[aria-label="Copier la valeur exacte dans la réponse"]')
		).not.toBeNull();
		await userEvent.click(decimal);
		const field = answerField(container);
		await vi.waitFor(() => expect(field.getPromptValue('0')).toMatch(/^0(\{,\}|,)75$/));
		// La carte a vu la réponse : « Valider » s'active
		await vi.waitFor(() => expect(buttonByText(container, 'Valider')?.disabled).toBe(false));

		// Réponse validée, case verrouillée : la copie ne se propose plus
		const validate = buttonByText(container, 'Valider');
		if (!validate) throw new Error('pas de « Valider »');
		await userEvent.click(validate);
		await vi.waitFor(() =>
			expect(panel()?.querySelector('button[aria-label^="Copier"]')).toBeNull()
		);

		// Ctrl + K ferme, puis rouvre telle qu'elle était
		await userEvent.keyboard('{Control>}k{/Control}');
		await vi.waitFor(() => expect(isShown(panel())).toBe(false));
		expect(document.body.classList.contains('calculatrice-panneau')).toBe(false);
		await userEvent.keyboard('{Control>}k{/Control}');
		await vi.waitFor(() => expect(isShown(panel())).toBe(true));
		expect(panel()?.querySelector('ol[aria-label="Historique des calculs"]')).not.toBeNull();
	});

	it('K3-L1 : carte de cours, la calculatrice reste, la copie ne se propose pas', async () => {
		await page.viewport(1280, 900);
		const { container } = await render(FlashCard, {
			instance: courseCard(),
			showCalculator: true
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);
		await typeInCalculator('3/4{Enter}');
		await waitFor(() => panel()?.querySelector('ol[aria-label="Historique des calculs"] li'));
		expect(panel()?.querySelector('button[aria-label^="Copier"]')).toBeNull();
	});
});

// E121 : `/automaths/test` pose la série dans un calque fixe (z-50), que les marges du `body`
// ne bougent pas. Le calque a ici les mêmes styles que dans la page.
describe('séance plein écran : le calque de la série laisse la place (E121)', () => {
	const STYLE_ID = 'calque-de-test';

	async function openInSession(width: number, height: number) {
		await page.viewport(width, height);
		const style = document.head.appendChild(document.createElement('style'));
		style.id = STYLE_ID;
		style.textContent =
			'.series-fullscreen { position: fixed; inset: 0; z-index: 50; overflow-y: auto; }';
		const layer = document.body.appendChild(document.createElement('div'));
		layer.className = 'series-fullscreen';
		const { container } = await render(QuestionCard, {
			target: layer,
			props: { instance: question(CALCULS_ONLY), interactive: true, showCalculator: true }
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);
		await calculatorField();
		return layer;
	}

	/** L'élément le plus haut, au centre de `target`, est-il dedans ? */
	function onTop(target: HTMLElement): boolean {
		const box = target.getBoundingClientRect();
		return target.contains(
			document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2)
		);
	}

	afterEach(() => {
		document.getElementById(STYLE_ID)?.remove();
		document.querySelectorAll('.series-fullscreen').forEach((layer) => layer.remove());
	});

	it('ordinateur : le panneau se voit, le calque s’arrête à son bord', async () => {
		const layer = await openInSession(1280, 900);
		const side = panel() as HTMLElement;
		expect(onTop(side)).toBe(true);
		expect(layer.getBoundingClientRect().right).toBeLessThanOrEqual(
			side.getBoundingClientRect().left
		);
	});

	it('téléphone : la barre repliée se voit, le calque garde sa place en bas', async () => {
		const layer = await openInSession(390, 844);
		await userEvent.click(buttonByText(panel() as HTMLElement, 'Question') as HTMLElement);
		const bar = await waitFor(() =>
			document.querySelector<HTMLElement>('[data-testid="calculatrice-barre"]')
		);
		expect(onTop(bar)).toBe(true);
		expect(parseFloat(getComputedStyle(layer).paddingBottom)).toBeGreaterThanOrEqual(
			bar.getBoundingClientRect().height
		);
	});
});

describe('aperçu du prof : onglet caché', () => {
	it('le bouton n’est plus affiché : la calculatrice se cache avec lui', async () => {
		await page.viewport(1280, 900);
		const { container } = await render(QuestionCard, {
			instance: question(CALCULS_ONLY),
			interactive: true,
			showCalculator: true
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);
		await calculatorField();
		expect(isShown(panel())).toBe(true);

		// Comme un onglet de l'aperçu qu'on quitte : la carte reste montée, cachée
		container.style.display = 'none';
		await vi.waitFor(() => expect(isShown(panel())).toBe(false));
		expect(document.body.classList.contains('calculatrice-panneau')).toBe(false);
		container.style.display = '';
		await vi.waitFor(() => expect(isShown(panel())).toBe(true));
	});
});

describe('téléphone : plein écran et barre repliée (K3-N3)', () => {
	it('« Question » réduit en barre ; toucher la valeur → exacte ou approchée → dans la réponse', async () => {
		await page.viewport(390, 844);
		const { container } = await render(QuestionCard, {
			instance: question(CALCULS_ONLY),
			interactive: true,
			showCalculator: true
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);
		await calculatorField();
		expect(panel()?.getAttribute('role')).toBe('dialog');

		await typeInCalculator('3/4{Enter}');
		await waitFor(() => panel()?.querySelector('ol[aria-label="Historique des calculs"] li'));
		// Pas de copie depuis l'historique au téléphone : depuis la barre
		expect(panel()?.querySelector('button[aria-label^="Copier la"]')).toBeNull();

		const collapse = buttonByText(panel() as HTMLElement, 'Question');
		if (!collapse) throw new Error('pas de « Question »');
		await userEvent.click(collapse);
		const bar = await waitFor(() =>
			document.querySelector<HTMLElement>('[data-testid="calculatrice-barre"]')
		);
		expect(isShown(panel())).toBe(false);
		expect(document.body.classList.contains('calculatrice-barre')).toBe(true);

		const value = bar.querySelector<HTMLButtonElement>(
			'button[aria-label="Copier le résultat dans la réponse"]'
		);
		if (!value) throw new Error('pas de valeur à toucher');
		await userEvent.click(value);
		const exact = await waitFor(() => buttonByText(bar, 'Valeur exacte'));
		expect(buttonByText(bar, 'Écriture décimale')).toBeDefined();
		await userEvent.click(exact);
		const field = answerField(container);
		await vi.waitFor(() => expect(field.getPromptValue('0')).toContain('frac'));
		await vi.waitFor(() => expect(buttonByText(container, 'Valider')?.disabled).toBe(false));

		// Toucher la barre la remonte, dans l'état laissé
		const reopen = bar.querySelector<HTMLButtonElement>(
			'button[aria-label="Rouvrir la calculatrice"]'
		);
		if (!reopen) throw new Error('pas de barre à toucher');
		await userEvent.click(reopen);
		await vi.waitFor(() => expect(isShown(panel())).toBe(true));
		expect(panel()?.querySelectorAll('ol[aria-label="Historique des calculs"] li')).toHaveLength(1);
	});
});
