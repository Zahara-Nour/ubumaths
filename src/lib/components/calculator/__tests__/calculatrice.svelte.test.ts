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

/**
 * Le champ, une fois ses écoutes posées (`NaturalField` vide son menu au même
 * moment) : taper plus tôt se perd (course vue à K9a). Et une fois le VRAI focus
 * arrivé : MathLive le pose 60 ms après `focus()`, mais `hasFocus()` dit oui tout
 * de suite et un clic n'y change rien ; Entrée tapée avant part dans la page (L266).
 */
function readyField(container: HTMLElement): MathfieldElement | null {
	const field = container.querySelector<MathfieldElement>('math-field');
	return field !== null && field.menuItems.length === 0 && document.activeElement === field
		? field
		: null;
}

/**
 * Attente large (10 s) : une CI chargée met plus de 2 s à poser le champ ou la
 * question « Remplacer f ? » (K7-N3 rouge au hasard, L206) ; un poste, quelques ms.
 */
async function waitFor<T>(read: () => T | null | undefined): Promise<T> {
	for (let i = 0; i < 500; i++) {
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
		// Toutes les applications sont prêtes depuis Suites (K10a)
		expect(button(tiles as HTMLElement, 'Calculs').disabled).toBe(false);
		expect(button(tiles as HTMLElement, 'Résoudre').disabled).toBe(false);
		expect(button(tiles as HTMLElement, 'Suites').disabled).toBe(false);
		expect(tiles.textContent).not.toContain('Bientôt');
		expect(tiles.textContent).toContain('Probabilités');
		expect(tiles.textContent).not.toContain('Hasard');

		await userEvent.click(button(tiles as HTMLElement, 'Calculs'));
		await waitFor(() => readyField(first.container));
		await first.unmount();

		// Rouvrir : même préréglage, même application, sans redemander
		const second = await render(Calculator);
		await waitFor(() => readyField(second.container));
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
		const field = (await waitFor(() => readyField(screen.container))) as MathfieldElement;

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
		const field = (await waitFor(() => readyField(screen.container))) as MathfieldElement;

		await userEvent.click(field);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		await userEvent.keyboard('*3{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		// Le refus est dans l'historique, la ligne reste à corriger
		expect(history.querySelectorAll('li')).toHaveLength(1);
		expect(field.value.replace(/\s/g, '')).toMatch(/^\\(?:cdot|times)3$/);

		// Une ligne acceptée vide le champ
		field.value = '2+3';
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(history.querySelectorAll('li')).toHaveLength(2));
		expect(field.value).toBe('');
		await screen.unmount();
	});

	it('K7 : un nom gardé paraît dans « Mémoire », s’insère, s’efface, et rouvre avec la page', async () => {
		const first = await render(Calculator);
		await waitFor(() =>
			first.container.textContent?.includes('Quelle calculatrice') ? true : null
		);
		await userEvent.click(button(first.container, 'Lycée'));
		await userEvent.click(button(first.container, 'Calculs'));
		const field = (await waitFor(() => readyField(first.container))) as MathfieldElement;

		field.value = 'a=5';
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		const band = await waitFor(() => first.container.querySelector('[aria-label="Mémoire"]'));
		expect(band.querySelectorAll('.calculatrice-nom')).toHaveLength(1);
		expect(first.container.textContent).toContain('Gardé dans la mémoire.');
		expect(field.value).toBe('');

		// Toucher le nom l'insère dans la saisie
		await userEvent.click(button(band as HTMLElement, 'Insérer a'));
		expect(field.value.replace(/\s/g, '')).toBe('a');
		await first.unmount();

		// Rouvrir : le nom est là, et il calcule
		const second = await render(Calculator);
		const again = (await waitFor(() => readyField(second.container))) as MathfieldElement;
		const reopened = await waitFor(() => second.container.querySelector('[aria-label="Mémoire"]'));
		expect(reopened.textContent).toContain('a');

		// ✕ l'efface, et la page rouverte ne l'a plus
		const remove = reopened.querySelector<HTMLButtonElement>('button[aria-label="Effacer a"]');
		if (remove === null) throw new Error('pas de ✕');
		await userEvent.click(remove);
		await waitFor(() =>
			second.container.querySelector('[aria-label="Mémoire"]') === null ? true : null
		);
		const stored = JSON.parse(localStorage.getItem(CALCULATOR_STORAGE_KEY) ?? '{}') as {
			calculators: { lycee: { names?: string[] } };
		};
		expect(stored.calculators.lycee.names).toEqual([]);
		expect(again).toBeTruthy();
		await second.unmount();
	});

	it('K7-N3 (décision 32) : f(x) = … sur f demande « Remplacer f » ou « Annuler »', async () => {
		const screen = await render(Calculator);
		await waitFor(() =>
			screen.container.textContent?.includes('Quelle calculatrice') ? true : null
		);
		await userEvent.click(button(screen.container, 'Collège'));
		await userEvent.click(button(screen.container, 'Calculs'));
		const field = (await waitFor(() => readyField(screen.container))) as MathfieldElement;

		field.value = 'f(x)=2x+3';
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		expect(history.querySelectorAll('li')).toHaveLength(1);

		// Annuler : rien ne change, la ligne reste à corriger (tapée : le champ la lie)
		await userEvent.click(field);
		await userEvent.keyboard('f(x)=0{Enter}');
		const question = await waitFor(() =>
			screen.container.querySelector('[aria-label="Remplacer f ?"]')
		);
		expect(question.textContent).toContain('est déjà définie');
		expect(history.querySelectorAll('li')).toHaveLength(1);
		await userEvent.click(button(question as HTMLElement, 'Annuler'));
		await vi.waitFor(
			() => expect(screen.container.querySelector('[aria-label="Remplacer f ?"]')).toBeNull(),
			{ timeout: 10_000 }
		);
		expect(field.value.replace(/\s|\\left|\\right/g, '')).toBe('f(x)=0');

		// Le champ corrigé pendant la question : elle se ferme (elle ne vaut que pour sa ligne)
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		await waitFor(() => screen.container.querySelector('[aria-label="Remplacer f ?"]'));
		await userEvent.click(field);
		await userEvent.keyboard('{Backspace}');
		await vi.waitFor(
			() => expect(screen.container.querySelector('[aria-label="Remplacer f ?"]')).toBeNull(),
			{ timeout: 10_000 }
		);
		await userEvent.keyboard('0');

		// Remplacer f : la ligne est écrite, f vaut 0
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		const again = await waitFor(() =>
			screen.container.querySelector('[aria-label="Remplacer f ?"]')
		);
		await userEvent.click(button(again as HTMLElement, 'Remplacer f'));
		await vi.waitFor(() => expect(history.querySelectorAll('li')).toHaveLength(2), {
			timeout: 10_000
		});
		expect(history.textContent).toContain('Remplacé dans la mémoire.');
		expect(field.value).toBe('');

		field.value = 'f(1)';
		await userEvent.click(field);
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(history.querySelectorAll('li')).toHaveLength(3), {
			timeout: 10_000
		});
		expect(history.lastElementChild?.textContent).toMatch(/0\s*$/);
		await screen.unmount();
	});
});
