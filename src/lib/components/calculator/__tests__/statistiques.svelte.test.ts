/**
 * K11a du chantier calculatrice : l'écran de Statistiques — la grille et ses
 * touches (K11a-N1), le Résumé selon le préréglage (N2), ses graphiques (N3),
 * la copie dans une question (N4), la case marquée (E1).
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import StatistiquesApp from '../StatistiquesApp.svelte';
import { createCalculsEngine } from '#lib/calculator/calculs.ts';
import type { Preset } from '#lib/calculator/presets.ts';
import type { StatRow } from '#lib/calculator/statistiques.ts';

const engine = createCalculsEngine();

function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find(
		(element) =>
			element.getAttribute('aria-label') === name ||
			element.textContent?.replace(/\s+/g, ' ').trim() === name
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

async function mount(preset: Preset, start: StatRow[], oncopy?: (latex: string) => void) {
	let rows: readonly StatRow[] = start;
	const onrows = vi.fn(async (next: readonly StatRow[]) => {
		rows = next;
		await screen.rerender({ rows: next });
	});
	const screen = await render(StatistiquesApp, {
		engine,
		preset,
		rows,
		onrows,
		...(oncopy !== undefined && { oncopy })
	});
	return { ...screen, onrows, rows: () => rows };
}

const SERIES: StatRow[] = ['12', '15', '9', '10', '13', '12', '12'].map((value) => ({
	value,
	count: ''
}));

describe('Statistiques', () => {
	it('K11a-N2 : le Résumé du collège, sans quartiles ni écart type', async () => {
		const { container } = await mount('college', SERIES);
		await userEvent.click(button(container, 'Résumé'));
		const summary = container.querySelector('[aria-label="Résumé"]') as HTMLElement;
		expect(summary.textContent).toContain('Moyenne');
		expect(summary.textContent).toContain('≈');
		expect(summary.textContent).not.toContain('Q1');
		expect(summary.textContent).not.toContain('Écart type');
		expect(container.textContent).toContain('Effectifs et fréquences');
		// N3 : le diagramme en bâtons ; pas de boîte au collège
		expect(container.querySelector('[aria-label="Diagramme en bâtons"] svg')).not.toBeNull();
		expect(container.querySelector('[aria-label="Boîte à moustaches"]')).toBeNull();
	});

	it('K11a-N2 et N3 : au lycée, Q1, Q3, écart type et la boîte à moustaches', async () => {
		const { container } = await mount('lycee', SERIES);
		await userEvent.click(button(container, 'Résumé'));
		const summary = container.querySelector('[aria-label="Résumé"]') as HTMLElement;
		expect(summary.textContent).toContain('Q1');
		expect(summary.textContent).toContain('Écart type');
		expect(container.querySelector('[aria-label="Boîte à moustaches"] svg')).not.toBeNull();

		await userEvent.click(button(container, 'Données'));
		expect(container.querySelector('[aria-label="Données"]')).not.toBeNull();
	});

	it('K11a-N4 : une ligne du Résumé se copie dans la réponse', async () => {
		const oncopy = vi.fn();
		const { container } = await mount('lycee', SERIES, oncopy);
		await userEvent.click(button(container, 'Résumé'));
		await userEvent.click(button(container, 'Copier moyenne dans la réponse'));
		expect(oncopy).toHaveBeenCalledWith('11{,}85714');
	});

	it('K11a-E1 : la case qui ne va pas est marquée et choisie', async () => {
		const { container } = await mount('college', [
			{ value: '12', count: '2' },
			{ value: '15', count: '' }
		]);
		await userEvent.click(button(container, 'Résumé'));
		expect(container.textContent).toContain('Écris un nombre.');
		const marked = container.querySelector('[aria-label="Effectif, ligne 2, vide, à corriger"]');
		expect(marked?.getAttribute('aria-current')).toBe('true');
	});

	it('K11a-N1 : Ligne suivante ajoute une ligne, Effacer la ligne la retire', async () => {
		const { container, rows } = await mount('college', [{ value: '12', count: '' }]);
		await userEvent.click(button(container, 'Ligne suivante'));
		expect(rows()).toHaveLength(2);
		expect(
			container.querySelector('[aria-label="Valeur, ligne 2, vide"]')?.getAttribute('aria-current')
		).toBe('true');

		await userEvent.click(button(container, 'Effacer la ligne'));
		expect(rows()).toEqual([{ value: '12', count: '' }]);
	});

	it('K11a-N1 : toucher une case la choisit, la saisie y écrit', async () => {
		const { container } = await mount('college', [{ value: '12', count: '' }]);
		// Le lecteur d'écran entend le contenu de la case (revue)
		expect(container.querySelector('[aria-label="Valeur, ligne 1 : 12"]')).not.toBeNull();
		await userEvent.click(button(container, 'Effectif, ligne 1, vide'));
		expect(container.textContent).toContain('Effectif, ligne 1');
	});
});
