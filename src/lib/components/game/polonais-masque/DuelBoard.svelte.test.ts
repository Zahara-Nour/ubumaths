/**
 * Le Polonais masqué, duel (lot 3c) : ce que voit et touche chaque joueur.
 * Le serveur (lot 3b) est remplacé par un faux `fetch` ; le canal, par une fonction
 * qui garde l'écouteur pour simuler une annonce `moved`.
 * Décisions : docs/wip/qui-est-ce-progress.md (D3, D21, D22, D24 à D26).
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import type { DuelView, InvitationView } from '#lib/server/polonais-masque/duel.ts';
import DuelBoard from './DuelBoard.svelte';

const ID = '00000000-0000-4000-8000-0000000000aa';
const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function duel(overrides: Partial<DuelView> = {}): DuelView {
	return {
		kind: 'duel',
		duelId: ID,
		status: 'playing',
		version: 4,
		grid: GRID,
		me: 0,
		opponentFirstName: 'Tom',
		turn: 0,
		phase: 'asking',
		pendingQuestion: null,
		exchanges: [],
		trap: [],
		mySecret: 7,
		expiresAt: null,
		deadline: new Date(Date.now() + 4 * 60_000).toISOString(),
		end: null,
		...overrides
	};
}

function reply(body: unknown, status = 200): Response {
	return new Response(JSON.stringify(body), {
		status,
		headers: { 'content-type': 'application/json' }
	});
}

/** Faux serveur : une réponse par appel, dans l'ordre ; les appels sont gardés */
function server(...responses: Response[]) {
	const calls: { url: string; method: string; body: unknown }[] = [];
	vi.stubGlobal(
		'fetch',
		vi.fn(async (url: string, init?: RequestInit) => {
			calls.push({
				url,
				method: init?.method ?? 'GET',
				body: init?.body ? JSON.parse(String(init.body)) : null
			});
			return responses.shift() ?? reply(duel());
		})
	);
	return calls;
}

function board(initial: DuelView | InvitationView, extra: Record<string, unknown> = {}) {
	let moved: ((version: number) => void) | undefined;
	const navigate = vi.fn();
	render(DuelBoard, {
		initial,
		canPlay: true,
		subscribe: async (onMoved: (version: number) => void) => {
			moved = onMoved;
			return () => {};
		},
		navigate,
		...extra
	});
	return { announce: (version: number) => moved?.(version), navigate };
}

afterEach(() => vi.unstubAllGlobals());

describe('DuelBoard — invitation', () => {
	it('un camarade de l’école voit « Léa te défie » et accepte : la partie démarre', async () => {
		const calls = server(reply(duel({ me: 1, opponentFirstName: 'Léa', turn: 0 })));
		board({
			kind: 'invitation',
			duelId: ID,
			creatorFirstName: 'Léa',
			expiresAt: new Date(Date.now() + 3_600_000).toISOString()
		});
		await expect.element(page.getByRole('heading', { name: 'Léa te défie' })).toBeVisible();
		await page.getByRole('button', { name: 'Accepter' }).click();
		await expect.element(page.getByRole('heading', { name: /Léa réfléchit/ })).toBeVisible();
		expect(calls[0]).toMatchObject({
			url: `/api/games/polonais-masque/duel/${ID}/join`,
			method: 'POST'
		});
	});

	it('le canal ne s’ouvre qu’une fois joueur : pas sur l’invitation, mais après « Accepter »', async () => {
		server(reply(duel({ me: 1, opponentFirstName: 'Léa' })));
		const subscribe = vi.fn(async () => () => {});
		render(DuelBoard, {
			initial: {
				kind: 'invitation',
				duelId: ID,
				creatorFirstName: 'Léa',
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			},
			canPlay: true,
			subscribe
		});
		await expect.element(page.getByRole('heading', { name: 'Léa te défie' })).toBeVisible();
		expect(subscribe).not.toHaveBeenCalled();
		await page.getByRole('button', { name: 'Accepter' }).click();
		await vi.waitFor(() => expect(subscribe).toHaveBeenCalledTimes(1));
	});

	it('sans consentement parental (D24) : « Accepter » est grisé, avec le message', async () => {
		server();
		board(
			{
				kind: 'invitation',
				duelId: ID,
				creatorFirstName: 'Léa',
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			},
			{ canPlay: false }
		);
		await expect.element(page.getByRole('button', { name: 'Accepter' })).toBeDisabled();
		await expect.element(page.getByText(/Consentement parental requis/)).toBeVisible();
	});
});

describe('DuelBoard — attente du créateur', () => {
	it('le lien du défi et « Copier » ; une annonce fait relire la partie, qui démarre', async () => {
		const calls = server(reply(duel({ version: 1 })));
		const { announce } = board(
			duel({
				status: 'waiting',
				version: 0,
				opponentFirstName: null,
				deadline: null,
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			})
		);
		await expect
			.element(page.getByRole('heading', { name: 'En attente d’un camarade' }))
			.toBeVisible();
		await vi.waitFor(() =>
			expect(
				(page.getByRole('textbox', { name: 'Lien du défi' }).element() as HTMLInputElement).value
			).toMatch(new RegExp(`/games/polonais-masque/duel/${ID}$`))
		);
		await expect.element(page.getByRole('button', { name: 'Copier le lien' })).toBeVisible();
		announce(1);
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		expect(calls[0]).toMatchObject({ url: `/api/games/polonais-masque/duel/${ID}`, method: 'GET' });
	});
});

