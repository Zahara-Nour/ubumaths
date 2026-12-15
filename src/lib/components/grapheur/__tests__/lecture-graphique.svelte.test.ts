/**
 * Lecture graphique de l'image dans le grapheur : les pointillés des calculs
 * `f(a)` de la console et le point glissant (lot 3 bis de la refonte de
 * l'Atelier). On lit le RENDU : traits, point, étiquettes, curseur.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import GraphSVG from '../GraphSVG.svelte';
import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
import { grapheurContext } from '#lib/stores/grapheur-context.ts';

// Une instance neuve par test, fournie aux composants par le contexte.
let grapheurStore = new GrapheurStore();

async function settle() {
	await new Promise((resolve) => setTimeout(resolve, 0));
}

/** Une courbe posée avec sa lecture, comme l'atelier la synchronise. */
function plotted(latex: string, at: number[], name = 'f'): string {
	const id = grapheurStore.addFunction(latex);
	grapheurStore.updateFunction(id, { reading: { name, at } });
	return id;
}

function attr(element: Element, name: string): number {
	return Number(element.getAttribute(name));
}

describe('lecture graphique — les calculs de la console', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -5, xMax: 5, yMin: -5, yMax: 5 });
	});

	it('f(2) sur x² : pointillés de l’axe des abscisses au point, puis à l’axe des ordonnées', async () => {
		plotted('x^2', [2]);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		const reading = container.querySelector('g.image-readings [data-source="console"]');
		expect(reading).not.toBeNull();
		const vertical = reading!.querySelector('line.lecture-verticale')!;
		const horizontal = reading!.querySelector('line.lecture-horizontale')!;
		const point = reading!.querySelector('circle.lecture-point')!;

		// Le trait vertical monte de l'axe au point, l'horizontal en repart
		expect(attr(vertical, 'x1')).toBeCloseTo(attr(vertical, 'x2'));
		expect(attr(vertical, 'y2')).toBeCloseTo(attr(point, 'cy'));
		expect(attr(horizontal, 'y1')).toBeCloseTo(attr(horizontal, 'y2'));
		expect(attr(horizontal, 'x1')).toBeCloseTo(attr(point, 'cx'));
		expect(vertical.getAttribute('stroke-dasharray')).not.toBeNull();

		// a et f(a) écrits au pied des pointillés
		expect(reading!.textContent).toContain('2');
		expect(reading!.textContent).toContain('4');
	});

	it('hors de l’ensemble de définition : rien de dessiné', async () => {
		plotted('\\sqrt{x}', [-1]);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		expect(container.querySelector('[data-source="console"]')).toBeNull();
	});

	it('une courbe sans lecture : ni pointillés ni point glissant', async () => {
		grapheurStore.addFunction('x^2');
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		expect(container.querySelector('g.image-readings')?.children.length ?? 0).toBe(0);
		expect(container.querySelector('[role="slider"]')).toBeNull();
	});
});

