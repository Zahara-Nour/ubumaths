/**
 * K10a du chantier calculatrice : l'écran de Suites — les suites de la mémoire
 * (Q-K10-2 (a)), le tableau des termes (K10-N3), le nuage (K10-N4), un terme
 * copiable dans une question, « + Suite » borné à trois suites (Q-K10-7 (a)).
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import SuitesApp from '../SuitesApp.svelte';
import { createCalculsEngine, runCalculsLine } from '#lib/calculator/calculs.ts';
import { createNameMemory, type NameMemory } from '#lib/calculator/names.ts';

const engine = createCalculsEngine();

function memoryWith(lines: readonly string[]): NameMemory {
	const memory = createNameMemory();
	for (const line of lines) {
		runCalculsLine(line, { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
	}
	return memory;
}

function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

async function mount(lines: readonly string[], oncopy?: (latex: string) => void) {
	return await render(SuitesApp, {
		engine,
		preset: 'lycee',
		memory: memoryWith(lines),
		angleUnit: 'rad',
		...(oncopy !== undefined && { oncopy })
	});
}

/** Les lignes du tableau, cases séparées par « | » (le texte rendu par MathLive). */
function rows(container: HTMLElement): string[] {
	return [...container.querySelectorAll('.calculatrice-tableau tbody tr')].map((row) =>
		[...row.children].map((cell) => cell.textContent?.replace(/\s+/g, '') ?? '').join('|')
	);
}

const RECURRENCE_U = 'u(n+1)=0{,}5u(n)+3\\text{ avec }u(0)=3';

describe('Suites', () => {
	it('K10-N3 : les suites de Calculs, leur tableau des termes, une colonne par suite', async () => {
		const { container } = await mount([RECURRENCE_U, 'v(n)=2n+1']);
		const list = container.querySelector('[aria-label="Suites"]') as HTMLElement;
		expect(list.querySelectorAll('[aria-label^="Cacher les termes"]')).toHaveLength(2);
		const lines = rows(container);
		expect(lines).toHaveLength(11);
		expect(lines[0]).toMatch(/^0\|3\|1$/);
		expect(lines[2]).toMatch(/^2\|5,25\|5$/);

		// L'œil cache une colonne
		await userEvent.click(
			container.querySelector('[aria-label="Cacher les termes de v"]') as HTMLElement
		);
		expect(rows(container)[0]).toMatch(/^0\|3$/);
	});

	it('K10-N4 : le nuage place les termes du tableau', async () => {
		const { container } = await mount(['v(n)=2n+1']);
		await userEvent.click(button(container, 'Nuage'));
		expect(container.querySelectorAll('.calculatrice-terme')).toHaveLength(11);
	});

	it('V242 : au survol d’un point du nuage, une bulle dit n et le terme', async () => {
		const { container } = await mount(['v(n)=2n+1']);
		await userEvent.click(button(container, 'Nuage'));
		const target = container.querySelectorAll('.calculatrice-terme-cible')[3] as SVGElement;
		expect(target).toBeDefined();
		await userEvent.hover(target);
		const bubble = await vi.waitFor(() => {
			const found = container.querySelector('.calculatrice-bulle');
			expect(found).not.toBeNull();
			return found as HTMLElement;
		});
		expect(container.querySelector('[role="status"].sr-only')?.textContent).toBe(
			'n = 3 ; v(3) = 7'
		);
		// Au-dessus du point, centrée sur lui
		const point = target.getBoundingClientRect();
		const box = bubble.getBoundingClientRect();
		expect(Math.abs(box.left + box.width / 2 - (point.left + point.width / 2))).toBeLessThan(2);
		expect(box.bottom).toBeLessThanOrEqual(point.top);
		await userEvent.unhover(target);
		await vi.waitFor(() => expect(container.querySelector('.calculatrice-bulle')).toBeNull());
	});

	it('dans une question, un terme touché se copie (exacte ou approchée)', async () => {
		const oncopy = vi.fn();
		const { container } = await mount(['u(n+1)=\\frac{u(n)}{3}+1\\text{ avec }u(0)=1'], oncopy);
		const term = container.querySelector('[aria-label^="u de 1 :"]') as HTMLElement;
		await userEvent.click(term);
		await userEvent.click(
			container.querySelector(
				'[aria-label="Copier la valeur exacte dans la réponse"]'
			) as HTMLElement
		);
		expect(oncopy).toHaveBeenCalledWith('\\dfrac{4}{3}');
	});

	it('Q-K10-7 : trois suites au plus, « + Suite » se grise', async () => {
		const { container } = await mount(['u(n)=n', 'v(n)=2n', 'w(n)=3n']);
		expect(button(container, 'Suite').disabled).toBe(true);
	});

	it('sans suite, l’invitation à en définir une', async () => {
		const { container } = await mount([]);
		expect(container.textContent).toContain('Touche « + Suite »');
		expect(button(container, 'Suite').disabled).toBe(false);
	});

	it('« + Suite » ouvre la récurrence de u, avec u₀ et u₁ au choix', async () => {
		const { container } = await mount([]);
		await userEvent.click(button(container, 'Suite'));
		expect(container.textContent).toContain('Suite u : u(n+1) =');
		expect(button(container, 'Par récurrence').getAttribute('aria-pressed')).toBe('true');
		await userEvent.click(button(container, 'Par formule'));
		expect(container.textContent).toContain('Suite u : u(n) =');
		expect(container.textContent).not.toContain('Premier terme');
	});

	it('K10b : la case Somme sous le tableau, une suite au choix ; Seuil ouvre la saisie', async () => {
		const { container } = await mount(['u(n+1)=0{,}5u(n)\\text{ avec }u(0)=1', 'v(n)=2n+1']);
		const tools = container.querySelector('[aria-label="Seuil et somme"]') as HTMLElement;
		const sum = () =>
			(tools.querySelector('[aria-label="Somme"]') as HTMLElement).textContent?.replace(/\s+/g, '');
		// De 0 à 10 par défaut, comme le tableau : 2 − 0,5^10
		expect(sum()).toContain('1,9990234375');
		await userEvent.click(
			tools.querySelector('[aria-label="Sommer les termes de v"]') as HTMLElement
		);
		expect(sum()).toContain('121');
		await userEvent.click(
			tools.querySelector('[aria-label="Seuil : taper une condition"]') as HTMLElement
		);
		expect(container.textContent).toContain('Seuil : le premier n tel que');
	});
});

/** Taper une ligne dans le champ, puis Entrée sur CE champ. */
async function submit(container: HTMLElement, latex: string) {
	await customElements.whenDefined('math-field');
	await vi.waitFor(() => {
		const element = container.querySelector<MathfieldElement>('math-field');
		expect(element?.menuItems).toHaveLength(0);
	});
	const field = container.querySelector('math-field') as MathfieldElement;
	field.value = latex;
	field.dispatchEvent(new Event('input', { bubbles: true }));
	field.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
}

describe('Suites : la relation tapée avec son premier terme (V230)', () => {
	it('« 2u(n) avec u(0) = 2 » : la suite est rangée sans redemander u(0)', async () => {
		const { container } = await mount([]);
		await userEvent.click(button(container, 'Suite'));
		await submit(container, '2u(n)\\text{ avec }u(0)=2');
		await vi.waitFor(() =>
			expect(container.querySelector('[aria-label="Cacher les termes de u"]')).not.toBeNull()
		);
		expect(rows(container)[3]).toMatch(/^3\|16$/);
	});
});
