/**
 * K2 du chantier calculatrice : le clavier virtuel dans la page.
 *
 * - K2-N2 : le clavier de MathLive ne s'ouvre jamais sur la ligne ;
 * - K2-N3 : à la souris, les 12 touches sous la saisie, raccourcis en petit,
 *   « Pavé » ouvre le clavier entier ; chaque raccourci affiché donne bien la
 *   touche quand on le tape ;
 * - K2-N1 : au doigt, le clavier entier ; « Outils » insère et rend le clavier ;
 * - K2-L2 : tablette tournée → deux colonnes, la saisie reste ;
 * - téléphone couché : clavier replié au départ, « Clavier » l'ouvre à la place
 *   de l'historique, la saisie reste visible ; Entrée le replie (la réponse se voit) ;
 * - revue de Q11 : ↑ après un refus, Entrée répétée sur un refus.
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import Calculator from '../Calculator.svelte';
import { CALCULATOR_STORAGE_KEY } from '#lib/calculator/storage.ts';
import { appBlock } from '#lib/calculator/keyboard.ts';

// Types
type Screen = Awaited<ReturnType<typeof render>>;

/** Un `MediaQueryList` qu'on fait changer (rotation de la tablette). */
class FakeQuery extends EventTarget {
	constructor(
		readonly media: string,
		public matches: boolean
	) {
		super();
	}
	set(matches: boolean) {
		this.matches = matches;
		this.dispatchEvent(new Event('change'));
	}
}

// Fonctions
function button(container: HTMLElement, name: string): HTMLButtonElement {
	const found = [...container.querySelectorAll('button')].find(
		(element) =>
			element.getAttribute('aria-label') === name ||
			element.textContent?.replace(/\s+/g, ' ').trim().startsWith(name)
	);
	if (!found) throw new Error(`pas de bouton « ${name} »`);
	return found;
}

async function waitFor<T>(read: () => T | null | undefined): Promise<T> {
	for (let i = 0; i < 100; i++) {
		const value = read();
		if (value !== null && value !== undefined && value !== false) return value;
		await new Promise((resolve) => setTimeout(resolve, 20));
	}
	throw new Error('attente trop longue');
}

/** La calculatrice ouverte sur Calculs, la saisie prête. */
async function openCalculs(preset: 'Collège' | 'Lycée') {
	const screen = await render(Calculator);
	await waitFor(() => screen.container.textContent?.includes('Quelle calculatrice'));
	await userEvent.click(button(screen.container, preset));
	await userEvent.click(button(screen.container, 'Calculs'));
	const field = (await waitFor(() =>
		screen.container.querySelector('math-field')
	)) as MathfieldElement;
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	return { screen, field };
}

function keyboard(screen: Screen): HTMLElement | null {
	return screen.container.querySelector('[aria-label="Clavier de la calculatrice"]');
}

/** Toucher une touche du clavier dessiné, par son nom. */
async function tap(screen: Screen, name: string) {
	const board = keyboard(screen);
	if (!board) throw new Error('pas de clavier');
	await userEvent.click(button(board, name));
}

const flat = (latex: string) => latex.replace(/\s/g, '');

