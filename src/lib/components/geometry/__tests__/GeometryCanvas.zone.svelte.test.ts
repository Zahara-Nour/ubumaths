/**
 * `zone(...)` à l'écran (outil n° 120) : un chemin rempli, sans bord, dessiné
 * AVANT (donc sous) les traits, même un segment écrit avant la zone ; en
 * croquis, un dessin rough sans trait. On lit le RENDU (`getComputedStyle`).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import GeometryCanvas from '../GeometryCanvas.svelte';
import { runDsl } from '#lib/geometry-core/index.ts';

const BLEU_CLAIR = 'rgb(37, 99, 235)';

const OGIVE = [
	'A = point(-3, 0)',
	'B = point(3, 0)',
	`C = point(0, ${3 * Math.sqrt(3)})`,
	'segment(A, B)',
	'gauche = arc(A, rayon=6, debut=0, fin=60)',
	'adroite = arc(B, rayon=6, debut=120, fin=180)',
	'z = zone(A, B, gauche, C, adroite)'
].join('\n');

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	document.documentElement.style.colorScheme = '';
});

async function renderFigure(
	script: string,
	renderMode: 'normal' | 'rough' = 'normal'
): Promise<SVGSVGElement> {
	const { figure } = runDsl(script);
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	const screen = await render(GeometryCanvas, {
		target: main,
		props: { figure, width: 400, height: 400, center: { x: 0, y: 2 }, renderMode }
	});
	await expect.poll(() => screen.container.querySelector('svg.geometry-canvas')).not.toBeNull();
	return screen.container.querySelector('svg.geometry-canvas') as SVGSVGElement;
}

describe('GeometryCanvas — zone()', () => {
	it('chemin rempli de bleu à 30 %, sans bord, avec deux arcs', async () => {
		document.documentElement.style.colorScheme = 'light';
		const svg = await renderFigure(OGIVE);
		const zone = svg.querySelector('path.zone') as SVGPathElement | null;
		expect(zone).not.toBeNull();
		const cs = getComputedStyle(zone!);
		expect(cs.fill).toBe(BLEU_CLAIR);
		expect(cs.fillOpacity).toBe('0.3');
		expect(cs.stroke).toBe('none');
		expect((zone!.getAttribute('d')!.match(/A /g) ?? []).length).toBe(2);
	});

	it('sous les traits : avant le segment et les arcs dans le document', async () => {
		const svg = await renderFigure(OGIVE);
		const zone = svg.querySelector('path.zone')!;
		const segment = svg.querySelector('g.elements line')!;
		const arc = svg.querySelector('g.elements path.arc')!;
		expect(zone.compareDocumentPosition(segment) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
		expect(zone.compareDocumentPosition(arc) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
	});

	it('croquis : dessin rough sans trait', async () => {
		const svg = await renderFigure(
			OGIVE.replace(
				'zone(A, B, gauche, C, adroite)',
				'zone(A, B, gauche, C, adroite, motif="plein")'
			),
			'rough'
		);
		const group = svg.querySelector('g.rough.zone');
		expect(group).not.toBeNull();
		expect(group!.querySelectorAll('path').length).toBeGreaterThan(0);
		for (const p of group!.querySelectorAll('path')) {
			// Un remplissage plein rough.js : chemin rempli, jamais de trait de bord
			const cs = getComputedStyle(p);
			expect(cs.fill === 'none' && cs.stroke !== 'none').toBe(false);
		}
	});
});
