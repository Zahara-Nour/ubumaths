/**
 * Case « figure » : image d'un point par une rotation, sur papier uni
 * ===================================================================
 *
 * Outil n° 71a (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, journal § 5) : `point A' = rotation(A, centre=O, angle=50)` sans
 * quadrillage. L'élève tourne dans le mauvais sens (rapporteur retourné) :
 * « Tu as tourné dans le mauvais sens… » ; à la correction, l'arc de 50° en O.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Fenêtre 0..12 × 0..8 ; O(4 ; 4), A(8 ; 4) : A' en (6,6 ; 7,1), le mauvais sens en (6,6 ; 0,9)
const BLOCK = [
	'```figure-a-completer',
	'fenetre: 0 ; 12 ; 0 ; 8',
	"verifier: point A' = rotation(A, centre=O, angle=50)",
	'---',
	'O = point(4, 4)',
	'A = point(8, 4)',
	'```'
].join('\n');

const TEMPLATE = {
	id: 'test-point-rotation-uni',
	title: 'Image par une rotation',
	status: 'draft',
	type: 'fill_in_blanks',
	variations: [
		{
			statement: templateMarkdown(
				`Construis le point $A'$, image de $A$ par la rotation de centre $O$ et d'angle $50^\\circ$ dans le sens inverse des aiguilles d'une montre.\n\n${BLOCK}`
			)
		}
	],
	grades: ['3e'],
	level: 1
} as unknown as QuestionTemplate;

function instance(): QuestionInstance {
	const result = generateInstance(TEMPLATE, 42);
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

function click(rect: SVGRectElement, clientX: number, clientY: number) {
	rect.dispatchEvent(new MouseEvent('click', { bubbles: true, clientX, clientY }));
}

/** Toucher un endroit, en unités de la figure (fenêtre 0..12 × 0..8) */
function tap(rect: SVGRectElement, x: number, y: number) {
	const box = rect.getBoundingClientRect();
	click(rect, box.left + (x / 12) * box.width, box.top + ((8 - y) / 8) * box.height);
}

/** Toucher depuis `center`, dans la direction absolue `deg` (degrés), à 2,5 unités */
function tapToward(rect: SVGRectElement, center: { x: number; y: number }, deg: number) {
	const angle = (deg * Math.PI) / 180;
	tap(rect, center.x + 2.5 * Math.cos(angle), center.y + 2.5 * Math.sin(angle));
}

function tool(container: HTMLElement, id: string) {
	(container.querySelector(`[data-testid="outil-${id}"]`) as HTMLButtonElement).click();
}

function byTestId(container: HTMLElement, id: string): HTMLButtonElement {
	return container.querySelector(`[data-testid="${id}"]`) as HTMLButtonElement;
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

const degreeShown = (container: HTMLElement) =>
	container.querySelector('[data-testid="rapporteur"]')?.getAttribute('aria-valuenow');

async function rendered() {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(), interactive: true }
	});
	return { container, rect: await zone(container) };
}

/**
 * Poser le rapporteur en `center` (base vers `base`), retourné ou non, puis viser
 * `deg` : toucher dans la direction absolue `toward`, ‹ › jusqu'à la graduation
 */
async function markAt(
	container: HTMLElement,
	rect: SVGRectElement,
	center: { x: number; y: number },
	base: { x: number; y: number },
	flip: boolean,
	deg: number,
	toward: number
) {
	tool(container, 'rapporteur');
	tap(rect, center.x + 0.05, center.y + 0.05);
	// La base visée sur A (aucun trait [OA] dans la figure : posée ailleurs, elle ne
	// s'appuierait sur rien et le point serait « placé à l'œil »)
	tap(rect, base.x + 0.05, base.y + 0.05);
	await expect.poll(() => all(container, 'rapporteur').length).toBe(1);
	if (flip) byTestId(container, 'rapporteur-retourner').click();
	const before = all(container, 'repere-eleve').length;
	tapToward(rect, center, toward);
	await expect.poll(() => all(container, 'repere-eleve').length).toBe(before + 1);
	for (let i = 0; i < 5 && Number(degreeShown(container)) !== deg; i++) {
		const shown = Number(degreeShown(container));
		byTestId(container, shown < deg ? 'rapporteur-plus' : 'rapporteur-moins').click();
		await expect.poll(() => Number(degreeShown(container))).not.toBe(shown);
	}
	expect(degreeShown(container)).toBe(String(deg));
}

/** La règle du sommet au dernier repère placé */
async function ruleToLastMark(
	container: HTMLElement,
	rect: SVGRectElement,
	from: { x: number; y: number }
) {
	tool(container, 'droite');
	const before = all(container, 'droite-eleve').length;
	tap(rect, from.x + 0.05, from.y + 0.05);
	const marks = all(container, 'repere-eleve');
	const box = marks[marks.length - 1].getBoundingClientRect();
	click(rect, box.left + box.width / 2, box.top + box.height / 2);
	await expect.poll(() => all(container, 'droite-eleve').length).toBe(before + 1);
}

const O = { x: 4, y: 4 };
const A = { x: 8, y: 4 };
/** L'image de A par la rotation de centre O et d'angle `deg` */
const rotated = (deg: number) => ({
	x: O.x + 4 * Math.cos((deg * Math.PI) / 180),
	y: O.y + 4 * Math.sin((deg * Math.PI) / 180)
});

describe('case « figure » : image d’un point par une rotation, papier uni', () => {
	it('tourné dans le mauvais sens : le message ; à la correction, l’arc de 50°', async () => {
		const { container, rect } = await rendered();
		// Rapporteur retourné : 50° dans le sens des aiguilles d'une montre
		await markAt(container, rect, O, A, true, 50, -50);
		await ruleToLastMark(container, rect, O);
		tool(container, 'compas');
		tap(rect, O.x + 0.05, O.y + 0.05);
		tap(rect, A.x + 0.05, A.y + 0.05);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
		tool(container, 'point');
		const wrong = rotated(-50);
		tap(rect, wrong.x + 0.05, wrong.y + 0.05);
		await expect.poll(() => all(container, 'point-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain(
				'Tu as tourné dans le mauvais sens : la rotation tourne dans le sens inverse des aiguilles d’une montre.'
			);
		await expect.poll(() => all(container, 'bon-point-angle').length).toBe(1);
		expect(all(container, 'bon-point-cote')).toHaveLength(2);
		expect(container.querySelector('[data-testid="bon-point"]')?.textContent).toContain('50°');
	});

	it('le geste juste : rapporteur, côté, cercle, point → juste', async () => {
		const { container, rect } = await rendered();
		await markAt(container, rect, O, A, false, 50, 50);
		await ruleToLastMark(container, rect, O);
		tool(container, 'compas');
		tap(rect, O.x + 0.05, O.y + 0.05);
		tap(rect, A.x + 0.05, A.y + 0.05);
		await expect.poll(() => all(container, 'cercle-eleve').length).toBe(1);
		tool(container, 'point');
		const right = rotated(50);
		tap(rect, right.x + 0.05, right.y + 0.05);
		await expect.poll(() => all(container, 'point-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.point-juste').length).toBe(1);
	});
});
