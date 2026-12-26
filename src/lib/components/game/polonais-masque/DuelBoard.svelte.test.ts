/**
 * Le Polonais masqué, duel (lot 3c) : ce que voit et touche chaque joueur.
 * Le serveur (lot 3b) est remplacé par un faux `fetch` ; le canal, par une fonction
 * qui garde l'écouteur pour simuler une annonce `moved`.
 * Décisions : docs/archive/wip/qui-est-ce-progress.md (D3, D21, D22, D24 à D26).
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import type { DuelView, InvitationView } from '#lib/server/polonais-masque/duel.ts';
import { cardLabel } from '#lib/games/polonais-masque/packs.ts';
import { figureLabel } from '#lib/games/polonais-masque/figures.ts';
import { fractionCard } from '#lib/games/polonais-masque/fractions.ts';
import { drawGrid } from '#lib/games/polonais-masque/grid.ts';
import DuelBoard from './DuelBoard.svelte';

const ID = '00000000-0000-4000-8000-0000000000aa';
const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function duel(overrides: Partial<DuelView> = {}): DuelView {
	return {
		kind: 'duel',
		duelId: ID,
		pack: 'entiers-2-99',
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

async function board(initial: DuelView | InvitationView, extra: Record<string, unknown> = {}) {
	let moved: ((version: number) => void) | undefined;
	const navigate = vi.fn();
	await render(DuelBoard, {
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
		await board({
			kind: 'invitation',
			duelId: ID,
			pack: 'entiers-2-99',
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
		await render(DuelBoard, {
			initial: {
				kind: 'invitation',
				duelId: ID,
				pack: 'entiers-2-99',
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
		await board(
			{
				kind: 'invitation',
				duelId: ID,
				pack: 'entiers-2-99',
				creatorFirstName: 'Léa',
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			},
			{ canPlay: false }
		);
		await expect
			.element(page.getByRole('button', { name: 'Accepter' }))
			.toHaveAttribute('aria-disabled', 'true');
		await expect.element(page.getByText(/Consentement parental requis/)).toBeVisible();
	});
});

describe('DuelBoard — attente du créateur', () => {
	it('le lien du défi et « Copier » ; une annonce fait relire la partie, qui démarre', async () => {
		const calls = server(reply(duel({ version: 1 })));
		const { announce } = await board(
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
			).toMatch(new RegExp(`/games/cache-cache/duel/${ID}$`))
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
		await board(duel());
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
		await board(duel({ turn: 1, phase: 'answering', pendingQuestion: { kind: 'even' } }));
		await expect.element(page.getByRole('heading', { name: 'Tom te demande :' })).toBeVisible();
		await page.getByRole('button', { name: 'Non', exact: true }).click();
		expect(calls[0].body).toEqual({ type: 'answer', value: false, version: 4 });
	});

	it('la partie a bougé (409 stale) : relue sans alerte', async () => {
		const calls = server(
			reply({ error: 'La partie a bougé : elle a été relue.', code: 'stale' }, 409),
			reply(duel({ turn: 1, version: 6 }))
		);
		await board(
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
		await board(duel({ turn: 1 }));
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
		await board(duel({ deadline: new Date(Date.now() + 40_000).toISOString() }));
		await expect.element(page.getByText(/Il te reste 0:[34]\d pour jouer/)).toBeVisible();
	});

	it('ma réponse fausse est corrigée (D3)', async () => {
		server();
		await board(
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
					end: { winner: 1, reason: 'resigned', opponentSecret: 42, wrongTraps: [], reward: null }
				})
			)
		);
		await board(duel());
		await page.getByRole('button', { name: 'Abandonner la partie' }).click();
		expect(calls).toHaveLength(0);
		// le focus va au choix le plus sûr, et la question nomme le groupe
		await expect.element(page.getByRole('button', { name: 'Continuer la partie' })).toHaveFocus();
		await expect
			.element(page.getByRole('group', { name: 'Abandonner donne la partie à Tom.' }))
			.toBeVisible();
		await page.getByRole('button', { name: 'Oui, abandonner' }).click();
		await expect
			.element(page.getByText('Tu as abandonné. La carte cachée de Tom était 42.', { exact: true }))
			.toBeVisible();
		expect(calls[0].body).toEqual({ type: 'resign', version: 4 });
	});
});

describe('DuelBoard — concurrence', () => {
	/** Faux serveur à réponses retenues : chaque appel attend qu'on le libère */
	function heldServer() {
		const calls: { url: string; method: string; body: unknown; release: (r: Response) => void }[] =
			[];
		vi.stubGlobal(
			'fetch',
			vi.fn(
				(url: string, init?: RequestInit) =>
					new Promise<Response>((resolve) => {
						calls.push({
							url,
							method: init?.method ?? 'GET',
							body: init?.body ? JSON.parse(String(init.body)) : null,
							release: resolve
						});
					})
			)
		);
		return calls;
	}

	it('deux touchers rapprochés : un envoi à la fois, le second porte les deux cartes', async () => {
		const calls = heldServer();
		await board(duel({ turn: 1 }));
		await page.getByRole('button', { name: '3', exact: true }).click();
		await page.getByRole('button', { name: '7', exact: true }).click();
		await vi.waitFor(() => expect(calls).toHaveLength(1));
		expect(calls[0].body).toEqual({ cards: [3] });
		calls[0].release(reply(duel({ turn: 1, trap: [{ card: 3, afterExchange: null }] })));
		await vi.waitFor(() => expect(calls).toHaveLength(2));
		expect(calls[1].body).toEqual({ cards: [3, 7] });
		calls[1].release(
			reply(
				duel({
					turn: 1,
					trap: [
						{ card: 3, afterExchange: null },
						{ card: 7, afterExchange: null }
					]
				})
			)
		);
		await expect
			.element(page.getByRole('button', { name: '7', exact: true }))
			.toHaveAttribute('aria-pressed', 'true');
		await expect
			.element(page.getByRole('button', { name: '3', exact: true }))
			.toHaveAttribute('aria-pressed', 'true');
	});

	it('une relecture partie avant un toucher n’efface pas la carte touchée', async () => {
		const calls = heldServer();
		const { announce } = await board(duel({ turn: 1 }));
		announce(5);
		await vi.waitFor(() => expect(calls).toHaveLength(1));
		await page.getByRole('button', { name: '3', exact: true }).click();
		await vi.waitFor(() => expect(calls).toHaveLength(2));
		calls[1].release(reply(duel({ turn: 1, trap: [{ card: 3, afterExchange: null }] })));
		// la relecture, partie avant le toucher, revient après, sans la carte 3
		calls[0].release(reply(duel({ turn: 1 })));
		await new Promise((r) => setTimeout(r, 100));
		await expect
			.element(page.getByRole('button', { name: '3', exact: true }))
			.toHaveAttribute('aria-pressed', 'true');
	});

	it('après « Accepter », une vieille relecture de l’invitation ne la fait pas revenir', async () => {
		const calls = heldServer();
		await board({
			kind: 'invitation',
			duelId: ID,
			pack: 'entiers-2-99',
			creatorFirstName: 'Léa',
			expiresAt: new Date(Date.now() + 3_600_000).toISOString()
		});
		document.dispatchEvent(new Event('visibilitychange'));
		await vi.waitFor(() => expect(calls).toHaveLength(1));
		await page.getByRole('button', { name: 'Accepter' }).click();
		await vi.waitFor(() => expect(calls).toHaveLength(2));
		calls[1].release(reply(duel({ me: 1, opponentFirstName: 'Léa' })));
		await expect.element(page.getByRole('heading', { name: /Léa réfléchit/ })).toBeVisible();
		calls[0].release(
			reply({
				kind: 'invitation',
				duelId: ID,
				pack: 'entiers-2-99',
				creatorFirstName: 'Léa',
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			})
		);
		await new Promise((r) => setTimeout(r, 100));
		await expect.element(page.getByRole('heading', { name: /Léa réfléchit/ })).toBeVisible();
	});

	it('le créateur dont l’invitation a expiré : « Ce défi a expiré » et « Nouveau défi »', async () => {
		server();
		await board(
			duel({
				status: 'waiting',
				version: 0,
				opponentFirstName: null,
				deadline: null,
				expiresAt: new Date(Date.now() - 1000).toISOString()
			})
		);
		await expect.element(page.getByRole('heading', { name: 'Ce défi a expiré.' })).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'Nouveau défi' })).toBeVisible();
	});
});

