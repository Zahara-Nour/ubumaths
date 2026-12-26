/**
 * La carte d'une fonction par morceaux : « sinon » tapé au VRAI clavier de
 * MathLive.
 *
 * Chantier `carte-morceaux-lignes`, PR 2 (phase 0 validée par David le
 * 2026-11-29) : MathLive fait de « sin » le sinus dès la 3e lettre, la carte
 * recevait `x^2\sin on` (x² fois sinus de o·n) et refusait (« Chaque morceau a
 * sa condition… »). Depuis Calcul, « sinon » marchait.
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import type { MathfieldElement } from 'mathlive';
import WithAtelier from './harness/WithAtelier.svelte';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { cardOf } from './harness/function-card';
import { onDesktopScreen } from './harness/desktop-screen';

// À 414 px (la page des tests), « Mes objets » est replié : on teste les cartes sur bureau
onDesktopScreen();

// =============================================================================
// Décor
// =============================================================================

async function typeInCard(keys: string, definition = 'x') {
	const atelier = new Atelier();
	atelier.create({ kind: 'function', name: 'f', definition }, 'keyboard');
	const { container } = await render(WithAtelier, { atelier });
	const card = cardOf(container, 'f');
	const field = card.querySelector('math-field') as MathfieldElement;
	await userEvent.click(field);
	await vi.waitFor(() => expect(document.activeElement).toBe(field));
	field.executeCommand('selectAll');
	await userEvent.keyboard(keys);
	return { atelier, card, field };
}

function alertOf(card: HTMLElement): string {
	return card.querySelector('[role="alert"]')?.textContent?.trim() ?? '';
}

// =============================================================================
// Cas normal
// =============================================================================

describe('« sinon » au dernier morceau, comme dans Calcul', () => {
	it('Entrée juste après « sinon » : acceptée, deux morceaux', async () => {
		const { atelier, card } = await typeInCard('x pour x<0, x^2{ArrowRight} sinon');
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toMatch(/sinon/));
		expect(atelier.get('f')?.definition).not.toMatch(/\\sin/);
		expect(alertOf(card)).toBe('');
	});

	it('sans espace avant : « x pour x<0, 2xsinon » acceptée', async () => {
		const { atelier, card } = await typeInCard('x pour x<0, 2xsinon');
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toMatch(/sinon/));
		expect(atelier.get('f')?.definition).not.toMatch(/\\sin/);
		expect(alertOf(card)).toBe('');
	});

	it('l’espace après « sinon » en fait un MOT avant la validation', async () => {
		const { field } = await typeInCard('x pour x<0, 2x sinon ');
		await vi.waitFor(() => expect(field.value).toMatch(/\\text\{\s*sinon\s*\}/));
		expect(field.value).not.toMatch(/\\sin/);
	});

	it('au repos, la dernière ligne dit « sinon »', async () => {
		const { card, field } = await typeInCard('x pour x<0, 2x sinon');
		await userEvent.keyboard('{Enter}');
		field.blur();
		const lines = () =>
			card.querySelector('button[aria-label^="Modifier la définition de f"] [data-latex]');
		await vi.waitFor(() => expect(lines()).not.toBeNull());
		const rows = lines()!.getAttribute('data-latex')!.split('\\\\');
		expect(rows).toHaveLength(2);
		expect(rows[1]).toMatch(/2\s*x\s*&\s*\\text\{sinon\}/);
		expect(alertOf(card)).toBe('');
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('le sinus reste un sinus hors de la fin d’un morceau', () => {
	it('f(x) = sin(x) : inchangée', async () => {
		const { atelier } = await typeInCard('sin(x');
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toMatch(/\\sin/));
	});

	it('l’espace après « sin » ne fait pas de mot', async () => {
		const { field } = await typeInCard('2x pour x<0, sin ');
		await vi.waitFor(() => expect(field.value).toMatch(/\\sin/));
		expect(field.value).not.toMatch(/\\text\{\s*sin/);
	});
});

// =============================================================================
// Cas d'erreur
// =============================================================================

describe('« sinon » sans autre morceau', () => {
	it('f(x) = 2x sinon : pas une écriture par morceaux, lue comme avant (2x·sin(o·n))', async () => {
		const { atelier, field } = await typeInCard('2x sinon ');
		await userEvent.keyboard('{Enter}');
		await vi.waitFor(() => expect(atelier.get('f')?.definition).toMatch(/\\sin/));
		expect(field.value).not.toMatch(/\\text\{\s*sinon/);
	});
});
