/**
 * Case « figure » : le triangle puis son cercle circonscrit (outil n° 98)
 * =====================================================================
 *
 * Chantier `outil-figure-composee-plus`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-figure-composee-plus-progress.md` § 2). Le triangle est la première étape
 * d'un programme de construction ; le cercle circonscrit est celui du triangle de l'élève.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..13 ; A(3 ; 6), B(9 ; 6) ; u = 5, v = 4 ; C(6,75 ; 9,31) au-dessus de (AB).
// Médiatrice de [AB] (arcs de rayon 6) : x = 6, de (6 ; 0,80) à (6 ; 11,20) ; de [AC] (arcs de
// rayon 5) : de (2,01 ; 10,90) à (7,74 ; 4,41) ; centre O(6 ; 6,38).
const C = { x: 6.75, y: 6 + Math.sqrt(25 - 3.75 ** 2) };
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 13',
	'outils: segment, droite, compas, report',
	'verifier: triangle ABC : AC = u ; BC = v',
	'verifier: cercle c = cercle_circonscrit(A, B, C)',
	'---',
	'A = point(3, 6)',
	'B = point(9, 6)',
	's = segment(A, B)',
	'u = segment(point(1, 12.5), point(6, 12.5))',
	'v = segment(point(7, 12.5), point(11, 12.5))',
	'```'
].join('\n');

function instance(): QuestionInstance {
	const template = {
		id: 'test-triangle-cercle',
		title: 'Le triangle puis son cercle circonscrit',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [
			{
				statement: templateMarkdown(
					`Construis le triangle $ABC$ tel que $AC = u$ et $BC = v$, puis son cercle circonscrit.\n\n${BLOCK}`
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

/** Toucher un endroit, en unités de la figure (fenêtre 0..12 × 0..13) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 12) * box.width,
			clientY: box.top + ((13 - y) / 13) * box.height
		})
	);
}

function tool(container: HTMLElement, id: string) {
	(container.querySelector(`[data-testid="outil-${id}"]`) as HTMLButtonElement).click();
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

/** Étape 1 : u reporté en A, v en B, puis [AC] et [BC] jusqu'au croisement du haut */
async function triangle(container: HTMLElement, rect: SVGRectElement) {
	tool(container, 'report');
	tap(rect, 1.05, 12.5);
	tap(rect, 5.95, 12.5);
	tap(rect, 3.05, 6.05);
	await expect.poll(() => all(container, 'report-eleve').length).toBe(1);
	tool(container, 'report');
	tap(rect, 7.05, 12.5);
	tap(rect, 10.95, 12.5);
	tap(rect, 9.05, 6.05);
	await expect.poll(() => all(container, 'report-eleve').length).toBe(2);
	tool(container, 'segment');
	tap(rect, 3.05, 6.05);
	tap(rect, C.x + 0.05, C.y + 0.05);
	tap(rect, 9.05, 6.05);
	tap(rect, C.x - 0.05, C.y + 0.05);
	await expect.poll(() => all(container, 'segment-eleve').length).toBe(2);
}

/** Deux cercles de même rayon (centre p passant par q, puis l'inverse) */
async function arcs(container: HTMLElement, rect: SVGRectElement, p: number[], q: number[]) {
	const before = all(container, 'cercle-eleve').length;
	tool(container, 'compas');
	tap(rect, p[0], p[1] + 0.05);
	tap(rect, q[0], q[1] + 0.05);
	tap(rect, q[0], q[1] + 0.05);
	tap(rect, p[0], p[1] + 0.05);
	await expect.poll(() => all(container, 'cercle-eleve').length).toBe(before + 2);
}

async function line(container: HTMLElement, rect: SVGRectElement, p: number[], q: number[]) {
	const before = all(container, 'droite-eleve').length;
	tool(container, 'droite');
	tap(rect, p[0], p[1]);
	tap(rect, q[0], q[1]);
	await expect.poll(() => all(container, 'droite-eleve').length).toBe(before + 1);
}

describe('case « figure » : le triangle puis son cercle circonscrit (outil n° 98)', () => {
	it('palette : Segment, Règle, Compas, Report', async () => {
		const { container } = await rendered();
		for (const id of ['segment', 'droite', 'compas', 'report']) {
			expect(container.querySelector(`[data-testid="outil-${id}"]`)).not.toBeNull();
		}
	});

	it('le triangle, deux médiatrices et le cercle de centre leur croisement : juste', async () => {
		const { container, rect } = await rendered();
		await triangle(container, rect);
		await arcs(container, rect, [3, 6], [9, 6]);
		await line(container, rect, [6, 11.2], [6, 0.8]);
		await arcs(container, rect, [3, 6], [C.x, C.y]);
		await line(container, rect, [2.01, 10.9], [7.74, 4.41]);
		const before = all(container, 'cercle-eleve').length;
		tool(container, 'compas');
		tap(rect, 6, 6.38);
		tap(rect, 3.05, 6.05);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(before + 1);
		button(container, 'Valider').click();
		await expect.poll(() => container.textContent).toContain('réponse juste');
		expect(container.textContent).not.toContain('Étape');
	});

	it('le triangle seul : « Étape 2 : … » ; la correction dessine le cercle de SON triangle', async () => {
		const { container, rect } = await rendered();
		await triangle(container, rect);
		button(container, 'Valider').click();
		await expect.poll(() => container.textContent).toContain('Étape 2 : ');
		await expect.poll(() => all(container, 'bon-cercle').length).toBe(1);
		// Le cercle de la correction est celui du C de l'élève (au-dessus de (AB)) : centre
		// O(6 ; 6,38), et non (6 ; 5,62) pour l'autre C ; hauteur du dessin = bas de la médiatrice
		const trait = container.querySelector('[data-testid="bon-cercle"] .bon-cercle-trait');
		const bottom = Number(all(container, 'bon-cercle-mediatrice')[0].getAttribute('y1'));
		const cy = Number(trait?.getAttribute('cy'));
		expect(cy / bottom).toBeCloseTo((13 - 6.378) / 13, 2);
	});

	it('C placé à l’œil : « Étape 1 : … » ; la correction dessine le triangle et son cercle', async () => {
		const { container, rect } = await rendered();
		tool(container, 'segment');
		tap(rect, 3.05, 6.05);
		tap(rect, 6.5, 9.5);
		tap(rect, 9.05, 6.05);
		tap(rect, 6.5, 9.5);
		await expect.poll(() => all(container, 'segment-eleve').length).toBe(2);
		button(container, 'Valider').click();
		await expect.poll(() => container.textContent).toContain('Étape 1 : ');
		await expect.poll(() => all(container, 'bon-triangle').length).toBeGreaterThan(0);
		expect(all(container, 'bon-cercle')).toHaveLength(1);
	});
});
