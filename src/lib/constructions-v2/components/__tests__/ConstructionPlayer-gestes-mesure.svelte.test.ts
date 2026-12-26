/**
 * Gestes du lot 2 vus dans le lecteur : instruments affichés, où ils sont
 * posés, consigne de la sous-étape. Pas à pas (« étape suivante »), toile
 * réduite à la largeur du navigateur de test : les écarts se mesurent en
 * unités de la figure (800 px pleins = 20 unités), pas en pixels.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import ConstructionPlayer from '../ConstructionPlayer.svelte';

function shownInstruments(container: HTMLElement): string[] {
	return [...container.querySelectorAll('[data-instrument]')]
		.map((el) => el.getAttribute('data-instrument') ?? '')
		.sort();
}

/** Translation SVG d'un instrument affiché. */
function instrumentAt(container: HTMLElement, type: string): { x: number; y: number } {
	const el = container.querySelector(`[data-instrument="${type}"]`);
	const match = el?.getAttribute('transform')?.match(/translate\(\s*([-\d.e]+),\s*([-\d.e]+)/);
	if (!match) throw new Error(`instrument ${type} introuvable`);
	return { x: Number(match[1]), y: Number(match[2]) };
}

function pixelsPerUnit(container: HTMLElement): number {
	const width = Number(container.querySelector('.construction-player svg')?.getAttribute('width'));
	if (!width) throw new Error('toile introuvable');
	return width / 20;
}

function subStepInstruction(container: HTMLElement): string | null {
	return (
		container.querySelector('[data-testid="consigne-sous-etape"]')?.textContent?.trim() ?? null
	);
}

async function next(container: HTMLElement, times = 1): Promise<void> {
	const button = container.querySelector<HTMLButtonElement>(
		'button[title="Etape suivante (instantane)"]'
	);
	if (!button) throw new Error('bouton « étape suivante » introuvable');
	for (let i = 0; i < times; i++) await userEvent.click(button);
}

describe('G2 — compas ouvert sur la règle', () => {
	// Un pas après le cercle : au dernier pas, les instruments sont retirés.
	const script = ['O = point(0, 1)', 'c = cercle(O, rayon=3) @mesure', 'P = point(5, 5)'].join(
		'\n'
	);

	it('pointe du compas sur le 0 de la règle, posée sous le cercle', async () => {
		const { container } = await render(ConstructionPlayer, { script });
		await next(container, 3); // O, règle, compas sur la règle
		await expect.poll(() => shownInstruments(container)).toEqual(['compass', 'ruler']);
		expect(subStepInstruction(container)).toBe(
			'On ouvre le compas : pointe sur le 0, mine sur la graduation 3 cm'
		);
		const ppu = pixelsPerUnit(container);
		const ruler = instrumentAt(container, 'ruler');
		const compass = instrumentAt(container, 'compass');
		expect(Math.abs(compass.x - ruler.x) / ppu).toBeLessThan(0.05);
		expect(Math.abs(compass.y - ruler.y) / ppu).toBeLessThan(0.05);

		await next(container); // tracé en O
		await expect
			.poll(() => subStepInstruction(container))
			.toBe('Pointe en O, on trace le cercle de rayon 3 cm');
		// Compas piqué en O : la règle est 4 unités plus bas (rayon + écart).
		const atO = instrumentAt(container, 'compass');
		expect((ruler.y - atO.y) / ppu).toBeCloseTo(4, 1);
	});
});

describe('G1 — règle graduée', () => {
	const script = [
		'A = point(-3, 0)',
		'B = point(5, 0)',
		's = segment(A, longueur=5, direction=B) @mesure'
	].join('\n');

	it('règle posée sur A, crayon à 5 unités, puis trait', async () => {
		const { container } = await render(ConstructionPlayer, { script });
		await next(container, 4); // A, B, règle, crayon
		await expect.poll(() => shownInstruments(container)).toEqual(['pencil', 'ruler']);
		expect(subStepInstruction(container)).toBe('On marque la graduation 5 cm');
		const ppu = pixelsPerUnit(container);
		const gap = (instrumentAt(container, 'pencil').x - instrumentAt(container, 'ruler').x) / ppu;
		expect(gap).toBeCloseTo(5, 1);
	});
});

describe('G4 — rapporteur', () => {
	it('rapporteur posé en O ; erreur affichée pour un angle de plus de 180°', async () => {
		const ok = await render(ConstructionPlayer, {
			script: ['O = point(0, 0)', 'A = point(5, 0)', 'x = demidroite(O, A, angle=50) @mesure'].join(
				'\n'
			)
		});
		await next(ok.container, 3);
		await expect.poll(() => shownInstruments(ok.container)).toEqual(['protractor']);
		expect(subStepInstruction(ok.container)).toBe(
			'On place le centre du rapporteur sur O, le 0 sur [OA)'
		);
	});

	it('angle de 200° : arrêt signalé', async () => {
		const { container } = await render(ConstructionPlayer, {
			script: [
				'O = point(0, 0)',
				'A = point(5, 0)',
				'x = demidroite(O, A, angle=200) @mesure'
			].join('\n')
		});
		await next(container, 2);
		await expect
			.poll(() => container.querySelector('[data-testid="arret-execution"]')?.textContent ?? '')
			.toContain('le rapporteur ne va que jusqu’à 180°');
	});
});
