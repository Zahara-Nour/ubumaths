/**
 * Case « figure » : tracer l'image d'un triangle par une translation
 * ==================================================================
 *
 * Outil n° 1 (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, `docs/archive/wip/outil-figure-controles/outil-figure-controles-progress.md` § 1b) : sur quadrillage,
 * au segment ; juste → segments en vert ; glissée dans l'autre sens → message
 * « mauvais sens » et l'image en pointillés, du côté de B.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { TRANSLATION_REVERSED_FEEDBACK } from '#lib/questions/construction/symmetry.ts';

// Fenêtre 0..12 × 0..8 ; triangle E(4 ; 3) F(7 ; 3) G(4 ; 5) ; flèche de A(1 ; 6) vers
// B(4 ; 7) : image (7 ; 4), (10 ; 4), (7 ; 6)
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 8',
	'grille: 1',
	'verifier: translation de A vers B',
	'---',
	'E = point(4, 3)',
	'F = point(7, 3)',
	'G = point(4, 5)',
	'polygone(E, F, G)',
	'A = point(1, 6)',
	'B = point(4, 7)',
	'vecteur(A, B)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-translation',
	title: 'Tracer l’image par une translation',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [
		{
			statement: templateMarkdown(
				`Trace l’image du triangle $EFG$ par la translation qui transforme $A$ en $B$.\n\n${BLOCK}`
			)
		}
	],
	grades: ['3e'],
	level: 1
} as unknown as QuestionTemplate;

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

function draw(rect: SVGRectElement, ...segments: [number, number, number, number][]) {
	for (const [x1, y1, x2, y2] of segments) {
		tap(rect, x1, y1);
		tap(rect, x2, y2);
	}
}

function validateButton(container: HTMLElement): HTMLButtonElement {
	const button = [...container.querySelectorAll('button')].find((b) =>
		b.textContent?.includes('Valider')
	);
	if (!button) throw new Error('bouton Valider absent');
	return button as HTMLButtonElement;
}

const segments = (container: HTMLElement, testid: string) =>
	[...container.querySelectorAll(`[data-testid="${testid}"]`)] as SVGLineElement[];

describe('case « figure » : image par une translation, sur quadrillage', () => {
	it('l’image du triangle : juste, en vert, pas de correction', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [7.1, 4.1, 9.9, 3.9], [10.1, 4.1, 7.2, 5.9], [6.9, 6.1, 7.1, 4.2]);
		await expect.poll(() => segments(container, 'segment-eleve').length).toBe(3);
		validateButton(container).click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBe(3);
		expect(segments(container, 'bon-segment')).toHaveLength(0);
	});

	it('glissée de B vers A : message, et l’image en pointillés du côté de B', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [1, 2, 4, 2], [4, 2, 1, 4], [1, 4, 1, 2]);
		await expect.poll(() => validateButton(container).disabled).toBe(false);
		validateButton(container).click();
		await expect
			.poll(() => container.textContent)
			.toContain(TRANSLATION_REVERSED_FEEDBACK('A', 'B'));
		const good = segments(container, 'bon-segment');
		expect(good).toHaveLength(3);
		// Tous à droite de x = 6,5 (l'image va de x = 7 à x = 10)
		const width = rect.width.baseVal.value;
		expect(
			Math.min(...good.map((l) => Math.min(l.x1.baseVal.value, l.x2.baseVal.value)))
		).toBeGreaterThan((6.5 / 12) * width);
	});
});
