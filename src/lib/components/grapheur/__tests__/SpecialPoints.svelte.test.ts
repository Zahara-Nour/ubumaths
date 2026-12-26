import { beforeEach, describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import SpecialPoints from '../SpecialPoints.svelte';
import { GrapheurStore } from '#lib/stores/grapheur.svelte.ts';
import { grapheurContext } from '#lib/stores/grapheur-context.ts';
import { createTransformer } from '#lib/grapheur/viewport.ts';
import type { Viewport } from '#lib/grapheur/types.ts';

// Une instance neuve par test, fournie aux composants par le contexte.
let grapheurStore = new GrapheurStore();

const viewport: Viewport = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };

async function renderPoints() {
	grapheurStore.setViewport(viewport);

	return await render(SpecialPoints, {
		context: grapheurContext(grapheurStore),
		props: {
			transformer: createTransformer(viewport, 800, 800)
		}
	});
}

function titles(container: Element, selector: string): string[] {
	return [...container.querySelectorAll(selector)].map(
		(el) => el.querySelector('title')?.textContent ?? ''
	);
}

/**
 * `analyzeFunction()` sait passer par l'analyse exacte de mathAST, mais le
 * composant ne lui donnait que l'évaluateur compilé : le chemin exact était
 * écrit, testé, et jamais emprunté par l'application.
 */
describe('SpecialPoints', () => {
	beforeEach(() => {
		grapheurStore = new GrapheurStore();
	});

	it('affiche le sommet d’une parabole', async () => {
		grapheurStore.addFunction('x^2-2');
		const { container } = await renderPoints();

		const markers = container.querySelectorAll('path.extremum-marker');
		expect(markers).toHaveLength(1);
		expect(titles(container, 'path.extremum-marker')[0]).toContain('Min');
	});

	it('sur une coupure, pas de contour blanc : le rond plein reste plein (V313)', async () => {
		grapheurStore.addFunction('\\begin{cases} x^2-1 & x<2 \\\\ 5-x & \\text{sinon} \\end{cases}');
		const { container } = await renderPoints();

		const strokes = [...container.querySelectorAll('path.extremum-marker')].map((marker) => [
			marker.querySelector('title')?.textContent,
			marker.getAttribute('stroke')
		]);
		expect(strokes).toEqual([
			['Min : (0 ; -1)', 'white'],
			['Max : (2 ; 3)', 'none']
		]);
	});

	it('affiche les deux zéros de x²−2', async () => {
		grapheurStore.addFunction('x^2-2');
		const { container } = await renderPoints();

		expect(container.querySelectorAll('path.root-marker')).toHaveLength(2);
	});

	/**
	 * `<title>` ne porte que du texte, donc pas de LaTeX : la valeur exacte y est
	 * écrite en syntaxe custom. C'est ce qu'un lecteur d'écran annonce.
	 */
	it('écrit la valeur exacte dans l’étiquette d’un zéro', async () => {
		grapheurStore.addFunction('x^2-2');
		const { container } = await renderPoints();

		const labels = titles(container, 'path.root-marker');
		expect(labels).toHaveLength(2);
		expect(labels.some((l) => l.includes('sqrt(2)'))).toBe(true);
		expect(labels.every((l) => !l.includes('1.414'))).toBe(true);
	});

	it('écrit l’ordonnée exacte et réduite d’un extremum', async () => {
		grapheurStore.addFunction('x^2-2');
		const { container } = await renderPoints();

		expect(titles(container, 'path.extremum-marker')[0]).toBe('Min : (0 ; -2)');
	});

	it('retombe sur la valeur approchée quand il n’y a pas d’exacte', async () => {
		grapheurStore.addFunction('e^x-x-2');
		const { container } = await renderPoints();

		const labels = titles(container, 'path.root-marker');
		expect(labels.length).toBeGreaterThan(0);
		expect(labels.every((l) => /\d/.test(l))).toBe(true);
	});

	it('n’invente pas de zéro pour (x-1)²', async () => {
		grapheurStore.addFunction('(x-1)^2');
		const { container } = await renderPoints();

		const labels = titles(container, 'path.root-marker');
		expect(labels).toHaveLength(1);
		// Le zéro est trouvé exactement : « 1 », et non l'arrondi « 1.000 ».
		expect(labels[0]).toBe('Zéro : x = 1');
	});

	/**
	 * Quand le curseur approche un marqueur, `CurveHover` s'y accroche et prend
	 * le relais : il pose `snappedPoint`, et le marqueur statique s'efface pour
	 * ne pas doubler l'affichage. C'est pourquoi ces marqueurs n'ont pas
	 * d'infobulle à eux — elle serait inatteignable — et pourquoi la forme
	 * rendue (√2) se lit dans l'infobulle du survol.
	 */
	it('s’efface au profit du survol quand celui-ci s’y accroche', async () => {
		grapheurStore.addFunction('x^2-2');
		grapheurStore.setSnappedPoint({
			x: Math.SQRT2,
			y: 0,
			type: 'root',
			functionIds: [grapheurStore.functions[0].id]
		});

		const { container } = await renderPoints();

		// Le zéro en −√2 reste, celui en +√2 laisse la place au survol.
		expect(container.querySelectorAll('path.root-marker')).toHaveLength(1);
		expect(titles(container, 'path.root-marker')[0]).toContain('-sqrt(2)');
	});

	it('n’analyse rien pendant une interaction', async () => {
		grapheurStore.addFunction('x^2-2');
		grapheurStore.setInteracting(true);
		const { container } = await renderPoints();

		expect(container.querySelectorAll('path.root-marker')).toHaveLength(0);
		grapheurStore.setInteracting(false);
	});

	// V178 (2026-12-02, tranché par David) : sur une courbe dense, les marques
	// couvraient la courbe. Au-delà de 12 zéros et extremums sur une courbe,
	// aucune marque au repos ; l'aimant du survol et le clic les trouvent.
	it('ne marque pas au repos une courbe de plus de 12 points', async () => {
		// sin x sur [−10 ; 10] : 7 zéros et 6 extremums
		grapheurStore.addFunction('\\sin(x)');
		grapheurStore.addFunction('x^2-2');
		const { container } = await renderPoints();

		// Seuls restent les 2 zéros et le sommet de x² − 2
		expect(container.querySelectorAll('path.root-marker')).toHaveLength(2);
		expect(container.querySelectorAll('path.extremum-marker')).toHaveLength(1);
	});

	it('marque encore une courbe de 12 points', async () => {
		// sin x sur [−9 ; 9,5] : 6 zéros (0, ±π, ±2π, 3π) et 6 extremums (±π/2, ±3π/2, ±5π/2)
		grapheurStore.addFunction('\\sin(x)');
		grapheurStore.setViewport({ xMin: -9, xMax: 9.5, yMin: -10, yMax: 10 });
		const { container } = await render(SpecialPoints, {
			context: grapheurContext(grapheurStore),
			props: {
				transformer: createTransformer({ xMin: -9, xMax: 9.5, yMin: -10, yMax: 10 }, 800, 800)
			}
		});

		const count =
			container.querySelectorAll('path.root-marker').length +
			container.querySelectorAll('path.extremum-marker').length;
		expect(count).toBe(12);
	});
});
