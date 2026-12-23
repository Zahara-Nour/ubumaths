/**
 * Un exposant tapé au clavier de l'ordinateur dans une CARTE de l'atelier (V359).
 *
 * Même défaut et même règle que la console et la calculatrice (V357, David,
 * 2026-12-23) : `x^12` s'affichait « x¹2 ». Un nombre reste en haut en entier,
 * ce qui suit redescend seul ; un exposant avec une lettre se quitte par →.
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import WithAtelier from './harness/WithAtelier.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { intervalLabelOf } from '#lib/atelier/interval.ts';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

type Created = Parameters<Atelier['create']>[0];

async function openCard(created: Created) {
	const atelier = new Atelier();
	atelier.create(created, 'keyboard');
	const { container } = await render(WithAtelier, { atelier });
	const card = [...container.querySelectorAll('.objet')].find(
		(el) => el.querySelector('.nom')?.textContent?.trim() === created.name
	);
	const field = card?.querySelector('math-field') as MathfieldElement | null | undefined;
	if (!field) throw new Error(`pas de champ pour ${created.name}`);
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	field.executeCommand('selectAll');
	return { atelier, field };
}

const openFunction = () => openCard({ kind: 'function', name: 'f', definition: 'x' });

// =============================================================================
// Tests
// =============================================================================

describe('un nombre reste en haut, la suite redescend (V359)', () => {
	it.each([
		['x^12', 'x^{12}'],
		['x^12+1', 'x^{12}+1'],
		['x^-12+1', 'x^{-12}+1'],
		['x^0,5+1', 'x^{0,5}+1'],
		['x^10/4', '\\frac{x^{10}}{4}'],
		['(x^10+1)*3', '\\left(x^{10}+1\\right)\\cdot3']
	])('%s', async (keys, latex) => {
		const { field } = await openFunction();
		await userEvent.keyboard(keys);
		expect(field.value).toBe(latex);
	});

	it('x^12 puis Entrée : x puissance 12 est rangé', async () => {
		const { atelier, field } = await openFunction();
		await userEvent.keyboard('x^12{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toMatch(/^x\^[{(]?12[})]?$/));
		expect(field.value).toBe('x^{12}');
	});

	it('9^0,5+1 dans la carte d’une fonction : la virgule est décimale', async () => {
		const { atelier } = await openFunction();
		await userEvent.keyboard('9^0,5+1{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toBe('9^{0{,}5}+1'));
		expect(atelier.get('f')?.error).toBeUndefined();
	});

	it('« x^12 sur [0;1] » : l’espace redescend, « sur » devient un mot', async () => {
		const { atelier, field } = await openFunction();
		await userEvent.keyboard('x^12 sur [[0;1]{Enter}');
		expect(field.value).toBe('x^{12}\\text{ sur }[0;1]');
		await vi.waitFor(() => expect(intervalLabelOf(atelier.get('f')!)).toBe('[0 ; 1]'));
	});

	it('carte d’une valeur : 2^20+1', async () => {
		const { field } = await openCard({ kind: 'value', name: 'a', definition: '1' });
		await userEvent.keyboard('2^20+1');
		expect(field.value).toBe('2^{20}+1');
	});
});

describe('ce qui marchait ne change pas', () => {
	it.each([
		['x^2+1', 'x^2+1'],
		['3x^2-2x', '3x^2-2x'],
		['e^2x', 'e^2x'],
		['x^n+1', 'x^{n+1}'],
		['x^2{ArrowRight}+1', 'x^2+1']
	])('%s', async (keys, latex) => {
		const { field } = await openFunction();
		await userEvent.keyboard(keys);
		expect(field.value).toBe(latex);
	});
});
