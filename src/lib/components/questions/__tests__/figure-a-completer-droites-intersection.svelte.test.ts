/**
 * Case « figure » : deux médiatrices et leur point d'intersection (outil n° 99)
 * ==========================================================================
 *
 * Chantier `outil-figure-composee-plus`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-figure-composee-plus-progress.md` § 1). Les droites sont des étapes
 * d'un programme de construction ; `point O = intersection(m, m')` les reprend par leur
 * nom. La correction dessine les deux médiatrices et le point O.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..10 × 0..10 ; A(4 ; 4), B(8 ; 4), C(4 ; 8). Médiatrices x = 6 et y = 6, O(6 ; 6).
// Cercles de rayon 4 : en A et B, coupés en (6 ; 4 ± √12) ; en A et C, en (4 ± √12 ; 6).
const H = Math.sqrt(12);
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 10 ; 0 ; 10',
	'outils: droite, compas, point',
	'verifier: droite m = mediatrice(A, B)',
	"verifier: droite m' = mediatrice(A, C)",
	"verifier: point O = intersection(m, m')",
	'---',
	'A = point(4, 4)',
	'B = point(8, 4)',
	'C = point(4, 8)',
	'polygone(A, B, C)',
	'```'
].join('\n');

function instance(): QuestionInstance {
	const template = {
		id: 'test-droites-intersection',
		title: 'Deux médiatrices et leur point d’intersection',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [
			{
				statement: templateMarkdown(
					`Construis les médiatrices de $[AB]$ et de $[AC]$, puis marque leur point d’intersection $O$.\n\n${BLOCK}`
				)
			}
		],
		grades: ['6e'],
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

/** Toucher un endroit, en unités de la figure (fenêtre 0..10 × 0..10) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 10) * box.width,
			clientY: box.top + ((10 - y) / 10) * box.height
		})
	);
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

/** Deux cercles de rayon 4 (centre p passant par q, puis l'inverse) */
async function circles(container: HTMLElement, rect: SVGRectElement, p: number[], q: number[]) {
	const before = all(container, 'cercle-eleve').length;
	button(container, 'Compas').click();
	tap(rect, p[0], p[1] + 0.05);
	tap(rect, q[0], q[1] + 0.05);
	tap(rect, q[0], q[1] + 0.05);
	tap(rect, p[0], p[1] + 0.05);
	await expect.poll(() => all(container, 'cercle-eleve').length).toBe(before + 2);
}

async function line(container: HTMLElement, rect: SVGRectElement, p: number[], q: number[]) {
	const before = all(container, 'droite-eleve').length;
	button(container, 'Règle').click();
	tap(rect, p[0], p[1]);
	tap(rect, q[0], q[1]);
	await expect.poll(() => all(container, 'droite-eleve').length).toBe(before + 1);
}

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	return { container, rect: await zone(container) };
}

describe('case « figure » : deux médiatrices et leur point d’intersection (outil n° 99)', () => {
	it('palette : Règle, Compas, Point', async () => {
		const { container } = await rendered();
		for (const id of ['droite', 'compas', 'point']) {
			expect(container.querySelector(`[data-testid="outil-${id}"]`)).not.toBeNull();
		}
	});

	it('les deux médiatrices construites, O marqué à leur croisement : juste', async () => {
		const { container, rect } = await rendered();
		await circles(container, rect, [4, 4], [8, 4]);
		await line(container, rect, [6, 4 + H], [6, 4 - H]);
		await circles(container, rect, [4, 4], [4, 8]);
		await line(container, rect, [4 + H, 6], [4 - H, 6]);
		button(container, 'Point').click();
		tap(rect, 6, 6);
		await expect.poll(() => all(container, 'point-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBeGreaterThan(0);
		expect(container.textContent).not.toContain('Étape');
	});

	it('la première seule : le message de l’étape 2 ; la correction dessine les deux droites et O', async () => {
		const { container, rect } = await rendered();
		await circles(container, rect, [4, 4], [8, 4]);
		await line(container, rect, [6, 4 + H], [6, 4 - H]);
		button(container, 'Valider').click();
		await expect.poll(() => container.textContent).toContain('Étape 2 : ');
		await expect.poll(() => all(container, 'bonne-droite').length).toBe(2);
		expect(all(container, 'bon-point')).toHaveLength(1);
		expect(container.querySelector('[data-testid="bon-point"] text')?.textContent).toBe('O');
	});
});
