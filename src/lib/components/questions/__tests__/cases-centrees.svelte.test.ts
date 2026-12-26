/**
 * Champ de réponse centré dans les séries (chantier `panier-test-ux`,
 * décision 5) : le paragraphe qui porte une case est centré sous l'énoncé
 * (Contrôle blanc, Course aux nombres : `QuestionCard` ; Saisie : `FlashCard`).
 * Ailleurs (Atelier, aperçus, correction), rien ne change : aligné au début.
 */
import { describe, it, expect, afterEach, beforeAll } from 'vitest';
import { render } from 'vitest-browser-svelte';
import QuestionCard from '../QuestionCard.svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

function generate(statement: string, expected: string[]): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-cases-centrees',
			title: 'Cases centrées',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [
				{
					statement: templateMarkdown(statement),
					blanks: expected.map((expectedAnswer) => ({ expectedAnswer }))
				}
			],
			grades: ['6'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

/** Une consigne sans case, puis une ligne de réponse */
const QUESTION = () => generate('Résous cette équation.\n\n$x=?$', ['3']);

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

/** Alignement du paragraphe qui porte la case, et de celui de la consigne (s'il est rendu) */
async function alignements(container: HTMLElement) {
	let field: Element | null = null;
	await expect
		.poll(() => {
			field = container.querySelector('.fill-blanks-container math-field');
			return field;
		})
		.toBeTruthy();
	const answer = (field as unknown as Element).closest('p');
	const instruction = [...container.querySelectorAll('.fill-blanks-container p')].find((p) =>
		p.textContent?.includes('Résous')
	);
	return {
		answer: answer ? getComputedStyle(answer).textAlign : null,
		instruction: instruction ? getComputedStyle(instruction).textAlign : null
	};
}

describe('case de réponse centrée dans les séries', () => {
	it('QuestionCard avec centerBlanks : la ligne de réponse est centrée', async () => {
		const { container } = await render(QuestionCard, {
			target: mainElement(),
			props: { instance: QUESTION(), interactive: true, centerBlanks: true }
		});
		expect((await alignements(container)).answer).toBe('center');
	});

	it('QuestionCard sans centerBlanks (hors série) : alignée au début', async () => {
		const { container } = await render(QuestionCard, {
			target: mainElement(),
			props: { instance: QUESTION(), interactive: true }
		});
		expect((await alignements(container)).answer).toBe('start');
	});

	it('FlashCard (Saisie) avec centerBlanks : la case centrée, la consigne sans case non', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: QUESTION(), interactive: true, centerBlanks: true }
		});
		const { answer, instruction } = await alignements(container);
		expect(answer).toBe('center');
		expect(instruction).toBe('start');
	});
});
