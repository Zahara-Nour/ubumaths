/**
 * Le curseur qui relie la loi et sa fonction de répartition (chantier
 * lois-post-bac, PR L1f-b ; phase 0 § 6f, validée le 2026-12-06) : la réglette
 * sous les deux dessins, le doigt glissé sur un dessin, l'aire ou les bâtons
 * jusqu'à x, la lecture de F(x), « Revenir » quand une aire était déjà là, et
 * pas de curseur dans un énoncé de question. Rendu dans <main>, décor réel.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import StatChart from '../StatChart.svelte';
import LawCursorOffHarness from './LawCursorOffHarness.svelte';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	buildStatChartScene,
	type LawScene,
	type StatChartScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';

let mains: HTMLElement[] = [];
function mainElement(width = 1100): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	main.style.width = `${width}px`;
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

function sceneOf(source: string): LawScene {
	const node = parseStatChartContent('loi', source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale: 'fr' }) as LawScene;
}

const NORMAL = 'Y ~ N(0 ; 1)\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui';
const NORMAL_QUANTILE = `${NORMAL}\nprobabilités: P(Y ⩽ ?) = 0,95`;
const BINOMIAL = 'X ~ B(10 ; 0,5)\nindicateurs: aucun\ndiagramme: oui\nrépartition: oui';

async function shown(scene: StatChartScene, width?: number) {
	return await render(StatChart, { target: mainElement(width), props: { scene } });
}

/** Les deux SVG : la loi, puis F */
function svgs(container: HTMLElement): SVGSVGElement[] {
	return [...container.querySelectorAll<SVGSVGElement>('.stat-cote-a-cote svg.stat-svg')];
}

function slider(container: HTMLElement): HTMLInputElement {
	const input = container.querySelector<HTMLInputElement>('.stat-curseur input[type="range"]');
	expect(input).not.toBeNull();
	return input!;
}

/** Pousser la réglette sur le rang de la position x */
async function slideTo(container: HTMLElement, scene: LawScene, x: number) {
	const rank = scene.cdfChart!.cursor!.stops.findIndex((s) => Math.abs(s.x - x) < 1e-9);
	expect(rank).toBeGreaterThanOrEqual(0);
	const input = slider(container);
	input.value = String(rank);
	input.dispatchEvent(new Event('input', { bubbles: true }));
	await new Promise((resolve) => requestAnimationFrame(resolve));
}

function sentence(container: HTMLElement): string {
	return container.querySelector('.stat-curseur-texte')?.textContent?.trim() ?? '';
}

