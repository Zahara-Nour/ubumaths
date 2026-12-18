import { beforeEach, describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import GraphSVG from '../GraphSVG.svelte';
import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
import { grapheurContext } from '#lib/stores/grapheur-context.ts';

// Une instance neuve par test, fournie aux composants par le contexte.
let grapheurStore = new GrapheurStore();

/**
 * Description lue par les lecteurs d'écran (écart V267) : elle était écrite sans
 * accents (« Graphique mathematique », « Fenetre … a … »), et la synthèse vocale
 * les prononçait de travers.
 */
describe('GraphSVG — description pour les lecteurs d’écran', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
		grapheurStore.setInteracting(false);
		grapheurStore.setViewport({ xMin: -10, xMax: 10, yMin: -5, yMax: 5 });
	});

	async function description(): Promise<string | null> {
		const { container } = await render(GraphSVG, { context: grapheurContext(grapheurStore) });
		await new Promise((resolve) => setTimeout(resolve, 0));
		return container.querySelector('[role="img"][aria-label]')?.getAttribute('aria-label') ?? null;
	}

	it('graphique vide : texte accentué', async () => {
		expect(await description()).toBe(
			'Graphique mathématique vide. Fenêtre de x = -10 à 10, y = -5 à 5.'
		);
	});

	it('avec une courbe : texte accentué', async () => {
		grapheurStore.addFunction('x^2');
		const texte = await description();
		expect(texte).toContain('Graphique mathématique avec 1 tracé(s) : ');
		expect(texte).toContain('Fenêtre de x = -10 à 10, y = -5 à 5.');
	});
});
