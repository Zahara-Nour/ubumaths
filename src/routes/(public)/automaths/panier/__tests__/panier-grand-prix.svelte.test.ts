/**
 * Panier — Grand Prix lancé depuis « Ma série », sans l'enregistrer
 * (chantier `grand-prix-panier`, phase 0 validée par David le 2026-12-11).
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

const goto = vi.hoisted(() => vi.fn(async () => {}));
vi.mock('$app/state', () => ({
	page: { url: new URL('http://localhost/automaths/panier'), state: {} }
}));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({ goto })
);
const toaster = vi.hoisted(() => ({
	success: vi.fn(),
	error: vi.fn(),
	warning: vi.fn(),
	info: vi.fn()
}));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({ toaster }));

import Page from '../+page.svelte';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
import { questionCart } from '#lib/stores/questionCart.svelte.ts';

const TEMPLATE_ID = '11111111-1111-4111-8111-111111111111';
const CLASS_ID = '22222222-2222-4222-8222-222222222222';
const CLASSES = [{ id: CLASS_ID, name: '6e B', studentCount: 20 }];

/** Remplit le cache des modèles sans appeler la vraie API */
async function seedTemplatesCache(templates: unknown[] = []) {
	questionTemplatesCache.clear();
	vi.stubGlobal('fetch', async () => new Response(JSON.stringify({ templates })));
	await questionTemplatesCache.fetchTemplates();
	vi.unstubAllGlobals();
}

async function renderPanier(
	userRole: string | null,
	grandPrixClasses: typeof CLASSES | null,
	templates: unknown[] = []
) {
	await seedTemplatesCache(templates);
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, {
		target: main,
		props: { data: { userRole, grandPrixClasses } } as never
	});
}

const grandPrixCard = () => page.getByRole('button', { name: /Grand Prix/ });

describe('Panier — Grand Prix', () => {
	beforeEach(() => {
		questionCart.clearCart();
		questionCart.addToCart(TEMPLATE_ID, 3, 20);
		goto.mockClear();
		Object.values(toaster).forEach((fn) => fn.mockClear());
		vi.spyOn(console, 'error').mockImplementation(() => {});
	});

	afterEach(() => {
		questionCart.clearCart();
	});

	it('prof : la course part avec les modèles du panier, sans série enregistrée', async () => {
		const fetchSpy = vi
			.spyOn(globalThis, 'fetch')
			// Réponse neuve à chaque appel : un corps ne se lit qu'une fois
			.mockImplementation(
				async () =>
					new Response(JSON.stringify({ raceId: 'course-1', joinCode: 'K7RX', existing: false }))
			);
		try {
			await renderPanier('teacher', CLASSES);
			await page.getByRole('button', { name: 'Commencer' }).click();
			await grandPrixCard().click();

			await expect.element(page.getByText('« Ma série » (3 questions)')).toBeInTheDocument();
			await page.getByRole('combobox', { name: 'Classe qui court' }).click();
			await page.getByRole('option', { name: '6e B (20 élèves)' }).click();
			await page.getByRole('button', { name: 'Ouvrir les écuries' }).click();

			await vi.waitFor(() =>
				expect(goto).toHaveBeenCalledWith('/dashboard/teacher/grand-prix/course-1')
			);
			const [, init] = fetchSpy.mock.calls.find(([u]) => u === '/api/grand-prix')!;
			const body = JSON.parse((init as RequestInit).body as string);
			expect(body).toEqual({
				items: [{ templateId: TEMPLATE_ID, quantity: 3, delay: 20 }],
				classId: CLASS_ID,
				format: 'teams',
				teamCount: 4,
				length: 'normal'
			});
			expect(fetchSpy.mock.calls.some(([u]) => u === '/api/series')).toBe(false);
		} finally {
			fetchSpy.mockRestore();
		}
	});

	it('lignes à 0 répétition : absentes de la course', async () => {
		questionCart.addToCart('33333333-3333-4333-8333-333333333333', 0, 20);
		const fetchSpy = vi
			.spyOn(globalThis, 'fetch')
			// Réponse neuve à chaque appel : un corps ne se lit qu'une fois
			.mockImplementation(
				async () =>
					new Response(JSON.stringify({ raceId: 'course-2', joinCode: 'K7RX', existing: false }))
			);
		try {
			await renderPanier('teacher', CLASSES);
			await page.getByRole('button', { name: 'Commencer' }).click();
			await grandPrixCard().click();
			await page.getByRole('combobox', { name: 'Classe qui court' }).click();
			await page.getByRole('option', { name: '6e B (20 élèves)' }).click();
			await page.getByRole('button', { name: 'Ouvrir les écuries' }).click();

			await vi.waitFor(() => expect(goto).toHaveBeenCalled());
			const [, init] = fetchSpy.mock.calls.find(([u]) => u === '/api/grand-prix')!;
			const body = JSON.parse((init as RequestInit).body as string);
			expect(body.items).toEqual([{ templateId: TEMPLATE_ID, quantity: 3, delay: 20 }]);
		} finally {
			fetchSpy.mockRestore();
		}
	});

	it('que des cartes de cours : cartes « Grand Prix » et « Czar » indisponibles, et pourquoi', async () => {
		await renderPanier('teacher', CLASSES, [
			{ id: TEMPLATE_ID, type: 'course_card', title: 'Carte', options: { courseCard: true } }
		]);
		await page.getByRole('button', { name: 'Commencer' }).click();
		await expect.element(grandPrixCard()).toBeDisabled();
		// Même raison sous la carte du Czar (ADR 0056)
		expect(
			page.getByText('Que des cartes de cours : elles ne se corrigent pas').elements()
		).toHaveLength(2);
	});

	it('plus de 500 questions : cartes « Grand Prix » et « Czar » indisponibles, et pourquoi', async () => {
		questionCart.clearCart();
		for (let i = 0; i < 6; i++) {
			questionCart.addToCart(`44444444-4444-4444-8444-44444444444${i}`, 99, 20);
		}
		await renderPanier('teacher', CLASSES);
		await page.getByRole('button', { name: 'Commencer' }).click();
		await expect.element(grandPrixCard()).toBeDisabled();
		// Même raison sous la carte du Czar (ADR 0056)
		expect(
			page.getByText('Trop de questions pour un jeu en classe : 500 au plus').elements()
		).toHaveLength(2);
	});

	it('admin, élève, visiteur : pas de carte « Grand Prix »', async () => {
		for (const role of ['admin', 'student', null]) {
			const { unmount } = await renderPanier(role, null);
			await page.getByRole('button', { name: 'Commencer' }).click();
			await expect.element(page.getByText('Flash-cards').first()).toBeInTheDocument();
			expect(grandPrixCard().elements()).toHaveLength(0);
			await unmount();
		}
	});
});
