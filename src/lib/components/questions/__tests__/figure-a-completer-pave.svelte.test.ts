/**
 * Case « figure » : compléter un pavé en perspective cavalière (outil n° 102)
 * =========================================================================
 *
 * Chantier `outil-perspective-tracer`, phase 0 validée par David le 2026-11-30
 * (`docs/wip/outil-perspective-tracer-progress.md`) : `verifier: pave A ; B ; C ; D ; E`,
 * sur quadrillage, au segment ; un interrupteur Trait plein · Tirets ; à la correction,
 * les arêtes qui se voient en trait plein, les cachées en tirets.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..14 × 0..10 ; ABCD de (3 ; 2) à (8 ; 6), E (5 ; 4) : E caché
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 14 ; 0 ; 10',
	'grille: 1',
	'verifier: pave A ; B ; C ; D ; E ; F ; G ; H',
	'---',
	'A = point(3, 2)',
	'B = point(8, 2)',
	'C = point(8, 6)',
	'D = point(3, 6)',
	'E = point(5, 4)',
	'polygone(A, B, C, D)',
	'segment(A, E, trait="tirets")',
	'```'
].join('\n');

function instance(): QuestionInstance {
	const template = {
		id: 'test-pave',
		title: 'Compléter un pavé',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [{ statement: templateMarkdown(`Complète le pavé ABCDEFGH.\n\n${BLOCK}`) }],
		grades: ['5e'],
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

/** Un toucher en (x ; y) de la figure (fenêtre 0..14 × 0..10) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 14) * box.width,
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

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** Le segment de (x1 ; y1) à (x2 ; y2), aux nœuds */
async function segment(
	container: HTMLElement,
	rect: SVGRectElement,
	[x1, y1, x2, y2]: number[],
	count: number
) {
	tap(rect, x1 + 0.1, y1 + 0.1);
	tap(rect, x2 - 0.1, y2 + 0.1);
	await expect.poll(() => all(container, 'segment-eleve').length).toBe(count);
}

const VISIBLE = [
	[8, 2, 10, 4],
	[8, 6, 10, 8],
	[3, 6, 5, 8],
	[10, 4, 10, 8],
	[10, 8, 5, 8]
];
const HIDDEN = [
	[5, 4, 10, 4],
	[5, 8, 5, 4]
];

describe('case « figure » : compléter un pavé en perspective (outil n° 102)', () => {
	it('Trait plein choisi au départ ; Tirets trace en tirets', async () => {
		const { container, rect } = await rendered();
		expect(button(container, 'Trait plein').getAttribute('aria-pressed')).toBe('true');
		await segment(container, rect, VISIBLE[0], 1);
		expect(all(container, 'segment-eleve')[0].classList.contains('trait-tirets')).toBe(false);
		button(container, 'Tirets').click();
		await expect.poll(() => button(container, 'Tirets').getAttribute('aria-pressed')).toBe('true');
		await segment(container, rect, HIDDEN[0], 2);
		expect(all(container, 'segment-eleve')[1].classList.contains('trait-tirets')).toBe(true);
	});

	it('les sept arêtes, les cachées en tirets : juste', async () => {
		const { container, rect } = await rendered();
		let count = 0;
		for (const s of VISIBLE) await segment(container, rect, s, ++count);
		button(container, 'Tirets').click();
		for (const s of HIDDEN) await segment(container, rect, s, ++count);
		button(container, 'Valider').click();
		await expect
			.poll(() => all(container, 'segment-eleve')[0]?.classList.contains('droite-juste'))
			.toBe(true);
	});

	it('une arête cachée en trait plein : le message, puis la correction', async () => {
		const { container, rect } = await rendered();
		let count = 0;
		for (const s of [...VISIBLE, ...HIDDEN]) await segment(container, rect, s, ++count);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('[EF] est cachée : trace-la en tirets.');
		// La carte peut montrer la figure deux fois (recto, verso) : la première seulement
		const first = () => container.querySelector('.figure-a-completer') as HTMLElement;
		await expect.poll(() => all(first(), 'bon-segment').length).toBe(7);
		const dashed = all(first(), 'bon-segment').filter((l) => l.classList.contains('arete-cachee'));
		expect(dashed).toHaveLength(2);
		const names = all(first(), 'nom-sommet-pave').map((g) => g.textContent?.trim());
		expect(names).toEqual(['F', 'G', 'H']);
	});
});
