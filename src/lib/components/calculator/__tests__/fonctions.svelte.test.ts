/**
 * K8 du chantier calculatrice : l'écran de Fonctions — la liste des fonctions
 * de la mémoire (Q-K8-1), l'œil qui cache une courbe, le menu « Sur la courbe »
 * au lycée seulement (K8-L3), un résultat écrit sous la courbe et copiable
 * dans une question (Q-K8-5).
 */

import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import FonctionsApp from '../FonctionsApp.svelte';
import { createCalculsEngine, runCalculsLine } from '#lib/calculator/calculs.ts';
import { createNameMemory, type NameMemory } from '#lib/calculator/names.ts';
import type { Preset } from '#lib/calculator/presets.ts';

const engine = createCalculsEngine();

function memoryWith(lines: readonly string[], preset: Preset): NameMemory {
	const memory = createNameMemory();
	for (const line of lines) {
		runCalculsLine(line, { engine, preset, memory, angleUnit: 'rad', ans: null });
	}
	return memory;
}

function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find((element) =>
		element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

async function mount(preset: Preset, lines: readonly string[], oncopy?: (latex: string) => void) {
	return await render(FonctionsApp, {
		engine,
		preset,
		memory: memoryWith(lines, preset),
		angleUnit: preset === 'college' ? 'deg' : 'rad',
		onangleunit: () => {},
		...(oncopy !== undefined && { oncopy })
	});
}

describe('Fonctions', () => {
	it('K8-N1 : les fonctions de la mémoire, l’œil cache une courbe', async () => {
		const { container } = await mount('lycee', [
			'a=2',
			'f\\left(x\\right)=x^2',
			'g\\left(x\\right)=2x+1'
		]);
		const list = container.querySelector('[aria-label="Fonctions"]') as HTMLElement;
		expect(list.querySelectorAll('[aria-label^="Cacher la courbe"]')).toHaveLength(2);
		expect(container.querySelectorAll('.function-curves path').length).toBeGreaterThan(0);
		// Q-K8-4 : aucune marque d'office, ni zéros, ni intersections, ni asymptotes
		expect(container.querySelector('.special-points')).toBeNull();
		expect(container.querySelector('.intersection-points')).toBeNull();
		expect(container.querySelector('.asymptote-lines')).toBeNull();

		await userEvent.click(
			container.querySelector('[aria-label="Cacher la courbe de g"]') as HTMLElement
		);
		expect(container.querySelector('[aria-label="Montrer la courbe de g"]')).not.toBeNull();
	});

	it('K8-L3 : pas de menu « Sur la courbe » au collège', async () => {
		const { container } = await mount('college', ['f\\left(x\\right)=2x+1']);
		expect(container.textContent).not.toContain('Sur la courbe');
	});

	it('K8-N3 + Q-K8-5 : les zéros écrits sous la courbe, marqués, copiables', async () => {
		const oncopy = vi.fn();
		const { container } = await mount('lycee', ['f\\left(x\\right)=x^2-4x+1'], oncopy);
		await userEvent.click(button(container, 'Sur la courbe de f'));
		await userEvent.click(button(container, 'Zéros'));
		expect(container.textContent).toContain('Zéros de');
		expect(container.querySelectorAll('.calculatrice-point')).toHaveLength(2);

		const copies = container.querySelectorAll<HTMLButtonElement>(
			'[aria-label="Copier la valeur exacte dans la réponse"]'
		);
		expect(copies).toHaveLength(2);
		await userEvent.click(copies[0]);
		expect(oncopy).toHaveBeenCalledWith('2 - \\sqrt{3}');
	});

	it('hors d’une question, rien à copier', async () => {
		const { container } = await mount('lycee', ['f\\left(x\\right)=x^2-4x+1']);
		await userEvent.click(button(container, 'Sur la courbe de f'));
		await userEvent.click(button(container, 'Zéros'));
		expect(container.querySelector('[aria-label^="Copier"]')).toBeNull();
	});

	it('K8-L2 : la fenêtre vide se dit', async () => {
		const { container } = await mount('lycee', ['f\\left(x\\right)=x^2+1']);
		await userEvent.click(button(container, 'Sur la courbe de f'));
		await userEvent.click(button(container, 'Zéros'));
		expect(container.textContent).toContain('Aucun zéro dans la fenêtre.');
	});

	it('les points d’une fenêtre qui a changé ne valent plus : à relancer', async () => {
		const { container } = await mount('lycee', ['f\\left(x\\right)=x^2-4x+1']);
		await userEvent.click(button(container, 'Sur la courbe de f'));
		await userEvent.click(button(container, 'Zéros'));
		expect(container.querySelectorAll('.calculatrice-point')).toHaveLength(2);
		await userEvent.click(container.querySelector('[aria-label="Agrandir"]') as HTMLElement);
		expect(container.textContent).toContain('La fenêtre a changé : relance l’outil.');
		expect(container.querySelectorAll('.calculatrice-point')).toHaveLength(0);
	});

	describe('Tableau de valeurs (Q-TV-1 (a), Q-TV-2 (a))', () => {
		const LINES = ['f\\left(x\\right)=\\frac{1}{x}', 'g\\left(x\\right)=x^2'];

		function headers(container: HTMLElement): number {
			return container.querySelectorAll('.calculatrice-tableau thead th').length;
		}

		it('l’onglet « Tableau » : une colonne par fonction visible, de −5 à 5', async () => {
			const { container } = await mount('college', LINES);
			expect(container.querySelector('.calculatrice-tableau')).toBeNull();
			await userEvent.click(button(container, 'Tableau'));
			expect(container.querySelector('.calculatrice-courbe')).toBeNull();
			expect(headers(container)).toBe(3);
			expect(container.querySelectorAll('.calculatrice-tableau tbody tr')).toHaveLength(11);
			// TV-L1 : f en 0, pas de valeur
			expect(container.querySelector('.calculatrice-tableau tbody')?.textContent).toContain(
				'pas de valeur'
			);

			await userEvent.click(
				container.querySelector('[aria-label="Cacher la courbe de f"]') as HTMLElement
			);
			expect(headers(container)).toBe(2);
			await userEvent.click(
				container.querySelector('[aria-label="Cacher la courbe de g"]') as HTMLElement
			);
			expect(container.textContent).toContain('Ouvre l’œil d’une fonction pour la tabuler.');
		});

		it('TV-N3 : une image touchée se copie, exacte ou approchée', async () => {
			const oncopy = vi.fn();
			const { container } = await mount('lycee', LINES, oncopy);
			await userEvent.click(button(container, 'Tableau'));
			// 3e ligne : x = −3, f(−3) = −1/3
			const cell = container.querySelector('[aria-label^="f de moins 3 :"]') as HTMLElement;
			expect(cell).not.toBeNull();
			await userEvent.click(cell);
			await userEvent.click(
				container.querySelector(
					'[aria-label="Copier la valeur exacte dans la réponse"]'
				) as HTMLElement
			);
			expect(oncopy).toHaveBeenCalledWith('-\\dfrac{1}{3}');
			await userEvent.click(
				container.querySelector(
					'[aria-label="Copier la valeur approchée dans la réponse"]'
				) as HTMLElement
			);
			expect(oncopy).toHaveBeenCalledWith('-0{,}3333');
		});

		it('hors d’une question, les cases ne sont pas des boutons', async () => {
			const { container } = await mount('lycee', LINES);
			await userEvent.click(button(container, 'Tableau'));
			expect(container.querySelector('.calculatrice-tableau tbody button')).toBeNull();
		});

		it('une image choisie suit sa fonction : cacher f ne copie pas une autre case', async () => {
			const { container } = await mount('lycee', LINES, vi.fn());
			await userEvent.click(button(container, 'Tableau'));
			await userEvent.click(
				container.querySelector('[aria-label^="f de moins 3 :"]') as HTMLElement
			);
			expect(
				container.querySelector('[aria-label="Copier la valeur exacte dans la réponse"]')
			).not.toBeNull();
			await userEvent.click(
				container.querySelector('[aria-label="Cacher la courbe de f"]') as HTMLElement
			);
			expect(container.querySelector('[aria-label^="Copier"]')).toBeNull();
		});

		it('un refus se dit au-dessus, le tableau d’avant reste (TV-L3)', async () => {
			const { container } = await mount('lycee', LINES);
			await userEvent.click(button(container, 'Tableau'));
			await userEvent.click(container.querySelector('[aria-label^="Début"]') as HTMLElement);
			await vi.waitFor(() =>
				expect(document.activeElement?.tagName.toLowerCase()).toBe('math-field')
			);
			await userEvent.keyboard('8');
			await userEvent.keyboard('{Enter}');
			await vi.waitFor(() =>
				expect(container.textContent).toContain('La fin doit être après le début.')
			);
			expect(container.querySelectorAll('.calculatrice-tableau tbody tr')).toHaveLength(11);
			// « Par défaut » rend la borne du registre
			await userEvent.click(container.querySelector('[aria-label^="Début"]') as HTMLElement);
			await userEvent.click(button(container, 'Par défaut'));
			expect(container.textContent).not.toContain('La fin doit être après le début.');
		});

		it('une case de borne ouvre la saisie', async () => {
			const { container } = await mount('lycee', LINES);
			await userEvent.click(button(container, 'Tableau'));
			await userEvent.click(container.querySelector('[aria-label^="Pas"]') as HTMLElement);
			expect(container.querySelector('.calculatrice-saisie')?.textContent).toContain('Pas =');
		});
	});
});
