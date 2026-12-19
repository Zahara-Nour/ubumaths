/**
 * Polygone des fréquences cumulées sur un petit téléphone (écart V288)
 * ====================================================================
 *
 * À 260 px de place (question sur un téléphone de 375 px), la dernière borne
 * (« 100 ») était cachée : le dessin gardait 300 px et défilait de côté. Choix
 * A de David (2026-12-19) : redessiné à la largeur disponible, texte à sa taille.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import StatChart from '../StatChart.svelte';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';

const APPELS = [
	'axes: Durée (min) ; Fréquence cumulée',
	'[0 ; 20[ = 30',
	'[20 ; 40[ = 20',
	'[40 ; 60[ = 20',
	'[60 ; 80[ = 20',
	'[80 ; 100[ = 10'
].join('\n');

let boxes: HTMLElement[] = [];
function boxOf(width: number): HTMLElement {
	const box = document.body.appendChild(document.createElement('div'));
	box.style.width = `${width}px`;
	boxes.push(box);
	return box;
}
afterEach(() => {
	for (const b of boxes) b.remove();
	boxes = [];
});

describe('frequences-cumulees à 260 px de place', () => {
	it('le dessin tient dans la place : pas de défilement de côté', async () => {
		const node = parseStatChartContent('frequences-cumulees', APPELS);
		const box = boxOf(260);
		const screen = await render(StatChart, { target: box, props: { node } });
		const svg = screen.container.querySelector<SVGSVGElement>('svg.stat-svg')!;
		await expect.poll(() => Math.round(svg.getBoundingClientRect().width)).toBe(260);
		const figure = screen.container.querySelector<HTMLElement>('.stat-figure')!;
		expect(figure.scrollWidth).toBeLessThanOrEqual(figure.clientWidth);
	});

	it('« 100 », la dernière borne, est écrit en entier dans le cadre', async () => {
		const node = parseStatChartContent('frequences-cumulees', APPELS);
		const box = boxOf(260);
		const screen = await render(StatChart, { target: box, props: { node } });
		const svg = screen.container.querySelector<SVGSVGElement>('svg.stat-svg')!;
		await expect.poll(() => Math.round(svg.getBoundingClientRect().width)).toBe(260);
		const labels = [...svg.querySelectorAll<SVGTextElement>('.stat-axes text')];
		const last = labels.find((t) => t.textContent === '100')!;
		expect(last).toBeDefined();
		const frame = svg.getBoundingClientRect();
		const r = last.getBoundingClientRect();
		expect(r.right).toBeLessThanOrEqual(frame.right);
		// Texte à sa taille (11 px), pas rétréci
		expect(parseFloat(getComputedStyle(last).fontSize)).toBe(11);
		expect(r.height).toBeGreaterThan(10);
	});
});
