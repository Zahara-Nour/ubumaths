/**
 * Lot 2 de la bibliothèque, PR d'affichage (2026-12-10).
 *
 * - Sur un écran plus étroit que la toile (iPhone), la toile prend la largeur
 *   disponible au lieu de déborder à droite (noms des droites coupés).
 * - Un nom à prime (`M'`) s'écrit avec un vrai signe « ′ » remonté, pas avec
 *   l'apostrophe que dessine la police des figures.
 */

import { afterEach, describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ConstructionPlayer from '../ConstructionPlayer.svelte';

const SCRIPT = `A = point(-6, 0)
B = point(6, 2)
d = droite(A, B)
M' = point(1, 3)`;

/** La toile de la figure (premier svg du lecteur). */
function figureSvg(container: HTMLElement): SVGSVGElement | null {
	return container.querySelector('.construction-player svg');
}

afterEach(() => {
	document.body.style.width = '';
});

describe('ConstructionPlayer — écran étroit', () => {
	it('320 px de large : la toile tient dans la largeur', async () => {
		document.body.style.width = '320px';
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			seekToEnd: true,
			showGrid: false
		});
		await expect
			.poll(() => Number(figureSvg(container)?.getAttribute('width') ?? 0))
			.toBeLessThanOrEqual(320);
		const svg = figureSvg(container);
		expect(Number(svg?.getAttribute('width'))).toBeGreaterThan(250);
		// même rapport largeur / hauteur que la toile pleine (800 × 600)
		const ratio = Number(svg?.getAttribute('width')) / Number(svg?.getAttribute('height'));
		expect(ratio).toBeCloseTo(800 / 600, 1);
	});

	it("l'écran s'élargit (rotation de l'iPhone) : la toile regrandit", async () => {
		document.body.style.width = '320px';
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			seekToEnd: true,
			showGrid: false
		});
		await expect
			.poll(() => Number(figureSvg(container)?.getAttribute('width') ?? 0))
			.toBeLessThanOrEqual(320);
		document.body.style.width = '1200px';
		await expect.poll(() => figureSvg(container)?.getAttribute('width')).toBe('800');
	});

	it('écran large : toile pleine de 800 px, inchangée', async () => {
		document.body.style.width = '1200px';
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			seekToEnd: true,
			showGrid: false
		});
		await expect.poll(() => figureSvg(container)?.getAttribute('width')).toBe('800');
	});
});

describe('ConstructionPlayer — nom à prime', () => {
	it("M' : vrai signe « ′ » dans un tspan remonté", async () => {
		const { container } = await render(ConstructionPlayer, {
			script: SCRIPT,
			seekToEnd: true,
			showGrid: false,
			width: 400,
			height: 300
		});
		const primed = () =>
			[...container.querySelectorAll('text')].find((t) => t.textContent?.trim() === 'M′');
		await expect.poll(primed).toBeTruthy();
		const tspan = primed()?.querySelector('tspan');
		expect(tspan?.textContent).toBe('′');
		expect(tspan?.getAttribute('baseline-shift')).toBe('35%');
		const texts = [...container.querySelectorAll('text')].map((t) => t.textContent?.trim());
		expect(texts).not.toContain("M'");
	});
});
