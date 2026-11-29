/**
 * Case « figure » : tracer des arcs de cercle au compas (outil n° 84)
 * ==================================================================
 *
 * Chantier `outil-compas-arcs`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-compas-arcs-progress.md` § 1 et § 1 bis) : `verifier: arc(A, O, B)`, le
 * Compas seul ; le centre, le départ, puis l'arc suit le pointeur (la souris, le doigt qui
 * glisse), un toucher sur l'arrivée le trace. À la correction, les arcs attendus en vert.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..10, quadrillage ; O(4 ; 4), rayon 2 : A à droite, B au-dessus ;
// P(9 ; 4) : D à droite, E au-dessus
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 10',
	'grille: 1',
	'verifier: arc(A, O, B)',
	'verifier: arc(D, P, E)',
	'---',
	'O = point(4, 4)',
	'A = point(6, 4)',
	'B = point(4, 6)',
	'P = point(9, 4)',
	'D = point(11, 4)',
	'E = point(9, 6)',
	'```'
].join('\n');

/** Le même quart sur papier uni (sans quadrillage) */
const PLAIN_BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 10',
	'verifier: arc(A, O, B)',
	'---',
	'O = point(4, 4)',
	'A = point(6, 4)',
	'B = point(4, 6)',
	'```'
].join('\n');

/** Le quart seul, sur quadrillage */
const GRID_BLOCK = PLAIN_BLOCK.replace(
	'fenetre: 0 ; 12 ; 0 ; 10',
	'fenetre: 0 ; 12 ; 0 ; 10\ngrille: 1'
);

