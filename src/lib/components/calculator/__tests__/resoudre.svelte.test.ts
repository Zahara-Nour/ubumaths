/**
 * K9a du chantier calculatrice : l'écran de Résoudre — une équation, ↵, la
 * réponse du registre et son approchée ; les bornes « de » / « à » ; « reprendre »
 * remet l'équation et ses bornes ; la copie dans une question. Et la question de
 * la décision 32 dans Calculs, qui gagne « Résoudre » (K9-N4). K9b : le bouton
 * « + une équation » (Q-K9b-2), un système de deux équations.
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import ResoudreApp from '../ResoudreApp.svelte';
import CalculsApp from '../CalculsApp.svelte';
import { createCalculsEngine } from '#lib/calculator/calculs.ts';
import { createNameMemory } from '#lib/calculator/names.ts';
import { DEFAULT_RESOUDRE, type ResoudreSettings } from '#lib/calculator/resoudre.ts';
import type { CalculsLine } from '#lib/calculator/storage.ts';
import { calculatorMarkup } from '#lib/calculator/markup.ts';

const engine = createCalculsEngine();

function button(container: HTMLElement, name: RegExp): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		name.test(element.getAttribute('aria-label') ?? element.textContent?.trim() ?? '')
	);
	if (!found) throw new Error(`pas de bouton ${name}`);
	return found;
}

async function mount(start: Partial<ResoudreSettings> = {}, oncopy?: (latex: string) => void) {
	let settings: ResoudreSettings = { ...DEFAULT_RESOUDRE, ...start };
	const onsettings = vi.fn(async (next: ResoudreSettings) => {
		settings = next;
		await screen.rerender({ settings: next });
	});
	const screen = await render(ResoudreApp, {
		engine,
		preset: 'lycee',
		memory: createNameMemory(),
		angleUnit: 'rad',
		onangleunit: () => {},
		settings,
		onsettings,
		...(oncopy !== undefined && { oncopy })
	});
	return { ...screen, onsettings, current: () => settings };
}

/** Le champ, une fois MathLive chargé. */
async function fieldOf(container: HTMLElement): Promise<MathfieldElement> {
	await customElements.whenDefined('math-field');
	// Les écoutes du champ sont posées avec son menu vidé (`NaturalField`, onMount)
	await vi.waitFor(() => {
		const element = container.querySelector<MathfieldElement>('math-field');
		expect(element?.menuItems).toHaveLength(0);
	});
	return container.querySelector('math-field') as MathfieldElement;
}

/** Poser une valeur comme si on l'avait tapée : le champ la lie sur `input`. */
async function write(container: HTMLElement, latex: string): Promise<MathfieldElement> {
	const field = await fieldOf(container);
	field.value = latex;
	field.dispatchEvent(new Event('input', { bubbles: true }));
	return field;
}

/** Entrée sur CE champ : pas celui qui aurait le focus ailleurs dans la page. */
async function submit(container: HTMLElement, latex: string) {
	const field = await write(container, latex);
	field.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
}

