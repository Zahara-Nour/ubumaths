/**
 * Case « figure » : colorier une région au pot de peinture (outil n° 82)
 * =====================================================================
 *
 * Chantier `outil-colorier-region`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-colorier-region-progress.md`) : `verifier: colorier disque(O, passant=A)`,
 * palette Compas · Colorier. L'élève trace le cercle, puis touche l'intérieur : la zone se
 * colorie ; retoucher la décolore. À la correction, la région hachurée.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..10, papier uni ; O(5 ; 5), A(8 ; 5) : le disque de rayon 3
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 10',
	'verifier: colorier disque(O, passant=A)',
	'---',
	'O = point(5, 5)',
	'A = point(8, 5)',
	'```'
].join('\n');

function instance(block = BLOCK): QuestionInstance {
	const template = {
		id: 'test-colorier',
		title: 'Colorier un disque',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [{ statement: templateMarkdown(`Colorie le disque.\n\n${block}`) }],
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

/** Un toucher en (x ; y) de la figure (fenêtre 0..12 × 0..10) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	rect.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: box.left + (x / 12) * box.width,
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

const hint = (container: HTMLElement) =>
	container.querySelector('[data-testid="consigne-outil"]')?.textContent ?? '';

async function rendered(block = BLOCK) {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(block), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/** Le cercle de centre O passant par A, au compas */
async function drawCircle(container: HTMLElement, rect: SVGRectElement) {
	button(container, 'Compas').click();
	tap(rect, 5.05, 5.05);
	tap(rect, 8.05, 4.95);
	await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
}

describe('case « figure » : colorier une région (outil n° 82)', () => {
	it('palette Compas · Colorier ; la consigne du pot de peinture', async () => {
		const { container } = await rendered();
		button(container, 'Colorier').click();
		await expect.poll(() => hint(container)).toContain('zone fermée');
	});

	it('le cercle, puis un toucher dedans : la zone coloriée, juste', async () => {
		const { container, rect } = await rendered();
		await drawCircle(container, rect);
		button(container, 'Colorier').click();
		tap(rect, 5.5, 6);
		await expect.poll(() => all(container, 'zone-coloriee').length).toBe(1);
		const d = all(container, 'zone-coloriee')[0].getAttribute('d') ?? '';
		expect(d.length).toBeGreaterThan(100);
		button(container, 'Valider').click();
		await expect
			.poll(() => all(container, 'zone-coloriee')[0]?.classList.contains('zone-juste'))
			.toBe(true);
	});

	it('retoucher décolore ; Effacer retire le dernier toucher', async () => {
		const { container, rect } = await rendered();
		await drawCircle(container, rect);
		button(container, 'Colorier').click();
		tap(rect, 5.5, 6);
		await expect.poll(() => all(container, 'zone-coloriee')[0]?.getAttribute('d')).not.toBe('');
		tap(rect, 4.5, 4);
		await expect.poll(() => all(container, 'zone-coloriee')[0]?.getAttribute('d')).toBe('');
		button(container, 'Effacer').click();
		await expect.poll(() => all(container, 'zone-coloriee')[0]?.getAttribute('d')).not.toBe('');
	});

	it('l’extérieur colorié : le message, puis la région hachurée', async () => {
		const { container, rect } = await rendered();
		await drawCircle(container, rect);
		button(container, 'Colorier').click();
		tap(rect, 1, 1);
		await expect.poll(() => all(container, 'zone-coloriee').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Tu as colorié l’extérieur du disque.');
		await expect.poll(() => all(container, 'bonne-region').length).toBe(1);
	});
});
