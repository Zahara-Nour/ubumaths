/**
 * Case « figure » : symétrique d'une droite, d'une demi-droite, d'un cercle
 * =========================================================================
 *
 * Outil n° 1 (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, `docs/archive/wip/outil-figure-controles/outil-figure-controles-progress.md` § 1a) : sur quadrillage,
 * l'élève trace la droite image à la Règle, la demi-droite à l'outil Demi-droite, le
 * cercle au compas ; faux → message, et la correction dessine la droite, la
 * demi-droite et le cercle images.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { SYMMETRY_CIRCLE_RADIUS_FEEDBACK } from '#lib/questions/construction/symmetry.ts';

// Fenêtre 0..12 × 0..8 ; axe x = 6. (AB) : A(1 ; 1), B(3 ; 2) → (11 ; 1), (9 ; 2).
// [CE) : C(2 ; 4), E(1 ; 3) → origine (10 ; 4), par (11 ; 3). Cercle de centre O(3 ; 6)
// par M(3 ; 7) → centre (9 ; 6), rayon 1.
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 8',
	'grille: 1',
	'outils: segment, droite, demidroite, compas',
	'verifier: symetrique par d',
	'---',
	'P = point(6, 0, visible=faux)',
	'Q = point(6, 8, visible=faux)',
	'd = droite(P, Q)',
	'A = point(1, 1)',
	'B = point(3, 2)',
	'droite(A, B)',
	'C = point(2, 4)',
	'E = point(1, 3)',
	'demidroite(C, E)',
	'O = point(3, 6)',
	'M = point(3, 7)',
	'cercle(O, passant=M)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-symetrique-droite-cercle',
	title: 'Tracer un symétrique',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [
		{
			statement: templateMarkdown(`Trace le symétrique de la figure par rapport à $d$.\n\n${BLOCK}`)
		}
	],
	grades: ['6e'],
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

/** La zone de tracé, une fois posée à l'écran (largeur non nulle, dans le document) */
async function zone(container: HTMLElement): Promise<SVGRectElement> {
	const current = () =>
		container.querySelector('[data-testid="zone-de-trace"]') as SVGRectElement | null;
	await expect
		.poll(() => (current()?.isConnected ? current()?.getBoundingClientRect().width : 0), {
			timeout: 5000
		})
		.toBeGreaterThan(0);
	return current() as SVGRectElement;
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

function validateButton(container: HTMLElement): HTMLButtonElement {
	const button = [...container.querySelectorAll('button')].find((b) =>
		b.textContent?.includes('Valider')
	);
	if (!button) throw new Error('bouton Valider absent');
	return button as HTMLButtonElement;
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

/** La droite et la demi-droite images, touchers un peu à côté des nœuds */
async function drawStraights(container: HTMLElement) {
	tool(container, 'droite').click();
	let rect = await zone(container);
	tap(rect, 11.1, 1.1);
	tap(rect, 8.9, 1.9);
	await expect.poll(() => all(container, 'droite-eleve').length).toBe(1);
	tool(container, 'demidroite').click();
	rect = await zone(container);
	tap(rect, 10.1, 4.1);
	tap(rect, 10.9, 2.9);
	await expect.poll(() => all(container, 'demi-droite-eleve').length).toBe(1);
}

describe('case « figure » : symétrique d’une droite, d’une demi-droite, d’un cercle', () => {
	it('tout juste : pas de message, pas de correction', async () => {
		const { container } = await rendered();
		await drawStraights(container);
		tool(container, 'compas').click();
		const rect = await zone(container);
		tap(rect, 9.05, 6.05);
		tap(rect, 9.05, 7.05);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
		validateButton(container).click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBeGreaterThan(0);
		expect(all(container, 'bon-cercle')).toHaveLength(0);
		expect(all(container, 'bonne-droite')).toHaveLength(0);
	});

	it('cercle au bon centre, trop grand : message, la correction dessine les trois images', async () => {
		const { container } = await rendered();
		await drawStraights(container);
		tool(container, 'compas').click();
		const rect = await zone(container);
		tap(rect, 9.05, 6.05);
		tap(rect, 9.05, 7.95);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
		validateButton(container).click();
		await expect.poll(() => container.textContent).toContain(SYMMETRY_CIRCLE_RADIUS_FEEDBACK);
		await expect.poll(() => all(container, 'bon-cercle').length).toBe(1);
		expect(all(container, 'bonne-droite')).toHaveLength(1);
		expect(all(container, 'bonne-demi-droite')).toHaveLength(1);
	});
});
