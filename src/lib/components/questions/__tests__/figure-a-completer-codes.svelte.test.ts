/**
 * Case « figure » : poser les codes et les noms des sommets (outil n° 86)
 * =====================================================================
 *
 * Chantier `outil-figure-codes`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-figure-codes-progress.md`) : `verifier: codes AB = AC`. Outil Noms : les
 * noms des sommets sont cachés, l'élève touche une lettre puis un sommet. Outil Codes :
 * toucher un côté fait 1, 2, 3 traits puis rien ; toucher un coin pose l'angle droit, puis
 * 1, 2, 3 arcs (outil n° 91), puis rien. Au pied d'une hauteur, une cible par coin (outil
 * n° 92). À la correction, les noms et les codes attendus.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FlashCard from '../FlashCard.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// Constantes
// ============================================================================

/** Triangle isocèle en A : A en haut (sommet 1), B en bas à gauche (2), C en bas à droite (3) */
function block(tools: string, verifier = 'codes AB = AC'): string {
	return [
		'```figure-a-completer',
		'fenetre: 0 ; 10 ; 0 ; 7',
		`outils: ${tools}`,
		`verifier: ${verifier}`,
		'---',
		'A = point(5, 6)',
		'B = point(2, 1)',
		'C = point(8, 1)',
		'polygone(A, B, C)',
		'```'
	].join('\n');
}

// ============================================================================
// Functions
// ============================================================================

