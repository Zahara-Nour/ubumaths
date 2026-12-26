/**
 * K12a du chantier calculatrice : l'écran de Probabilités — la loi des cases
 * (E, V, σ, réponse et seuil à 7 chiffres, tableau du registre), le choix de la
 * loi, la case marquée, la copie dans une question.
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import ProbabilitesApp from '../ProbabilitesApp.svelte';
import { createCalculsEngine } from '#lib/calculator/calculs.ts';
import { createNameMemory } from '#lib/calculator/names.ts';
import { DEFAULT_PROBABILITES, type ProbabilitesSettings } from '#lib/calculator/probabilites.ts';

const engine = createCalculsEngine();

function button(container: HTMLElement, name: RegExp): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		name.test(element.getAttribute('aria-label') ?? element.textContent?.trim() ?? '')
	);
	if (!found) throw new Error(`pas de bouton ${name}`);
	return found;
}

async function mount(start: Partial<ProbabilitesSettings>, oncopy?: (latex: string) => void) {
	const onsettings = vi.fn(async (next: ProbabilitesSettings) => {
		await screen.rerender({ settings: next });
	});
	const screen = await render(ProbabilitesApp, {
		engine,
		preset: 'lycee',
		memory: createNameMemory(),
		angleUnit: 'rad',
		settings: { ...DEFAULT_PROBABILITES, ...start },
		onsettings,
		...(oncopy !== undefined && { oncopy })
	});
	return { ...screen, onsettings };
}

describe('Probabilités', () => {
	it('sans n ni p : la phrase qui dit quoi toucher', async () => {
		const { container } = await mount({});
		expect(container.textContent).toContain('Touche n puis p');
	});

	it('B(10 ; 0,3), une question et un seuil : à 7 chiffres, et le tableau', async () => {
		const { container } = await mount({
			n: '10',
			p: '0{,}3',
			question: 'P(X\\le4)',
			threshold: '0{,}95'
		});
		expect(container.textContent).toContain('X suit B(10 ; 0,3)');
		expect(container.textContent).toContain('σ(X) ≈ 1,449\u202f138');
		expect(container.textContent).toContain('P(X ⩽ 4) ≈ 0,849\u202f731\u202f7');
		expect(container.textContent).toContain('k = 5 (P(X ⩽ 5) ≈ 0,952\u202f651\u202f0)');
		// Le tableau du registre, sans ses lignes arrondies répétées
		expect(container.querySelector('table')).not.toBeNull();
		expect(container.textContent).not.toContain('0,850');
	});

	it('Géométrique : la case n disparaît, la loi change', async () => {
		const { container, onsettings } = await mount({ n: '10', p: '0{,}2' });
		await userEvent.click(button(container, /^Géométrique$/));
		expect(onsettings).toHaveBeenCalledWith(expect.objectContaining({ law: 'geometrique' }));
		expect(container.textContent).toContain('X suit G(0,2)');
		expect(() => button(container, /^n :/)).toThrow();
	});

	it('une case refusée est marquée, la phrase du registre dite', async () => {
		const { container } = await mount({ n: '10', p: '1{,}2' });
		expect(container.textContent).toContain('p : B(n ; p) : p est un nombre entre 0 et 1');
		expect(button(container, /^p :/).getAttribute('aria-invalid')).toBe('true');
	});

	it('dans une question, la réponse se copie', async () => {
		const oncopy = vi.fn();
		const { container } = await mount({ n: '10', p: '0{,}3', question: 'P(X\\le4)' }, oncopy);
		await userEvent.click(button(container, /^Copier la probabilité/));
		expect(oncopy).toHaveBeenCalledWith('0{,}8497317');
	});

	it('K12b — Tableau : la grille, puis Calculer donne E, V, σ, copiables', async () => {
		const oncopy = vi.fn();
		const rows = [
			{ value: '1', count: '0{,}2' },
			{ value: '2', count: '0{,}5' },
			{ value: '3', count: '0{,}3' }
		];
		const { container } = await mount({ law: 'tableau', rows }, oncopy);
		expect(container.querySelector('[aria-label="Loi de X"]')).not.toBeNull();
		expect(container.querySelector('[aria-label^="Probabilité, ligne 2 : "]')).not.toBeNull();
		// Ni case n ni case p
		expect(() => button(container, /^p :/)).toThrow();
		await userEvent.click(button(container, /^Calculer$/));
		expect(container.textContent).toContain(
			'X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3'
		);
		expect(container.textContent).toContain('E(X) = 21/10 = 2,1');
		expect(container.textContent).toContain('σ(X) = 7/10 = 0,7');
		await userEvent.click(button(container, /^Copier E\(X\)/));
		expect(oncopy).toHaveBeenCalledWith('2{,}1');
	});

	it('K12b — Tableau : somme ≠ 1 dite ; une case vide marquée et choisie', async () => {
		const { container } = await mount({
			law: 'tableau',
			rows: [
				{ value: '1', count: '0{,}2' },
				{ value: '2', count: '0{,}9' }
			]
		});
		await userEvent.click(button(container, /^Calculer$/));
		expect(container.textContent).toContain('La somme des probabilités fait 11/10, pas 1.');

		const empty = await mount({ law: 'tableau', rows: [{ value: '1', count: '' }] });
		await userEvent.click(button(empty.container, /^Calculer$/));
		const marked = empty.container.querySelector(
			'[aria-label="Probabilité, ligne 1, vide, à corriger"]'
		);
		expect(marked?.getAttribute('aria-current')).toBe('true');
	});

	it('K12b — passer de Binomiale à Tableau', async () => {
		const { container, onsettings } = await mount({ n: '10', p: '0{,}3' });
		await userEvent.click(button(container, /^Tableau$/));
		expect(onsettings).toHaveBeenCalledWith(expect.objectContaining({ law: 'tableau' }));
		expect(container.textContent).toContain('Écris chaque valeur et sa probabilité');
	});

	it('K12c — Tableau : la question répond avec Calculer, copiable', async () => {
		const oncopy = vi.fn();
		const rows = [
			{ value: '0', count: '0{,}1' },
			{ value: '1', count: '0{,}4' },
			{ value: '2', count: '0{,}3' },
			{ value: '3', count: '0{,}2' }
		];
		const { container } = await mount({ law: 'tableau', rows, question: 'P(X\\ge2)' }, oncopy);
		expect(button(container, /^Question : /)).toBeDefined();
		await userEvent.click(button(container, /^Calculer$/));
		expect(container.textContent).toContain('P(X ⩾ 2) = 1/2 = 0,5');
		await userEvent.click(button(container, /^Copier la probabilité/));
		expect(oncopy).toHaveBeenCalledWith('0{,}5');
	});

	it('K12c — Tableau : la case Question ouvre la saisie et ses modèles, à la place de la grille', async () => {
		const { container } = await mount({ law: 'tableau', rows: [{ value: '1', count: '1' }] });
		await userEvent.click(button(container, /^Question : vide/));
		expect(container.querySelector('[aria-label="Modèles de question"]')).not.toBeNull();
		expect(container.querySelector('[aria-label="Loi de X"]')).toBeNull();
		await userEvent.click(button(container, /^Annuler$/));
		expect(container.querySelector('[aria-label="Loi de X"]')).not.toBeNull();
	});

	it('K12c — une fraction courte : boutons exacte et approchée', async () => {
		const oncopy = vi.fn();
		const rows = [
			{ value: '-1', count: '\\frac{1}{3}' },
			{ value: '1', count: '\\frac{2}{3}' }
		];
		const { container } = await mount({ law: 'tableau', rows }, oncopy);
		await userEvent.click(button(container, /^Calculer$/));
		const copies = [...container.querySelectorAll('button')].filter((element) =>
			/^Copier E\(X\)/.test(element.getAttribute('aria-label') ?? '')
		);
		expect(copies.map((element) => element.textContent?.trim())).toEqual(['exacte', 'approchée']);
		await userEvent.click(copies[0]);
		expect(oncopy).toHaveBeenCalledWith('\\frac{1}{3}');
	});
});
