/**
 * Recto sans saisie (« En classe », flash-cards) : la ligne `x = ?` du modèle
 * « Résous cette équation » ne s'affiche plus (signalé par David le 2026-12-09),
 * et `3+4=?` se lit `3+4`. En saisie, rien ne change : la case reste.
 *
 * Rendu dans <main> : décor réel de l'application.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import FillBlanksInput from '../FillBlanksInput.svelte';
import type { InstanceBlank } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

// Variables
let mains: HTMLElement[] = [];

// Functions
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}

afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

function mathBlank(expectedAnswer: string): InstanceBlank {
	return { type: 'math', expectedAnswer } as InstanceBlank;
}

async function screenOf(statement: string, blanks: InstanceBlank[], flashMode: boolean) {
	return await render(FillBlanksInput, {
		target: mainElement(),
		props: { statement: statement as ResolvedMarkdown, blanks, flashMode, validationResults: [] }
	});
}

/** Formules statiques affichées, dans l'ordre. */
function formulas(container: HTMLElement): string[] {
	return [...container.querySelectorAll('math-div, math-span')].map((el) => el.textContent ?? '');
}

describe('FillBlanksInput — recto sans saisie', () => {
	const EQUATION = 'Résous cette équation.\n\n$$6x=9$$\n\n$x=\\placeholder[0]{}$';

	it('équation : la ligne x = ? disparaît, l’équation reste', async () => {
		const screen = await screenOf(EQUATION, [mathBlank('3/2')], true);
		expect(formulas(screen.container)).toEqual(['6x=9']);
		expect(screen.container.textContent).toContain('Résous cette équation.');
	});

	it('calcul : 3+4=? se lit 3+4', async () => {
		const screen = await screenOf('Calcule.\n\n$3+4=\\placeholder[0]{}$', [mathBlank('7')], true);
		expect(formulas(screen.container)).toEqual(['3+4']);
	});

	it('case au milieu : gardée', async () => {
		const screen = await screenOf('Complète.\n\n$3+\\placeholder[0]{}=7$', [mathBlank('4')], true);
		expect(formulas(screen.container)).toEqual(['3+\\boxed{?}=7']);
	});

	it('en saisie : la case x = ? reste à remplir', async () => {
		const screen = await screenOf(EQUATION, [mathBlank('3/2')], false);
		expect(screen.container.querySelectorAll('math-field')).toHaveLength(1);
	});
});
