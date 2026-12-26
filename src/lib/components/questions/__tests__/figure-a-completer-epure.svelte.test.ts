/**
 * Épure dans la copie corrigée (chantier `epures-achras`, étape 1) : juste mais trop
 * longue, le verdict reste « Juste » et la remarque dit le nombre de gestes ; fausse,
 * la solution de l'auteur est dessinée trait par trait, sans l'équerre.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import CorrectionCard from '../CorrectionCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import type { TestAnswerResult } from '#lib/types/test.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

const STATEMENT = [
	'Trace la perpendiculaire à (KL) passant par A.',
	'',
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 8',
	'verifier: droite p = perpendiculaire(A, d)',
	'gestes: 3',
	'nommer: Q',
	'tracer: c = cercle(K, passant=A)',
	'tracer: k = cercle(L, passant=A)',
	'tracer: P = intersection(c, k, 1)',
	'tracer: Q = intersection(c, k, 2)',
	'tracer: p = droite(P, Q)',
	'---',
	'K = point(1, 4)',
	'L = point(8, 4)',
	'd = droite(K, L)',
	'A = point(3, 6)',
	'```'
].join('\n');

const THREE = 'cercle(1;4;3;6)|cercle(8;4;3;6)|droite(3;6;3;2)';

let main: HTMLElement | undefined;
afterEach(() => main?.remove());

async function show(answer: string): Promise<HTMLElement> {
	const generated = generateInstance(
		{
			id: 'test-epure',
			title: 'Épure',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [{ statement: templateMarkdown(STATEMENT) }],
			grades: ['6'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!generated.success) throw new Error(generated.errors.join(' ; '));
	const answerResult: TestAnswerResult = {
		index: 0,
		instance: generated.instance,
		userAnswer: { value: [answer], isCorrect: false, timeSpent: 3, attempts: 1, submittedAt: '' },
		isCorrect: false
	};
	main = document.body.appendChild(document.createElement('main'));
	const { container } = await render(CorrectionCard, { target: main, props: { answerResult } });
	return container.querySelector('.flip-front') as HTMLElement;
}

const verdictOf = (recto: HTMLElement) =>
	recto.querySelector('[data-testid="global-verdict"]')?.getAttribute('data-kind');

describe('copie corrigée : épure', () => {
	it('juste mais trop longue : « Juste », et la remarque', async () => {
		const recto = await show(`${THREE}|droite(1;4;3;6)`);
		await expect.poll(() => verdictOf(recto), { timeout: 5000 }).toBe('correct');
		await expect
			.poll(() => recto.textContent, { timeout: 5000 })
			.toContain('Construite en 4 gestes, on peut en 3.');
		expect(recto.querySelector('[data-testid="bon-point"]')).toBeNull();
	});

	it('fausse : les trois traits de l’auteur, pas la construction à l’équerre', async () => {
		const recto = await show('droite(1;4;3;6)');
		await expect
			.poll(() => recto.querySelectorAll('[data-testid="bonne-epure-cercle"]').length, {
				timeout: 5000
			})
			.toBe(2);
		expect(recto.querySelectorAll('[data-testid="bonne-epure-trait"]')).toHaveLength(1);
		expect(recto.querySelectorAll('[data-testid="bonne-droite"]')).toHaveLength(1);
		expect(recto.querySelector('[data-testid="bonne-droite-perpendiculaire"]')).toBeNull();
		// Le point que le texte cite, seul nommé (V366) : le symétrique de A
		const points = [...recto.querySelectorAll('[data-testid="bon-point"]')];
		expect(points.map((p) => p.textContent?.trim())).toEqual(['Q']);
		expect(verdictOf(recto)).toBe('incorrect');
		expect(recto.textContent).not.toContain('gestes');
	});
});
