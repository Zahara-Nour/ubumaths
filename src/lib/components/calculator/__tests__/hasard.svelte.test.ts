/**
 * K4 du chantier calculatrice : l'application Hasard à l'écran.
 *
 * K4-N1 tirer une fois (dé, pièce, entre a et b) ; simuler 1 000 lancers →
 * tableau total 1000, graphique de la fréquence d'une issue ; K4-N2 urne ;
 * K4-L1 borne ; K4-E1 refus d'une phrase, aucune probabilité théorique ;
 * réglages rouverts tels quels (page publique) ; dans une question, Hasard
 * seule s'ouvre directement.
 */

import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import Calculator from '../Calculator.svelte';
import QuestionCard from '#lib/components/questions/QuestionCard.svelte';
import { CALCULATOR_STORAGE_KEY } from '#lib/calculator/storage.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// Masquée en production (Q2) : ouverte ici

// Fonctions
function button(root: ParentNode, name: string): HTMLButtonElement {
	const found = [...root.querySelectorAll('button')].find((element) =>
		element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

function input(root: ParentNode, label: string): HTMLInputElement {
	const found = root.querySelector<HTMLInputElement>(`input[aria-label="${label}"]`);
	if (!found) throw new Error(`pas de champ « ${label} »`);
	return found;
}

async function waitFor<T>(read: () => T | null | undefined | false): Promise<T> {
	for (let i = 0; i < 150; i++) {
		const value = read();
		if (value !== null && value !== undefined && value !== false) return value;
		await new Promise((resolve) => setTimeout(resolve, 20));
	}
	throw new Error('attente trop longue');
}

function rows(root: ParentNode): string[][] {
	return [...root.querySelectorAll('tbody tr')].map((row) =>
		[...row.querySelectorAll('th, td')].map(
			(cell) => cell.textContent?.replace(/\s+/g, ' ').trim() ?? ''
		)
	);
}

async function openHasard(): Promise<{ container: HTMLElement; unmount: () => Promise<void> }> {
	const screen = await render(Calculator);
	await waitFor(() => screen.container.textContent?.includes('Quelle calculatrice'));
	await userEvent.click(button(screen.container, 'Collège'));
	await userEvent.click(button(screen.container, 'Hasard'));
	await waitFor(() => screen.container.querySelector('[data-testid="hasard"]'));
	return { container: screen.container, unmount: screen.unmount };
}

function question(): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-hasard',
			title: 'Hasard',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [
				{
					statement: templateMarkdown('Lance un dé 1000 fois. Fréquence du 6 : $f=?$.'),
					blanks: [{ expectedAnswer: '0,17' }]
				}
			],
			options: { calculator: { preset: 'college', apps: ['hasard'] } },
			grades: ['3'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

describe('Hasard, page publique', () => {
	beforeEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));
	afterEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));

	it('la tuile Hasard est prête au collège', async () => {
		const screen = await render(Calculator);
		await waitFor(() => screen.container.textContent?.includes('Quelle calculatrice'));
		await userEvent.click(button(screen.container, 'Collège'));
		const tiles = await waitFor(() =>
			screen.container.querySelector<HTMLElement>('ul[aria-label="Applications"]')
		);
		expect(button(tiles, 'Hasard').disabled).toBe(false);
		await screen.unmount();
	});

	it('K4-N1 : dé, pièce, entier entre a et b ; a > b refusé', async () => {
		const { container, unmount } = await openHasard();

		await userEvent.click(button(container, 'Lancer un dé'));
		const draws = await waitFor(() => container.querySelector('ol[aria-label="Tirages"]'));
		expect(draws.querySelector('li')?.textContent).toMatch(/^\s*[1-6]\s*dé\s*$/);

		await userEvent.click(button(container, 'Lancer une pièce'));
		expect(draws.querySelector('li')?.textContent).toMatch(/^\s*(Pile|Face)\s*pièce\s*$/);

		await userEvent.fill(input(container, 'Plus petit entier'), '10');
		await userEvent.fill(input(container, 'Plus grand entier'), '12');
		await userEvent.click(button(container, 'Tirer'));
		expect(draws.querySelector('li')?.textContent).toMatch(/^\s*1[0-2]\s*entre 10 et 12\s*$/);
		expect(draws.querySelectorAll('li')).toHaveLength(3);

		await userEvent.fill(input(container, 'Plus petit entier'), '13');
		await userEvent.click(button(container, 'Tirer'));
		expect(container.querySelector('[role="alert"]')?.textContent).toBe(
			'Le premier nombre doit être plus petit que le second.'
		);
		await unmount();
	});

	it('V354 : un tirage de plus de 4 chiffres est groupé', async () => {
		const { container, unmount } = await openHasard();
		await userEvent.fill(input(container, 'Plus petit entier'), '250000');
		await userEvent.fill(input(container, 'Plus grand entier'), '250000');
		await userEvent.click(button(container, 'Tirer'));
		const draws = await waitFor(() => container.querySelector('ol[aria-label="Tirages"]'));
		expect(draws.querySelector('li')?.textContent).toMatch(
			/^\s*250\u202f000\s*entre 250\u202f000 et 250\u202f000\s*$/
		);
		await unmount();
	});

	it('K4-N1 : 1000 lancers de dé → tableau total 1000, graphique de la fréquence', async () => {
		const { container, unmount } = await openHasard();
		await userEvent.click(button(container, 'Simuler'));
		const table = await waitFor(() => container.querySelector('table'));

		expect(table.querySelector('caption')?.textContent?.trim()).toBe('1000 lancers d’un dé');
		const shown = rows(table);
		expect(shown.map((row) => row[0])).toEqual(['1', '2', '3', '4', '5', '6']);
		expect(shown.reduce((sum, row) => sum + Number(row[1]), 0)).toBe(1000);
		expect(
			[...(table.querySelectorAll('tfoot th, tfoot td') ?? [])].map((cell) =>
				cell.textContent?.trim()
			)
		).toEqual(['Total', '1000', '1']);

		// Le graphique suit la première issue ; toucher « 6 » le fait suivre
		await waitFor(() => container.querySelector('svg'));
		expect(container.textContent).toContain('Fréquence de « 1 »');
		await userEvent.click(button(table, '6'));
		await waitFor(() => container.textContent?.includes('Fréquence de « 6 »'));
		expect(button(table, '6').getAttribute('aria-pressed')).toBe('true');

		// Aucune probabilité théorique (décision 17)
		expect(container.textContent).not.toMatch(/probabilit|1\/6|espérance/i);
		await unmount();
	});

	it('K4-N2 et réouverture : urne 3 rouges, 2 bleues, 100 tirages ; réglages gardés', async () => {
		const first = await openHasard();
		await userEvent.click(button(first.container, 'Une urne'));
		await userEvent.click(button(first.container, '100'));
		await userEvent.click(button(first.container, 'Simuler'));
		const table = await waitFor(() => first.container.querySelector('table'));
		expect(table.querySelector('caption')?.textContent?.trim()).toBe(
			'100 tirages avec remise dans l’urne'
		);
		expect(rows(table).map((row) => row[0])).toEqual(['rouge', 'bleue']);
		await first.unmount();

		// Rouvrir la page : Hasard, l'urne et 100 répétitions sont toujours là
		const second = await render(Calculator);
		await waitFor(() => second.container.querySelector('[data-testid="hasard"]'));
		expect(button(second.container, 'Une urne').getAttribute('aria-pressed')).toBe('true');
		expect(input(second.container, 'Nombre de répétitions').value).toBe('100');
		expect(input(second.container, 'Couleur 1').value).toBe('rouge');
		await second.unmount();
	});

	it('K4-L1 et K4-E1 : borne dite, urne vide refusée', async () => {
		const { container, unmount } = await openHasard();
		await userEvent.fill(input(container, 'Nombre de répétitions'), '100001');
		await userEvent.click(button(container, 'Simuler'));
		expect(container.querySelector('[role="alert"]')?.textContent).toBe(
			'Au plus 100 000 répétitions.'
		);
		expect(container.querySelector('table')).toBeNull();

		await userEvent.fill(input(container, 'Nombre de répétitions'), '10');
		await userEvent.click(button(container, 'Une urne'));
		await userEvent.fill(input(container, 'Nombre de boules rouge'), '0');
		await userEvent.fill(input(container, 'Nombre de boules bleue'), '0');
		await userEvent.click(button(container, 'Simuler'));
		expect(container.querySelector('[role="alert"]')?.textContent).toBe(
			'L’urne est vide : mets-y au moins une boule.'
		);
		await unmount();
	});
});

describe('Hasard dans une question', () => {
	afterEach(() => {
		document.body.classList.remove('calculatrice-panneau', 'calculatrice-barre');
	});

	it('Hasard seule : ouverte directement, simulation faite', async () => {
		const { container } = await render(QuestionCard, {
			instance: question(),
			interactive: true,
			showCalculator: true
		});
		const open = await waitFor(() =>
			container.querySelector<HTMLButtonElement>('[data-testid="calculator-button"]')
		);
		await userEvent.click(open);
		const panel = await waitFor(() =>
			document.querySelector<HTMLElement>(
				'[data-testid="calculatrice-question"] [data-testid="hasard"]'
			)
		);
		await userEvent.click(button(panel, 'Simuler'));
		const table = await waitFor(() => panel.querySelector('table'));
		expect(rows(table)).toHaveLength(6);
	});
});
