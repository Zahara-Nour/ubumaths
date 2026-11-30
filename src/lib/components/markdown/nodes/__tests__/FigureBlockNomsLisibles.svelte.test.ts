/**
 * Bloc ```figure à l'écran — outil n° 37 (chantier `outil-figure-rendu`, 2026-11-30)
 *
 * Une figure `grande` (560 unités) affichée sur un téléphone (~340 px) était
 * réduite d'environ 0,6 : ses noms de points tombaient à 8 px. Ils gardent
 * désormais 13 px à l'écran, quelle que soit la réduction de la figure.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FigureBlock from '../FigureBlock.svelte';
import { parseFigureContent } from '#lib/ubumark/parser/figure-parser.ts';

const SOURCE = `fenetre: 0 ; 8 ; 0 ; 5
taille: grande
---
A = point(1, 1)
B = point(6, 1, etiquette="bas")
texte(4, 4, "abc")`;

const AXES_SOURCE = `fenetre: -1 ; 8 ; -1 ; 5
taille: grande
axes: oui
---
A = point(5, 3)`;

let mains: HTMLElement[] = [];
function mainElement(widthPx: number): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	main.style.width = `${widthPx}px`;
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

async function svgOf(container: HTMLElement): Promise<SVGSVGElement> {
	// 5 s : le premier rendu charge geometry-core à la demande
	await expect
		.poll(() => container.querySelector('svg[role="img"]'), { timeout: 5000 })
		.not.toBeNull();
	return container.querySelector('svg[role="img"]') as SVGSVGElement;
}

/** Taille d'un texte À L'ÉCRAN, en px : `font-size` (unités du dessin) × réduction du SVG */
function screenFontPx(svg: SVGSVGElement, text: string): number {
	const el = [...svg.querySelectorAll('text')].find((t) => t.textContent === text);
	if (!el) throw new Error(`texte ${text} absent`);
	const reduction = svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
	return Number.parseFloat(getComputedStyle(el).fontSize) * reduction;
}

describe('FigureBlock — noms lisibles sur téléphone (n° 37)', () => {
	it('figure grande dans 340 px : noms et textes à ~13 px à l’écran', async () => {
		const node = parseFigureContent(SOURCE);
		const screen = await render(FigureBlock, { target: mainElement(340), props: { node } });
		const svg = await svgOf(screen.container);
		// La figure est bien réduite
		expect(svg.getBoundingClientRect().width).toBeLessThan(345);
		await expect.poll(() => screenFontPx(svg, 'A')).toBeGreaterThan(12);
		expect(screenFontPx(svg, 'A')).toBeLessThan(14);
		expect(screenFontPx(svg, 'B')).toBeGreaterThan(12);
		expect(screenFontPx(svg, 'abc')).toBeGreaterThan(12);
	});

	it('figure affichée en entier (800 px) : 13 px, comme avant', async () => {
		const node = parseFigureContent(SOURCE);
		const screen = await render(FigureBlock, { target: mainElement(800), props: { node } });
		const svg = await svgOf(screen.container);
		expect(svg.getBoundingClientRect().width).toBeCloseTo(560, 0);
		expect(screenFontPx(svg, 'A')).toBeCloseTo(13, 0);
	});

	it('repère dans 340 px : graduations à ~10 px, marge de 26 px à l’écran', async () => {
		const node = parseFigureContent(AXES_SOURCE);
		const screen = await render(FigureBlock, { target: mainElement(340), props: { node } });
		const svg = await svgOf(screen.container);
		await expect.poll(() => screenFontPx(svg, '2')).toBeGreaterThan(9);
		expect(screenFontPx(svg, '2')).toBeLessThan(11);
		expect(screenFontPx(svg, 'A')).toBeGreaterThan(12);
		// Marge (flèches, graduations) : 26 px à l'écran, quelle que soit la réduction
		const window = svg.querySelector('svg') as SVGSVGElement;
		const reduction = svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
		expect(window.x.baseVal.value * reduction).toBeCloseTo(26, 0);
	});

	it('repère affiché en entier (800 px) : graduations à 10 px, comme avant', async () => {
		const node = parseFigureContent(AXES_SOURCE);
		const screen = await render(FigureBlock, { target: mainElement(800), props: { node } });
		const svg = await svgOf(screen.container);
		expect(screenFontPx(svg, '2')).toBeCloseTo(10, 0);
	});
});