describe('Résoudre', () => {
	it('une équation : la réponse et son approchée', async () => {
		const { container } = await mount();
		await submit(container, 'x^2-4x+1=3');
		await vi.waitFor(() =>
			expect(container.querySelector('ol[aria-label="Résolutions"]')).not.toBeNull()
		);
		const history = container.querySelector('ol[aria-label="Résolutions"]') as HTMLElement;
		expect(history.textContent).toContain('4,449490');
		expect(history.textContent).toContain('≈');
	});

	it('un refus : la phrase, l’équation reste dans la saisie', async () => {
		const { container } = await mount();
		await submit(container, 'x+y=1');
		await vi.waitFor(() => expect(container.textContent).toContain('ajoute une deuxième équation'));
		const field = container.querySelector('math-field') as MathfieldElement;
		expect(field.value.replace(/\s/g, '')).toBe('x+y=1');
	});

	it('les bornes : « de » puis « à », l’équation attend', async () => {
		const { container, current } = await mount();
		await write(container, 'x=1');
		await userEvent.click(button(container, /^De :/));
		await vi.waitFor(() => expect(container.textContent).toContain('De ='));
		await submit(container, '0');
		await vi.waitFor(() => expect(current().from).toBe('0'));
		// « à » s'ouvre de lui-même
		await vi.waitFor(() => expect(container.textContent).toContain('À ='));
		await submit(container, '5');
		await vi.waitFor(() => expect(current().to).toBe('5'));
		const back = await fieldOf(container);
		await vi.waitFor(() => expect(back.value.replace(/\s/g, '')).toBe('x=1'));
		back.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
		await vi.waitFor(() => expect(current().lines).toHaveLength(1));
		expect(current().lines[0].input).toBe('\\text{résoudre }x=1\\text{ dans }[0;5]');
		expect(container.querySelector('ol')?.textContent).toContain('sur');
	});

	it('une seule borne : la phrase', async () => {
		const { container } = await mount({ from: '0' });
		await submit(container, 'x=4');
		await vi.waitFor(() => expect(container.textContent).toContain('Donne les deux bornes'));
	});

	it('reprendre : l’équation et ses bornes reviennent', async () => {
		const line: CalculsLine = {
			input: '\\text{résoudre }x^2=2\\text{ dans }[0;5]',
			outcome: { kind: 'answer', exact: 'S = \\left\\{ \\sqrt{2} \\right\\}' }
		};
		const { container, current } = await mount({ lines: [line] });
		await userEvent.click(button(container, /^Reprendre/));
		await vi.waitFor(() => expect(current().from).toBe('0'));
		expect(current().to).toBe('5');
		const field = container.querySelector('math-field') as MathfieldElement;
		expect(field.value.replace(/\s/g, '')).toBe('x^2=2');
	});

	it('dans une question, la réponse se copie', async () => {
		const oncopy = vi.fn();
		const line: CalculsLine = {
			input: '\\text{résoudre }2x=1',
			outcome: {
				kind: 'answer',
				exact: 'S = \\left\\{ \\dfrac{1}{2} \\right\\}',
				relation: '=',
				approx: '\\left\\{ 0{,}5 \\right\\}'
			}
		};
		const { container } = await mount({ lines: [line] }, oncopy);
		await userEvent.click(button(container, /^Copier la valeur exacte/));
		expect(oncopy).toHaveBeenCalledWith('S = \\left\\{ \\dfrac{1}{2} \\right\\}');
	});
});

describe('Résoudre : un système (K9b, Q-K9b-2)', () => {
	it('« + une équation » : la deuxième s’écrit, les deux partent ensemble', async () => {
		const { container, current } = await mount();
		await write(container, '2x+y=5');
		await userEvent.click(button(container, /^Ajouter une deuxième équation/));
		await vi.waitFor(() => expect(container.textContent).toContain('Deuxième équation'));
		// L'intervalle disparaît
		expect(container.querySelector('[aria-label="Intervalle"]')).toBeNull();
		await submit(container, 'x-y=1');
		await vi.waitFor(() => expect(current().lines).toHaveLength(1));
		expect(current().lines[0].input).toBe('\\text{résoudre }2x+y=5\\text{ et }x-y=1');
		expect(current().lines[0].outcome.kind).toBe('answer');
	});

	it('↵ sur la première équation, la deuxième vide : la deuxième s’ouvre', async () => {
		const { container, current } = await mount();
		await write(container, 'x=1');
		await userEvent.click(button(container, /^Ajouter une deuxième équation/));
		// Revenir à la première, puis ↵
		await userEvent.click(button(container, /^Première équation/));
		await submit(container, 'x+y=3');
		// La première attend sur son bouton, la saisie prend la deuxième
		await vi.waitFor(() => expect(button(container, /^Première équation : /)).toBeTruthy());
		expect(current().lines).toHaveLength(0);
	});

	it('V234 : la première vide, « + une équation » la laisse à écrire', async () => {
		const { container } = await mount();
		await userEvent.click(button(container, /^Ajouter une deuxième équation/));
		await vi.waitFor(() => expect(container.textContent).toContain('Première équation'));
		// La deuxième attend sur son bouton, vide
		expect(button(container, /^Deuxième équation/)).toBeTruthy();
	});

	it('V234 : ↵ sur la deuxième, la première vide : la phrase, la saisie y revient', async () => {
		const { container, current } = await mount();
		await write(container, 'x=1');
		await userEvent.click(button(container, /^Ajouter une deuxième équation/));
		// La première vidée : revenir, l'effacer, repasser à la deuxième
		await userEvent.click(button(container, /^Première équation/));
		await write(container, '');
		await userEvent.click(button(container, /^Deuxième équation/));
		await submit(container, 'x-y=1');
		await vi.waitFor(() => expect(container.textContent).toContain('Tape la première équation.'));
		expect(current().lines).toHaveLength(0);
		// La deuxième attend, gardée ; la saisie est sur la première
		await vi.waitFor(() => expect(button(container, /^Deuxième équation : /)).toBeTruthy());
	});

	it('« − une équation » : retour à une seule équation, l’intervalle revient', async () => {
		const { container } = await mount();
		await write(container, 'x^2=4');
		await userEvent.click(button(container, /^Ajouter une deuxième équation/));
		await userEvent.click(button(container, /^Retirer la deuxième équation/));
		await vi.waitFor(() =>
			expect(container.querySelector('[aria-label="Intervalle"]')).not.toBeNull()
		);
		const field = await fieldOf(container);
		await vi.waitFor(() => expect(field.value.replace(/\s/g, '')).toBe('x^2=4'));
	});

	it('V240 : le système de l’historique s’écrit avec une accolade', async () => {
		const line: CalculsLine = {
			input: '\\text{résoudre }2x+y=5\\text{ et }x-y=1',
			outcome: { kind: 'answer', exact: 'S = \\left\\{ \\left(2\\,;\\,1\\right) \\right\\}' }
		};
		const { container } = await mount({ lines: [line] });
		const braced = calculatorMarkup('\\begin{cases}2x+y=5\\\\x-y=1\\end{cases}');
		expect(braced).not.toBeNull();
		expect(button(container, /^Reprendre/).innerHTML).toContain(braced);
	});

	it('reprendre un système : les deux équations reviennent', async () => {
		const line: CalculsLine = {
			input: '\\text{résoudre }2x+y=5\\text{ et }x-y=1',
			outcome: { kind: 'answer', exact: 'S = \\left\\{ \\left(2\\,;\\,1\\right) \\right\\}' }
		};
		const { container } = await mount({ lines: [line] });
		await userEvent.click(button(container, /^Reprendre/));
		await vi.waitFor(() => expect(container.textContent).toContain('Deuxième équation'));
		const field = container.querySelector('math-field') as MathfieldElement;
		expect(field.value.replace(/\s/g, '')).toBe('2x+y=5');
	});
});

