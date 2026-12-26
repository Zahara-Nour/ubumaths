/**
 * Case « figure » : demi-droite et point sous condition (outil n° 85)
 * ===================================================================
 *
 * Chantier `outil-demi-droite`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-demi-droite-progress.md` § 1) : sur quadrillage, tracer (AB), [AC] et
 * [CD), placer E = (AB) ∩ [CD) et F sur (AB) hors de [AB]. L'outil Demi-droite trace de
 * l'origine au bord de la fenêtre ; les touchers vont aux nœuds ; la correction dessine
 * la demi-droite et place F sur un nœud qui remplit la condition.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..10 × 0..8, quadrillage d'une unité ; (AB) : y = 2 ; [CD) vers le bas, E(5 ; 2)
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 8',
	'grille: 1',
	'outils: droite, segment, demidroite, point',
	'verifier: droite_par A ; B',
	'verifier: segment [AC]',
	'verifier: demidroite [CD)',
	'verifier: point E = intersection(droite(A, B), demidroite(C, D))',
	'verifier: point F sur (AB) hors de [AB]',
	'---',
	'A = point(1, 2)',
	'B = point(3, 2)',
	'C = point(5, 6)',
	'D = point(5, 4)',
	'```'
].join('\n');

function instance(): QuestionInstance {
	const template = {
		id: 'test-demi-droite',
		title: 'Tracer une demi-droite',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [{ statement: templateMarkdown(`Suis le programme.\n\n${BLOCK}`) }],
		grades: ['CM2'],
		level: 1
	} as unknown as QuestionTemplate;
	const result = generateInstance(template, 42);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

async function zone(container: HTMLElement): Promise<SVGRectElement> {
	await expect
		.poll(() => container.querySelector('[data-testid="zone-de-trace"]'), { timeout: 5000 })
		.not.toBeNull();
	return container.querySelector('[data-testid="zone-de-trace"]') as SVGRectElement;
}

/** Toucher un endroit, en unités de la figure (fenêtre 0..10 × 0..8) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 10) * box.width,
			clientY: box.top + ((8 - y) / 8) * box.height
		})
	);
}

function tool(container: HTMLElement, id: string): HTMLButtonElement {
	const found = container.querySelector(`[data-testid="outil-${id}"]`);
	if (!found) throw new Error(`outil ${id} absent`);
	return found as HTMLButtonElement;
}

function button(container: HTMLElement, text: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((b) =>
		b.textContent?.includes(text)
	);
	if (!found) throw new Error(`bouton ${text} absent`);
	return found as HTMLButtonElement;
}

const all = (container: HTMLElement, testid: string) =>
	[...container.querySelectorAll(`[data-testid="${testid}"]`)] as SVGElement[];

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** (AB) et [AC], touchers un peu à côté des nœuds (ils y vont) */
async function drawLineAndSegment(container: HTMLElement, rect: SVGRectElement) {
	tool(container, 'droite').click();
	tap(rect, 1.1, 2.1);
	tap(rect, 2.9, 1.9);
	tool(container, 'segment').click();
	tap(rect, 1.1, 1.9);
	tap(rect, 4.9, 6.1);
	await expect.poll(() => all(container, 'segment-eleve').length).toBe(1);
}

describe('case « figure » : demi-droite et point sous condition (outil n° 85)', () => {
	it('palette : Règle, Segment, Demi-droite, Point', async () => {
		const { container } = await rendered();
		for (const id of ['droite', 'segment', 'demidroite', 'point']) {
			expect(container.querySelector(`[data-testid="outil-${id}"]`)).not.toBeNull();
		}
		expect(tool(container, 'demidroite').textContent).toContain('Demi-droite');
	});

	it('trace [CD) de C jusqu’au bord de la fenêtre', async () => {
		const { container, rect } = await rendered();
		tool(container, 'demidroite').click();
		tap(rect, 5.1, 6.1);
		tap(rect, 4.9, 3.9);
		await expect.poll(() => all(container, 'demi-droite-eleve').length).toBe(1);
		const ray = all(container, 'demi-droite-eleve')[0];
		const y1 = Number(ray.getAttribute('y1'));
		const y2 = Number(ray.getAttribute('y2'));
		// De C vers le bas, jusqu'au bord bas de la fenêtre (au-delà de D), verticale
		const box = rect.getBBox();
		expect(y2).toBeGreaterThan(y1);
		expect(Math.abs(y2 - (box.y + box.height))).toBeLessThan(1);
		expect(Math.abs(Number(ray.getAttribute('x1')) - Number(ray.getAttribute('x2')))).toBeLessThan(
			0.5
		);
		expect(all(container, 'droite-eleve')).toHaveLength(0);
	});

	it('la droite (CD) à la place : le message de l’étape 3, la correction dessine [CD) et F', async () => {
		const { container, rect } = await rendered();
		await drawLineAndSegment(container, rect);
		tool(container, 'droite').click();
		tap(rect, 5.1, 6.1);
		tap(rect, 4.9, 3.9);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Étape 3 : Tu as tracé la droite (CD) : [CD) s’arrête en C, son origine.');
		await expect.poll(() => all(container, 'bonne-demi-droite').length).toBe(1);
		const names = all(container, 'bon-point').map((p) => p.querySelector('text')?.textContent);
		expect(names).toEqual(['E', 'F']);
	});

	it('tout juste : F n’importe où sur (AB) hors de [AB]', async () => {
		const { container, rect } = await rendered();
		await drawLineAndSegment(container, rect);
		tool(container, 'demidroite').click();
		tap(rect, 5.1, 6.1);
		tap(rect, 4.9, 3.9);
		tool(container, 'point').click();
		tap(rect, 5.1, 2.1);
		tap(rect, 8.1, 1.9);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelector('.point-juste')).not.toBeNull();
	});
});
