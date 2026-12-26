/**
 * Case « figure » sur papier pointé : terminer un carré (outil 30, CP-060)
 * =======================================================================
 *
 * Comportements validés par David le 2026-11-30 (`docs/wip/outil-figure-rendu-progress.md`
 * § 30) : `papier: pointé` dessine un point à chaque nœud, sans lignes ; tout le
 * reste est celui du quadrillage (toucher au nœud le plus proche, jugement).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { NOT_A_SQUARE_FEEDBACK } from '#lib/questions/construction/judge.ts';

// Fenêtre 0..10 × 0..7 ; côté donné [AB] de (2 ; 3) à (5 ; 3), sommets sans lettre
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 7',
	'grille: 1',
	'papier: pointé',
	'outils: segment',
	'verifier: carre A ; B',
	'---',
	'A = point(2, 3, visible=faux)',
	'B = point(5, 3, visible=faux)',
	's = segment(A, B)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-papier-pointe',
	title: 'Terminer un carré sur papier pointé',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [{ statement: templateMarkdown(`Termine le carré.\n\n${BLOCK}`) }],
	grades: ['CP'],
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

/** Toucher un endroit, en unités de la figure (fenêtre 0..10 × 0..7) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 10) * box.width,
			clientY: box.top + ((7 - y) / 7) * box.height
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

describe('case « figure » sur papier pointé (outil 30)', () => {
	it('un point visible par nœud (11 × 8), aucune ligne de grille', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		// La figure où l'élève trace (la carte rend l'énoncé deux fois : 176 points sur la page)
		const figure = rect.closest('svg.figure-svg');
		if (!figure) throw new Error('figure absente');
		const dots = [...figure.querySelectorAll('.figure-grille-point')] as SVGCircleElement[];
		expect(dots).toHaveLength(11 * 8);
		expect(figure.querySelectorAll('.figure-grille')).toHaveLength(0);
		// Rendu : chaque point a un rayon et une couleur de remplissage visibles
		const dot = dots[0];
		expect(dot.r.baseVal.value).toBeGreaterThan(1);
		const fill = getComputedStyle(dot).fill;
		expect(fill).not.toBe('none');
		expect(fill).not.toBe('rgba(0, 0, 0, 0)');
	});

	it('touchers près des points : les trois côtés, juste, en vert', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [5.3, 2.8, 4.8, 6.2], [5.1, 5.9, 2.2, 6.1], [1.8, 6.2, 2.1, 3.3]);
		await expect.poll(() => segments(container, 'segment-eleve').length).toBe(3);
		validateButton(container).click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBe(3);
	});

	it('rectangle au lieu de carré : faux, même message que sur quadrillage', async () => {
		const { container } = await render(FlashCard, {
			target: mainElement(),
			props: { instance: instance(), interactive: true }
		});
		const rect = await zone(container);
		draw(rect, [5, 3, 5, 1], [5, 1, 2, 1], [2, 1, 2, 3]);
		await expect.poll(() => validateButton(container).disabled).toBe(false);
		validateButton(container).click();
		await expect.poll(() => container.textContent).toContain(NOT_A_SQUARE_FEEDBACK);
	});
});
