/**
 * Cache-cache, partie solo : ce que l'élève voit et touche (lot 2,
 * docs/wip/qui-est-ce-progress.md). La logique est testée dans src/lib/games/polonais-masque/.
 */
import { createRawSnippet } from 'svelte';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import {
	cardLabel,
	drawGrid,
	figureLabel,
	figureQuestionFact,
	fractionLabel,
	newGame,
	parseSoloSave,
	serializeSoloSave,
	SOLO_STORAGE_KEY,
	studentAsks,
	trap,
	type GameState,
	type MoveResult
} from '#lib/games/polonais-masque/index.ts';
import PolonaisMasque from './PolonaisMasque.svelte';

const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

function cards() {
	return page.getByRole('list', { name: /Ta grille/ }).getByRole('button');
}

beforeEach(() => localStorage.clear());

describe('PolonaisMasque', () => {
	it('sans partie gardée : on choisit son adversaire, puis la grille de 24 nombres s’affiche', async () => {
		await render(PolonaisMasque);
		await page.getByRole('button', { name: /Le Galopin/ }).click();
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		expect(cards().elements()).toHaveLength(24);
		expect(localStorage.getItem(SOLO_STORAGE_KEY)).not.toBeNull();
	});

	it('un nombre touché passe à la trappe, touché à nouveau il en sort', async () => {
		await render(PolonaisMasque);
		await page.getByRole('button', { name: /Le Czar/ }).click();
		const first = cards().first();
		await first.click();
		await expect.element(first).toHaveAttribute('aria-pressed', 'true');
		await first.click();
		await expect.element(first).toHaveAttribute('aria-pressed', 'false');
	});

	it('reprend la partie gardée : la réponse de l’ordinateur et la trappe', async () => {
		// Polonais de l'ordinateur : 42, pair
		let state = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		state = ok(trap(state, 0, 3));
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque);
		await expect
			.element(page.getByRole('heading', { name: /Le Czar répond/ }))
			.toHaveTextContent(/oui/);
		await expect
			.element(page.getByRole('button', { name: '3', exact: true }))
			.toHaveAttribute('aria-pressed', 'true');
		await expect.element(page.getByText('Ta carte cachée :')).toHaveTextContent('7');
	});

	it('une sauvegarde illisible est ignorée : retour au choix de l’adversaire', async () => {
		localStorage.setItem(SOLO_STORAGE_KEY, '{abîmée');
		await render(PolonaisMasque);
		await expect
			.element(page.getByRole('heading', { name: 'Choisis ton adversaire' }))
			.toBeVisible();
	});

	it('une réponse fausse de l’élève est corrigée sous ses yeux, et l’ordinateur rejoue', async () => {
		// au tour de l'ordinateur, qui demande « pair ? » ; Polonais de l'élève : 7
		let state = newGame(GRID, [7, 42]);
		state = { ...state, turn: 1, phase: 'answering', pendingQuestion: { kind: 'even' } };
		localStorage.setItem(
			SOLO_STORAGE_KEY,
			serializeSoloSave({ version: 1, level: 'galopin', state })
		);
		await render(PolonaisMasque);
		await page.getByRole('button', { name: 'Oui', exact: true }).click();
		// la phrase est à l'écran, et dans la zone lue par le lecteur d'écran
		await expect
			.element(page.getByRole('status'))
			.toHaveTextContent(/Tu as répondu oui, mais 7 n’est pas pair/);
		const correction = page.getByText(/Tu as répondu oui, mais 7 n’est pas pair/).last();
		await expect.element(correction).toBeVisible();
		// l'ordinateur rejoue : sa nouvelle question arrive, la correction reste sous les yeux
		await expect
			.element(page.getByRole('heading', { name: /Le Galopin te demande/ }), { timeout: 3000 })
			.toBeVisible();
		await expect.element(correction).toBeVisible();
	});

	it('l’élève peut abandonner en cours de partie : retour au choix, sauvegarde effacée', async () => {
		await render(PolonaisMasque);
		await page.getByRole('button', { name: /Le Czar/ }).click();
		await page.getByRole('button', { name: 'Abandonner la partie' }).click();
		await expect
			.element(page.getByRole('heading', { name: 'Choisis ton adversaire' }))
			.toBeVisible();
		expect(localStorage.getItem(SOLO_STORAGE_KEY)).toBeNull();
	});

	it('le bouton touché disparu, le focus va au titre du panneau', async () => {
		await render(PolonaisMasque);
		await page.getByRole('button', { name: /Le Galopin/ }).click();
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toHaveFocus();
	});

	it('en fin de partie, la grille n’est plus que du texte, et le Polonais y est nommé', async () => {
		// l'élève devine 42 : gagné
		const state = {
			...newGame(GRID, [7, 42]),
			phase: 'finished' as const,
			outcome: { winner: 0 as const, reason: 'found' as const }
		};
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque);
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		expect(cards().elements()).toHaveLength(0);
		await expect
			.element(page.getByRole('listitem').filter({ hasText: 'la carte cachée' }))
			.toHaveTextContent(/^42/);
	});

	it('le pack des nombres est choisi d’office ; on peut prendre les fractions', async () => {
		await render(PolonaisMasque);
		const numbers = page.getByRole('button', { name: /Les nombres de 2 à 99/ });
		const fractions = page.getByRole('button', { name: /Les fractions/ });
		await expect.element(numbers).toHaveAttribute('aria-pressed', 'true');
		await expect.element(fractions).toHaveAttribute('aria-pressed', 'false');
		await fractions.click();
		await expect.element(fractions).toHaveAttribute('aria-pressed', 'true');
		await page.getByRole('button', { name: /Le Galopin/ }).click();
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		const names = cards()
			.elements()
			.map((el) => el.textContent?.trim() ?? '');
		expect(names).toHaveLength(24);
		for (const name of names) expect(name).toMatch(/^\d+\/\d+/);
		expect(parseSoloSave(localStorage.getItem(SOLO_STORAGE_KEY))?.state.pack).toBe('fractions');
	});

	it('reprend une partie de fractions : cartes, trappe et Polonais en fractions', async () => {
		const grid = drawGrid(() => 0.37, 'fractions');
		let state = newGame(grid, [grid[0], grid[1]], 'fractions');
		state = ok(trap(state, 0, grid[2]));
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque);
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		await expect
			.element(page.getByRole('button', { name: fractionLabel(grid[2]), exact: true }))
			.toHaveAttribute('aria-pressed', 'true');
		await expect
			.element(page.getByText('Ta carte cachée :'))
			.toHaveTextContent(fractionLabel(grid[0]));
	});

	it('les figures : 24 cartes dessinées, désignées par une lettre de A à X, avec défi (lot 5c)', async () => {
		const challenge = createRawSnippet(() => ({ render: () => '<p>Défier un camarade</p>' }));
		await render(PolonaisMasque, { challenge });
		await expect.element(page.getByText('Défier un camarade')).toBeVisible();
		await page.getByRole('button', { name: /Les figures/ }).click();
		await expect.element(page.getByText('Défier un camarade')).toBeVisible();
		await expect.element(page.getByText(/pas encore contre un camarade/)).not.toBeInTheDocument();
		await page.getByRole('button', { name: /Le Galopin/ }).click();
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		const names = cards()
			.elements()
			.map((el) => el.textContent?.replace(/\s+/g, ' ').trim() ?? '');
		expect(names).toEqual([...'ABCDEFGHIJKLMNOPQRSTUVWX'].map((l) => `Figure ${l}`));
		expect(cards().first().element().querySelector('svg')).not.toBeNull();
		await expect.element(page.getByText(/Il reste 24\s+figures/)).toBeVisible();
	});

	it('les figures : à la fin, le Polonais est nommé, et le bilan dit pourquoi (D34)', async () => {
		const grid = drawGrid(() => 0.37, 'figures');
		// Polonais de l'élève : la figure A ; de l'ordinateur : la figure B, passée à la trappe trop tôt
		let state = newGame(grid, [grid[0], grid[1]], 'figures');
		const question = { kind: 'fig_sides', sides: 3 } as const;
		state = ok(studentAsks(state, question));
		state = ok(trap(state, 0, grid[1]));
		state = {
			...state,
			phase: 'finished',
			outcome: { winner: 1, reason: 'found' }
		};
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque);
		await expect.element(page.getByRole('heading', { name: 'Perdu…' })).toBeVisible();
		await expect
			.element(page.getByText(/a trouvé ta carte cachée/).last())
			.toHaveTextContent(
				`Le Czar a trouvé ta carte cachée, la figure A (${figureLabel(grid[0])}). La sienne était la figure B (${figureLabel(grid[1])}).`
			);
		await expect
			.element(page.getByText(/Une figure est passée\s+à la trappe alors\s+qu'elle pouvait/))
			.toBeVisible();
		await expect
			.element(page.getByText(figureQuestionFact(grid[1], question), { exact: false }))
			.toBeVisible();
	});
});

