/**
 * Case « figure » sur papier triangulaire : symétrique par un axe à 60° (outil 111, 6-180)
 * =====================================================================================
 *
 * Phase 0 suivie par David le 2026-12-01 (`docs/wip/outil-papier-triangulaire-progress.md`) :
 * `papier: triangulaire` dessine les points du réseau en triangles ; chaque toucher va au
 * point le plus proche ; le symétrique se juge sur ces points.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { SYMMETRY_FLIPPED_LATTICE_FEEDBACK } from '#lib/questions/construction/symmetry.ts';

const H = Math.sqrt(3) / 2;

// Fenêtre 0..8 × 0..6 ; axe d à 60° par (4 ; 0) ; [AB] de (5 ; 0) à (7 ; 0), [BC] vers (6,5 ; √3/2)
// → image A' (3,5 ; √3/2), B' (2,5 ; 3√3/2), C' (3,5 ; 3√3/2)
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 8 ; 0 ; 6',
	'grille: 1',
	'papier: triangulaire',
	'outils: segment',
	'verifier: symetrique par d',
	'---',
	'P = point(4, 0, visible=faux)',
	'Q = point(4.5, sqrt(3)/2, visible=faux)',
	'd = droite(P, Q)',
	'A = point(5, 0)',
	'B = point(7, 0)',
	'C = point(6.5, sqrt(3)/2)',
	's = segment(A, B)',
	't = segment(B, C)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-papier-triangulaire',
	title: 'Symétrique sur papier triangulaire',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [{ statement: templateMarkdown(`Trace le symétrique par rapport à d.\n\n${BLOCK}`) }],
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

async function zone(container: HTMLElement): Promise<SVGRectElement> {
	await expect
		.poll(() => container.querySelector('[data-testid="zone-de-trace"]'), { timeout: 5000 })
		.not.toBeNull();
	return container.querySelector('[data-testid="zone-de-trace"]') as SVGRectElement;
}

/** Toucher un endroit, en unités de la figure (fenêtre 0..8 × 0..6) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 8) * box.width,
			clientY: box.top + ((6 - y) / 6) * box.height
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

describe('case « figure » sur papier triangulaire (outil 111)', () => {
	it('les 60 points du réseau, rangée 1 décalée, aucune ligne de grille', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		const figure = rect.closest('svg.figure-svg');
		if (!figure) throw new Error('figure absente');
		const dots = [...figure.querySelectorAll('.figure-grille-point')] as SVGCircleElement[];
		expect(dots).toHaveLength(60);
		expect(figure.querySelectorAll('.figure-grille')).toHaveLength(0);
		const xs = new Set(dots.map((d) => Math.round(d.cx.baseVal.value * 10)));
		// Rangées paires et impaires : 9 + 8 abscisses distinctes
		expect(xs.size).toBe(17);
	});

	it('touchers près des points : image juste, en vert', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [3.4, H + 0.1, 2.6, 3 * H - 0.15], [2.4, 3 * H + 0.1, 3.6, 3 * H - 0.1]);
		await expect.poll(() => segments(container, 'segment-eleve').length).toBe(2);
		validateButton(container).click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBe(2);
	});

	it('image retournée par une verticale : faux, avec le message du réseau', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [3, 0.1, 1, 0.1], [1, 0.1, 1.5, H]);
		await expect.poll(() => validateButton(container).disabled).toBe(false);
		validateButton(container).click();
		await expect.poll(() => container.textContent).toContain(SYMMETRY_FLIPPED_LATTICE_FEEDBACK);
	});

	it('clavier : flèches haut puis bas reviennent au même point, annoncé par sa rangée', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		const key = (k: string) =>
			rect.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true }));
		rect.focus({ focusVisible: true } as FocusOptions);
		await expect.poll(() => container.querySelector('[data-testid="curseur"]')).not.toBeNull();
		key('ArrowRight');
		const status = () => container.querySelector('p[role="status"]')?.textContent ?? '';
		await expect.poll(status).toMatch(/rangée \d/);
		const before = status();
		key('ArrowUp');
		await expect.poll(status).not.toBe(before);
		expect(status()).toMatch(/rangée \d/);
		key('ArrowDown');
		await expect.poll(status).toBe(before);
	});
});