describe('lecture graphique — le point glissant', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -5, xMax: 5, yMin: -5, yMax: 5 });
	});

	it('un curseur par courbe lue, hors de l’image décorative, qui dit sa lecture', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		expect(slider).not.toBeNull();
		expect(slider.getAttribute('aria-label')).toBe('Lecture graphique de f');
		expect(slider.getAttribute('aria-valuetext')).toBe('Lecture de f en x = 0 : f(0) = 0');
		// Atteignable : ni dans le SVG masqué, ni dans l'image `role="img"`
		expect(slider.closest('[aria-hidden="true"], [role="img"]')).toBeNull();
		expect(slider.tabIndex).toBe(0);
		// Son point est dessiné sur la courbe
		expect(container.querySelector('[data-source="curseur"] circle.lecture-point')).not.toBeNull();
	});

	it('les flèches le déplacent, la lecture suit, la touche ne remonte pas au graphe', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		const seen: KeyboardEvent[] = [];
		window.addEventListener('keydown', (event) => seen.push(event));
		slider.focus();
		await userEvent.keyboard('{ArrowRight}');
		await settle();

		const text = slider.getAttribute('aria-valuetext') ?? '';
		const at = Number(/x = (-?[\d,]+)/.exec(text)?.[1].replace(',', '.'));
		expect(at).toBeGreaterThan(0);
		expect(text).toContain(`f(${String(at).replace('.', ',')})`);
		// Consommée : le KeyboardHandler du grapheur l'ignore (`defaultPrevented`, #1487)
		expect(seen.at(-1)?.defaultPrevented).toBe(true);
	});

	it('Début et Fin : les bornes de la fenêtre, aimantées vers l’intérieur', async () => {
		grapheurStore.setViewport({ xMin: -4.3, xMax: 4.8, yMin: -5, yMax: 5 });
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		slider.focus();
		await userEvent.keyboard('{End}');
		await settle();
		expect(slider.getAttribute('aria-valuenow')).toBe('4.5');
		await userEvent.keyboard('{Home}');
		await settle();
		expect(slider.getAttribute('aria-valuenow')).toBe('-4');
	});

	it('fenêtre déplacée : la vraie abscisse reste dans les bornes annoncées', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();
		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		slider.focus();
		await userEvent.keyboard('{ArrowRight}');
		await settle();

		grapheurStore.setViewport({ xMin: 10, xMax: 20, yMin: -5, yMax: 5 });
		await settle();
		const now = attr(slider, 'aria-valuenow');
		expect(now).toBeGreaterThanOrEqual(attr(slider, 'aria-valuemin'));
		expect(now).toBeLessThanOrEqual(attr(slider, 'aria-valuemax'));
	});
});

describe('lecture graphique — le point glissant au pointeur', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -5, xMax: 5, yMin: -5, yMax: 5 });
	});

	/** Le SVG a pris la taille de son cadre (ResizeObserver) : pixels et repère s'accordent. */
	async function sized(container: HTMLElement) {
		await vi.waitFor(() => {
			const svg = container.querySelector('svg[viewBox]')!;
			const frame = container.querySelector('.reading-sliders')!.getBoundingClientRect();
			expect(Number(svg.getAttribute('viewBox')!.split(' ')[2])).toBeCloseTo(frame.width, 0);
		});
	}

	/** Un évènement pointeur au-dessus de l'abscisse `x` du repère. */
	function pointer(type: string, slider: HTMLElement, x: number): PointerEvent {
		const frame = slider.parentElement!.getBoundingClientRect();
		const { xMin, xMax } = grapheurStore.viewport;
		const clientX = frame.left + ((x - xMin) / (xMax - xMin)) * frame.width;
		return new PointerEvent(type, { bubbles: true, button: 0, pointerId: 1, clientX });
	}

	it('glisser puis relâcher : le point suit, la lecture est annoncée', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await sized(container);
		const slider = container.querySelector('[role="slider"]') as HTMLElement;

		slider.dispatchEvent(pointer('pointerdown', slider, 0));
		slider.dispatchEvent(pointer('pointermove', slider, 2));
		await settle();
		expect(slider.getAttribute('aria-valuenow')).toBe('2');
		slider.dispatchEvent(pointer('pointerup', slider, 2));
		await settle();

		expect(container.querySelector('.reading-sliders [aria-live]')?.textContent).toContain(
			'f(2) = 4'
		);
	});

	it('un geste annulé arrête le glissé : un simple survol ne déplace plus le point', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await sized(container);
		const slider = container.querySelector('[role="slider"]') as HTMLElement;

		slider.dispatchEvent(pointer('pointerdown', slider, 0));
		slider.dispatchEvent(pointer('pointermove', slider, 1));
		slider.dispatchEvent(pointer('pointercancel', slider, 1));
		slider.dispatchEvent(pointer('pointermove', slider, 3));
		await settle();

		expect(slider.getAttribute('aria-valuenow')).toBe('1');
	});

	it('la même lecture annoncée deux fois est relue', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await sized(container);
		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		const live = () => container.querySelector('.reading-sliders [aria-live]')?.textContent;

		for (const _ of [1, 2]) {
			slider.dispatchEvent(pointer('pointerdown', slider, 2));
			slider.dispatchEvent(pointer('pointerup', slider, 2));
			await settle();
		}
		const second = live();
		slider.dispatchEvent(pointer('pointerdown', slider, 2));
		slider.dispatchEvent(pointer('pointerup', slider, 2));
		await settle();

		expect(live()).not.toBe(second);
		expect(live()?.trim()).toBe(second?.trim());
	});
});