describe('PolonaisMasque — le pack des courbes (lot 7b)', () => {
	it('24 courbes tracées, une lettre de A à X, la fenêtre dite une fois ; pas de défi (7c)', async () => {
		const challenge = createRawSnippet(() => ({ render: () => '<p>Défier un camarade</p>' }));
		await render(PolonaisMasque, { challenge });
		await page.getByRole('button', { name: /Les courbes/ }).click();
		await expect.element(page.getByText('Défier un camarade')).not.toBeInTheDocument();
		await page.getByRole('button', { name: /Le Galopin/ }).click();
		await expect.element(page.getByRole('heading', { name: 'À toi de jouer' })).toBeVisible();
		const names = cards()
			.elements()
			.map((el) => el.textContent?.replace(/\s+/g, ' ').trim() ?? '');
		expect(names).toEqual([...'ABCDEFGHIJKLMNOPQRSTUVWX'].map((l) => `Courbe ${l}`));
		expect(cards().first().element().querySelector('svg polyline')).not.toBeNull();
		await expect.element(page.getByText(/Il reste 24\s+courbes/)).toBeVisible();
		expect(page.getByText(/tracée pour x de −4 à 4/).elements()).toHaveLength(1);
	});

	it('à la fin, les courbes sont nommées par leur lettre et leur formule', async () => {
		const grid = drawGrid(() => 0.37, 'courbes');
		const state: GameState = {
			...newGame(grid, [grid[0], grid[1]], 'courbes'),
			phase: 'finished',
			outcome: { winner: 1, reason: 'found' }
		};
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque);
		await expect
			.element(page.getByText(/a trouvé ta carte cachée/).last())
			.toHaveTextContent(
				`Le Czar a trouvé ta carte cachée, la courbe A (${cardLabel('courbes', grid[0])}). La sienne était la courbe B (${cardLabel('courbes', grid[1])}).`
			);
	});
});