describe('DuelBoard — fin', () => {
	it('gagné en trouvant : la gidouille du jour est dite (lot 6, D43)', async () => {
		await board(
			duel({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: { winner: 0, reason: 'found', opponentSecret: 42, wrongTraps: [], reward: 'versee' }
			})
		);
		await expect
			.element(
				page.getByText('+1 gidouille : ta première victoire du jour à Cache-cache.', {
					exact: true
				})
			)
			.toBeVisible();
	});

	it('sans gidouille (abandon, délai) : aucune phrase de gidouille', async () => {
		await board(
			duel({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: { winner: 0, reason: 'timeout', opponentSecret: 42, wrongTraps: [], reward: null }
			})
		);
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		expect(document.body.textContent ?? '').not.toMatch(/gidouille/i);
	});

	it('le texte de la raison, le Polonais de Tom dans la grille, et « Nouveau défi » (D22)', async () => {
		const calls = server(
			reply({ duelId: '00000000-0000-4000-8000-0000000000bb', existing: false })
		);
		const { navigate } = await board(
			duel({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: { winner: 0, reason: 'timeout', opponentSecret: 42, wrongTraps: [], reward: null }
			})
		);
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		await expect
			.element(
				page.getByText('Tom n’a pas joué à temps : tu gagnes. Sa carte cachée était 42.', {
					exact: true
				})
			)
			.toBeVisible();
		await expect
			.element(page.getByRole('listitem').filter({ hasText: 'la carte cachée' }))
			.toHaveTextContent(/^42/);
		await page.getByRole('button', { name: 'Nouveau défi' }).click();
		await vi.waitFor(() =>
			expect(navigate).toHaveBeenCalledWith(
				'/games/cache-cache/duel/00000000-0000-4000-8000-0000000000bb'
			)
		);
		expect(calls[0]).toMatchObject({ url: '/api/games/polonais-masque/duel', method: 'POST' });
	});
});

