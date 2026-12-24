/**
 * Une épure à l'écran (chantier `epures-achras`, étape 4) : ce que l'élève lit après
 * « Vérifier », ce qui part au serveur, et jamais de corrigé.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import EpurePartie from '../EpurePartie.svelte';
import type { VerdictEpure } from '#lib/games/epures/campagne.ts';
import type { FigureEpure, PartieEpure } from '#lib/games/epures/epures.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Médiatrice de [AB] : A(3 ; 4), B(7 ; 4), en 3 gestes */
const EPURE: FigureEpure = {
	enonce: 'À la règle et au compas, construis la médiatrice de $[AB]$.',
	budget: 3,
	source: [
		'fenetre: 0 ; 10 ; 0 ; 8',
		'outils: droite, compas, report',
		'verifier: droite m = mediatrice(A, B)',
		'gestes: 3',
		'tracer: c1 = cercle(A, passant=B)',
		'tracer: c2 = cercle(B, passant=A)',
		'tracer: P = intersection(c1, c2, 1)',
		'tracer: Q = intersection(c1, c2, 2)',
		'tracer: m = droite(P, Q)',
		'---',
		'A = point(3, 4)',
		'B = point(7, 4)',
		'segment(A, B)'
	].join('\n')
};
const A = { x: 3, y: 4 };
const B = { x: 7, y: 4 };
const H = 2 * Math.sqrt(3);
const P = { x: 5, y: 4 + H };
const Q = { x: 5, y: 4 - H };

// ============================================================================
// FONCTIONS
// ============================================================================

let mains: HTMLElement[] = [];
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	vi.unstubAllGlobals();
});

function serveur(...reponses: Response[]) {
	const fetchMock = vi.fn(
		async (_url: string, _init: RequestInit) =>
			reponses.shift() ?? new Response(null, { status: 500 })
	);
	vi.stubGlobal('fetch', fetchMock);
	return fetchMock;
}
const json = (corps: unknown) =>
	new Response(JSON.stringify(corps), { headers: { 'Content-Type': 'application/json' } });
const corps = (f: ReturnType<typeof serveur>, n: number): Record<string, unknown> =>
	JSON.parse(String(f.mock.calls[n][1].body));

async function ouvrir(
	envoyer = true,
	partie: PartieEpure = { numero: 1 },
	suites: { onenregistree?: () => void; onperimee?: () => void } = {}
) {
	const verdicts: VerdictEpure[] = [];
	const target = document.body.appendChild(document.createElement('main'));
	target.style.width = '600px';
	mains.push(target);
	await render(EpurePartie, {
		target,
		props: {
			epure: EPURE,
			partie,
			envoyer,
			onverdict: (v: VerdictEpure) => verdicts.push(v),
			...suites
		}
	});
	await expect.element(page.getByTestId('zone-de-trace')).toBeInTheDocument();
	return verdicts;
}

/** Touche la figure en coordonnées de la fenêtre 10 × 8 */
function toucher({ x, y }: { x: number; y: number }) {
	const zone = page.getByTestId('zone-de-trace').element();
	const r = zone.getBoundingClientRect();
	zone.dispatchEvent(
		new MouseEvent('click', {
			bubbles: true,
			clientX: r.left + (x / 10) * r.width,
			clientY: r.top + ((8 - y) / 8) * r.height
		})
	);
}
const bouton = (name: string | RegExp) => page.getByRole('button', { name, exact: true });
const compteur = () => page.getByTestId('compteur-gestes');

async function cercles() {
	await bouton('Compas').click();
	for (const p of [A, B, B, A]) toucher(p);
	await expect.element(compteur()).toHaveTextContent('Gestes : 2 sur 3');
}
async function mediatrice() {
	await cercles();
	await bouton(/^(Règle|Droite)$/).click();
	toucher(P);
	toucher(Q);
	await expect.element(compteur()).toHaveTextContent('Gestes : 3 sur 3');
}

