/**
 * Lot d'écarts `calc-affichage` (2026-12-07) : ce que la calculatrice montre.
 * V236 : la virgule tapée entre deux chiffres s'affiche « 0,5 », sans espace.
 * V237 : le signe moins des réponses en texte. V238 : le titre du tableau de loi
 * sur une ligne.
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import Calculator from '../Calculator.svelte';
import ProbabilitesApp from '../ProbabilitesApp.svelte';
import { CALCULATOR_STORAGE_KEY } from '#lib/calculator/storage.ts';
import { calculatorMarkup } from '#lib/calculator/markup.ts';
import { createCalculsEngine } from '#lib/calculator/calculs.ts';
import { createNameMemory } from '#lib/calculator/names.ts';
import { DEFAULT_PROBABILITES, type ProbabilitesSettings } from '#lib/calculator/probabilites.ts';

function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

/** Le champ, une fois ses écoutes posées (`NaturalField` vide son menu au même moment) */
function readyField(container: HTMLElement): MathfieldElement | null {
	const field = container.querySelector<MathfieldElement>('math-field');
	return field !== null && field.menuItems.length === 0 ? field : null;
}

async function waitFor<T>(read: () => T | null | undefined): Promise<T> {
	for (let i = 0; i < 100; i++) {
		const value = read();
		if (value !== null && value !== undefined) return value;
		await new Promise((resolve) => setTimeout(resolve, 20));
	}
	throw new Error('attente trop longue');
}

async function mountProbabilites(start: Partial<ProbabilitesSettings>) {
	const onsettings = vi.fn(async (next: ProbabilitesSettings) => {
		await screen.rerender({ settings: next });
	});
	const screen = await render(ProbabilitesApp, {
		engine: createCalculsEngine(),
		preset: 'lycee',
		memory: createNameMemory(),
		angleUnit: 'rad',
		settings: { ...DEFAULT_PROBABILITES, ...start },
		onsettings
	});
	return screen;
}

async function openCalculs(): Promise<MathfieldElement> {
	const screen = await render(Calculator);
	await waitFor(() =>
		screen.container.textContent?.includes('Quelle calculatrice') ? true : null
	);
	await userEvent.click(button(screen.container, 'Lycée'));
	await userEvent.click(button(screen.container, 'Calculs'));
	const field = (await waitFor(() => readyField(screen.container))) as MathfieldElement;
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	return field;
}

describe('calc-affichage', () => {
	beforeEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));
	afterEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));

	it('V236 : la virgule entre deux chiffres devient celle de MathLive, le curseur reste au bout', async () => {
		const field = await openCalculs();
		await userEvent.keyboard('0,5+1');
		await vi.waitFor(() => expect(field.value).toBe('0{,}5+1'));
	});

	it('V236 : une virgule tapée au milieu d’un nombre, le curseur reste juste après elle', async () => {
		const field = await openCalculs();
		await userEvent.keyboard('15{ArrowLeft},');
		// La réécriture d'abord, la frappe suivante ensuite (le cas vu à la revue : `1{2,}5`)
		await vi.waitFor(() => expect(field.value).toBe('1{,}5'));
		await userEvent.keyboard('2');
		await vi.waitFor(() => expect(field.value).toBe('1{,}25'));
	});

	it('V236 : une virgule qui n’est pas entre deux chiffres ne change pas', async () => {
		const field = await openCalculs();
		await userEvent.keyboard('0,');
		await vi.waitFor(() => expect(field.value).toBe('0,'));
	});

	it('V354 : ligne tapée et réponse groupées, la ligne reprise et Ans gardent leurs chiffres collés', async () => {
		const field = await openCalculs();
		await userEvent.keyboard('12345*100');
		await vi.waitFor(() => expect(field.value).toMatch(/^12345.*100$/));
		const typed = field.value;
		await userEvent.keyboard('{Enter}');
		const history = await waitFor(() =>
			document.querySelector('[aria-label="Historique des calculs"]')
		);
		// Le HTML relu par le navigateur, comme celui de l'historique
		const written = (latex: string) => {
			const holder = document.createElement('div');
			holder.innerHTML = calculatorMarkup(latex) ?? '';
			return holder.innerHTML;
		};
		await vi.waitFor(() => expect(history.innerHTML).toContain(written('1\\,234\\,500')));
		expect(history.innerHTML).toContain(written(typed.replace('12345', '12\\,345')));

		await userEvent.keyboard('Ans+1{Enter}');
		await vi.waitFor(() => expect(history.innerHTML).toContain(written('1\\,234\\,501')));

		await userEvent.click(button(document.body, 'Reprendre le calcul'));
		await vi.waitFor(() => expect(field.value).toBe(typed));
	});

	it('V237 : la loi d’un tableau dit « −2 » avec le signe moins', async () => {
		const { container } = await mountProbabilites({
			law: 'tableau',
			rows: [
				{ value: '-2', count: '0{,}5' },
				{ value: '3', count: '0{,}5' }
			]
		});
		await userEvent.click(button(container, 'Calculer'));
		await vi.waitFor(() => expect(container.textContent).toContain('X prend les valeurs −2 ; 3'));
	});

	it('V238 : « Loi de X : B(20 ; 0,3) » tient sur une ligne', async () => {
		const { container } = await mountProbabilites({ n: '20', p: '0{,}3' });
		const caption = await waitFor(() => container.querySelector('caption'));
		expect(caption.textContent).toContain('B(20 ; 0,3)');
		const lineHeight = Number.parseFloat(getComputedStyle(caption).lineHeight);
		expect(caption.getBoundingClientRect().height).toBeLessThan(1.5 * lineHeight);
	});
});
