/**
 * Simulateur de moyennes (`/moyennes`) : le rendu des trois méthodes, d'une ligne fausse, de la
 * note qu'il faut, et les notes gardées sur l'appareil seulement (phase 0 du 2026-12-11).
 */
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import AverageSimulator from '../AverageSimulator.svelte';
import { STORAGE_KEY } from '#lib/averages/scenarios.ts';

beforeEach(() => {
	localStorage.clear();
});

afterEach(() => {
	localStorage.clear();
});

describe('AverageSimulator', () => {
	it('s’ouvre sur 4/10 et 30/40 : 11,5 en A, 13,6 en C, avec leurs calculs', async () => {
		await render(AverageSimulator);
		await expect.element(page.getByText('(8 + 15) ÷ 2 = 11,5').first()).toBeVisible();
		await expect.element(page.getByText('(4 + 30) ÷ (10 + 40) × 20 = 13,6')).toBeVisible();
	});

	it('gagner + 1 : la note qu’il faut pour chaque méthode', async () => {
		await render(AverageSimulator);
		// A : (8 + 15 + x) / 3 = 12,5 ; C : (34 + x) / 70 × 20 = 14,6
		await expect.element(page.getByText('Il faut 14,5 / 20').first()).toBeVisible();
		await expect.element(page.getByText('Il faut 17,1 / 20')).toBeVisible();
	});

	it('atteindre une moyenne trop haute : impossible en un seul devoir', async () => {
		await render(AverageSimulator);
		await page.getByRole('button', { name: 'Atteindre une moyenne' }).click();
		await page.getByRole('textbox', { name: 'Moyenne visée' }).fill('19');
		await expect
			.element(page.getByText('Impossible en un seul devoir : il faudrait 34 / 20').first())
			.toBeVisible();
	});

	it('une note plus grande que le barème : en rouge, et elle ne compte pas', async () => {
		await render(AverageSimulator);
		await page.getByRole('textbox', { name: 'Note 1', exact: true }).fill('12');
		await expect
			.element(page.getByText('La note dépasse le barème (10). Cette note ne compte pas.'))
			.toBeVisible();
		await expect
			.element(page.getByRole('textbox', { name: 'Note 1', exact: true }))
			.toHaveAttribute('aria-invalid', 'true');
		// Seule 30/40 compte : 15 en A
		await expect.element(page.getByText('15 ÷ 1 = 15').first()).toBeVisible();
	});

	it('un scénario remplit les notes et dit ce qu’il faut regarder', async () => {
		await render(AverageSimulator);
		await page.getByRole('button', { name: 'Le coefficient 3' }).click();
		await expect.element(page.getByText(/Le devoir commun compte comme trois notes/)).toBeVisible();
		await expect.element(page.getByText('(15 + 14 + 3 × 8) ÷ (1 + 1 + 3) = 10,6')).toBeVisible();
	});

	it('les notes sont gardées dans le navigateur, puis effacées sur demande', async () => {
		await render(AverageSimulator);
		await page.getByRole('textbox', { name: 'Note 1', exact: true }).fill('9');
		await expect.poll(() => localStorage.getItem(STORAGE_KEY)).toContain('"score":"9"');

		await page.getByRole('textbox', { name: 'Barème de la prochaine note' }).fill('40');
		await page.getByRole('button', { name: 'Effacer mes notes' }).click();
		// Rien ne reste : ni les notes, ni le barème de la prochaine note
		await expect.poll(() => localStorage.getItem(STORAGE_KEY)).toBeNull();
		await expect.element(page.getByText('Ajoute une note pour commencer.').first()).toBeVisible();
		await expect
			.element(page.getByRole('textbox', { name: 'Barème de la prochaine note' }))
			.toHaveValue('20');
	});

	it('retaper le barème de la prochaine note garde la note du curseur', async () => {
		await render(AverageSimulator);
		const outOf = page.getByRole('textbox', { name: 'Barème de la prochaine note' });
		await expect.element(page.getByText('10 / 20', { exact: true })).toBeVisible();
		// « 2 » en passant, comme en retapant « 25 » : le curseur se recale sur 2 sans oublier 10
		await outOf.fill('2');
		await expect.element(page.getByText('2 / 2', { exact: true })).toBeVisible();
		await outOf.fill('20');
		await expect.element(page.getByText('10 / 20', { exact: true })).toBeVisible();
	});

	it('le curseur répond au clavier', async () => {
		await render(AverageSimulator);
		const slider = page.getByRole('slider', { name: 'Prochaine note' });
		(slider.element() as HTMLInputElement).focus();
		await userEvent.keyboard('{ArrowRight}');
		await expect.element(page.getByText('10,25 / 20', { exact: true })).toBeVisible();
	});

	it('modifier une note fait disparaître la bulle du scénario', async () => {
		await render(AverageSimulator);
		await page.getByRole('button', { name: 'Le coefficient 3' }).click();
		await expect.element(page.getByText(/Le devoir commun compte/)).toBeVisible();
		await page.getByRole('textbox', { name: 'Note 3', exact: true }).fill('18');
		await expect.element(page.getByText(/Le devoir commun compte/)).not.toBeInTheDocument();
	});

	it('une case ne dépasse pas 20 caractères', async () => {
		await render(AverageSimulator);
		await expect
			.element(page.getByRole('textbox', { name: 'Note 1', exact: true }))
			.toHaveAttribute('maxlength', '20');
	});

	it('relit les notes gardées', async () => {
		localStorage.setItem(
			STORAGE_KEY,
			JSON.stringify({
				rows: [{ score: '7', outOf: '10', coefficient: '1' }],
				next: { outOf: '20', coefficient: '1' }
			})
		);
		await render(AverageSimulator);
		await expect.element(page.getByText('7 ÷ 10 × 20 = 14')).toBeVisible();
	});
});