// ============================================================================
// TESTS
// ============================================================================

describe('Épure : après « Vérifier »', () => {
	it('gagnée : la gidouille versée, la figure figée, la construction envoyée une fois', async () => {
		const f = serveur(json({ verdict: 'gagnee', recompense: 'versee' }));
		const verdicts = await ouvrir();
		await mediatrice();
		await bouton('Vérifier').click();
		await expect.element(page.getByText('Épure gagnée en 3 gestes.')).toBeVisible();
		await expect
			.element(page.getByText('+1 gidouille : ta première épure gagnée aujourd’hui.'))
			.toBeVisible();
		await expect.element(bouton('Vérifier')).not.toBeInTheDocument();
		expect(verdicts).toEqual(['gagnee']);
		expect(f).toHaveBeenCalledTimes(1);
		expect(corps(f, 0)).toEqual({ numero: 1, construction: expect.stringContaining('droite(') });
	});

	it('juste mais trop longue : le message, on peut continuer, réponse envoyée sans gain', async () => {
		const f = serveur(json({ verdict: 'trop_longue', recompense: null }));
		const verdicts = await ouvrir();
		await mediatrice();
		await bouton('Compas').click();
		toucher(P);
		toucher(A);
		await expect.element(compteur()).toHaveTextContent('Gestes : 4 sur 3');
		await bouton('Vérifier').click();
		await expect.element(page.getByText('Juste, mais en 4 gestes : on peut en 3.')).toBeVisible();
		await expect.element(bouton('Vérifier')).toBeVisible();
		await expect.element(page.getByText(/gidouille/)).not.toBeInTheDocument();
		expect(verdicts).toEqual(['trop_longue']);
		await vi.waitFor(() => expect(f).toHaveBeenCalledTimes(1));
	});

	it('fausse : le message du juge, jamais le corrigé ; revérifiée, elle ne repart pas', async () => {
		const f = serveur(json({ verdict: 'fausse', recompense: null }));
		const verdicts = await ouvrir();
		await cercles();
		await bouton('Vérifier').click();
		await vi.waitFor(() => expect(verdicts).toEqual(['fausse']));
		await expect.element(page.getByTestId('bonne-epure')).not.toBeInTheDocument();
		await expect.element(page.getByTestId('bonne-droite')).not.toBeInTheDocument();
		await expect.element(compteur()).toHaveTextContent('Gestes : 2 sur 3');
		await bouton('Vérifier').click();
		// Un cercle de plus, effacé : la même construction qu'avant
		toucher(A);
		toucher(P);
		await expect.element(compteur()).toHaveTextContent('Gestes : 3 sur 3');
		await bouton('Effacer').click();
		await expect.element(compteur()).toHaveTextContent('Gestes : 2 sur 3');
		await bouton('Vérifier').click();
		await vi.waitFor(() => expect(verdicts).toEqual(['fausse', 'fausse']));
		expect(f).toHaveBeenCalledTimes(1);
	});

	it('gidouille en échec : « Réessayer » ne recompte pas la réponse', async () => {
		const f = serveur(
			json({ verdict: 'gagnee', recompense: 'echec' }),
			json({ verdict: 'gagnee', recompense: 'versee' })
		);
		await ouvrir();
		await mediatrice();
		await bouton('Vérifier').click();
		await expect
			.element(page.getByText('Gidouille non enregistrée, réessaie plus tard.'))
			.toBeVisible();
		await expect.element(page.getByText('Épure gagnée en 3 gestes.')).toBeVisible();
		await bouton('Réessayer').click();
		await expect.element(page.getByText(/^\+1 gidouille/)).toBeVisible();
		expect(corps(f, 1).renvoi).toBe(true);
	});

	it('serveur en panne : l’épure reste gagnée, le renvoi recompte tout', async () => {
		const f = serveur(new Response(null, { status: 500 }));
		await ouvrir();
		await mediatrice();
		await bouton('Vérifier').click();
		await bouton('Réessayer').click();
		await vi.waitFor(() => expect(f).toHaveBeenCalledTimes(2));
		expect(corps(f, 1).renvoi).toBeUndefined();
	});

	it('épure changée ou dépubliée entre-temps : on le dit, sans « Réessayer »', async () => {
		for (const reponse of [
			json({ verdict: 'fausse', recompense: null }),
			new Response('{"error":"epure_indisponible"}', { status: 404 })
		]) {
			serveur(reponse);
			await ouvrir();
			await mediatrice();
			await bouton('Vérifier').click();
			await expect.element(page.getByText(/^Cette épure a changé/)).toBeVisible();
			await expect.element(bouton('Réessayer')).not.toBeInTheDocument();
			mains.pop()?.remove();
		}
	});

	it('fausse, envoi perdu : revérifiée, elle repart', async () => {
		const f = serveur(
			new Response(null, { status: 429 }),
			json({ verdict: 'fausse', recompense: null })
		);
		await ouvrir();
		await cercles();
		await bouton('Vérifier').click();
		await vi.waitFor(() => expect(f).toHaveBeenCalledTimes(1));
		toucher(A);
		toucher(P);
		await expect.element(compteur()).toHaveTextContent('Gestes : 3 sur 3');
		await bouton('Effacer').click();
		await expect.element(compteur()).toHaveTextContent('Gestes : 2 sur 3');
		await bouton('Vérifier').click();
		await vi.waitFor(() => expect(f).toHaveBeenCalledTimes(2));
		expect(corps(f, 1)).toEqual(corps(f, 0));
	});

	it('épure du jour : la date part, la réussite enregistrée est annoncée', async () => {
		const f = serveur(json({ verdict: 'gagnee', recompense: 'deja_gagnee' }));
		const suites = { onenregistree: vi.fn(), onperimee: vi.fn() };
		await ouvrir(true, { date: '2026-12-24', empreinte: 'a1' }, suites);
		await mediatrice();
		await bouton('Vérifier').click();
		await vi.waitFor(() => expect(suites.onenregistree).toHaveBeenCalledOnce());
		expect(corps(f, 0)).toEqual({
			date: '2026-12-24',
			empreinte: 'a1',
			construction: expect.stringContaining('droite(')
		});
		expect(suites.onperimee).not.toHaveBeenCalled();
	});

	it('épure d’hier (409), gagnée ou fausse : le parent est prévenu, pas d’erreur', async () => {
		for (const tracer of [mediatrice, cercles]) {
			serveur(new Response('{"error":"epure_perimee"}', { status: 409 }));
			const suites = { onenregistree: vi.fn(), onperimee: vi.fn() };
			await ouvrir(true, { date: '2026-12-23', empreinte: 'a1' }, suites);
			await tracer();
			await bouton('Vérifier').click();
			await vi.waitFor(() => expect(suites.onperimee).toHaveBeenCalledOnce());
			expect(suites.onenregistree).not.toHaveBeenCalled();
			await expect.element(bouton('Réessayer')).not.toBeInTheDocument();
			mains.pop()?.remove();
		}
	});

	it('sans compte : tout se joue, rien ne part', async () => {
		const f = serveur();
		const verdicts = await ouvrir(false);
		await mediatrice();
		await bouton('Vérifier').click();
		await expect.element(page.getByText('Épure gagnée en 3 gestes.')).toBeVisible();
		await expect.element(page.getByText(/gidouille/)).not.toBeInTheDocument();
		expect(verdicts).toEqual(['gagnee']);
		expect(f).not.toHaveBeenCalled();
	});

	it('« Recommencer » : plus un trait, plus de message', async () => {
		await ouvrir(false);
		await cercles();
		await bouton('Vérifier').click();
		await bouton('Recommencer').click();
		await expect.element(compteur()).toHaveTextContent('Gestes : 0 sur 3');
		await expect.element(bouton('Vérifier')).toBeDisabled();
	});
});