function instance(source: string): QuestionInstance {
	const template = {
		id: 'test-codes',
		title: 'Coder un triangle',
		status: 'draft',
		type: 'fill_in_blanks',
		variations: [
			{ statement: templateMarkdown(`ABC est isocèle en A. Nomme-le et code-le.\n\n${source}`) }
		],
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

const all = (container: HTMLElement, testid: string) =>
	[...container.querySelectorAll(`[data-testid="${testid}"]`)] as SVGElement[];

function button(container: HTMLElement, text: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find(
		(b) => b.textContent?.trim() === text
	);
	if (!found) throw new Error(`bouton ${text} absent`);
	return found as HTMLButtonElement;
}

function side(container: HTMLElement, from: number, to: number): SVGElement {
	const found = all(container, 'cote').find((s) =>
		s.getAttribute('aria-label')?.startsWith(`Côté du sommet ${from} au sommet ${to},`)
	);
	if (!found) throw new Error(`côté ${from}-${to} absent`);
	return found;
}

const click = (el: Element) => el.dispatchEvent(new MouseEvent('click', { bubbles: true }));

async function rendered(source: string) {
	const { container } = await render(FlashCard, {
		target: mainElement(),
		props: { instance: instance(source), interactive: true }
	});
	await expect
		.poll(() => container.querySelector('.figure-codes'), { timeout: 5000 })
		.not.toBeNull();
	return container;
}

/** Les noms des points dessinés par la figure elle-même */
const figureNames = (container: HTMLElement) =>
	[...container.querySelectorAll('text.figure-etiquette')].map((t) => t.textContent);

// ============================================================================
// Tests
// ============================================================================

describe('case « figure » : codes et noms à poser (outil n° 86)', () => {
	it('outil Codes : noms affichés, un trait sur [AB] et [AC] → juste, en vert', async () => {
		const container = await rendered(block('codes'));
		expect(figureNames(container)).toEqual(expect.arrayContaining(['A', 'B', 'C']));
		click(side(container, 1, 2));
		click(side(container, 1, 3));
		await expect.poll(() => all(container, 'trait-eleve').length).toBe(2);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.code-juste').length).toBe(2);
	});

	it('noms de la figure hors des coins : B sous le point, à gauche (etiquettes-codes)', async () => {
		const container = await rendered(block('codes'));
		const nameOf = (v: string) =>
			[...container.querySelectorAll('text.figure-etiquette')].find((t) => t.textContent === v);
		const dotOf = (v: string) =>
			container.querySelector(`circle[data-element="${nameOf(v)?.getAttribute('data-element')}"]`);
		const at = (el: Element | null | undefined, x: string, y: string) => ({
			x: Number(el?.getAttribute(x)),
			y: Number(el?.getAttribute(y))
		});
		const name = at(nameOf('B'), 'x', 'y');
		const dot = at(dotOf('B'), 'cx', 'cy');
		// En haut à droite (le défaut), le nom tombait dans l'angle en B
		expect(name.x).toBeLessThan(dot.x);
		expect(name.y).toBeGreaterThan(dot.y);
		const top = at(nameOf('A'), 'x', 'y');
		const apex = at(dotOf('A'), 'cx', 'cy');
		expect(top.y).toBeLessThan(apex.y);
	});

	it('un côté touché deux fois : deux traits ; quatre fois : plus rien', async () => {
		const container = await rendered(block('codes'));
		click(side(container, 2, 3));
		await expect.poll(() => all(container, 'trait-eleve').length).toBe(1);
		click(side(container, 2, 3));
		await expect.poll(() => all(container, 'trait-eleve').length).toBe(2);
		click(side(container, 2, 3));
		click(side(container, 2, 3));
		await expect.poll(() => all(container, 'trait-eleve').length).toBe(0);
	});

	it('un coin touché : le petit carré ; faux, avec son message et la correction', async () => {
		const container = await rendered(block('codes'));
		click(side(container, 1, 2));
		click(side(container, 1, 3));
		const corners = all(container, 'coin');
		expect(corners).toHaveLength(3);
		click(corners[1]);
		await expect.poll(() => all(container, 'angle-droit-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('L’angle en B n’est pas droit : retire son code.');
		await expect.poll(() => all(container, 'bons-codes').length).toBe(1);
	});

	it('outil Noms : noms cachés ; lettres posées, B et C échangés → juste', async () => {
		const container = await rendered(block('noms, codes'));
		expect(figureNames(container)).not.toEqual(expect.arrayContaining(['A']));
		const vertices = all(container, 'sommet');
		expect(vertices).toHaveLength(3);
		button(container, 'A').click();
		await expect.poll(() => container.textContent).toContain('Touche le sommet où poser A.');
		click(vertices[0]);
		button(container, 'C').click();
		click(all(container, 'sommet')[1]);
		button(container, 'B').click();
		click(all(container, 'sommet')[2]);
		await expect
			.poll(() => all(container, 'nom-eleve').map((t) => t.textContent))
			.toEqual(['A', 'C', 'B']);
		button(container, 'Codes').click();
		await expect.poll(() => all(container, 'cote').length).toBe(3);
		click(side(container, 1, 2));
		click(side(container, 1, 3));
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.nom-juste').length).toBe(3);
	});

	it('outil Noms : A en bas, faux ; la correction montre les bons noms', async () => {
		const container = await rendered(block('noms'));
		button(container, 'A').click();
		click(all(container, 'sommet')[1]);
		button(container, 'B').click();
		click(all(container, 'sommet')[0]);
		button(container, 'C').click();
		click(all(container, 'sommet')[2]);
		await expect.poll(() => all(container, 'nom-eleve').length).toBe(3);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Sur la figure, [AB] et [AC] n’ont pas la même longueur.');
		await expect
			.poll(() => all(container, 'bon-nom').map((t) => t.textContent))
			.toEqual(['A', 'B', 'C']);
	});

	it('n° 91 : un coin tourne carré → 1, 2, 3 arcs → rien', async () => {
		const container = await rendered(block('codes', 'codes angle B = angle C'));
		const corner = () => all(container, 'coin')[1];
		click(corner());
		await expect.poll(() => all(container, 'angle-droit-eleve').length).toBe(1);
		click(corner());
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		expect(all(container, 'angle-droit-eleve')).toHaveLength(0);
		expect(corner().getAttribute('aria-label')).toBe('Angle au sommet 2, codé de 1 arc');
		click(corner());
		click(corner());
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(3);
		click(corner());
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(0);
	});

	it('n° 91 : un arc en B et en C → juste, en vert, arcs dans les coins', async () => {
		const container = await rendered(block('codes', 'codes angle B = angle C'));
		const corners = () => all(container, 'coin');
		for (const i of [1, 2]) {
			click(corners()[i]);
			click(corners()[i]);
		}
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(2);
		// Chaque arc : un petit arc de cercle (« A r r 0 0 … »)
		for (const arc of all(container, 'arc-eleve')) {
			expect(arc.getAttribute('d')).toMatch(/^M [-\d.]+ [-\d.]+ A 14 14 0 0 [01] /);
		}
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.code-juste').length).toBe(2);
	});

	it('n° 91 : un arc en B seul → message et correction', async () => {
		const container = await rendered(block('codes', 'codes angle B = angle C'));
		const corners = () => all(container, 'coin');
		click(corners()[1]);
		click(corners()[1]);
		await expect.poll(() => all(container, 'arc-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect
			.poll(() => container.textContent)
			.toContain('Les angles en B et en C ont la même mesure : code-les de la même façon.');
		await expect
			.poll(() => container.querySelectorAll('[data-testid="bons-codes"] path').length)
			.toBe(2);
	});

	it('un sommet nommé touché sans lettre choisie : la lettre s’en va', async () => {
		const container = await rendered(block('noms'));
		button(container, 'A').click();
		click(all(container, 'sommet')[0]);
		await expect.poll(() => all(container, 'nom-eleve').length).toBe(1);
		click(all(container, 'sommet')[0]);
		await expect.poll(() => all(container, 'nom-eleve').length).toBe(0);
	});
});

describe('case « figure » : coin d’un sommet de trois côtés (outil n° 92)', () => {
	/** Triangle ABC et sa hauteur [AH] ; ordre de lecture : A (1), B (2), H (3), C (4) */
	const hauteur = [
		'```figure-a-completer',
		'fenetre: 0 ; 10 ; 0 ; 7',
		'outils: codes',
		'verifier: codes angle droit AHB',
		'---',
		'A = point(3, 6)',
		'B = point(0, 1)',
		'C = point(9, 1)',
		'H = point(3, 1)',
		'polygone(A, B, C)',
		'segment(A, H)',
		'```'
	].join('\n');

	const corner = (container: HTMLElement, label: string) => {
		const found = all(container, 'coin').find((c) =>
			c.getAttribute('aria-label')?.startsWith(label)
		);
		if (!found) throw new Error(`coin « ${label} » absent`);
		return found;
	};

	it('deux cibles en H et en A ; le carré dans un coin de H → juste', async () => {
		const container = await rendered(hauteur);
		expect(all(container, 'coin')).toHaveLength(6);
		click(corner(container, 'Angle au sommet 3, entre les sommets 1 et 4'));
		await expect.poll(() => all(container, 'angle-droit-eleve').length).toBe(1);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.code-juste').length).toBe(1);
	});

	it('le carré en B : faux, la correction pose le carré au pied', async () => {
		const container = await rendered(hauteur);
		click(corner(container, 'Angle au sommet 2'));
		await expect.poll(() => all(container, 'angle-droit-eleve').length).toBe(1);
		// Les cibles des deux coins du pied, avant que « Valider » les retire
		const spot = (label: string) => Number(corner(container, label).getAttribute('cx'));
		const towardB = spot('Angle au sommet 3, entre les sommets 1 et 2');
		const towardC = spot('Angle au sommet 3, entre les sommets 1 et 4');
		button(container, 'Valider').click();
		await expect
			.poll(() => container.querySelectorAll('[data-testid="bons-codes"] path').length)
			.toBe(1);
		// Le coin du carré de la correction (son 2e point) est dans le coin AHB, côté B
		const d = container.querySelector('[data-testid="bons-codes"] path')?.getAttribute('d') ?? '';
		const cornerX = Number((d.match(/-?\d+(?:\.\d+)?/g) ?? [])[2]);
		expect(Math.abs(cornerX - towardB)).toBeLessThan(Math.abs(cornerX - towardC));
	});
});

describe('case « figure » : coder la construction d’un symétrique (outil n° 94)', () => {
	/** Axe vertical x = 5 ; A à 3 de l'axe, B à 2 */
	const symetrie = [
		'```figure-a-completer',
		'fenetre: 0 ; 10 ; 0 ; 7',
		'outils: codes',
		'verifier: codes symetrique A ; B par d',
		'---',
		'P = point(5, 0, visible=faux)',
		'Q = point(5, 7, visible=faux)',
		'd = droite(P, Q)',
		'A = point(2, 5)',
		"A' = point(8, 5)",
		'B = point(3, 2)',
		"B' = point(7, 2)",
		'segment(A, A\', trait="pointilles")',
		'segment(B, B\', trait="pointilles")',
		'```'
	].join('\n');

	const labelled = (container: HTMLElement, testid: string, label: string) => {
		const found = all(container, testid).find((c) =>
			c.getAttribute('aria-label')?.startsWith(label)
		);
		if (!found) throw new Error(`« ${label} » absent`);
		return found;
	};

	it('quatre moitiés à toucher, l’axe non ; quatre coins par pied', async () => {
		const container = await rendered(symetrie);
		expect(all(container, 'cote')).toHaveLength(4);
		expect(all(container, 'coin')).toHaveLength(8);
	});

	it('moitiés codées pareil et carré au pied → juste, en vert', async () => {
		const container = await rendered(symetrie);
		click(labelled(container, 'cote', "Moitié de [AA'] du côté de A,"));
		click(labelled(container, 'cote', "Moitié de [AA'] du côté de A',"));
		click(labelled(container, 'coin', "Angle 1 au pied de [AA']"));
		for (const end of ['B,', "B',"]) {
			const half = labelled(container, 'cote', `Moitié de [BB'] du côté de ${end}`);
			click(half);
			click(half);
		}
		click(labelled(container, 'coin', "Angle 2 au pied de [BB']"));
		await expect.poll(() => all(container, 'trait-eleve').length).toBe(6);
		button(container, 'Valider').click();
		await expect.poll(() => container.querySelectorAll('.code-juste').length).toBe(8);
	});

	it('une seule moitié codée : faux, la correction code tout', async () => {
		const container = await rendered(symetrie);
		click(labelled(container, 'cote', "Moitié de [AA'] du côté de A,"));
		button(container, 'Valider').click();
		await expect
			.poll(() => container.querySelectorAll('[data-testid="bons-codes"] line').length)
			.toBe(6);
		expect(container.querySelectorAll('[data-testid="bons-codes"] path')).toHaveLength(2);
	});
});
