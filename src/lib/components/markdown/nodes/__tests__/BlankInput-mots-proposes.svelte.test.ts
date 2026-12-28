/**
 * BlankInput — mots proposés pendant la frappe (chantier `mots-proposes`)
 * Phase 0 validée par David (2026-12-28, `docs/wip/mots-proposes-progress.md`).
 */
import { page, userEvent } from 'vitest/browser';
import { describe, it, expect, vi, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import BlankInput from '../BlankInput.svelte';

const SOLIDS = ['boule', 'cône', 'cube', 'cylindre', 'pavé droit', 'prisme droit', 'pyramide'];

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

async function open(props: Record<string, unknown> = {}, style = '') {
	const main = document.body.appendChild(document.createElement('main'));
	main.setAttribute('style', style);
	mains.push(main);
	const onValueChange = vi.fn();
	const onSubmit = vi.fn();
	await render(BlankInput, {
		target: main,
		props: { index: 1, suggestions: SOLIDS, onValueChange, onSubmit, ...props }
	});
	const input = main.querySelector('input')!;
	return { main, input, onValueChange, onSubmit };
}

const options = () =>
	page
		.getByRole('option')
		.elements()
		.map((o) => o.textContent?.trim());

describe('BlankInput — mots proposés', () => {
	it('rien à 1 lettre, la liste à 2 lettres', async () => {
		const { input } = await open();
		await userEvent.type(input, 'c');
		expect(options()).toEqual([]);
		await userEvent.type(input, 'y');
		await expect.poll(options).toEqual(['cylindre']);
		expect(input.getAttribute('aria-expanded')).toBe('true');
	});

	it('toucher un mot remplit la case, ferme la liste, garde le focus, ne valide pas', async () => {
		const { input, onValueChange, onSubmit } = await open();
		await userEvent.type(input, 'dr');
		await page.getByRole('option', { name: 'prisme droit' }).click();
		expect(input.value).toBe('prisme droit');
		expect(onValueChange).toHaveBeenLastCalledWith('prisme droit');
		expect(options()).toEqual([]);
		expect(document.activeElement).toBe(input);
		expect(onSubmit).not.toHaveBeenCalled();
	});

	it('flèches puis Entrée : prend le mot sans valider ; Entrée suivante valide', async () => {
		const { input, onSubmit } = await open();
		await userEvent.type(input, 'dr');
		await userEvent.keyboard('{ArrowDown}{ArrowDown}');
		const active = document.getElementById(input.getAttribute('aria-activedescendant') ?? '');
		expect(active?.textContent?.trim()).toBe('prisme droit');
		await userEvent.keyboard('{Enter}');
		expect(input.value).toBe('prisme droit');
		expect(onSubmit).not.toHaveBeenCalled();
		await userEvent.keyboard('{Enter}');
		expect(onSubmit).toHaveBeenCalledTimes(1);
	});

	it('liste ouverte sans mot choisi : Entrée valide', async () => {
		const { input, onSubmit } = await open();
		await userEvent.type(input, 'dr');
		await userEvent.keyboard('{Enter}');
		expect(onSubmit).toHaveBeenCalledTimes(1);
		expect(input.value).toBe('dr');
		expect(options()).toEqual([]);
	});

	it('Échap ferme, la frappe suivante rouvre', async () => {
		const { input } = await open();
		await userEvent.type(input, 'cy');
		await userEvent.keyboard('{Escape}');
		expect(options()).toEqual([]);
		expect(input.value).toBe('cy');
		await userEvent.type(input, 'l');
		await expect.poll(options).toEqual(['cylindre']);
	});

	it('quitter la case ferme la liste', async () => {
		const { input } = await open();
		await userEvent.type(input, 'cy');
		input.blur();
		await expect.poll(options).toEqual([]);
	});

	it('aucun mot ne correspond : rien', async () => {
		const { input } = await open();
		await userEvent.type(input, 'zz');
		expect(options()).toEqual([]);
		expect(input.getAttribute('aria-expanded')).toBe('false');
	});

	it('case jugée : pas de liste', async () => {
		const { input } = await open({ isCorrect: false });
		await userEvent.type(input, 'cy');
		expect(options()).toEqual([]);
	});

	it('sans mots proposés : case de texte ordinaire', async () => {
		const { input } = await open({ suggestions: undefined });
		await userEvent.type(input, 'cy');
		expect(input.getAttribute('role')).toBeNull();
		expect(input.getAttribute('aria-expanded')).toBeNull();
		expect(options()).toEqual([]);
	});

	it('collée sous la case ; au-dessus quand la place manque en bas', async () => {
		const top = await open({}, 'position:fixed;top:20px;left:20px');
		await userEvent.type(top.input, 'cy');
		const below = page.getByRole('listbox').element().getBoundingClientRect();
		expect(below.top).toBeGreaterThanOrEqual(top.input.getBoundingClientRect().bottom);
		top.input.blur();
		await expect.poll(options).toEqual([]);

		const bottom = await open({}, 'position:fixed;bottom:5px;left:20px');
		await userEvent.type(bottom.input, 'dr');
		const above = page.getByRole('listbox').element().getBoundingClientRect();
		expect(above.bottom).toBeLessThanOrEqual(bottom.input.getBoundingClientRect().top);
	});

	it('jamais coupée par un parent qui défile ou se transforme', async () => {
		const { input } = await open(
			{},
			'overflow:hidden;height:40px;transform:translateY(10px);margin:20px'
		);
		await userEvent.type(input, 'cy');
		const option = page.getByRole('option').element();
		const box = option.getBoundingClientRect();
		expect(box.top).toBeGreaterThanOrEqual(input.getBoundingClientRect().bottom);
		const hit = document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2);
		expect(option.contains(hit)).toBe(true);
	});
});
