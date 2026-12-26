/**
 * Case « figure » : construire un triangle, puis le mesurer (outil n° 97, phase 0
 * validée par David le 2026-11-29, `docs/wip/outil-construire-mesurer-progress.md`).
 *
 * `triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC · mesure ACB` : la palette du
 * triangle plus le rapporteur ; une case par mesure sous la figure (longueur en cm,
 * virgule permise ; angle en degrés entiers) ; le triangle jugé d'abord.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Constantes
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 9',
	'verifier: triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC · mesure ACB',
	'---',
	'A = point(3, 4)',
	'B = point(9, 4)',
	's = segment(A, B)',
	'M = milieu(A, B)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-triangle-mesures',
	title: 'Construire puis mesurer',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [
		{
			statement: templateMarkdown(
				`Construis C avec AC = 4 cm et BC = 5 cm, puis mesure [MC] et l’angle ACB.\n\n${BLOCK}`
			)
		}
	],
	grades: ['6e'],
	level: 1
} as unknown as QuestionTemplate;

// Functions
function instance(): QuestionInstance {
	const result = generateInstance(TEMPLATE, 42);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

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

function button(container: HTMLElement, text: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((b) =>
		b.textContent?.includes(text)
	);
	if (!found) throw new Error(`bouton ${text} absent`);
	return found as HTMLButtonElement;
}

function input(container: HTMLElement, label: string): HTMLInputElement {
	return container.querySelector(`input[aria-label="${label}"]`) as HTMLInputElement;
}

function type(field: HTMLInputElement, text: string) {
	field.value = text;
	field.dispatchEvent(new Event('input', { bubbles: true }));
}

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	await expect
		.poll(() => container.querySelector('[data-testid="zone-de-trace"]'), { timeout: 5000 })
		.not.toBeNull();
	return container;
}

describe('case « figure » : triangle puis mesures', () => {
	it('une case par mesure, avec leur nom ; la palette a la règle et le rapporteur', async () => {
		const container = await rendered();
		expect(input(container, 'Longueur du segment [MC], en cm')).not.toBeNull();
		expect(input(container, 'Mesure de l’angle ACB, en degrés')).not.toBeNull();
		expect(container.querySelector('[data-testid="outil-regle"]')).not.toBeNull();
		expect(container.querySelector('[data-testid="outil-rapporteur"]')).not.toBeNull();
		expect(container.querySelector('[data-testid="outil-compas"]')).not.toBeNull();
	});

	it('la longueur garde sa virgule (3.4 → 3,4) ; l’angle, des chiffres seulement', async () => {
		const container = await rendered();
		const length = input(container, 'Longueur du segment [MC], en cm');
		type(length, '3.4');
		await expect.poll(() => length.value).toBe('3,4');
		const angle = input(container, 'Mesure de l’angle ACB, en degrés');
		type(angle, '75,5');
		await expect.poll(() => angle.value).toBe('75');
		expect(length.value).toBe('3,4');
		await expect
			.poll(() => container.textContent)
			.toContain('Au degré près : tape un nombre entier.');
	});

	it('la virgule tient pendant la frappe (« 3, », « 3,0 ») et après avoir effacé la décimale', async () => {
		const container = await rendered();
		const length = input(container, 'Longueur du segment [MC], en cm');
		type(length, '3,');
		await new Promise((resolve) => setTimeout(resolve, 50));
		expect(length.value).toBe('3,');
		type(length, '3,4');
		await expect.poll(() => length.value).toBe('3,4');
		type(length, '3,');
		await new Promise((resolve) => setTimeout(resolve, 50));
		expect(length.value).toBe('3,');
		type(length, '3,0');
		await new Promise((resolve) => setTimeout(resolve, 50));
		expect(length.value).toBe('3,0');
	});

	it('mesures tapées sans triangle : le message du triangle, et sa correction', async () => {
		const container = await rendered();
		type(input(container, 'Longueur du segment [MC], en cm'), '3,4');
		type(input(container, 'Mesure de l’angle ACB, en degrés'), '75');
		await expect.poll(() => button(container, 'Valider').disabled).toBe(false);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Trace les côtés [AC] et [BC] du triangle.');
		await expect
			.poll(() => container.querySelectorAll('[data-testid="bonne-longueur"]').length)
			.toBe(1);
		expect(container.querySelector('[data-testid="bonne-longueur"] text')?.textContent).toBe(
			'3,4 cm'
		);
		expect(container.querySelectorAll('[data-testid="bonne-mesure"]')).toHaveLength(1);
		// [MC] en pointillés : l'élève n'avait pas à le tracer, la correction le montre
		expect(container.querySelectorAll('[data-testid="segment-mesure"]')).toHaveLength(1);
	});
});
