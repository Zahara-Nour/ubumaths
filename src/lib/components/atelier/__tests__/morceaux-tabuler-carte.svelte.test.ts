/**
 * « Tabuler » depuis la carte d'une fonction par morceaux (chantier
 * `morceaux-etude`, PR 1, phase 0 validée par David le 2026-11-29) : le
 * tableau s'écrit comme pour une autre fonction, chaque image dans son morceau.
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import AtelierContainer from '../AtelierContainer.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { chooseCardAction } from './harness/function-card';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

function field(dialog: HTMLElement, label: string): HTMLInputElement {
	const input = dialog.querySelector(`form.tabuler input[aria-label^="${label}"]`);
	if (!input) throw new Error(`pas de champ ${label}`);
	return input as HTMLInputElement;
}

function shown(atelier: Atelier, column: number, row: number): string {
	const v = atelier.cellValue(column, row);
	return v.kind === 'number' ? v.shown : v.kind;
}

// =============================================================================
// Cas normal
// =============================================================================

describe('Tabuler une fonction par morceaux depuis sa carte', () => {
	it('le tableau s’écrit, chaque image dans son morceau', async () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x pour x < 0, x^2 sinon' }, 'text');
		const { container } = await render(AtelierContainer, { atelier, ephemeral: true });
		await chooseCardAction(container, 'f', 'Tabuler');
		const dialog = await vi.waitFor(() => {
			const found = document.querySelector<HTMLElement>('[role="dialog"]:has(form.tabuler)');
			expect(found).toBeTruthy();
			return found!;
		});

		await userEvent.fill(field(dialog, 'Début'), '-2');
		await userEvent.fill(field(dialog, 'Fin'), '2');
		await userEvent.fill(field(dialog, 'Pas'), '1');
		await userEvent.click(dialog.querySelector('form.tabuler button[type="submit"]')!);

		await vi.waitFor(() => expect(atelier.cell(1, 1)).toBe('=f(A1)'));
		expect([1, 2, 3, 4, 5].map((row) => shown(atelier, 1, row))).toEqual([
			'-2',
			'-1',
			'0',
			'1',
			'4'
		]);
	});
});
