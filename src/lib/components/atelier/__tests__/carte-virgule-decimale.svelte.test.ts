/**
 * La virgule décimale tapée dans la carte d'une fonction (ou d'une suite).
 *
 * Signalé par David le 2026-11-29 : `h(x) = 1,4` passe dans la console, `3,5`
 * tapé dans la carte était refusé (« « 3,5 » n'est pas une expression
 * valide »). Le champ de la carte rend une virgule NUE (`3,5`), que la lecture
 * LaTeX prend pour un séparateur ; la console lit son champ en texte, où une
 * virgule entre deux chiffres est décimale (`max(1,2)` y est refusé : « ; »).
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import WithAtelier from './harness/WithAtelier.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { intervalLabelOf } from '#lib/atelier/interval.ts';
import { cardOf } from './harness/function-card';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

async function typeInCard(kind: 'function' | 'sequence', name: string, keys: string) {
	const atelier = new Atelier();
	atelier.create(
		kind === 'function' ? { kind, name, definition: 'x' } : { kind, name, definition: 'n' },
		'keyboard'
	);
	const { container } = await render(WithAtelier, { atelier });
	const card = cardOf(container, name);
	const field = card.querySelector('math-field') as MathfieldElement;
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	field.executeCommand('selectAll');
	await userEvent.keyboard(keys);
	await userEvent.keyboard('{Enter}');
	return { atelier, card };
}

// =============================================================================
// Cas normal
// =============================================================================

describe('la virgule entre deux chiffres est décimale, comme dans la console', () => {
	it.each([
		['3,5', '3{,}5'],
		['2,5x', '2{,}5x']
	])('fonction : %s', async (keys, stored) => {
		const { atelier, card } = await typeInCard('function', 'g', keys);
		await vi.waitFor(() => expect(atelier.get('g')?.definition).toBe(stored));
		expect(card.querySelector('[role="alert"]')).toBeNull();
	});

	it('condition d’une fonction : x pour x > 1,5', async () => {
		const { atelier, card } = await typeInCard('function', 'g', 'x pour x>1,5');
		// (le libellé écrit `]1.5 ; +∞[`, depuis la console aussi : défaut d'affichage à part)
		await vi.waitFor(() =>
			expect(intervalLabelOf(atelier.get('g')!)).toMatch(/^\]1[.,]5 ; \+∞\[$/)
		);
		expect(card.querySelector('[role="alert"]')).toBeNull();
	});

	it('suite : u(n) = 0,5n', async () => {
		const { atelier, card } = await typeInCard('sequence', 'u', '0,5n');
		await vi.waitFor(() => expect(atelier.get('u')?.definition).toBe('0{,}5n'));
		// L'alerte de la carte d'une suite est toujours là, vide sans refus
		expect(card.querySelector('[role="alert"]')?.textContent ?? '').toBe('');
	});
});