describe('DuelBoard — pack des fractions (lot 4c)', () => {
	/** 24 fractions : les 6 de dénominateur 2, les 9 de 3, puis 9 de 4 */
	const FRACTIONS = Array.from({ length: 24 }, (_, i) => i);
	const TROIS_QUARTS = fractionCard(3, 4);

	it('l’invitation dit avec quelles cartes on joue', async () => {
		server();
		await board({
			kind: 'invitation',
			duelId: ID,
			pack: 'fractions',
			creatorFirstName: 'Léa',
			expiresAt: new Date(Date.now() + 3_600_000).toISOString()
		});
		await expect.element(page.getByText('Cartes : Les fractions')).toBeVisible();
	});

	it('le créateur en attente voit aussi le pack', async () => {
		server();
		await board(
			duel({
				pack: 'fractions',
				grid: FRACTIONS,
				mySecret: TROIS_QUARTS,
				status: 'waiting',
				opponentFirstName: null,
				deadline: null,
				expiresAt: new Date(Date.now() + 3_600_000).toISOString()
			})
		);
		await expect.element(page.getByText('Cartes : Les fractions')).toBeVisible();
	});

	it('les questions du pack, et mon Polonais en fraction', async () => {
		const calls = server(
			reply(
				duel({
					pack: 'fractions',
					grid: FRACTIONS,
					mySecret: TROIS_QUARTS,
					version: 5,
					phase: 'answering',
					pendingQuestion: { kind: 'frac_integer' }
				})
			)
		);
		await board(duel({ pack: 'fractions', grid: FRACTIONS, mySecret: TROIS_QUARTS }));
		// Le Polonais : lu « 3/4 », jamais son numéro de carte
		await expect.element(page.getByText('Ta carte cachée :')).toHaveTextContent(/3\/4/);
		await expect
			.element(page.getByText('Ta carte cachée :'))
			.not.toHaveTextContent(new RegExp(`\\b${TROIS_QUARTS}\\b`));

		await page.getByRole('combobox', { name: 'Choisis une question' }).click();
		// Les questions des fractions seulement : « Ton nombre est-il pair ? » des entiers n'y est pas
		const pairs = page.getByRole('option', { name: /pair/i }).elements();
		expect(pairs.map((o) => o.textContent?.trim())).toEqual(['Son numérateur est-il pair ?']);
		await expect
			.element(page.getByRole('option', { name: /nombre entier/i }).first())
			.toBeVisible();
		await page
			.getByRole('option', { name: /nombre entier/i })
			.first()
			.click();
		await page.getByRole('button', { name: 'Demander' }).click();
		await vi.waitFor(() =>
			expect(calls[0]?.body).toMatchObject({ type: 'ask', question: 'frac_integer' })
		);
	});

	it('« Est-ce … ? » propose les fractions de la grille', async () => {
		server();
		await board(duel({ pack: 'fractions', grid: FRACTIONS, mySecret: TROIS_QUARTS }));
		await page.getByRole('combobox', { name: /Est-ce/ }).click();
		await expect.element(page.getByRole('option', { name: 'Est-ce 1/2 ?' })).toBeVisible();
		expect(page.getByRole('option', { name: 'Est-ce 0 ?' }).elements()).toHaveLength(0);
	});

	it('« Nouveau défi » garde le pack de la partie', async () => {
		const calls = server(
			reply({ duelId: '00000000-0000-4000-8000-0000000000bb', existing: false })
		);
		await board(
			duel({
				pack: 'fractions',
				grid: FRACTIONS,
				mySecret: TROIS_QUARTS,
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: { winner: 0, reason: 'resigned', opponentSecret: 0, wrongTraps: [], reward: null }
			})
		);
		await expect
			.element(
				page.getByText('Tom a abandonné : tu gagnes. Sa carte cachée était 1/2.', { exact: true })
			)
			.toBeVisible();
		await page.getByRole('button', { name: 'Nouveau défi' }).click();
		await vi.waitFor(() => expect(calls[0]?.body).toEqual({ pack: 'fractions' }));
	});
});

