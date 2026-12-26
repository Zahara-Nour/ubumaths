/**
 * ExpectedResultView — décor écran du résultat attendu (corrections-modeles, 3b, R4)
 * ===================================================================================
 *
 * Asserte le RENDU : une case → la valeur seule, sans l'énoncé ; QCM → les bons
 * choix seuls avec la lettre de leur position affichée ; QCM mêlé à une case →
 * le bloc du QCM réduit à son bon choix.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ExpectedResultView from '../ExpectedResultView.svelte';
import { buildExpectedResult } from '#lib/questions/expected-result.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fixtures
function generate(statement: string, expected: string[]): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-resultat-attendu-vue',
			title: 'Résultat attendu',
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

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

async function show(instance: QuestionInstance) {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return await render(ExpectedResultView, {
		target: main,
		props: { result: buildExpectedResult(instance) }
	});
}

const text = (el: Element | null) => (el?.textContent ?? '').replace(/\s+/g, ' ').trim();
const formulas = (root: HTMLElement) =>
	[...root.querySelectorAll('math-span, math-field')].map((m) => m.textContent ?? '').join('\n');

// Tests
describe('une case : la valeur seule', () => {
	it('phrase à trou : « 36 », ni la phrase ni le contexte', async () => {
		const { container } = await show(
			generate("Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.", ['36'])
		);
		const value = container.querySelector('[data-kind="value"]');
		expect(value).not.toBeNull();
		expect(formulas(container)).toContain('36');
		expect(text(container)).not.toContain('Léa');
		expect(text(container)).not.toContain('paie');
	});
});

describe('QCM : les bons choix seuls, avec leur lettre', () => {
	it('« B » et « 12 », sans les mauvais choix', async () => {
		const { container } = await show(
			generate('Quel nombre est pair ?\n\n```choix\nmelanger: non\n- 9\n- 12\n- 7\n```', ['1'])
		);
		const items = [...container.querySelectorAll('[data-kind="correct-choices"] li')];
		expect(items).toHaveLength(1);
		expect(text(items[0].querySelector('[data-letter]'))).toBe('B');
		expect(text(items[0])).toContain('12');
		expect(text(container)).not.toContain('Quel nombre');
	});
});

describe('QCM et case : lignes complétées, bon choix seul dans le bloc', () => {
	it('la case remplie et « B impair » seul', async () => {
		const { container } = await show(
			generate('Calcule $2+3=?$.\n\n```choix\nmelanger: non\n- pair\n- impair\n```', ['5', '1'])
		);
		expect(formulas(container)).toContain('5');
		const items = [...container.querySelectorAll('[data-kind="correct-choices"] li')];
		expect(items).toHaveLength(1);
		expect(text(items[0].querySelector('[data-letter]'))).toBe('B');
		expect(text(items[0])).toContain('impair');
		expect(text(container)).not.toMatch(/\bpair\b/);
	});
});
