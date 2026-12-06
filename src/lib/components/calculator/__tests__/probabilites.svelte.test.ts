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
		expect(container.textContent).toContain('σ(X) ≈ 1,449138');
		expect(container.textContent).toContain('P(X ⩽ 4) ≈ 0,8497317');
		expect(container.textContent).toContain('k = 5 (P(X ⩽ 5) ≈ 0,9526510)');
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
});