describe('DuelBoard — pack des figures (lot 5c)', () => {
	const FIGURES = drawGrid(() => 0.37, 'figures');
	// Mon Polonais : la figure C ; celui de Tom : la figure B
	const MINE = FIGURES[2];
	const figures = (overrides: Partial<DuelView> = {}) =>
		duel({ pack: 'figures', grid: FIGURES, mySecret: MINE, ...overrides });

	it('mon Polonais est dessiné, avec sa lettre, jamais son nom (D34)', async () => {
		server();
		await board(figures());
		const strip = page.getByText('Ta carte cachée :');
		await expect.element(strip).toHaveTextContent(/Figure\s*C/);
		expect(strip.element().querySelector('svg')).not.toBeNull();
	});

	/** Aucun nom de figure de la grille (« le carré »…) dans la page, tant que la partie dure */
	function expectNoFigureName() {
		const text = document.body.textContent ?? '';
		for (const card of FIGURES) expect(text, figureLabel(card)).not.toContain(figureLabel(card));
	}

	it('pendant la partie, aucun nom de figure dans la page (D34)', async () => {
		server();
		await board(figures());
		await expect.element(page.getByRole('button', { name: 'Demander' })).toBeVisible();
		expectNoFigureName();
	});

	it('« Est-ce … ? » propose les figures par leur lettre, jamais par leur nom', async () => {
		server();
		await board(figures());
		const trigger = page.getByRole('combobox', { name: /Est-ce/ });
		await expect.element(trigger).toHaveAccessibleName(/Choisis la figure à deviner/);
		await trigger.click();
		const options = page
			.getByRole('option', { name: /^Est-ce/ })
			.elements()
			.map((o) => o.textContent?.trim());
		expect(options).toEqual([...'ABCDEFGHIJKLMNOPQRSTUVWX'].map((l) => `Est-ce la figure ${l} ?`));
	});

	it('les phrases parlent de figures, pas de nombres', async () => {
		server();
		await board(
			figures({
				turn: 0,
				phase: 'trapping',
				exchanges: [
					{ asker: 0, question: { kind: 'fig_sides', sides: 3 }, given: true, truth: true }
				]
			})
		);
		await expect
			.element(page.getByText(/Passe à la trappe les figures qui ne peuvent plus/))
			.toBeVisible();
	});

	it('à sa question, je réponds en voyant MA figure, petite et lettrée', async () => {
		server();
		await board(
			figures({ turn: 1, phase: 'answering', pendingQuestion: { kind: 'fig_right_angle' } })
		);
		await expect.element(page.getByRole('button', { name: 'Oui' })).toBeVisible();
		// La phrase est coupée par le dessin : on lit le paragraphe de la question en entier
		const question = document.querySelector('p.text-lg')?.textContent ?? '';
		expect(question).toMatch(/\(ta\s+figure\s*:\s*Figure\s*C\s*\)/);
		expect(document.querySelector('p.text-lg svg')).not.toBeNull();
		expectNoFigureName();
	});

	it('en attendant : « tu peux passer des figures à la trappe »', async () => {
		server();
		await board(figures({ turn: 1, phase: 'asking' }));
		await expect.element(page.getByText(/tu peux passer des figures à la trappe/)).toBeVisible();
	});

	it('à la fin, les figures sont nommées (lettre et nom)', async () => {
		server();
		await board(
			figures({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: {
					winner: 0,
					reason: 'resigned',
					opponentSecret: FIGURES[1],
					wrongTraps: [],
					reward: null
				}
			})
		);
		await expect
			.element(
				page.getByText(
					`Tom a abandonné : tu gagnes. Sa carte cachée était la figure B (${figureLabel(FIGURES[1])}).`,
					{ exact: true }
				)
			)
			.toBeVisible();
	});

	it('le bilan de fin montre une trappe fautive par sa lettre et son dessin', async () => {
		server();
		await board(
			figures({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: {
					winner: 1,
					reason: 'found',
					opponentSecret: FIGURES[1],
					wrongTraps: [{ card: FIGURES[1], exchanges: [] }],
					reward: null
				}
			})
		);
		await expect.element(page.getByText(/Une figure est passée/)).toBeVisible();
		const item = document.querySelector('li.border-destructive\\/40');
		expect(item?.textContent ?? '').toMatch(/Figure\s*B/);
		expect(item?.querySelector('svg')).not.toBeNull();
	});
});