describe('DuelBoard — partie', () => {
	it('à mon tour : je pose une question de la liste, envoyée par sa clé avec la version lue', async () => {
		const calls = server(
			reply(duel({ version: 5, phase: 'answering', pendingQuestion: { kind: 'even' } }))
		);
		board(duel());
		await page.getByRole('combobox', { name: 'Choisis une question' }).click();
		await page.getByRole('option', { name: /pair/i }).first().click();
		await page.getByRole('button', { name: 'Demander' }).click();
		await expect.element(page.getByRole('heading', { name: /Tom réfléchit/ })).toBeVisible();
		expect(calls[0].url).toBe(`/api/games/polonais-masque/duel/${ID}/move`);
		expect(calls[0].body).toMatchObject({ type: 'ask', version: 4 });
		expect(typeof (calls[0].body as { question: unknown }).question).toBe('string');
	});

	it('Tom me pose une question : je réponds oui ou non', async () => {
		const calls = server(reply(duel({ turn: 1, phase: 'trapping', version: 5 })));
		board(duel({ turn: 1, phase: 'answering', pendingQuestion: { kind: 'even' } }));
		await expect.element(page.getByRole('heading', { name: 'Tom te demande :' })).toBeVisible();
		await page.getByRole('button', { name: 'Non', exact: true }).click();
		expect(calls[0].body).toEqual({ type: 'answer', value: false, version: 4 });
	});

	it('la partie a bougé (409 stale) : relue sans alerte', async () => {
		const calls = server(
			reply({ error: 'La partie a bougé : elle a été relue.', code: 'stale' }, 409),
			reply(duel({ turn: 1, version: 6 }))
		);
		board(
			duel({
				phase: 'trapping',
				exchanges: [{ asker: 0, question: { kind: 'even' }, given: false, truth: false }]
			})
		);
		await page.getByRole('button', { name: 'Fin de mon tour' }).click();
		await expect.element(page.getByRole('heading', { name: /Tom réfléchit/ })).toBeVisible();
		expect(calls.map((c) => c.method)).toEqual(['POST', 'GET']);
		expect(page.getByRole('alert').elements()).toHaveLength(0);
	});

	it('pendant le tour de Tom (D26), je passe une carte à la trappe : la trappe entière est envoyée', async () => {
		const calls = server(reply(duel({ turn: 1, trap: [{ card: 3, afterExchange: null }] })));
		board(duel({ turn: 1 }));
		const three = page.getByRole('button', { name: '3', exact: true });
		await three.click();
		await expect.element(three).toHaveAttribute('aria-pressed', 'true');
		expect(calls[0]).toMatchObject({
			url: `/api/games/polonais-masque/duel/${ID}/trap`,
			method: 'PUT',
			body: { cards: [3] }
		});
	});

	it('dernière minute (D21) : le compte à rebours chez celui qui doit jouer', async () => {
		server();
		board(duel({ deadline: new Date(Date.now() + 40_000).toISOString() }));
		await expect.element(page.getByText(/Il te reste 0:[34]\d pour jouer/)).toBeVisible();
	});

	it('ma réponse fausse est corrigée (D3)', async () => {
		server();
		board(
			duel({
				turn: 1,
				phase: 'trapping',
				exchanges: [{ asker: 1, question: { kind: 'even' }, given: true, truth: false }]
			})
		);
		await expect
			.element(
				page.getByText('Tu as répondu oui, mais 7 n’est pas pair. Tom rejoue.', { exact: true })
			)
			.toBeVisible();
	});

	it('abandonner demande une confirmation, puis envoie « resign »', async () => {
		const calls = server(
			reply(
				duel({
					status: 'finished',
					phase: 'finished',
					end: { winner: 1, reason: 'resigned', opponentSecret: 42, wrongTraps: [] }
				})
			)
		);
		board(duel());
		await page.getByRole('button', { name: 'Abandonner la partie' }).click();
		expect(calls).toHaveLength(0);
		await page.getByRole('button', { name: 'Oui, abandonner' }).click();
		await expect
			.element(page.getByText('Tu as abandonné. Le Polonais de Tom était 42.', { exact: true }))
			.toBeVisible();
		expect(calls[0].body).toEqual({ type: 'resign', version: 4 });
	});
});

describe('DuelBoard — fin', () => {
	it('le texte de la raison, le Polonais de Tom dans la grille, et « Nouveau défi » (D22)', async () => {
		const calls = server(
			reply({ duelId: '00000000-0000-4000-8000-0000000000bb', existing: false })
		);
		const { navigate } = board(
			duel({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: { winner: 0, reason: 'timeout', opponentSecret: 42, wrongTraps: [] }
			})
		);
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		await expect
			.element(
				page.getByText('Tom n’a pas joué à temps : tu gagnes. Son Polonais était 42.', {
					exact: true
				})
			)
			.toBeVisible();
		await expect
			.element(page.getByRole('listitem').filter({ hasText: 'le Polonais' }))
			.toHaveTextContent(/^42/);
		await page.getByRole('button', { name: 'Nouveau défi' }).click();
		await vi.waitFor(() =>
			expect(navigate).toHaveBeenCalledWith(
				'/games/polonais-masque/duel/00000000-0000-4000-8000-0000000000bb'
			)
		);
		expect(calls[0]).toMatchObject({ url: '/api/games/polonais-masque/duel', method: 'POST' });
	});
});
