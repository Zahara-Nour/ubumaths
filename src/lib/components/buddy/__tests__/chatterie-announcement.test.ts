/**
 * Annonce du Palotin gardée 10 minutes dans l'onglet (chantier `badges-legers`, Q1)
 * ==================================================================================
 *
 * Revenir à l'accueil entre deux courses ne recalcule plus la Chatterie (81 appels
 * à la base par retour, mesure du 2026-12-18). Ce que l'élève voit :
 * - nominal : la 1ʳᵉ visite annonce comme avant ; les suivantes, pendant 10 minutes,
 *   redisent les siestes sans redemander au serveur ;
 * - limite : une nouveauté déjà annoncée n'est jamais rejouée ; un autre élève sur
 *   la même tablette ne reçoit jamais l'annonce du précédent ; la fin d'une séance
 *   de révision oublie l'annonce (les siestes ont pu finir) ;
 * - erreur : une réponse en échec n'est pas gardée.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { NO_NEWS, type MathouNews } from '#lib/mathoux/news.ts';
import {
	CHATTERIE_MEMORY_MS,
	fetchChatterieAnnouncement,
	forgetChatterieAnnouncement
} from '../chatterie-announcement';
import { fetchMathouNews } from '#lib/components/mathoux/mathou-news.ts';

vi.mock('$app/paths', () => ({ resolve: (path: string) => `/${path}` }));

// Constantes
const ELEVE_A = '00000000-0000-4000-8000-00000000000a';
const ELEVE_B = '00000000-0000-4000-8000-00000000000b';
const T0 = Date.UTC(2026, 11, 18, 16, 5);
const MINUTE = 60_000;
const NAISSANCE: MathouNews = {
	firstVisit: false,
	total: 1,
	items: [
		{
			kind: 'birth',
			notionId: 'fractions',
			name: 'Fractions',
			raceIndex: 0,
			stage: 'chaton',
			newStars: []
		}
	]
};

// Functions
function summary(napping: number, news: MathouNews = NO_NEWS, studentId: string = ELEVE_A) {
	return { studentId, born: 3, napping, toDiscover: 0, news };
}

/** `fetch` simulé : rend les corps donnés, un par appel (le dernier ensuite). */
function mockFetch(...bodies: Array<{ ok: boolean; body: unknown }>) {
	let call = 0;
	const fetchMock = vi.fn().mockImplementation(() => {
		const { ok, body } = bodies[Math.min(call++, bodies.length - 1)];
		return Promise.resolve({ ok, json: () => Promise.resolve(body) });
	});
	vi.stubGlobal('fetch', fetchMock);
	return fetchMock;
}

const ok = (body: unknown) => ({ ok: true, body });

beforeEach(() => forgetChatterieAnnouncement());
afterEach(() => vi.unstubAllGlobals());

describe('annonce du Palotin gardée dans l’onglet', () => {
	it('retours à 16 h 05 et 16 h 09 : un seul calcul, même annonce', async () => {
		const fetchMock = mockFetch(ok(summary(2)));
		const first = await fetchChatterieAnnouncement(ELEVE_A, T0);
		const second = await fetchChatterieAnnouncement(ELEVE_A, T0 + 4 * MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(1);
		expect(first?.message).toBe('2 Mathoux font la sieste.');
		expect(second).toEqual(first);
	});

	it('retour à 16 h 20 : au-delà de 10 minutes, on redemande', async () => {
		const fetchMock = mockFetch(ok(summary(2)), ok(summary(1)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		const later = await fetchChatterieAnnouncement(ELEVE_A, T0 + CHATTERIE_MEMORY_MS);
		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(later?.message).toBe('1 Mathou fait la sieste.');
	});

	it('une nouveauté annoncée n’est pas rejouée : la visite suivante parle des siestes', async () => {
		const fetchMock = mockFetch(ok(summary(2, NAISSANCE)));
		const first = await fetchChatterieAnnouncement(ELEVE_A, T0);
		const second = await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(first?.kind).toBe('news');
		expect(second).toEqual({
			kind: 'napping',
			message: '2 Mathoux font la sieste.',
			expression: 'thinking'
		});
		expect(fetchMock).toHaveBeenCalledTimes(1);
	});

	it('nouveauté sans sieste : la visite suivante ne dit rien', async () => {
		mockFetch(ok(summary(0, NAISSANCE)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		expect(await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE)).toBeNull();
	});

	it('un autre élève sur le même onglet : jamais l’annonce du précédent', async () => {
		const fetchMock = mockFetch(ok(summary(2)), ok(summary(0, NO_NEWS, ELEVE_B)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		const other = await fetchChatterieAnnouncement(ELEVE_B, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(other).toBeNull();
	});

	it('élève inconnu : rien n’est gardé, on demande à chaque fois', async () => {
		const fetchMock = mockFetch(ok(summary(2)));
		await fetchChatterieAnnouncement(null, T0);
		await fetchChatterieAnnouncement(null, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
	});

	it('réponse en échec : rien n’est gardé, la visite suivante redemande', async () => {
		const fetchMock = mockFetch({ ok: false, body: {} }, ok(summary(2)));
		expect(await fetchChatterieAnnouncement(ELEVE_A, T0)).toBeNull();
		const next = await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(next?.message).toBe('2 Mathoux font la sieste.');
	});

	it('réponse illisible : rien n’est gardé', async () => {
		const fetchMock = mockFetch(ok({ napping: 'beaucoup' }), ok(summary(1)));
		expect(await fetchChatterieAnnouncement(ELEVE_A, T0)).toBeNull();
		await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
	});

	it('la fin d’une séance de révision oublie l’annonce gardée', async () => {
		const fetchMock = mockFetch(ok(summary(2)), ok(summary(0)), ok(summary(0)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		await fetchMathouNews();
		const after = await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(3);
		expect(after).toBeNull();
	});

	it('réponse d’une autre session que l’élève affiché : annoncée mais jamais gardée', async () => {
		// Onglet qui affiche encore A alors qu'un autre onglet a connecté B
		const fetchMock = mockFetch(ok(summary(4, NO_NEWS, ELEVE_B)), ok(summary(1)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		const next = await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(next?.message).toBe('1 Mathou fait la sieste.');
	});

	it('un appel sans élève n’efface pas l’annonce gardée d’un élève', async () => {
		const fetchMock = mockFetch(ok(summary(2)));
		await fetchChatterieAnnouncement(ELEVE_A, T0);
		await fetchChatterieAnnouncement(null, T0 + MINUTE);
		await fetchChatterieAnnouncement(ELEVE_A, T0 + 2 * MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(2);
	});

	it('réponse partie avant la fin de séance : elle ne ressuscite pas l’annonce oubliée', async () => {
		let release: (value: unknown) => void = () => {};
		const pending = new Promise((resolve) => (release = resolve));
		let call = 0;
		const fetchMock = vi.fn().mockImplementation(async () => {
			call++;
			if (call === 1) await pending;
			const body = call === 1 ? summary(3) : summary(0);
			return { ok: true, json: () => Promise.resolve(body) };
		});
		vi.stubGlobal('fetch', fetchMock);

		const inFlight = fetchChatterieAnnouncement(ELEVE_A, T0);
		await fetchMathouNews(); // fin de séance pendant la demande du Palotin
		release(undefined);
		await inFlight;
		const after = await fetchChatterieAnnouncement(ELEVE_A, T0 + MINUTE);
		expect(fetchMock).toHaveBeenCalledTimes(3);
		expect(after).toBeNull();
	});
});
