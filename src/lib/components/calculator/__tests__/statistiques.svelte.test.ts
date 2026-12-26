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
import { DEFAULT_PAIRED, type PairedSettings } from '#lib/calculator/deux-variables.ts';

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

async function mount(
	preset: Preset,
	start: StatRow[],
	oncopy?: (latex: string) => void,
	startPaired: PairedSettings = DEFAULT_PAIRED
) {
	let rows: readonly StatRow[] = start;
	let paired = startPaired;
	const onrows = vi.fn(async (next: readonly StatRow[]) => {
		rows = next;
		await screen.rerender({ rows: next });
	});
	const onpaired = vi.fn(async (next: PairedSettings) => {
		paired = next;
		await screen.rerender({ paired: next });
	});
	const screen = await render(StatistiquesApp, {
		engine,
		preset,
		rows,
		onrows,
		paired,
		onpaired,
		...(oncopy !== undefined && { oncopy })
	});
	return { ...screen, onrows, onpaired, rows: () => rows, paired: () => paired };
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

	it('V241 : le diagramme en bâtons dessine des bâtons fins, pas des barres', async () => {
		const { container } = await mount('lycee', SERIES);
		await userEvent.click(button(container, 'Résumé'));
		const rects = [
			...container.querySelectorAll<SVGRectElement>(
				'[aria-label="Diagramme en bâtons"] rect.stat-barre'
			)
		];
		expect(rects.length).toBeGreaterThan(1);
		const width = Number(rects[0].getAttribute('width'));
		const step = Number(rects[1].getAttribute('x')) - Number(rects[0].getAttribute('x'));
		// Un bâton : au plus un dixième de l'écart entre deux valeurs (les barres en prenaient 0,6)
		expect(width / step).toBeLessThanOrEqual(0.1);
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

/** Ventes y selon l'année x : y ≈ 3,685714x + 7,933333 */
const SALES: PairedSettings = {
	open: true,
	rows: [
		['1', '12'],
		['2', '15'],
		['3', '19'],
		['4', '22'],
		['5', '27'],
		['6', '30']
	].map(([value, count]) => ({ value, count })),
	axis: 'x',
	given: '8'
};

describe('Statistiques à deux variables (K11b)', () => {
	it('K11b-N1 : la bascule au lycée seulement, la grille à une variable gardée', async () => {
		const college = await mount('college', SERIES);
		expect(college.container.querySelector('[aria-label="Nombre de variables"]')).toBeNull();
		await college.unmount();

		const { container, paired, rows } = await mount('lycee', SERIES);
		await userEvent.click(button(container, 'Deux variables'));
		expect(paired().open).toBe(true);
		expect(container.querySelector('[aria-label="Données à deux variables"]')).not.toBeNull();
		expect(button(container, 'Deux variables').getAttribute('aria-pressed')).toBe('true');

		await userEvent.click(button(container, 'Une variable'));
		expect(container.querySelector('[aria-label="Données"]')).not.toBeNull();
		expect(rows()).toEqual(SERIES);
	});

	it('au collège, des réglages « deux variables » restés ouverts ne s’ouvrent pas', async () => {
		const { container } = await mount('college', SERIES, undefined, SALES);
		expect(container.querySelector('[aria-label="Données"]')).not.toBeNull();
	});

	it('K11b-N3 et N4 : le Résumé, la prévision et le nuage', async () => {
		const { container } = await mount('lycee', SERIES, undefined, SALES);
		await userEvent.click(button(container, 'Résumé'));
		const summary = container.querySelector('[aria-label="Résumé"]') as HTMLElement;
		expect(summary.textContent).toContain('Droite d’ajustement');
		expect(summary.textContent).toContain('Coefficient de corrélation r');
		const forecast = container.querySelector('[aria-label="Prévoir"]') as HTMLElement;
		expect(forecast.textContent).toContain('extrapolation');
		expect(container.querySelector('[aria-label="Nuage de points"] svg')).not.toBeNull();
	});

	it('Q-K11b-1 (b) : y connu donne x', async () => {
		const { container, paired } = await mount('lycee', SERIES, undefined, {
			...SALES,
			given: '40'
		});
		await userEvent.click(button(container, 'Résumé'));
		await userEvent.click(button(container, 'y connu'));
		expect(paired().axis).toBe('y');
		const forecast = container.querySelector('[aria-label="Prévoir"]') as HTMLElement;
		expect(forecast.textContent).toMatch(/x\s*≈/);
	});

	it('décision 7 : l’équation et la prévision se copient', async () => {
		const oncopy = vi.fn();
		const { container } = await mount('lycee', SERIES, oncopy, SALES);
		await userEvent.click(button(container, 'Résumé'));
		await userEvent.click(button(container, 'Copier l’équation dans la réponse'));
		expect(oncopy).toHaveBeenCalledWith('y=3{,}685714x+7{,}933333');
		await userEvent.click(button(container, 'Copier y prévu dans la réponse'));
		expect(oncopy).toHaveBeenCalledWith('37{,}41905');
	});

	it('K11b-E1 : x sans y, la case marquée', async () => {
		const { container } = await mount('lycee', SERIES, undefined, {
			...SALES,
			rows: [
				{ value: '1', count: '2' },
				{ value: '2', count: '' }
			]
		});
		await userEvent.click(button(container, 'Résumé'));
		expect(container.textContent).toContain('Il manque y sur cette ligne.');
	});
});
