import { beforeEach, describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import GraphSVG from '../GraphSVG.svelte';
import ViewportControls from '../ViewportControls.svelte';
import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
import { grapheurContext } from '#lib/stores/grapheur-context.ts';

// Une instance neuve par test, fournie aux composants par le contexte.
let grapheurStore = new GrapheurStore();

const width = () => grapheurStore.viewport.xMax - grapheurStore.viewport.xMin;
const height = () => grapheurStore.viewport.yMax - grapheurStore.viewport.yMin;

/** Un doigt posé, déplacé ou levé, en pixels du graphe. */
function finger(svg: Element, type: string, id: number, x: number, y: number, primary = false) {
	const rect = svg.getBoundingClientRect();
	svg.dispatchEvent(
		new PointerEvent(type, {
			clientX: rect.left + x,
			clientY: rect.top + y,
			bubbles: true,
			pointerId: id,
			pointerType: 'touch',
			isPrimary: primary,
			button: 0
		})
	);
}

/**
 * Chantier calculatrice, K5 (décision 26) : au téléphone, deux doigts qui
 * s'écartent zooment, comme partout ailleurs. Avant, le second doigt
 * remplaçait le premier et la vue sautait.
 */
describe('GraphSVG — zoom à deux doigts', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
	});

	async function mount() {
		const screen = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		const svg = screen.container.querySelector('svg');
		expect(svg).not.toBeNull();
		return svg!;
	}

	it('deux doigts qui s’écartent du double divisent la fenêtre par deux', async () => {
		const svg = await mount();
		const before = { w: width(), h: height() };

		finger(svg, 'pointerdown', 11, 300, 300, true);
		finger(svg, 'pointerdown', 12, 400, 300);
		finger(svg, 'pointermove', 11, 250, 300);
		finger(svg, 'pointermove', 12, 450, 300);

		expect(width()).toBeCloseTo(before.w / 2, 5);
		expect(height()).toBeCloseTo(before.h / 2, 5);
		// Pendant le geste, les analyses dorment, comme pendant un glisser.
		expect(grapheurStore.isInteracting).toBe(true);

		finger(svg, 'pointerup', 11, 250, 300);
		finger(svg, 'pointerup', 12, 450, 300);
		expect(grapheurStore.isInteracting).toBe(false);
	});

	it('le doigt qui reste déplace la vue depuis là où le zoom l’a laissée, sans saut', async () => {
		const svg = await mount();

		finger(svg, 'pointerdown', 21, 300, 300, true);
		finger(svg, 'pointerdown', 22, 400, 300);
		finger(svg, 'pointermove', 22, 500, 300);
		finger(svg, 'pointerup', 21, 300, 300);
		const afterPinch = { ...grapheurStore.viewport };
		expect(grapheurStore.isInteracting).toBe(true);

		// Le doigt restant n'a pas bougé : la vue non plus.
		finger(svg, 'pointermove', 22, 500, 300);
		expect(grapheurStore.viewport).toEqual(afterPinch);

		// Puis il glisse vers la droite : la vue part vers la gauche, même largeur.
		finger(svg, 'pointermove', 22, 560, 300);
		expect(grapheurStore.viewport.xMin).toBeLessThan(afterPinch.xMin);
		expect(width()).toBeCloseTo(afterPinch.xMax - afterPinch.xMin, 9);

		finger(svg, 'pointerup', 22, 560, 300);
		expect(grapheurStore.isInteracting).toBe(false);
	});

	it('un geste interrompu par le navigateur s’arrête sans laisser le graphe en sommeil', async () => {
		const svg = await mount();

		finger(svg, 'pointerdown', 31, 300, 300, true);
		finger(svg, 'pointerdown', 32, 400, 300);
		finger(svg, 'pointercancel', 31, 300, 300);
		finger(svg, 'pointercancel', 32, 400, 300);

		expect(grapheurStore.isInteracting).toBe(false);
	});

	it('un troisième doigt qui se pose puis se lève ne casse pas le zoom', async () => {
		const svg = await mount();
		const before = width();

		finger(svg, 'pointerdown', 51, 300, 300, true);
		finger(svg, 'pointerdown', 52, 400, 300);
		finger(svg, 'pointerdown', 53, 100, 100);
		finger(svg, 'pointerup', 53, 100, 100);
		finger(svg, 'pointermove', 51, 250, 300);
		finger(svg, 'pointermove', 52, 450, 300);

		expect(width()).toBeCloseTo(before / 2, 5);
		finger(svg, 'pointerup', 51, 250, 300);
		finger(svg, 'pointerup', 52, 450, 300);
		expect(grapheurStore.isInteracting).toBe(false);
	});

	it('un zoom commencé sur un terme de suite n’épingle rien en se terminant', async () => {
		const id = grapheurStore.addSequence('explicit', '2n');
		grapheurStore.updateSequence(id, { firstIndex: 0 });
		grapheurStore.setViewport({ xMin: -1, xMax: 6, yMin: -2, yMax: 12 });
		const svg = await mount();
		await new Promise((resolve) => setTimeout(resolve, 50));
		// Le terme (2 ; 4) dans le graphe de 800 × 600 du test.
		const tx = (3 / 7) * 800;
		const ty = (8 / 14) * 600;

		finger(svg, 'pointermove', 61, tx, ty);
		await new Promise((resolve) => setTimeout(resolve, 0));
		finger(svg, 'pointerdown', 61, tx, ty, true);
		finger(svg, 'pointerdown', 62, tx + 100, ty);
		finger(svg, 'pointerup', 62, tx + 100, ty);
		finger(svg, 'pointerup', 61, tx, ty);

		expect(grapheurStore.pinnedLabels).toEqual([]);
	});

	it('la souris qui appuie pendant un zoom n’efface pas les doigts posés', async () => {
		const svg = await mount();
		const before = width();

		finger(svg, 'pointerdown', 71, 300, 300, true);
		finger(svg, 'pointerdown', 72, 400, 300);
		const rect = svg.getBoundingClientRect();
		svg.dispatchEvent(
			new PointerEvent('pointerdown', {
				clientX: rect.left + 50,
				clientY: rect.top + 50,
				bubbles: true,
				pointerId: 1,
				pointerType: 'mouse',
				isPrimary: true,
				button: 0
			})
		);
		finger(svg, 'pointermove', 71, 250, 300);
		finger(svg, 'pointermove', 72, 450, 300);

		expect(width()).toBeCloseTo(before / 2, 5);
	});

	it('un doigt seul déplace toujours la vue (gestes de l’atelier gardés)', async () => {
		const svg = await mount();
		const before = { ...grapheurStore.viewport };

		finger(svg, 'pointerdown', 41, 300, 200, true);
		finger(svg, 'pointermove', 41, 360, 200);
		finger(svg, 'pointerup', 41, 360, 200);

		expect(grapheurStore.viewport.xMin).toBeLessThan(before.xMin);
		expect(width()).toBeCloseTo(before.xMax - before.xMin, 9);
	});
});

