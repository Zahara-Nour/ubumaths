/**
 * Un exposant tapé au clavier de l'ordinateur, dans le VRAI champ (V357).
 *
 * MathLive (`smartSuperscript`) sortait de l'exposant après un seul chiffre :
 * `2^20` s'affichait « 2²0 ». Règle de David (2026-12-23) : un nombre reste en
 * haut en entier (signe et virgule compris), ce qui suit redescend seul ; un
 * exposant avec une lettre se quitte par →.
 */

import { beforeAll, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { commandCatalog } from '#lib/atelier/commands.ts';
import { commandWords, type CommandWord } from '#lib/atelier/natural-input.ts';
import NaturalField from '../NaturalField.svelte';

// =============================================================================
// Décor
// =============================================================================

let words: CommandWord[];

beforeAll(() => {
	words = [...commandWords(commandCatalog(new WebReplEngine()))];
});

async function openField(history: string[] = []) {
	const submitted: string[] = [];
	const { container, component } = await render(NaturalField, {
		words,
		history: () => history,
		onsubmit: (latex: string) => void submitted.push(latex)
	});
	const field = container.querySelector('math-field') as MathfieldElement;
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	return { field, component, submitted };
}

async function typed(keys: string): Promise<string> {
	const { field } = await openField();
	await userEvent.keyboard(keys);
	return field.value;
}

// =============================================================================
// Tests
// =============================================================================

describe('un nombre reste en haut, la suite redescend (V357)', () => {
	it.each([
		['2^20', '2^{20}'],
		['2^20+1', '2^{20}+1'],
		['2^100-1', '2^{100}-1'],
		['2^-3+1', '2^{-3}+1'],
		['2^-12=4', '2^{-12}=4'],
		['2^0,5+1', '2^{0{,}5}+1'],
		['2^0,25*3', '2^{0{,}25}\\times3'],
		['10^12*3', '10^{12}\\times3'],
		['2^10/4', '\\frac{2^{10}}{4}'],
		['2^10x', '2^{10}x'],
		['(2^10+1)*3', '\\left(2^{10}+1\\right)\\times3'],
		// Comme `e^2x` : la lettre redescend, signe ou pas
		['e^-2x', 'e^{-2}x'],
		['u_1{ArrowRight}^20+1', 'u_1^{20}+1']
	])('%s', async (keys, latex) => {
		expect(await typed(keys)).toBe(latex);
	});
});

describe('claviers français', () => {
	it('`]` par AltGr sous Windows (Ctrl + Alt) sort de l’exposant', async () => {
		const { field } = await openField();
		await userEvent.keyboard('10^3');
		field.dispatchEvent(
			new KeyboardEvent('keydown', { key: ']', ctrlKey: true, altKey: true, bubbles: true })
		);
		expect(field.position).toBe(field.lastOffset);
	});

	it('`^` touche morte : « ^2 » écrit d’un coup, puis 0 et +', async () => {
		const { field } = await openField();
		await userEvent.keyboard('2');
		field.executeCommand(['typedText', '^2'] as never);
		await userEvent.keyboard('0+1');
		expect(field.value).toBe('2^{20}+1');
	});
});

describe('ce qui marchait ne change pas', () => {
	it.each([
		['x^2+1', 'x^2+1'],
		['x^2=4', 'x^2=4'],
		['3^2/4', '\\frac{3^2}{4}'],
		['3^2*5', '3^2\\times5'],
		['e^2x', 'e^2x'],
		['(x^2+1)(x-1)', '\\left(x^2+1\\right)\\left(x-1\\right)'],
		['x^n+1', 'x^{n+1}'],
		['x^2{ArrowRight}+1', 'x^2+1']
	])('%s', async (keys, latex) => {
		expect(await typed(keys)).toBe(latex);
	});

	it('Entrée après une unité au carré : la même ligne qu’avec une espace', async () => {
		const { submitted } = await openField();
		await userEvent.keyboard('5 m^2{Enter}');
		expect(submitted).toEqual(['5\\,m^2']);
	});

	it('↑ au bout d’un exposant rappelle la saisie précédente', async () => {
		const { field } = await openField(['7+8']);
		await userEvent.keyboard('x^2{ArrowUp}');
		expect(field.value).toBe('7+8');
	});

	it('la borne d’une somme garde ce qu’on y tape', async () => {
		const { field } = await openField();
		field.value = '\\sum_{k=1}^{20}k';
		field.position = 7;
		await userEvent.keyboard('+1');
		expect(field.value).toBe('\\sum_{k=1}^{20+1}k');
	});
});

describe('les touches dessinées de la calculatrice', () => {
	const insert = (latex: string) => ({ kind: 'insert', latex }) as const;

	it('▢^▢ puis 2, 0, + : tout reste en haut, comme avant', async () => {
		const { field, component } = await openField();
		for (const latex of ['2', '#@^{#?}', '2', '0', '+']) component.press(insert(latex));
		expect(field.value).toBe('2^{20+}');
	});

	it('2^20 tapé au clavier puis la touche + : redescend', async () => {
		const { field, component } = await openField();
		await userEvent.keyboard('2^20');
		component.press(insert('+'));
		component.press(insert('1'));
		expect(field.value).toBe('2^{20}+1');
	});
});