describe('Calculs : « Résoudre » dans la question de la décision 32 (K9-N4)', () => {
	it('lycée : f(x) = 0 sur f existante → Résoudre résout, f reste', async () => {
		let lines: CalculsLine[] = [];
		const memory = createNameMemory();
		const online = vi.fn(async (line: CalculsLine) => {
			lines = [...lines, line];
			await screen.rerender({ lines });
		});
		const screen = await render(CalculsApp, {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			lines,
			ans: null,
			online,
			onclear: () => {},
			onangleunit: () => {}
		});
		await submit(screen.container, 'f(x)=x-4');
		await vi.waitFor(() => expect(lines).toHaveLength(1));
		await submit(screen.container, 'f(x)=0');
		await vi.waitFor(() =>
			expect(screen.container.querySelector('[aria-label="Remplacer f ?"]')).not.toBeNull()
		);
		const question = screen.container.querySelector('[aria-label="Remplacer f ?"]') as HTMLElement;
		await userEvent.click(button(question, /^Résoudre$/));
		await vi.waitFor(() => expect(lines).toHaveLength(2));
		expect(lines[1].input).toBe('\\text{résoudre }f(x)=0');
		expect(lines[1].outcome).toMatchObject({ exact: 'S = \\left\\{ 4 \\right\\}' });
		expect(memory.functionNames).toContain('f');
	});

	it('une question sans Résoudre : pas de bouton', async () => {
		let lines: CalculsLine[] = [];
		const online = vi.fn(async (line: CalculsLine) => {
			lines = [...lines, line];
			await screen.rerender({ lines });
		});
		const screen = await render(CalculsApp, {
			engine,
			preset: 'lycee',
			memory: createNameMemory(),
			angleUnit: 'rad',
			lines,
			ans: null,
			online,
			onclear: () => {},
			onangleunit: () => {},
			apps: ['calculs']
		});
		await submit(screen.container, 'f(x)=x-4');
		await vi.waitFor(() => expect(lines).toHaveLength(1));
		await submit(screen.container, 'f(x)=0');
		await vi.waitFor(() =>
			expect(screen.container.querySelector('[aria-label="Remplacer f ?"]')).not.toBeNull()
		);
		const question = screen.container.querySelector('[aria-label="Remplacer f ?"]') as HTMLElement;
		expect(() => button(question, /^Résoudre$/)).toThrow();
	});
});