function instance(block = BLOCK): QuestionInstance {
	const template = {
		id: 'test-arcs',
		title: 'Tracer des arcs de cercle',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [{ statement: templateMarkdown(`Trace les arcs.\n\n${block}`) }],
		grades: ['CM1'],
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

/** Un endroit de la figure (fenêtre 0..12 × 0..10), à l'écran */
function client(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	return {
		clientX: box.left + (x / 12) * box.width,
		clientY: box.top + ((10 - y) / 10) * box.height
	};
}

function tap(rect: SVGRectElement, x: number, y: number) {
	rect.dispatchEvent(new MouseEvent('click', { bubbles: true, ...client(rect, x, y) }));
}

/** Le pointeur (souris, doigt qui glisse) passe par là */
function move(rect: SVGRectElement, x: number, y: number) {
	rect.dispatchEvent(new PointerEvent('pointermove', { bubbles: true, ...client(rect, x, y) }));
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

const hint = (container: HTMLElement) =>
	container.querySelector('[data-testid="consigne-outil"]')?.textContent ?? '';

async function rendered(block = BLOCK) {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(block), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** Points de passage autour du centre (cx ; cy), rayon 2, de `from` à `to` degrés */
function sweepAround(rect: SVGRectElement, cx: number, cy: number, from: number, to: number) {
	const steps = Math.ceil(Math.abs(to - from) / 15);
	for (let k = 1; k <= steps; k++) {
		const t = ((from + ((to - from) * k) / steps) * Math.PI) / 180;
		move(rect, cx + 2 * Math.cos(t), cy + 2 * Math.sin(t));
	}
}

describe('case « figure » : arcs de cercle (outil n° 84)', () => {
	it('le Compas seul, sans palette ; les consignes du geste', async () => {
		const { container, rect } = await rendered();
		expect(container.querySelector('[data-testid="outil-compas"]')).toBeNull();
		expect(hint(container)).toBe('Touche où piquer le compas : le centre de l’arc.');
		tap(rect, 4.1, 4.1);
		await expect
			.poll(() => hint(container))
			.toBe('Touche le point où commence l’arc, pour ouvrir le compas.');
		tap(rect, 6.1, 3.9);
		await expect.poll(() => hint(container)).toContain('Tourne le compas');
		expect(all(container, 'arc-en-cours')).toHaveLength(1);
	});

	it('trois touchers et un mouvement par arc : juste, en vert', async () => {
		const { container, rect } = await rendered();
		// Centre O, départ A, la mine tourne jusqu'à B, toucher B
		tap(rect, 4.1, 4.1);
		tap(rect, 6.1, 3.9);
		sweepAround(rect, 4, 4, 0, 85);
		await expect.poll(() => all(container, 'arc-apercu').length).toBe(1);
		tap(rect, 4.1, 6.1);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		expect(all(container, 'arc-en-cours')).toHaveLength(0);
		// Le second arc, de E vers D (dans l'autre sens)
		tap(rect, 9.1, 4.1);
		tap(rect, 9.1, 6.1);
		sweepAround(rect, 9, 4, 90, 5);
		tap(rect, 11.1, 3.9);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(2);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBe(2);
	});

	it('tourner par le grand côté : le mauvais côté ; les arcs attendus à la correction', async () => {
		const { container, rect } = await rendered();
		tap(rect, 4.1, 4.1);
		tap(rect, 6.1, 3.9);
		// Dans le sens des aiguilles d'une montre, de A jusqu'à B par le bas
		sweepAround(rect, 4, 4, 0, -265);
		tap(rect, 4.1, 6.1);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Ton arc de A à B passe du mauvais côté.');
		await expect.poll(() => all(container, 'bon-arc').length).toBe(2);
	});

	it('un tour complet : le cercle entier', async () => {
		const { container, rect } = await rendered();
		tap(rect, 4.1, 4.1);
		tap(rect, 6.1, 3.9);
		sweepAround(rect, 4, 4, 0, 365);
		tap(rect, 4.1, 6.1);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Trace seulement l’arc de A à B, pas le cercle entier.');
	});

	it('Effacer : l’arc en attente disparaît', async () => {
		const { container, rect } = await rendered();
		tap(rect, 4.1, 4.1);
		tap(rect, 6.1, 3.9);
		await expect.poll(() => all(container, 'arc-en-cours').length).toBe(1);
		button(container, 'Effacer').click();
		await expect.poll(() => all(container, 'arc-en-cours').length).toBe(0);
	});

	it.each([
		['quadrillage', GRID_BLOCK],
		['papier uni', PLAIN_BLOCK]
	])('%s : le compas levé au milieu du quart, puis repris : juste', async (_, block) => {
		const { container, rect } = await rendered(block);
		tap(rect, 4.05, 4.05);
		tap(rect, 6.05, 3.95);
		sweepAround(rect, 4, 4, 0, 45);
		// Arrêt à 45°, hors de tout nœud et de tout point
		const stop = { x: 4 + Math.SQRT2, y: 4 + Math.SQRT2 };
		tap(rect, stop.x + 0.05, stop.y + 0.05);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		// Reprendre : le centre, puis la fin du premier morceau (touchée à peu près)
		tap(rect, 4.05, 4.05);
		tap(rect, stop.x - 0.1, stop.y + 0.05);
		sweepAround(rect, 4, 4, 45, 85);
		tap(rect, 4.05, 6.05);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(2);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.droite-juste').length).toBe(2);
	});

	it('papier uni, sans pointeur : ↻ fait tourner la mine, Entrée sur B trace le grand arc', async () => {
		const { container, rect } = await rendered(PLAIN_BLOCK);
		tap(rect, 4.05, 4.05);
		tap(rect, 6.05, 3.95);
		await expect.poll(() => all(container, 'arc-en-cours').length).toBe(1);
		const clockwise = container.querySelector('[data-testid="arc-tourner-moins"]');
		if (!(clockwise instanceof HTMLButtonElement)) throw new Error('bouton ↻ absent');
		for (let k = 0; k < 18; k++) clockwise.click();
		await expect.poll(() => all(container, 'arc-apercu').length).toBe(1);
		const pointB = container.querySelector('[aria-label="Point B"]');
		if (!pointB) throw new Error('point B absent');
		pointB.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Ton arc de A à B passe du mauvais côté.');
	});

	it.each([
		// [tourné jusqu'à, arrivée, grand arc, drapeau de sens]
		['90° (sens trigonométrique)', 85, [4.05, 6.05], '0', '0'],
		['270° (sens trigonométrique)', 265, [4.05, 1.95], '1', '0'],
		['270° (sens des aiguilles d’une montre)', -265, [4.05, 6.05], '1', '1']
	])('le chemin SVG d’un arc de %s : ses drapeaux', async (_, to, end, large, flag) => {
		const { container, rect } = await rendered();
		tap(rect, 4.05, 4.05);
		tap(rect, 6.05, 3.95);
		sweepAround(rect, 4, 4, 0, Number(to));
		const [ex, ey] = end as number[];
		tap(rect, ex, ey);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		const d = all(container, 'arc-eleve')[0].getAttribute('d') ?? '';
		const match = /A [\d.]+ [\d.]+ 0 (\d) (\d) /.exec(d);
		expect(match?.slice(1)).toEqual([large, flag]);
	});
});