describe('PolonaisMasque — la gidouille d’une victoire (lot 6)', () => {
	const ELEVE = { role: 'student', hasSchool: true, canPlay: true };

	/** Partie gardée, à l'élève de jouer ; le Polonais de l'ordinateur est 42 */
	function partieAGagner(level: 'galopin' | 'czar' = 'czar') {
		localStorage.setItem(
			SOLO_STORAGE_KEY,
			serializeSoloSave({ version: 1, level, state: newGame(GRID, [7, 42]) })
		);
	}

	async function devine(card: string) {
		await page.getByRole('combobox', { name: /Est-ce/ }).click();
		await page.getByRole('option', { name: `Est-ce ${card} ?`, exact: true }).click();
		await page.getByRole('button', { name: 'Deviner' }).click();
	}

	function server(body: unknown, status = 200) {
		const calls: { url: string; body: unknown }[] = [];
		vi.stubGlobal(
			'fetch',
			vi.fn(async (url: string, init?: RequestInit) => {
				calls.push({ url, body: init?.body ? JSON.parse(String(init.body)) : null });
				return new Response(JSON.stringify(body), { status });
			})
		);
		return calls;
	}

	afterEach(() => vi.unstubAllGlobals());

	it('un élève gagne : la victoire part au serveur (pack, adversaire), « +1 gidouille »', async () => {
		const calls = server({ reward: 'versee' });
		partieAGagner('galopin');
		await render(PolonaisMasque, { player: ELEVE });
		await devine('42');
		await expect
			.element(page.getByText('+1 gidouille : ta première victoire du jour à Cache-cache.'))
			.toBeVisible();
		expect(calls).toEqual([
			{
				url: '/api/games/polonais-masque/solo/win',
				body: { pack: 'entiers-2-99', level: 'galopin' }
			}
		]);
	});

	it('gidouille déjà gagnée : il le lit', async () => {
		server({ reward: 'deja_gagnee' });
		partieAGagner();
		await render(PolonaisMasque, { player: ELEVE });
		await devine('42');
		await expect.element(page.getByText('Ta gidouille du jour est déjà gagnée.')).toBeVisible();
	});

	it('le serveur en panne : « réessaie », et Réessayer renvoie', async () => {
		const calls = server({ error: 'panne' }, 500);
		partieAGagner();
		await render(PolonaisMasque, { player: ELEVE });
		await devine('42');
		await expect.element(page.getByText(/Gidouille non enregistrée/)).toBeVisible();
		await page.getByRole('button', { name: 'Réessayer' }).click();
		await vi.waitFor(() => expect(calls).toHaveLength(2));
	});

	it('un visiteur gagne : invité à se connecter, rien n’est envoyé', async () => {
		const calls = server({ reward: 'versee' });
		partieAGagner();
		await render(PolonaisMasque, { player: null });
		await devine('42');
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		await expect
			.element(page.getByRole('link', { name: 'Connecte-toi' }))
			.toHaveAttribute('href', '/auth/login');
		expect(calls).toHaveLength(0);
	});

	it('perdu : ni envoi ni phrase de gidouille', async () => {
		const calls = server({ reward: 'versee' });
		partieAGagner();
		await render(PolonaisMasque, { player: ELEVE });
		await devine('3');
		await expect.element(page.getByRole('heading', { name: 'Perdu…' })).toBeVisible();
		expect(calls).toHaveLength(0);
		expect(document.body.textContent ?? '').not.toMatch(/gidouille/i);
	});

	it('une partie gagnée relue après un rechargement n’est pas renvoyée', async () => {
		const calls = server({ reward: 'versee' });
		const state = {
			...newGame(GRID, [7, 42]),
			phase: 'finished' as const,
			outcome: { winner: 0 as const, reason: 'found' as const }
		};
		localStorage.setItem(SOLO_STORAGE_KEY, serializeSoloSave({ version: 1, level: 'czar', state }));
		await render(PolonaisMasque, { player: ELEVE });
		await expect.element(page.getByRole('heading', { name: 'Gagné !' })).toBeVisible();
		expect(calls).toHaveLength(0);
	});
});