describe('le clavier de la calculatrice, à la souris', () => {
	beforeEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));
	afterEach(() => localStorage.removeItem(CALCULATOR_STORAGE_KEY));

	it('K2-N2 : le clavier de MathLive ne s’ouvre pas sur la ligne', async () => {
		const { screen, field } = await openCalculs('Lycée');
		expect(field.mathVirtualKeyboardPolicy).toBe('manual');
		await userEvent.click(field);
		await new Promise((resolve) => setTimeout(resolve, 100));
		expect(window.mathVirtualKeyboard.visible).toBe(false);
		await screen.unmount();
	});

	it('K2-N3 : les 12 touches sous la saisie, avec le raccourci ; « Pavé » ouvre le reste', async () => {
		const { screen } = await openCalculs('Lycée');
		const board = await waitFor(() => keyboard(screen));
		expect(board.dataset.mode).toBe('block');
		expect(board.querySelectorAll('button')).toHaveLength(12);
		expect(board.textContent).toContain('sqrt');
		expect(board.querySelector('[aria-label="Pavé"]')).toBeNull();

		await userEvent.click(button(screen.container, 'Pavé'));
		const full = await waitFor(() => keyboard(screen)?.querySelector('[aria-label="Pavé"]'));
		expect(full.querySelectorAll('button')).toHaveLength(23);
		await screen.unmount();
	});

	it('les touches écrivent dans la saisie, ↵ calcule', async () => {
		const { screen, field } = await openCalculs('Collège');
		await userEvent.click(button(screen.container, 'Pavé'));
		await waitFor(() => keyboard(screen)?.querySelector('[aria-label="Pavé"]'));

		await tap(screen, 'Racine carrée');
		await tap(screen, '3');
		await tap(screen, '4');
		expect(flat(field.value)).toBe('\\sqrt{34}');
		// Le curseur est resté dans le champ
		expect(document.activeElement).toBe(field);

		await tap(screen, 'Calculer');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		expect(history.textContent).toContain('5,830952');
		expect(field.value).toBe('');

		// Ans s'écrit droit et se lit comme la dernière réponse
		await tap(screen, 'Ans, la dernière réponse');
		expect(field.value).toContain('\\mathrm{Ans}');
		await screen.unmount();
	});

	it('chaque raccourci affiché donne la même chose que la touche (décision 31)', async () => {
		for (const preset of ['Lycée', 'Collège'] as const) {
			const { screen, field } = await openCalculs(preset);
			const keys = appBlock(preset === 'Lycée' ? 'lycee' : 'college');
			for (const key of keys) {
				if (key.shortcut === undefined) continue;
				// La touche, puis 3 dans la case ou les parenthèses qu'elle ouvre. Après
				// `^2`, un chiffre continuerait l'exposant (`2^23` = 2²³, V357) : x
				const next = /\d$/.test(key.shortcut) ? 'x' : '3';
				field.value = '2';
				field.position = field.lastOffset;
				await tap(screen, key.name);
				await userEvent.keyboard(next);
				await vi.waitFor(() => expect(field.value).toContain(next));
				const byKey = flat(field.value);

				// Le raccourci tapé ; une fonction se tape avec sa parenthèse
				field.value = '2';
				field.position = field.lastOffset;
				const fn = key.action.kind === 'insert' && key.action.latex.includes('\\left(');
				await userEvent.keyboard(`${key.shortcut}${fn ? '(' : ''}${next}`);
				await vi.waitFor(() =>
					expect(flat(field.value), `${preset}, ${key.label} (${key.shortcut})`).toBe(byKey)
				);
			}
			await screen.unmount();
			localStorage.removeItem(CALCULATOR_STORAGE_KEY);
		}
	});

	it('« Outils » : une commande insère son modèle à trous et rend le clavier', async () => {
		const { screen, field } = await openCalculs('Lycée');
		await tap(screen, 'Outils');
		const tools = await waitFor(() =>
			screen.container.querySelector('[aria-label="Liste des outils"]')
		);
		expect(tools.textContent).toContain('Comparer');
		expect(tools.textContent).toContain('dériver');

		await userEvent.click(button(tools as HTMLElement, 'factoriser'));
		expect(field.value).toContain('\\text{factoriser}');
		expect(screen.container.querySelector('[aria-label="Liste des outils"]')).toBeNull();
		expect(document.activeElement).toBe(field);
		await screen.unmount();
	});

	it('« Outils » sur une ligne déjà tapée : la commande ouvre la ligne, la saisie va dans sa case', async () => {
		const { screen, field } = await openCalculs('Lycée');
		await userEvent.keyboard('x^2{ArrowRight}-1');
		await vi.waitFor(() => expect(flat(field.value)).toBe('x^2-1'));
		await tap(screen, 'Outils');
		const tools = await waitFor(() =>
			screen.container.querySelector('[aria-label="Liste des outils"]')
		);
		await userEvent.click(button(tools as HTMLElement, 'factoriser'));
		expect(flat(field.value)).toBe('\\text{factoriser}\\,x^2-1\\,');

		// Une autre commande remplace la première, l'argument reste
		await tap(screen, 'Outils');
		const again = await waitFor(() =>
			screen.container.querySelector('[aria-label="Liste des outils"]')
		);
		await userEvent.click(button(again as HTMLElement, 'développer'));
		expect(flat(field.value)).toBe('\\text{développer}\\,x^2-1\\,');
		await screen.unmount();
	});

	it('× après une fraction tapée au clavier dessiné sort du dénominateur', async () => {
		const { screen, field } = await openCalculs('Collège');
		await userEvent.click(button(screen.container, 'Pavé'));
		await waitFor(() => keyboard(screen)?.querySelector('[aria-label="Pavé"]'));
		for (const name of ['1', 'Fraction', '4', 'Fois', '3']) await tap(screen, name);
		// MathLive écrit `\\frac14` : 3 est hors de la fraction
		expect(flat(field.value)).toBe('\\frac14\\times3');
		await screen.unmount();
	});

	it('après un refus, ↑ rend la ligne d’avant ; Entrée répétée ne remplit pas l’historique', async () => {
		const { screen, field } = await openCalculs('Collège');
		await userEvent.keyboard('2+3{Enter}');
		await userEvent.keyboard('*3{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector('ol[aria-label="Historique des calculs"]')
		);
		await vi.waitFor(() => expect(history.querySelectorAll('li')).toHaveLength(2));
		expect(flat(field.value)).toMatch(/^\\(?:cdot|times)3$/);

		await userEvent.keyboard('{Enter}');
		await userEvent.keyboard('{Enter}');
		await new Promise((resolve) => setTimeout(resolve, 50));
		expect(history.querySelectorAll('li')).toHaveLength(2);

		await userEvent.keyboard('{ArrowUp}');
		expect(flat(field.value)).toBe('2+3');
		await screen.unmount();
	});
});

