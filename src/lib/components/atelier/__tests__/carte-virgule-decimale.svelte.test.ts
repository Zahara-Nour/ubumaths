/**
 * La virgule décimale tapée dans une carte, quel que soit son type (V360).
 *
 * Signalé par David le 2026-11-29 : `h(x) = 1,4` passe dans la console, `3,5`
 * tapé dans la carte était refusé (« « 3,5 » n'est pas une expression
 * valide »). Le champ de la carte rend une virgule NUE (`3,5`), que la lecture
 * LaTeX prend pour un séparateur ; la console lit son champ en texte, où une
 * virgule entre deux chiffres est décimale (`max(1,2)` y est refusé : « ; »).
 *
 * V360 (2026-12-24) : la correction n'avait couvert que les fonctions et les
 * suites ; `a = 0,5+1` et `y = 0,5x+1` restaient refusés. Un type de carte
 * ajouté doit entrer dans `CARDS`.
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import WithAtelier from './harness/WithAtelier.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import type { ObjectKind } from '#lib/atelier/types.ts';
import { intervalLabelOf } from '#lib/atelier/interval.ts';
import { cardOf } from './harness/function-card';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

type Kind = Exclude<ObjectKind, 'list'>;

/** Chaque type de carte qui a un champ de définition (une liste a le sien, sans formule). */
const CARDS: Record<Kind, { name: string; definition: string }> = {
	value: { name: 'a', definition: '1' },
	function: { name: 'g', definition: 'x' },
	sequence: { name: 'u', definition: 'n' },
	curve: { name: 'c', definition: 'y=x' },
	point: { name: 'P', definition: '(1;2)' }
};

async function typeInCard(kind: Kind, keys: string) {
	const { name, definition } = CARDS[kind];
	const atelier = new Atelier();
	const created = atelier.create({ kind, name, definition }, 'keyboard');
	if (!created.ok) throw new Error(created.message);
	const { container } = await render(WithAtelier, { atelier });
	const card = cardOf(container, name);
	const field = card.querySelector('math-field') as MathfieldElement;
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	field.executeCommand('selectAll');
	await userEvent.keyboard(keys);
	await userEvent.keyboard('{Enter}');
	return { atelier, card, name, before: definition };
}

/** Le refus affiché, vide s'il n'y en a pas (l'alerte d'une suite est toujours là). */
const alertOf = (card: HTMLElement) =>
	[...card.querySelectorAll('[role="alert"]')].map((el) => el.textContent?.trim()).join('');

// =============================================================================
// Cas normal
// =============================================================================

describe('la virgule entre deux chiffres est décimale, comme dans la console', () => {
	it.each<[Kind, string, string]>([
		['value', '0,5+1', '0{,}5+1'],
		['value', '2,5*10^3', '2{,}5\\cdot10^3'],
		['value', '1,5/2', '\\frac{1{,}5}{2}'],
		['value', '0,25/0,5', '\\frac{0{,}25}{0{,}5}'],
		['function', '3,5', '3{,}5'],
		['function', 'x+1,5/x', 'x+\\frac{1{,}5}{x}'],
		['function', '2,5x', '2{,}5x'],
		['sequence', '0,5n', '0{,}5n'],
		['curve', 'y=0,5x+1', 'y=0{,}5x+1'],
		['point', '(1,5;2)', '\\left(1{,}5;2\\right)']
	])('%s : %s', async (kind, keys, stored) => {
		const { atelier, card, name } = await typeInCard(kind, keys);
		await vi.waitFor(() => expect(atelier.get(name)?.definition).toBe(stored));
		expect(atelier.get(name)?.status).toBe('ok');
		expect(alertOf(card)).toBe('');
	});

	it('condition d’une fonction : x pour x > 1,5', async () => {
		const { atelier, card } = await typeInCard('function', 'x pour x>1,5');
		await vi.waitFor(() => expect(intervalLabelOf(atelier.get('g')!)).toBe(']1,5 ; +∞['));
		expect(alertOf(card)).toBe('');
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('ce qui passait reste rangé pareil', () => {
	it.each([
		['0,5', '0,5'],
		['2,5 m', '2{,}5\\unit{m}'],
		['max(1;2)', '\\max\\left(1;2\\right)'],
		['max(1,5;2)', '\\max\\left(1{,}5;2\\right)']
	])('valeur : %s', async (keys, stored) => {
		const { atelier, card } = await typeInCard('value', keys);
		await vi.waitFor(() => expect(atelier.get('a')?.definition).toBe(stored));
		expect(alertOf(card)).toBe('');
	});
});

// =============================================================================
// Refus
// =============================================================================

describe('une virgule qui voudrait séparer est refusée, rien n’est rangé', () => {
	it.each<[Kind, string]>([
		['value', 'max(1,2)'],
		['function', 'max(1,2)'],
		['sequence', 'max(1,2)'],
		['curve', 'y=max(1,2)']
	])('%s : %s demande « ; »', async (kind, keys) => {
		const { atelier, card, name, before } = await typeInCard(kind, keys);
		await vi.waitFor(() =>
			expect(alertOf(card)).toBe('Sépare les valeurs avec « ; » : max(1 ; 2)')
		);
		expect(atelier.get(name)?.definition).toBe(before);
		// Lisible en entier : sous le champ, sans déborder de la carte (vu à l'écran, V360)
		const refusal = card.querySelector('.refus')!.getBoundingClientRect();
		const field = card.querySelector('math-field')!.getBoundingClientRect();
		expect(refusal.top).toBeGreaterThanOrEqual(field.bottom);
		expect(refusal.right).toBeLessThanOrEqual(card.getBoundingClientRect().right);
	});

	it('valeur : 1,2,3, redit comme tapé', async () => {
		const { atelier, card } = await typeInCard('value', '1,2,3');
		await vi.waitFor(() => expect(alertOf(card)).toContain('« 1,2,3 »'));
		expect(atelier.get('a')?.definition).toBe('1');
	});
});
