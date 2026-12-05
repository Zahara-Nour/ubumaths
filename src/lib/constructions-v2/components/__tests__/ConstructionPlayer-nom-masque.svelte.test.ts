/**
 * V139 — un point au nom masqué (`_p4`, ou `etiquette="aucune"`) ne montre
 * pas son nom pendant son apparition en fondu (calque `points-overlay` de
 * `ConstructionCanvas`), pas seulement une fois l'animation finie.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ConstructionPlayer from '../ConstructionPlayer.svelte';

/** Textes écrits dans le calque des points en cours d'apparition. */
function overlayTexts(container: HTMLElement): string[] | null {
	const overlay = container.querySelector('svg.points-overlay');
	if (!overlay) return null;
	return [...overlay.querySelectorAll('text')].map((t) => t.textContent?.trim() ?? '');
}

describe('ConstructionPlayer — nom masqué pendant le fondu', () => {
	for (const script of ['_p4 = point(3, 2)', 'P = point(3, 2, etiquette="aucune")']) {
		it(`${script} : le rond apparaît, sans nom`, async () => {
			const { container } = await render(ConstructionPlayer, {
				script,
				width: 400,
				height: 300,
				autoPlay: true
			});
			await expect.poll(() => overlayTexts(container), { timeout: 3000 }).not.toBeNull();
			const texts = overlayTexts(container) ?? [];
			expect(texts).not.toContain('_p4');
			expect(texts).not.toContain('P');
		});
	}
});
