/**
 * IconActionButton : l'infobulle s'ouvre au focus clavier comme au survol,
 * un seul arrêt de tabulation, et un bouton indisponible ignore le clic.
 */
import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import { Share2 } from '@lucide/svelte';
import IconActionButton from '../IconActionButton.svelte';

/** Texte de l'infobulle ouverte (contenu Bits UI, rendu dans un portail) */
function tooltipText(): string | null {
	return document.querySelector('[data-slot="tooltip-content"]')?.textContent ?? null;
}

describe('IconActionButton', () => {
	it("le focus clavier ouvre l'infobulle, en un seul arrêt de tabulation", async () => {
		await render(IconActionButton, {
			label: 'Partager',
			description: 'Copier le lien de la série',
			icon: Share2,
			onclick: () => {}
		});
		await userEvent.keyboard('{Tab}');
		const button = page.getByRole('button', { name: 'Partager' });
		await expect.element(button).toHaveFocus();
		await expect.poll(() => tooltipText()).toContain('Partager');
	});

	it("indisponible : focalisable, l'infobulle dit pourquoi, le clic ne fait rien", async () => {
		const onclick = vi.fn();
		await render(IconActionButton, {
			label: 'Partager',
			icon: Share2,
			onclick,
			disabledReason: 'Toutes les questions sont à 0 répétition'
		});
		const button = page.getByRole('button', { name: 'Partager' });
		await button.hover();
		await expect.poll(() => tooltipText()).toContain('Partager');
		await expect
			.element(button)
			.toHaveAccessibleDescription('Toutes les questions sont à 0 répétition');
		// Playwright ne clique pas un bouton `aria-disabled` : clic DOM
		(button.element() as HTMLButtonElement).click();
		expect(onclick).not.toHaveBeenCalled();
	});
});