describe('le clavier de la calculatrice, au doigt', () => {
	let touch: FakeQuery;
	let columns: FakeQuery;
	let lying: FakeQuery;

	beforeEach(() => {
		localStorage.removeItem(CALCULATOR_STORAGE_KEY);
		touch = new FakeQuery('(pointer: coarse)', true);
		columns = new FakeQuery('deux colonnes', false);
		lying = new FakeQuery('téléphone couché', false);
		const real = window.matchMedia.bind(window);
		vi.spyOn(window, 'matchMedia').mockImplementation((query: string) => {
			if (query === '(pointer: coarse)') return touch as unknown as MediaQueryList;
			if (query.includes('max-height')) return lying as unknown as MediaQueryList;
			if (query.includes('orientation: landscape')) return columns as unknown as MediaQueryList;
			return real(query);
		});
	});
	afterEach(() => {
		vi.restoreAllMocks();
		localStorage.removeItem(CALCULATOR_STORAGE_KEY);
	});

	it('K2-N1 : le clavier entier, ⌄ le cache, « Clavier » le rend', async () => {
		const { screen } = await openCalculs('Lycée');
		const board = await waitFor(() => keyboard(screen));
		expect(board.dataset.mode).toBe('full');
		expect(board.querySelector('[aria-label="Pavé"]')).not.toBeNull();
		// Pas de bouton « Pavé » au doigt : le pavé est déjà là
		expect(screen.container.querySelector('[aria-pressed][class*="h-7"]')).toBeNull();

		await tap(screen, 'Cacher le clavier');
		await waitFor(() => keyboard(screen) === null);
		await userEvent.click(button(screen.container, 'Clavier'));
		await waitFor(() => keyboard(screen));
		await screen.unmount();
	});

	it('K2-L2 : la tablette tournée passe en deux colonnes, la saisie reste', async () => {
		const { screen, field } = await openCalculs('Lycée');
		await tap(screen, '7');
		await tap(screen, 'Plus');
		const zone = screen.container.querySelector<HTMLElement>('.calculatrice-calculs');
		expect(zone?.dataset.colonnes).toBe('1');

		columns.set(true);
		await vi.waitFor(() => expect(zone?.dataset.colonnes).toBe('2'));
		// Le même champ, la même saisie
		expect(screen.container.querySelector('math-field')).toBe(field);
		expect(flat(field.value)).toBe('7+');

		columns.set(false);
		await vi.waitFor(() => expect(zone?.dataset.colonnes).toBe('1'));
		expect(screen.container.querySelector('math-field')).toBe(field);
		expect(flat(field.value)).toBe('7+');
		await screen.unmount();
	});

	it('téléphone couché : clavier replié au départ, « Clavier » l’ouvre à la place de l’historique', async () => {
		lying.matches = true;
		const { screen, field } = await openCalculs('Lycée');
		await userEvent.keyboard('2+3{Enter}');
		const history = await waitFor(() =>
			screen.container.querySelector<HTMLElement>('[aria-label="Historique des calculs"]')
		);
		// Au départ : saisie et historique seuls
		expect(keyboard(screen)).toBeNull();
		expect(history.checkVisibility()).toBe(true);

		await userEvent.click(button(screen.container, 'Clavier'));
		const board = await waitFor(() => keyboard(screen));
		expect(board.dataset.mode).toBe('full');
		// Le clavier prend la place de l'historique ; la saisie reste, le même champ
		expect(history.checkVisibility()).toBe(false);
		expect(screen.container.querySelector('math-field')).toBe(field);
		expect(field.checkVisibility()).toBe(true);
		await tap(screen, '7');
		expect(flat(field.value)).toBe('7');

		// ⌄ le replie : l'historique revient
		await tap(screen, 'Cacher le clavier');
		await waitFor(() => keyboard(screen) === null);
		expect(history.checkVisibility()).toBe(true);
		await screen.unmount();
	});

	it('téléphone couché : toucher la saisie n’ouvre pas le clavier (seul « Clavier »)', async () => {
		lying.matches = true;
		const { screen, field } = await openCalculs('Lycée');
		// Ouvert au toucher, il remontait la saisie et le même toucher tapait une touche
		field.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, composed: true }));
		await new Promise((resolve) => setTimeout(resolve, 100));
		expect(keyboard(screen)).toBeNull();
		await screen.unmount();
	});

	it('téléphone couché : après Entrée, le clavier se replie et la réponse se voit', async () => {
		lying.matches = true;
		const { screen } = await openCalculs('Lycée');
		await userEvent.click(button(screen.container, 'Clavier'));
		await waitFor(() => keyboard(screen));
		await tap(screen, '7');
		await tap(screen, 'Plus');
		await tap(screen, '2');
		await tap(screen, 'Calculer');
		await waitFor(() => keyboard(screen) === null);
		const history = await waitFor(() =>
			screen.container.querySelector<HTMLElement>('[aria-label="Historique des calculs"]')
		);
		expect(history.checkVisibility()).toBe(true);
		expect(history.textContent).toContain('9');
		await screen.unmount();
	});

	it('téléphone tourné : couché, le clavier se replie ; debout, il revient', async () => {
		const { screen, field } = await openCalculs('Lycée');
		await waitFor(() => keyboard(screen));
		await tap(screen, '7');

		lying.set(true);
		await waitFor(() => keyboard(screen) === null);
		expect(screen.container.querySelector('math-field')).toBe(field);
		expect(flat(field.value)).toBe('7');

		lying.set(false);
		await waitFor(() => keyboard(screen));
		expect(flat(field.value)).toBe('7');
		await screen.unmount();
	});
});