describe('loi à densité', () => {
	it('départ à la médiane : la phrase, l’aire jusqu’à 0, la lecture sur F', async () => {
		const screen = await shown(sceneOf(NORMAL));
		expect(sentence(screen.container)).toBe('F(0) = P(Y ⩽ 0) ≈ 0,500');
		const [law, cdf] = svgs(screen.container);
		expect(law.querySelector('polygon.stat-aire')).not.toBeNull();
		expect(cdf.querySelector('.stat-lecture')?.textContent).toContain('x = 0');
		expect(slider(screen.container).getAttribute('aria-valuetext')).toBe('F(0) = P(Y ⩽ 0) ≈ 0,500');
	});

	it('réglette en 1,2 : la phrase, la lecture « 0,885 », l’aire jusqu’à 1,2', async () => {
		const scene = sceneOf(NORMAL);
		const screen = await shown(scene);
		const [law] = svgs(screen.container);
		const before = law.querySelector<SVGPolygonElement>('polygon.stat-aire')!.getBBox().width;
		await slideTo(screen.container, scene, 1.2);
		expect(sentence(screen.container)).toBe('F(1,2) = P(Y ⩽ 1,2) ≈ 0,885');
		const [lawAfter, cdf] = svgs(screen.container);
		expect(
			lawAfter.querySelector<SVGPolygonElement>('polygon.stat-aire')!.getBBox().width
		).toBeGreaterThan(before);
		const reading = cdf.querySelector('.stat-lecture')!.textContent!;
		expect(reading).toContain('0,885');
		expect(reading).toContain('x = 1,2');
	});

	it('le doigt posé sur F en x = 2 : le curseur y va (aimanté à l’entier)', async () => {
		const screen = await shown(sceneOf(NORMAL));
		const cdf = svgs(screen.container)[1];
		const rect = cdf.getBoundingClientRect();
		const view = cdf.viewBox.baseVal;
		// Cadre : marge gauche 44, marge droite 12 (StatChart) ; x de −4 à 4 ; un peu à côté de 2
		const plot = view.width - 44 - 12;
		const vx = 44 + ((2.04 + 4) / 8) * plot;
		const clientX = rect.left + (vx * rect.width) / view.width;
		const clientY = rect.top + rect.height / 2;
		cdf.dispatchEvent(
			new PointerEvent('pointerdown', { clientX, clientY, pointerId: 1, bubbles: true })
		);
		cdf.dispatchEvent(
			new PointerEvent('pointerup', { clientX, clientY, pointerId: 1, bubbles: true })
		);
		await new Promise((resolve) => requestAnimationFrame(resolve));
		expect(sentence(screen.container)).toBe('F(2) = P(Y ⩽ 2) ≈ 0,977');
	});

	it('quantile déjà dessiné : il reste jusqu’au premier geste, puis « Revenir » le remet', async () => {
		const scene = sceneOf(NORMAL_QUANTILE);
		const screen = await shown(scene);
		expect(sentence(screen.container)).toBe('Fais glisser le curseur pour lire F(x).');
		expect(svgs(screen.container)[0].querySelector('.stat-quantile')).not.toBeNull();
		expect(screen.container.querySelector('.stat-curseur button')).toBeNull();

		await slideTo(screen.container, scene, 1.2);
		expect(sentence(screen.container)).toBe('F(1,2) = P(Y ⩽ 1,2) ≈ 0,885');
		expect(svgs(screen.container)[0].querySelector('.stat-quantile')).toBeNull();
		const back = screen.container.querySelector<HTMLButtonElement>('.stat-curseur button')!;
		expect(back.textContent?.trim()).toBe('Revenir');

		back.click();
		await new Promise((resolve) => requestAnimationFrame(resolve));
		expect(sentence(screen.container)).toBe('Fais glisser le curseur pour lire F(x).');
		expect(svgs(screen.container)[0].querySelector('.stat-quantile')).not.toBeNull();
		expect(svgs(screen.container)[1].textContent).toContain('0,95');
	});
});

describe('loi discrète', () => {
	it('B(10 ; 0,5) en 4 : cinq bâtons en couleur, six en gris, le palier lu sur F', async () => {
		const scene = sceneOf(BINOMIAL);
		const screen = await shown(scene);
		await slideTo(screen.container, scene, 4);
		expect(sentence(screen.container)).toBe('F(4) = P(X ⩽ 4) ≈ 0,377');
		const [bars, cdf] = svgs(screen.container);
		const rects = [...bars.querySelectorAll('rect.stat-barre')];
		expect(rects).toHaveLength(11);
		expect(rects.filter((r) => r.classList.contains('stat-rectangle-hors'))).toHaveLength(6);
		expect(cdf.querySelector('.stat-lecture')?.textContent).toContain('0,377');
	});
});

describe('pas de curseur', () => {
	it('énoncé de question (Q-F-1) : les deux dessins, sans réglette', async () => {
		const screen = await render(LawCursorOffHarness, {
			target: mainElement(),
			props: { scene: sceneOf(NORMAL) }
		});
		expect(svgs(screen.container)).toHaveLength(2);
		expect(screen.container.querySelector('.stat-curseur')).toBeNull();
		expect(screen.container.querySelector('.stat-saisissable')).toBeNull();
	});

	it('F repliée par l’Atelier (`cdfHidden`) : la loi seule', async () => {
		const screen = await shown({ ...sceneOf(NORMAL), cdfHidden: true });
		expect(screen.container.querySelector('.stat-cote-a-cote')).toBeNull();
		expect(screen.container.querySelectorAll('svg.stat-svg')).toHaveLength(1);
		expect(screen.container.querySelector('.stat-curseur')).toBeNull();
	});
});
