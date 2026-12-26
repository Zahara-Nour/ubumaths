/**
 * V259 : le nom d'une courbe implicite est écrit près de la courbe, pas au centre
 * de la toile. On lit les boîtes RENDUES (`getBBox`) du tracé et du nom.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import GeometryCanvas from '../GeometryCanvas.svelte';
import { runDsl } from '#lib/geometry-core/index.ts';

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

describe('GeometryCanvas — nom d’une courbe implicite (V259)', () => {
	it('le nom touche presque la courbe, loin du centre de la toile', async () => {
		// Cercle de centre (2.5, 1.5) et de rayon 0.8 : le centre de la toile (0, 0) en est loin.
		const { figure } = runDsl('c = courbe("(x - 2.5)^2 + (y - 1.5)^2 = 0.64")');
		const main = document.body.appendChild(document.createElement('main'));
		mains.push(main);
		const screen = await render(GeometryCanvas, {
			target: main,
			props: { figure, width: 400, height: 300, center: { x: 0, y: 0 } }
		});
		await expect
			.poll(() => screen.container.querySelector('svg.geometry-canvas path.function-curve'))
			.not.toBeNull();
		const svg = screen.container.querySelector('svg.geometry-canvas') as SVGSVGElement;
		const curve = svg.querySelector('path.function-curve') as SVGPathElement;
		const label = [...svg.querySelectorAll('text.label')].find(
			(t) => t.textContent?.trim() === 'c'
		) as SVGTextElement | undefined;
		expect(label).toBeDefined();

		const box = curve.getBBox();
		const x = Number(label!.getAttribute('x'));
		const y = Number(label!.getAttribute('y'));
		// Le nom (décalé de 10 px au plus du point d'ancrage) reste dans la boîte du
		// cercle élargie de 15 px.
		expect(x).toBeGreaterThan(box.x - 15);
		expect(x).toBeLessThan(box.x + box.width + 15);
		expect(y).toBeGreaterThan(box.y - 15);
		expect(y).toBeLessThan(box.y + box.height + 15);
	});
});