describe('DuelBoard — pack des courbes (lot 7c)', () => {
	const CURVES = drawGrid(() => 0.37, 'courbes');
	// Ma courbe cachée : la courbe C ; celle de Tom : la courbe B
	const MINE = CURVES[2];
	const courbes = (overrides: Partial<DuelView> = {}) =>
		duel({ pack: 'courbes', grid: CURVES, mySecret: MINE, ...overrides });

	/** Aucune formule de la grille dans la page, tant que la partie dure (D46) */
	function expectNoFormula() {
		const text = document.body.textContent ?? '';
		for (const card of CURVES)
			expect(text, cardLabel('courbes', card)).not.toContain(cardLabel('courbes', card));
	}

	it('24 courbes tracées, la fenêtre dite une fois, aucune formule pendant la partie', async () => {
		server();
		await board(courbes());
		await expect.element(page.getByRole('button', { name: 'Demander' })).toBeVisible();
		expect(page.getByText(/tracée pour x de −4 à 4/).elements()).toHaveLength(1);
		expect(document.querySelectorAll('svg polyline').length).toBeGreaterThanOrEqual(24);
		expectNoFormula();
	});

	it('ma courbe cachée est tracée, avec sa lettre', async () => {
		server();
		await board(courbes());
		const strip = page.getByText('Ta carte cachée :');
		await expect.element(strip).toHaveTextContent(/Courbe\s*C/);
		expect(strip.element().querySelector('svg')).not.toBeNull();
	});

	it('« Est-ce … ? » propose les courbes par leur lettre', async () => {
		server();
		await board(courbes());
		const trigger = page.getByRole('combobox', { name: /Est-ce/ });
		await expect.element(trigger).toHaveAccessibleName(/Choisis la courbe à deviner/);
		await trigger.click();
		const options = page
			.getByRole('option', { name: /^Est-ce/ })
			.elements()
			.map((o) => o.textContent?.trim());
		expect(options).toEqual([...'ABCDEFGHIJKLMNOPQRSTUVWX'].map((l) => `Est-ce la courbe ${l} ?`));
	});

	it('à sa question, je réponds en voyant MA courbe, petite et lettrée', async () => {
		server();
		await board(
			courbes({ turn: 1, phase: 'answering', pendingQuestion: { kind: 'curve_increasing' } })
		);
		await expect.element(page.getByRole('button', { name: 'Oui' })).toBeVisible();
		const question = document.querySelector('p.text-lg')?.textContent ?? '';
		expect(question).toMatch(/\(ta\s+courbe\s*:\s*Courbe\s*C\s*\)/);
		expect(document.querySelector('p.text-lg svg')).not.toBeNull();
		expectNoFormula();
	});

	it('à la fin, les courbes sont nommées par leur lettre et leur formule', async () => {
		server();
		await board(
			courbes({
				status: 'finished',
				phase: 'finished',
				deadline: null,
				end: {
					winner: 0,
					reason: 'resigned',
					opponentSecret: CURVES[1],
					wrongTraps: [],
					reward: null
				}
			})
		);
		await expect
			.element(
				page.getByText(
					`Tom a abandonné : tu gagnes. Sa carte cachée était la courbe B (${cardLabel('courbes', CURVES[1])}).`,
					{ exact: true }
				)
			)
			.toBeVisible();
	});
});
