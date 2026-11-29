/**
 * La carte d'une fonction par morceaux : plusieurs lignes au repos, une ligne
 * pendant la modification.
 *
 * Chantier `carte-morceaux-lignes` (phase 0 validée par David le 2026-11-29,
 * journal `docs/wip/carte-morceaux-lignes-progress.md`) : Q1 l'accolade du
 * manuel, Q2 le curseur à la fin de la ligne.
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import WithAtelier from './harness/WithAtelier.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { CalcDesk } from '#lib/atelier/desk.svelte.ts';
import { cardOf } from './harness/function-card';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

const PIECEWISE = 'f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0';

async function cardWith(...lines: string[]) {
	const desk = new CalcDesk(new Atelier());
	for (const line of lines) desk.submit(line);
	const { container } = await render(WithAtelier, { atelier: desk.atelier });
	const card = cardOf(container, 'f');
	return { atelier: desk.atelier, desk, card, field: fieldOf(card) };
}

function fieldOf(card: HTMLElement): MathfieldElement {
	const field = card.querySelector('math-field');
	if (!field) throw new Error('pas de champ');
	return field as MathfieldElement;
}

/** Le bouton des lignes au repos, ou `null` (la carte montre le champ). */
function linesOf(card: HTMLElement): HTMLButtonElement | null {
	return card.querySelector<HTMLButtonElement>('button[aria-label^="Modifier la définition de f"]');
}

function isShown(element: Element): boolean {
	return (element as HTMLElement).offsetParent !== null;
}

// =============================================================================
// Cas normal
// =============================================================================

describe('au repos : un morceau par ligne', () => {
	it('deux morceaux : l’accolade, le champ caché', async () => {
		const { card, field } = await cardWith(PIECEWISE);
		const lines = linesOf(card);
		expect(lines).not.toBeNull();
		expect(isShown(lines!)).toBe(true);
		expect(lines!.querySelector('[data-latex]')?.getAttribute('data-latex')).toMatch(
			/^\\begin\{cases\}/
		);
		expect(isShown(field)).toBe(false);
		// Le lecteur d'écran lit les morceaux un par un : dans le NOM du bouton (un
		// `aria-label` masque le contenu, revue)
		expect(lines!.getAttribute('aria-label')).toMatch(
			/^Modifier la définition de f : .+ pour .+ ; .+ pour /
		);
	});

	it('clic : une ligne, le curseur à la fin, prêt à taper', async () => {
		const { card, field } = await cardWith(PIECEWISE);
		await userEvent.click(linesOf(card)!);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		expect(isShown(field)).toBe(true);
		expect(linesOf(card)).toBeNull();
		expect(field.value).toContain('\\text{ pour }');
		expect(field.position).toBe(field.lastOffset);
	});

	it('Tab au clavier : la carte passe sur une ligne', async () => {
		const { card, field } = await cardWith(PIECEWISE);
		linesOf(card)!.focus();
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		expect(linesOf(card)).toBeNull();
	});

	it('Entrée : rangé, puis de nouveau les lignes', async () => {
		const { atelier, card, field } = await cardWith(PIECEWISE);
		await userEvent.click(linesOf(card)!);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		field.executeCommand('selectAll');
		// « sinon » tapé au vrai clavier devient `\sin on`, refusé : défaut à part, noté au journal
		await userEvent.keyboard('x pour x<0, x^2 pour x>0');
		await userEvent.keyboard('{Enter}');
		field.blur();
		await vi.waitFor(() => expect(linesOf(card)).not.toBeNull());
		expect(atelier.get('f')?.definition).toContain('x>0');
	});

	it('modifiée dans Calcul : les lignes suivent', async () => {
		const { desk, card } = await cardWith(PIECEWISE);
		desk.submit('f(x) = x pour x < 0, x^2 pour 0 ≤ x < 1, 1 sinon');
		await vi.waitFor(() => {
			const latex = linesOf(card)?.querySelector('[data-latex]')?.getAttribute('data-latex');
			expect(latex?.split('\\\\')).toHaveLength(3);
		});
	});
});

// =============================================================================
// Limites
// =============================================================================

describe('une seule ligne : rien ne change', () => {
	it.each([['f(x) = x^2'], ['f(x) = x pour x > 2']])(
		'%s : le champ, pas de lignes',
		async (line) => {
			const { card, field } = await cardWith(line);
			expect(linesOf(card)).toBeNull();
			expect(isShown(field)).toBe(true);
		}
	);
});

// =============================================================================
// Erreur
// =============================================================================

describe('saisie refusée', () => {
	it('clic ailleurs : la carte reste sur une ligne, avec le message ; Échap rétablit', async () => {
		const { atelier, card, field } = await cardWith(PIECEWISE);
		await userEvent.click(linesOf(card)!);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		field.executeCommand('selectAll');
		await userEvent.keyboard('x pour x<0, x^2 pour x<1');
		field.blur();
		await vi.waitFor(() => expect(card.querySelector('[role="alert"]')).not.toBeNull());
		expect(linesOf(card)).toBeNull();
		expect(isShown(field)).toBe(true);
		expect(atelier.get('f')?.definition).not.toContain('x<1');

		await userEvent.click(field);
		await vi.waitFor(() => expect(document.activeElement).toBe(field));
		await userEvent.keyboard('{Escape}');
		field.blur();
		await vi.waitFor(() => expect(linesOf(card)).not.toBeNull());
	});
});
