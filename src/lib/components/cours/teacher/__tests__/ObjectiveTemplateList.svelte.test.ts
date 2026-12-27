/**
 * Liste de modèles d'un objectif (objectifs-chapitre, étape 3, PR 2)
 * ==================================================================
 * Chercher, ajouter, ranger, retirer ; brouillon marqué ; une liste illisible
 * ne perd aucun modèle déjà choisi.
 */

import { describe, it, expect, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import ObjectiveTemplateList from '../ObjectiveTemplateList.svelte';
import type { TemplateOption } from '#lib/questions/template-options.ts';

// Données fictives
function option(id: string, title: string, extra: Partial<TemplateOption> = {}): TemplateOption {
	return { id, title, grades: ['6'], level: 1, draft: false, notion: 'Équations', ...extra };
}
const OPTIONS = [
	option('a', 'Résoudre une équation'),
	option('b', 'Factoriser une expression', { draft: true, notion: 'Calcul littéral' }),
	option('c', 'Développer une expression', { notion: 'Calcul littéral' })
];

async function show(
	props: Partial<{
		ids: string[];
		options: TemplateOption[] | null;
		failed: boolean;
		excludeCourseCards: boolean;
	}>
) {
	const onRetry = vi.fn();
	await render(ObjectiveTemplateList, {
		title: 'Me tester',
		hint: 'Aide',
		ids: [],
		options: OPTIONS,
		failed: false,
		onRetry,
		...props
	});
	return { onRetry };
}

const chosen = () =>
	[...document.querySelectorAll('ol li')].map((li) => li.textContent?.replace(/\s+/g, ' ').trim());

describe('ObjectiveTemplateList', () => {
	it('cherche sans accents et ajoute le modèle à la fin', async () => {
		await show({ ids: ['c'] });
		await page.getByRole('searchbox').fill('equation resoudre');
		await page.getByRole('button', { name: /Ajouter.*Résoudre une équation/ }).click();
		await expect.poll(() => chosen().length).toBe(2);
		expect(chosen()[0]).toContain('Développer');
		expect(chosen()[1]).toContain('Résoudre');
		// Déjà choisi : il ne se propose plus
		await expect.element(page.getByText('Aucun modèle à ajouter.')).toBeVisible();
	});

	it('« Me tester » ne propose pas les cartes de cours', async () => {
		const options = [option('d', 'Équation : le cours', { courseCard: true }), ...OPTIONS];
		await show({ options, excludeCourseCards: true });
		await page.getByRole('searchbox').fill('equation');
		await expect.element(page.getByRole('button', { name: /Résoudre/ })).toBeVisible();
		expect(document.body.textContent).not.toContain('le cours');
	});

	it('monte, descend et retire', async () => {
		await show({ ids: ['a', 'b', 'c'] });
		await page.getByRole('button', { name: 'Monter le modèle 3 : Développer' }).click();
		await expect.poll(() => chosen()[1]).toContain('Développer');
		await page.getByRole('button', { name: 'Descendre le modèle 1 : Résoudre' }).click();
		await expect.poll(() => chosen()[0]).toContain('Développer');
		await page.getByRole('button', { name: /^Retirer le modèle \d : Factoriser/ }).click();
		await expect.poll(() => chosen().length).toBe(2);
		await expect
			.element(page.getByRole('button', { name: 'Monter le modèle 1 : Développer' }))
			.toBeDisabled();
	});

	it('au clavier, le focus reste sur un bouton voisin', async () => {
		await show({ ids: ['a', 'b', 'c'] });
		const label = () => document.activeElement?.getAttribute('aria-label');
		await page.getByRole('button', { name: /^Monter le modèle 2/ }).click();
		// Arrivé en tête, « Monter » est désactivé : le focus passe à « Descendre »
		await expect.poll(label).toBe('Descendre le modèle 1 : Factoriser une expression');
		await page.getByRole('button', { name: /^Retirer le modèle 3/ }).click();
		await expect.poll(label).toMatch(/^Retirer le modèle 2/);
	});

	it('marque un brouillon et un modèle supprimé', async () => {
		await show({ ids: ['b', 'disparu'] });
		await expect.poll(() => chosen()[0]).toContain('brouillon');
		expect(chosen()[1]).toContain('Modèle supprimé');
	});

	it('liste illisible : les modèles choisis restent, « Réessayer » relance', async () => {
		const { onRetry } = await show({ ids: ['a', 'b'], options: null, failed: true });
		await expect.element(page.getByText('Me tester (2)')).toBeVisible();
		expect(chosen()).toHaveLength(2);
		await page.getByRole('button', { name: 'Réessayer' }).click();
		expect(onRetry).toHaveBeenCalledOnce();
	});

	it('50 modèles : plus de recherche', async () => {
		await show({ ids: Array.from({ length: 50 }, (_, i) => `m${i}`) });
		await expect.element(page.getByText('50 modèles au plus.')).toBeVisible();
		await expect.element(page.getByRole('searchbox')).not.toBeInTheDocument();
	});
});
