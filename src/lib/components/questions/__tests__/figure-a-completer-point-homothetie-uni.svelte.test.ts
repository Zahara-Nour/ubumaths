/**
 * Case « figure » : image d'un point par une homothétie, sur papier uni
 * =====================================================================
 *
 * Outil n° 71b (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, journal § 5) : `point A' = homothetie(A, centre=O, rapport=…)` sans
 * quadrillage. Le geste : la règle graduée 0 en O, le Point sur la graduation de OA'.
 * Rapport 1,5, point à 6 cm de O vers A → juste ; rapport -0,5, point du côté de A →
 * « Le rapport est négatif… » ; à la correction, [OA] et [OA'] en pointillés.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..8 ; O(4 ; 4), A(8 ; 4) : OA = 4 cm
const block = (ratio: string) =>
	[
		'```figure-a-completer',
		'fenetre: 0 ; 12 ; 0 ; 8',
		`verifier: point A' = homothetie(A, centre=O, rapport=${ratio})`,
		'---',
		'O = point(4, 4)',
		'A = point(8, 4)',
		'```'
	].join('\n');

function instance(ratio: string): QuestionInstance {
	const template = {
		id: 'test-point-homothetie-uni',
		title: 'Image par une homothétie',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [
			{
				statement: templateMarkdown(
					`Construis le point $A'$, image de $A$ par l'homothétie de centre $O$ et de rapport $${ratio}$.\n\n${block(ratio)}`
				)
			}
		],
		grades: ['3e'],
		level: 1
	} as unknown as QuestionTemplate;
	const result = generateInstance(template, 42);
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

async function zone(container: HTMLElement): Promise<SVGRectElement> {
	await expect
		.poll(() => container.querySelector('[data-testid="zone-de-trace"]'), { timeout: 5000 })
		.not.toBeNull();
	return container.querySelector('[data-testid="zone-de-trace"]') as SVGRectElement;
}

/** Toucher un endroit, en unités de la figure (fenêtre 0..12 × 0..8) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 12) * box.width,
			clientY: box.top + ((8 - y) / 8) * box.height
		})
	);
}

function tool(container: HTMLElement, id: string): HTMLButtonElement {
	const found = container.querySelector(`[data-testid="outil-${id}"]`);
	if (!found) throw new Error(`outil ${id} absent`);
	return found as HTMLButtonElement;
}

function button(container: HTMLElement, text: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((b) =>
		b.textContent?.includes(text)
	);
	if (!found) throw new Error(`bouton ${text} absent`);
	return found as HTMLButtonElement;
}

const all = (container: HTMLElement, testid: string) =>
	[...container.querySelectorAll(`[data-testid="${testid}"]`)] as SVGElement[];

async function rendered(ratio: string) {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(ratio), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** La règle 0 en O, graduée vers A ; le Point touché près de la graduation `x` (cm, sur y = 4) */
async function markOnRuler(container: HTMLElement, rect: SVGRectElement, x: number) {
	tool(container, 'regle').click();
	tap(rect, 4.02, 4.02);
	tap(rect, 7.98, 4.02);
	await expect.poll(() => all(container, 'regle').length).toBe(1);
	tool(container, 'point').click();
	tap(rect, x + 0.02, 4.04);
	await expect.poll(() => all(container, 'point-eleve').length).toBe(1);
}

describe('case « figure » : image d’un point par une homothétie, papier uni', () => {
	it('palette : la règle graduée en plus des instruments', async () => {
		const { container } = await rendered('1.5');
		for (const id of ['point', 'droite', 'regle']) {
			expect(container.querySelector(`[data-testid="outil-${id}"]`)).not.toBeNull();
		}
	});

	it('rapport 1,5 : point sur la graduation 6 cm de O vers A → juste', async () => {
		const { container, rect } = await rendered('1.5');
		await markOnRuler(container, rect, 10);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.point-juste').length).toBe(1);
	});

	it('rapport -0,5 du côté de A : le message du côté ; à la correction, [OA] et [OA’]', async () => {
		const { container, rect } = await rendered('-0.5');
		await markOnRuler(container, rect, 6);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Le rapport est négatif : A’ est de l’autre côté de O.');
		await expect.poll(() => all(container, 'bon-point-cote').length).toBe(2);
	});
});
