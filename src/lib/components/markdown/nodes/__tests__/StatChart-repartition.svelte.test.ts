/**
 * La loi et sa fonction de répartition côte à côte (chantier lois-post-bac,
 * PR L1f-a ; phase 0 § 6b, § 6e) : deux dessins l'un à côté de l'autre sur
 * une page large, l'un sous l'autre sur un téléphone ; l'escalier d'une loi
 * discrète (points pleins, points ouverts) ; la lecture du quantile sur F.
 * Rendu dans <main>, décor réel.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import StatChart from '../StatChart.svelte';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

let mains: HTMLElement[] = [];
function mainElement(width: number): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	main.style.width = `${width}px`;
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

function sceneOf(source: string) {
	const node = parseStatChartContent('loi', source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale: 'fr' });
}

const NORMAL = 'Y ~ N(0 ; 1)\ndiagramme: oui\nrépartition: oui\nprobabilités: P(Y ⩽ ?) = 0,95';
const BINOMIAL =
	'X ~ B(10 ; 0,5)\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui\nprobabilités: P(X ⩽ ?) = 0,95';

/** Les deux dessins de la loi : le sien, puis celui de F */
function drawings(container: HTMLElement): DOMRect[] {
	const pair = container.querySelector('.stat-cote-a-cote')!;
	expect(pair).not.toBeNull();
	return [...pair.querySelectorAll(':scope > div > figure svg.stat-svg')].map((svg) =>
		svg.getBoundingClientRect()
	);
}

describe('côte à côte', () => {
	it('page large : F à droite de la courbe, à la même hauteur', async () => {
		const screen = await render(StatChart, {
			target: mainElement(1100),
			props: { scene: sceneOf(NORMAL) }
		});
		const [law, cdf] = drawings(screen.container);
		expect(cdf.width).toBeGreaterThan(100);
		expect(cdf.left).toBeGreaterThanOrEqual(law.right - 1);
		expect(Math.abs(cdf.bottom - law.bottom)).toBeLessThan(40);
		expect(screen.container.textContent).toContain('F(x)');
	});

	it('téléphone : F sous la courbe', async () => {
		const screen = await render(StatChart, {
			target: mainElement(360),
			props: { scene: sceneOf(NORMAL) }
		});
		const [law, cdf] = drawings(screen.container);
		expect(cdf.top).toBeGreaterThanOrEqual(law.bottom - 1);
		expect(cdf.width).toBeGreaterThan(250);
	});
});

describe('l’escalier et la lecture du quantile', () => {
	it('B(10 ; 0,5) : 12 paliers visibles, points ouverts creux, lecture jusqu’à k = 8', async () => {
		const screen = await render(StatChart, {
			target: mainElement(1100),
			props: { scene: sceneOf(BINOMIAL) }
		});
		const steps = screen.container.querySelectorAll<SVGLineElement>('.stat-paliers line');
		expect(steps).toHaveLength(12);
		expect(steps[5].getBoundingClientRect().width).toBeGreaterThan(5);
		const open = screen.container.querySelector<SVGCircleElement>('.stat-point-ouvert')!;
		const fill = getComputedStyle(open).fill;
		const stroke = getComputedStyle(open).stroke;
		expect(fill).not.toBe(stroke);
		const reading = screen.container.querySelector('.stat-cote-a-cote .stat-lecture')!;
		expect(reading.textContent).toContain('0,95');
		expect(reading.textContent).toContain('k = 8');
		expect(getComputedStyle(reading.querySelector('polyline')!).strokeDasharray).not.toBe('none');
	});

	it('N(0 ; 1), P(Y ⩽ ?) = 0,999 : « a ≈ 3,09 » à gauche de a, dans le dessin de F', async () => {
		const screen = await render(StatChart, {
			target: mainElement(1100),
			props: {
				scene: sceneOf(
					'Y ~ N(0 ; 1)\ndiagramme: oui\nrépartition: oui\nprobabilités: P(Y ⩽ ?) = 0,999'
				)
			}
		});
		const [, cdf] = drawings(screen.container);
		const label = [
			...screen.container.querySelectorAll<SVGTextElement>('.stat-cote-a-cote .stat-lecture text')
		].find((text) => text.textContent?.startsWith('a ≈'))!;
		expect(label).toBeDefined();
		expect(label.getAttribute('text-anchor')).toBe('end');
		expect(label.getBoundingClientRect().right).toBeLessThanOrEqual(cdf.right);
	});

	it('sans `répartition:` : un seul dessin, comme avant', async () => {
		const screen = await render(StatChart, {
			target: mainElement(1100),
			props: { scene: sceneOf('X ~ B(10 ; 0,5)\ndiagramme: oui') }
		});
		expect(screen.container.querySelector('.stat-cote-a-cote')).toBeNull();
		expect(screen.container.querySelectorAll('svg.stat-svg')).toHaveLength(1);
	});
});