describe('ViewportControls — « Ajuster »', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
	});

	async function clickFit() {
		const screen = await render(ViewportControls, {
			props: { svgWidth: 400, svgHeight: 300 },
			context: grapheurContext(grapheurStore)
		});
		screen.container.querySelector<HTMLButtonElement>('button[aria-label="Ajuster"]')!.click();
	}

	it('cadre x² − 40 : le sommet (0 ; −40) entre dans la fenêtre, les abscisses restent', async () => {
		grapheurStore.addFunction('x^2-40');
		const before = { ...grapheurStore.viewport };

		await clickFit();

		expect(grapheurStore.viewport.xMin).toBe(before.xMin);
		expect(grapheurStore.viewport.xMax).toBe(before.xMax);
		expect(grapheurStore.viewport.yMin).toBeLessThan(-40);
		expect(grapheurStore.viewport.yMax).toBeGreaterThan(60);
	});

	it('une suite en rangs est cadrée par ses termes', async () => {
		const id = grapheurStore.addSequence('explicit', 'n^2');
		grapheurStore.updateSequence(id, { firstIndex: 0 });

		await clickFit();

		// Termes 0, 1, 4, … 100 aux rangs 0 à 10.
		expect(grapheurStore.viewport.yMax).toBeGreaterThan(100);
		expect(grapheurStore.viewport.yMin).toBeLessThan(0);
	});

	it('une courbe cachée ne compte pas ; sans courbe, la vue ne bouge pas', async () => {
		const id = grapheurStore.addFunction('x^2-40');
		grapheurStore.updateFunction(id, { visible: false });
		const before = { ...grapheurStore.viewport };

		await clickFit();

		expect(grapheurStore.viewport).toEqual(before);
	});
});
