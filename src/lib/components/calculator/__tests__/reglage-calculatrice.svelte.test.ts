/**
 * K3-N1 du chantier calculatrice : la case « Calculatrice » de l'éditeur de
 * modèle. Cochée → préréglage proposé d'après les niveaux, toutes ses
 * applications cochées ; changer de préréglage recoche les siennes ; la
 * dernière application ne se décoche pas.
 */

import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import { flushSync } from 'svelte';
import CalculatorOptionEditor from '../CalculatorOptionEditor.svelte';
import type { CalculatorOption } from '#lib/calculator/question.ts';
import type { GradeCode } from '#lib/types/grades.ts';

function checkbox(root: HTMLElement, label: string): HTMLButtonElement {
	const found = [...root.querySelectorAll<HTMLButtonElement>('button[role="checkbox"]')].find(
		(box) => box.closest('div')?.textContent?.trim() === label
	);
	if (!found) throw new Error(`pas de case « ${label} »`);
	return found;
}

function button(root: HTMLElement, label: string): HTMLButtonElement {
	const found = [...root.querySelectorAll<HTMLButtonElement>('button')].find(
		(b) => b.textContent?.trim() === label
	);
	if (!found) throw new Error(`pas de bouton « ${label} »`);
	return found;
}

async function mount(grades: GradeCode[], start: CalculatorOption | null = null) {
	let option = $state<CalculatorOption | null>(start);
	const screen = await render(CalculatorOptionEditor, {
		get option() {
			return option;
		},
		set option(value) {
			option = value;
		},
		grades
	});
	return { container: screen.container, read: () => option };
}

describe('case « Calculatrice » de l’éditeur (K3-N1)', () => {
	it('cochée : Lycée proposé pour un modèle de lycée, toutes ses applications', async () => {
		const { container, read } = await mount(['1_SPE']);
		expect(container.textContent).not.toContain('Préréglage');

		await userEvent.click(checkbox(container, 'Calculatrice'));
		flushSync();
		expect(read()).toEqual({
			preset: 'lycee',
			apps: ['calculs', 'fonctions', 'suites', 'statistiques', 'probabilites', 'resoudre']
		});
		expect(button(container, 'Lycée').getAttribute('aria-pressed')).toBe('true');
		// Les applications pas encore prêtes se cochent, annoncées « bientôt »
		expect(container.textContent).toContain('Suites (bientôt)');

		// Collège : ses applications à lui, toutes cochées
		await userEvent.click(button(container, 'Collège'));
		flushSync();
		expect(read()).toEqual({
			preset: 'college',
			apps: ['calculs', 'fonctions', 'statistiques', 'hasard']
		});

		// Décochée : plus de réglage
		await userEvent.click(checkbox(container, 'Calculatrice'));
		flushSync();
		expect(read()).toBeNull();
	});

	it('la dernière application ne se décoche pas ; sans application prête, un avertissement', async () => {
		const { container, read } = await mount(['4'], { preset: 'college', apps: ['statistiques'] });
		expect(checkbox(container, 'Statistiques (bientôt)').disabled).toBe(true);
		expect(container.textContent).toContain("l'élève ne verra pas de bouton");

		await userEvent.click(checkbox(container, 'Calculs'));
		flushSync();
		expect(read()).toEqual({ preset: 'college', apps: ['calculs', 'statistiques'] });
		expect(container.textContent).not.toContain("l'élève ne verra pas de bouton");
	});
});