describe('lecture graphique — la calculatrice : le point au toucher (David, 2026-12-06)', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -5, xMax: 5, yMin: -5, yMax: 5 });
	});

	/** Toucher le graphe au point (x ; y) du repère : appuyer puis lever, sans bouger. */
	function tap(container: HTMLElement, x: number, y: number) {
		const svg = container.querySelector('svg[viewBox]') as SVGSVGElement;
		const frame = svg.getBoundingClientRect();
		const { xMin, xMax, yMin, yMax } = grapheurStore.viewport;
		const clientX = frame.left + ((x - xMin) / (xMax - xMin)) * frame.width;
		const clientY = frame.top + ((yMax - y) / (yMax - yMin)) * frame.height;
		const options = { bubbles: true, button: 0, pointerId: 1, isPrimary: true, clientX, clientY };
		svg.dispatchEvent(new PointerEvent('pointerdown', options));
		svg.dispatchEvent(new PointerEvent('pointerup', options));
	}

	async function sized(container: HTMLElement) {
		await vi.waitFor(() => {
			const svg = container.querySelector('svg[viewBox]')!;
			const frame = svg.getBoundingClientRect();
			expect(Number(svg.getAttribute('viewBox')!.split(' ')[2])).toBeCloseTo(frame.width, 0);
		});
	}

	it('aucun point d’office ; toucher la courbe le pose là ; toucher ailleurs le retire', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, {
			context: grapheurContext(grapheurStore),
			props: { readingOnTouch: true }
		});
		await sized(container);
		expect(container.querySelector('[role="slider"]')).toBeNull();

		tap(container, 2, 4);
		await settle();
		const slider = container.querySelector('[role="slider"]') as HTMLElement;
		expect(slider).not.toBeNull();
		expect(slider.getAttribute('aria-valuenow')).toBe('2');

		tap(container, 2, -4);
		await settle();
		expect(container.querySelector('[role="slider"]')).toBeNull();
	});

	it('une courbe cachée perd son point : réaffichée, pas de point sans toucher', async () => {
		const id = plotted('x^2', []);
		const { container } = await render(GraphSVG, {
			context: grapheurContext(grapheurStore),
			props: { readingOnTouch: true }
		});
		await sized(container);
		tap(container, 2, 4);
		await settle();
		expect(container.querySelector('[role="slider"]')).not.toBeNull();

		grapheurStore.updateFunction(id, { visible: false });
		await settle();
		grapheurStore.updateFunction(id, { visible: true });
		await settle();
		expect(container.querySelector('[role="slider"]')).toBeNull();
	});

	it('sans le réglage (l’Atelier), le point reste posé d’office', async () => {
		plotted('x^2', []);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();
		expect(container.querySelector('[role="slider"]')).not.toBeNull();
	});
});

describe('lecture graphique — une seule étiquette collée au point (David, 2026-12-06)', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -5, xMax: 5, yMin: -5, yMax: 5 });
	});

	it('f(2) sur x² : une étiquette « f(2) = 4 », près du point', async () => {
		plotted('x^2', [2]);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();

		const reading = container.querySelector('g.image-readings [data-source="console"]')!;
		const boxes = reading.querySelectorAll('rect.tooltip-bg');
		expect(boxes).toHaveLength(1);
		expect(reading.textContent).toContain('f(2) = 4');
		const point = reading.querySelector('circle.lecture-point')!;
		const box = boxes[0];
		const gap = Math.abs(attr(box, 'y') + attr(box, 'height') / 2 - attr(point, 'cy'));
		expect(gap, 'étiquette à hauteur du point').toBeLessThan(40);
	});

	it('une lecture approchée : « f(1,41) ≈ 1,99 »', async () => {
		plotted('x^2', [Math.SQRT2]);
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await settle();
		const text = container.querySelector('g.image-readings [data-source="console"]')!.textContent!;
		expect(text).toContain('f(1,41) ≈ 2');
	});
});
