/**
 * Le bouton « Répartition » sous une ligne de loi (chantier lois-post-bac,
 * PR L1f-b ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6f) :
 * relâché, la loi seule ; enfoncé, F à côté avec son curseur. `.exponentielle`
 * part enfoncé (F montrée comme avant) ; pas de bouton quand F ne se dessine pas.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { tick } from 'svelte';
import AtelierContainer from '../AtelierContainer.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { onDesktopScreen } from './harness/desktop-screen';

onDesktopScreen();

async function settle() {
	await tick();
	await new Promise((r) => setTimeout(r, 0));
	await tick();
}

async function lineOf(command: string): Promise<HTMLElement> {
	const view = await render(AtelierContainer, { atelier: new Atelier(), ephemeral: true });
	const field = view.container.querySelector('input[type="text"]') as HTMLInputElement;
	const form = view.container.querySelector('form') as HTMLFormElement;
	field.value = command;
	field.dispatchEvent(new Event('input', { bubbles: true }));
	await settle();
	form.dispatchEvent(new SubmitEvent('submit', { bubbles: true, cancelable: true }));
	await settle();
	const lines = view.container.querySelectorAll<HTMLElement>('ol.historique > li');
	expect(lines.length).toBeGreaterThan(0);
	return lines[lines.length - 1];
}

function button(line: HTMLElement): HTMLButtonElement | null {
	return (
		[...line.querySelectorAll<HTMLButtonElement>('button.choix')].find(
			(b) => b.textContent?.includes('Répartition') === true
		) ?? null
	);
}

describe('le bouton « Répartition »', () => {
	it('.normale Y 0 1 : relâché, la loi seule ; enfoncé, F et le curseur ; relâché à nouveau', async () => {
		const line = await lineOf('.normale Y 0 1');
		const toggle = button(line);
		expect(toggle).not.toBeNull();
		expect(toggle!.getAttribute('aria-pressed')).toBe('false');
		expect(line.querySelector('.stat-cote-a-cote')).toBeNull();
		expect(line.querySelectorAll('svg.stat-svg')).toHaveLength(1);

		toggle!.click();
		await settle();
		expect(toggle!.getAttribute('aria-pressed')).toBe('true');
		expect(line.querySelectorAll('.stat-cote-a-cote svg.stat-svg')).toHaveLength(2);
		expect(line.querySelector('.stat-curseur-texte')?.textContent?.trim()).toBe(
			'F(0) = P(Y ⩽ 0) ≈ 0,500'
		);

		toggle!.click();
		await settle();
		expect(toggle!.getAttribute('aria-pressed')).toBe('false');
		expect(line.querySelector('.stat-cote-a-cote')).toBeNull();
	});

	it('.exponentielle T 0,5 : enfoncé d’emblée', async () => {
		const line = await lineOf('.exponentielle T 0,5');
		expect(button(line)?.getAttribute('aria-pressed')).toBe('true');
		expect(line.querySelectorAll('.stat-cote-a-cote svg.stat-svg')).toHaveLength(2);
	});

	it('.binomiale X 100 0,3 : ni bâtons ni escalier, pas de bouton', async () => {
		const line = await lineOf('.binomiale X 100 0,3');
		expect(button(line)).toBeNull();
	});
});
