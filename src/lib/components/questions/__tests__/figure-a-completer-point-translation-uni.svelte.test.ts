/**
 * Case « figure » : image d'un point par une translation, sur papier uni
 * ======================================================================
 *
 * Outil n° 71c (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, journal § 5) : `point M' = translation(M, vecteur=(A, B))` sans
 * quadrillage. Le geste : AM reporté depuis B, AB reporté depuis M, le Point à
 * l'intersection des deux arcs → juste ; à l'autre intersection → « ABM’M est croisé » ;
 * à la correction, [AM], [BM'] et [MM'] en pointillés.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..8 ; A(1 ; 6), B(4 ; 7), M(5 ; 2) → M'(8 ; 3) ; l'autre
// intersection des reports : (24/13 ; 23/13)
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 8',
	"verifier: point M' = translation(M, vecteur=(A, B))",
	'---',
	'A = point(1, 6)',
	'B = point(4, 7)',
	'vecteur(A, B)',
	'M = point(5, 2)',
	'```'
].join('\n');

function instance(): QuestionInstance {
	const template = {
		id: 'test-point-translation-uni',
		title: 'Image par une translation',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [
			{
				statement: templateMarkdown(
					`Construis le point $M'$, image de $M$ par la translation qui transforme $A$ en $B$.\n\n${BLOCK}`
				)
			}
		],
		grades: ['4e'],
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

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** Les deux reports : AM depuis B, AB depuis M ; puis le Point touché près de (x ; y) */
async function construct(container: HTMLElement, rect: SVGRectElement, x: number, y: number) {
	tool(container, 'report').click();
	tap(rect, 1.02, 6.02);
	tap(rect, 5.02, 2.02);
	await expect.poll(() => all(container, 'ecartement').length).toBe(1);
	tap(rect, 4.02, 7.02);
	await expect.poll(() => all(container, 'report-eleve').length).toBe(1);
	// Le report garde son écartement : le reprendre pour en prendre un autre
	tool(container, 'report').click();
	tap(rect, 1.02, 6.02);
	tap(rect, 4.02, 7.02);
	await expect.poll(() => all(container, 'ecartement').length).toBe(1);
	tap(rect, 5.02, 2.02);
	await expect.poll(() => all(container, 'report-eleve').length).toBe(2);
	tool(container, 'point').click();
	tap(rect, x + 0.03, y + 0.03);
	await expect.poll(() => all(container, 'point-eleve').length).toBe(1);
}

describe('case « figure » : image d’un point par une translation, papier uni', () => {
	it('palette : le report et le compas parmi les instruments', async () => {
		const { container } = await rendered();
		for (const id of ['point', 'compas', 'report']) {
			expect(container.querySelector(`[data-testid="outil-${id}"]`)).not.toBeNull();
		}
	});

	it('les deux reports, M’ à leur intersection → juste', async () => {
		const { container, rect } = await rendered();
		await construct(container, rect, 8, 3);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.point-juste').length).toBe(1);
	});

	it('l’autre intersection : ABM’M croisé ; à la correction, trois côtés en pointillés', async () => {
		const { container, rect } = await rendered();
		await construct(container, rect, 24 / 13, 23 / 13);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Avec ce point, ABM’M est croisé : prends l’autre intersection.');
		await expect.poll(() => all(container, 'bon-point-cote').length).toBe(3);
	});
});
