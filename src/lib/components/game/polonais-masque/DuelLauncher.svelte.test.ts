/**
 * Le Polonais masqué (lot 3c) : le bouton « Défier un camarade » et la liste
 * « Tes défis en cours » de la page du jeu (D20, D24).
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import { toaster } from '#lib/stores/toaster.svelte.ts';
import DuelChallenge from './DuelChallenge.svelte';
import DuelList from './DuelList.svelte';

const ID = '00000000-0000-4000-8000-0000000000cc';

function reply(body: unknown, status = 200): Response {
	return new Response(JSON.stringify(body), {
		status,
		headers: { 'content-type': 'application/json' }
	});
}

afterEach(() => vi.unstubAllGlobals());

describe('DuelChallenge', () => {
	it('un élève défie un camarade : l’invitation est créée, la page du duel s’ouvre', async () => {
		const fetchMock = vi.fn(async () => reply({ duelId: ID, existing: false }));
		vi.stubGlobal('fetch', fetchMock);
		const navigate = vi.fn();
		await render(DuelChallenge, {
			player: { role: 'student', hasSchool: true, canPlay: true },
			pack: 'fractions',
			navigate
		});
		await page.getByRole('button', { name: 'Défier un camarade' }).click();
		await vi.waitFor(() =>
			expect(navigate).toHaveBeenCalledWith(`/games/polonais-masque/duel/${ID}`)
		);
		// Le pack choisi dans « Choisis tes cartes » part avec le défi (D29)
		expect(fetchMock).toHaveBeenCalledWith('/api/games/polonais-masque/duel', {
			method: 'POST',
			headers: { 'content-type': 'application/json' },
			body: JSON.stringify({ pack: 'fractions' })
		});
	});

	it('un défi déjà ouvert avec un autre pack : le message le dit, et la page du défi s’ouvre', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => reply({ duelId: ID, existing: true, pack: 'entiers-2-99' }))
		);
		const info = vi.spyOn(toaster, 'info');
		const navigate = vi.fn();
		await render(DuelChallenge, {
			player: { role: 'student', hasSchool: true, canPlay: true },
			pack: 'fractions',
			navigate
		});
		await page.getByRole('button', { name: 'Défier un camarade' }).click();
		await vi.waitFor(() =>
			expect(navigate).toHaveBeenCalledWith(`/games/polonais-masque/duel/${ID}`)
		);
		expect(info).toHaveBeenCalledWith('Tu as déjà un défi ouvert, avec les nombres de 2 à 99.');
		info.mockRestore();
	});

	it('un défi déjà ouvert avec le même pack : pas de message', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => reply({ duelId: ID, existing: true, pack: 'fractions' }))
		);
		const info = vi.spyOn(toaster, 'info');
		const navigate = vi.fn();
		await render(DuelChallenge, {
			player: { role: 'student', hasSchool: true, canPlay: true },
			pack: 'fractions',
			navigate
		});
		await page.getByRole('button', { name: 'Défier un camarade' }).click();
		await vi.waitFor(() => expect(navigate).toHaveBeenCalled());
		expect(info).not.toHaveBeenCalled();
		info.mockRestore();
	});

	it('sans consentement parental (D24) : bouton grisé, message dessous', async () => {
		await render(DuelChallenge, { player: { role: 'student', hasSchool: true, canPlay: false } });
		await expect
			.element(page.getByRole('button', { name: 'Défier un camarade' }))
			.toHaveAttribute('aria-disabled', 'true');
		await expect.element(page.getByText(/Consentement parental requis/)).toBeVisible();
	});

	it('un visiteur est invité à se connecter', async () => {
		await render(DuelChallenge, { player: null });
		await expect
			.element(page.getByRole('link', { name: 'Connecte-toi pour défier un camarade' }))
			.toHaveAttribute('href', '/auth/login?redirectTo=%2Fgames%2Fpolonais-masque');
	});

	it('un prof ne voit pas le bouton', async () => {
		await render(DuelChallenge, { player: { role: 'teacher', hasSchool: true, canPlay: true } });
		expect(page.getByRole('button').elements()).toHaveLength(0);
	});

	it('un élève sans école ne voit pas le bouton', async () => {
		await render(DuelChallenge, { player: { role: 'student', hasSchool: false, canPlay: true } });
		expect(page.getByRole('button').elements()).toHaveLength(0);
	});
});

describe('DuelList (D20)', () => {
	it('l’invitation ouverte et les parties en cours, avec un lien pour reprendre', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () =>
				reply({
					duels: [
						{
							duelId: ID,
							pack: 'fractions',
							status: 'playing',
							opponentFirstName: 'Tom',
							myTurn: true,
							expiresAt: null,
							deadline: null
						}
					]
				})
			)
		);
		await render(DuelList, { enabled: true });
		await expect.element(page.getByRole('heading', { name: 'Tes défis en cours' })).toBeVisible();
		await expect.element(page.getByText('Contre Tom', { exact: true })).toBeVisible();
		await expect.element(page.getByText('À toi de jouer')).toBeVisible();
		await expect.element(page.getByText('Les fractions')).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: /Reprendre/ }))
			.toHaveAttribute('href', `/games/polonais-masque/duel/${ID}`);
	});

	it('rien du tout quand la liste est vide', async () => {
		const fetchMock = vi.fn(async () => reply({ duels: [] }));
		vi.stubGlobal('fetch', fetchMock);
		await render(DuelList, { enabled: true });
		await vi.waitFor(() => expect(fetchMock).toHaveBeenCalled());
		expect(page.getByRole('heading').elements()).toHaveLength(0);
	});

	it('pour qui n’est pas élève, la liste n’est même pas demandée', async () => {
		const fetchMock = vi.fn(async () => reply({ duels: [] }));
		vi.stubGlobal('fetch', fetchMock);
		await render(DuelList, { enabled: false });
		expect(fetchMock).not.toHaveBeenCalled();
	});
});
