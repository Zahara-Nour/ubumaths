/**
 * K1-N1 et K1-L3 du chantier calculatrice : la première ouverture demande
 * Collège ou Lycée, puis l'accueil à tuiles ; elle rouvre là où on l'a
 * laissée ; une ligne de Calculs s'affiche ; « Tout effacer » vide.
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import Calculator from '../Calculator.svelte';
import { CALCULATOR_STORAGE_KEY } from '#lib/calculator/storage.ts';

function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

async function waitFor<T>(read: () => T | null | undefined): Promise<T> {
	for (let i = 0; i < 100; i++) {
		const value = read();
		if (value !== null && value !== undefined) return value;
		await new Promise((resolve) => setTimeout(resolve, 20));
	}
	throw new Error('attente trop longue');
}

describe('la calculatrice de la page publique', () => {
	beforeEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));
	afterEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));

	it('K1-N1 : choix Collège / Lycée, accueil, réouverture au même endroit', async () => {
		const first = await render(Calculator);
		await waitFor(() =>
			first.container.textContent?.includes('Quelle calculatrice') ? true : null
		);

		await userEvent.click(button(first.container, 'Lycée'));
		const tiles = await waitFor(() =>
			first.container.querySelector('ul[aria-label="Applications"]')
		);
		// Calculs seule est prête (K1) ; les autres annoncent leur arrivée
		expect(button(tiles as HTMLElement, 'Calculs').disabled).toBe(false);
		expect(button(tiles as HTMLElement, 'Résoudre').disabled).toBe(true);
		expect(tiles.textContent).toContain('Probabilités');
		expect(tiles.textContent).not.toContain('Hasard');

		await userEvent.click(button(tiles as HTMLElement, 'Calculs'));
		await waitFor(() => first.container.querySelector('math-field'));
		await first.unmount();

		// Rouvrir : même préréglage, même application, sans redemander
		const second = await render(Calculator);
		await waitFor(() => second.container.querySelector('math-field'));
		expect(second.container.textContent).not.toContain('Quelle calculatrice');
		expect(button(second.container, 'Lycée').getAttribute('aria-pressed')).toBe('true');
		// Le lycée démarre en radians
		expect(button(second.container, 'RAD')).toBeTruthy();
		await second.unmount();
	});

	it('une ligne validée s’affiche, et « Tout effacer » vide l’historique', async () => {
		const screen = await render(Calculator);
		await waitFor(() =>
			screen.container.textContent?.includes('Quelle calculatrice') ? true : null
		);
		await userEvent.click(button(screen.container, 'Collège'));
		await userEvent.click(button(screen.container, 'Calculs'));
		const field = (await waitFor(() =>
			screen.container.querySelector('math-field')
		)) as MathfieldElement;

		await userEvent.click(field);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		await userEvent.keyboard('2+3{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		expect(history.querySelectorAll('li')).toHaveLength(1);
		// Collège : pas d'étiquette DEG / RAD (degrés toujours)
		expect(screen.container.textContent).not.toContain('RAD');

		await userEvent.click(button(screen.container, 'Tout effacer'));
		await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]') === null
				? true
				: null
		);
		const stored = JSON.parse(localStorage.getItem(CALCULATOR_STORAGE_KEY) ?? '{}') as {
			calculators: { college: { lines: unknown[] } };
		};
		expect(stored.calculators.college.lines).toEqual([]);
		await screen.unmount();
	});

	it('Q11 : après un refus, la saisie reste dans le champ', async () => {
		const screen = await render(Calculator);
		await waitFor(() =>
			screen.container.textContent?.includes('Quelle calculatrice') ? true : null
		);
		await userEvent.click(button(screen.container, 'Collège'));
		await userEvent.click(button(screen.container, 'Calculs'));
		const field = (await waitFor(() =>
			screen.container.querySelector('math-field')
		)) as MathfieldElement;

		await userEvent.click(field);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		await userEvent.keyboard('+3{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		// Le refus est dans l'historique, la ligne reste à corriger
		expect(history.querySelectorAll('li')).toHaveLength(1);
		expect(field.value.replace(/\s/g, '')).toBe('+3');

		// Une ligne acceptée vide le champ
		field.value = '2+3';
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(history.querySelectorAll('li')).toHaveLength(2));
		expect(field.value).toBe('');
		await screen.unmount();
	});
});
