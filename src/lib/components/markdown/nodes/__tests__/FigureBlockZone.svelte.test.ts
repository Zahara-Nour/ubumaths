/**
 * Bloc ```figure — `zone(...)` (outil n° 120) RENDUE à l'écran : chemin
 * rempli (bleu à 30 %), sans bord, avant les traits.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FigureBlock from '../FigureBlock.svelte';
import { parseFigureContent } from '#lib/ubumark/parser/figure-parser.ts';

const BLOCK = [
	'fenetre: -4 ; 4 ; -1 ; 6',
	'---',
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

describe('FigureBlock — zone()', () => {
	it('chemin rempli de bleu à 30 %, sans trait, avant le segment', async () => {
		document.documentElement.style.colorScheme = 'light';
		const node = parseFigureContent(BLOCK);
		expect(node.errors).toEqual([]);
		const main = document.body.appendChild(document.createElement('main'));
		main.style.width = '800px';
		mains.push(main);
		const screen = await render(FigureBlock, { target: main, props: { node } });
		await expect
			.poll(() => screen.container.querySelector('svg.figure-svg'), { timeout: 5000 })
			.not.toBeNull();
		const svg = screen.container.querySelector('svg.figure-svg')!;
		const paths = [...svg.querySelectorAll('path[data-element]')];
		const zone = paths.find((p) => getComputedStyle(p).stroke === 'none');
		expect(zone).toBeDefined();
		const cs = getComputedStyle(zone!);
		expect(cs.fill).toBe('rgb(37, 99, 235)');
		expect(cs.fillOpacity).toBe('0.3');
		const segment = svg.querySelector('line[data-element]')!;
		expect(zone!.compareDocumentPosition(segment) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
	});
});
