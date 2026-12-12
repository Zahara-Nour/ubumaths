/**
 * Une base lente ne déconnecte personne
 * =====================================
 *
 * 2026-12-11, Grand Prix de 16 h 50 : la base a mis plus de 10 s à répondre. Le délai
 * dépassé de la lecture du profil comptait comme « profil absent » ; le hook appelait
 * `signOut()` et dix élèves, puis le prof, recevaient des 401 jusqu'à la fin de la course.
 *
 * Décision de David (phase 0, même jour) : délai ou erreur → 503 « réessaie », sans
 * déconnexion ; seul un profil réellement absent déconnecte.
 */
import { describe, it, expect, vi, beforeAll, beforeEach, afterEach } from 'vitest';
import type { RequestEvent } from '@sveltejs/kit';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { deserialize } from '$app/forms';

vi.mock('#lib/server/errorMonitoring.ts', () => ({ logError: vi.fn() }));

/** Options de cookies reçues par le client Supabase du handle (`setAll` compris) */
const ssr = vi.hoisted(() => ({
	cookies: null as null | {
		setAll: (c: { name: string; value: string; options: object }[]) => void;
	},
	client: null as unknown,
	/** `global.fetch` passé au client : seul chemin des appels au serveur d'authentification */
	fetch: null as null | typeof fetch
}));
vi.mock('@supabase/ssr', () => ({
	createServerClient: (
		_url: string,
		_key: string,
		opts: { cookies: typeof ssr.cookies; global?: { fetch?: typeof fetch } }
	) => {
		ssr.cookies = opts.cookies;
		ssr.fetch = opts.global?.fetch ?? null;
		return ssr.client;
	}
}));

import {
	AuthApiError,
	AuthInvalidJwtError,
	AuthInvalidTokenResponseError,
	AuthRetryableFetchError,
	AuthSessionMissingError,
	AuthUnknownError
} from '@supabase/supabase-js';
import { userProfileHandle, SERVICE_SLOW_MESSAGE } from '../userProfileHandle';
import { loadUserProfile } from '../auth';
import { handle as supabaseHandle, isAuthServerUnavailable } from '../supabase';
import { requireAuth } from '../middleware/auth';

// ============================================================================
// HELPERS
// ============================================================================

const PROFILE = { id: 'compte-1', role: 'student', status: 'approved' };

type ProfileQuery = () => Promise<{ data: unknown; error: unknown }>;

/** Client Supabase factice : `from('profiles')…maybeSingle()` rend ce que dit `query` */
function fakeSupabase(query: ProfileQuery) {
	const signOut = vi.fn().mockResolvedValue({ error: null });
	const chain = {
		select: () => chain,
		eq: () => chain,
		maybeSingle: query,
		single: query
	};
	return { client: { from: () => chain, auth: { signOut } }, signOut };
}

function evenement(
	chemin: string,
	session: { user: { id: string } | null; unavailable?: boolean },
	query: ProfileQuery
) {
	const { client, signOut } = fakeSupabase(query);
	const event = {
		url: new URL(`http://localhost${chemin}`),
		request: new Request(`http://localhost${chemin}`),
		setHeaders: vi.fn(),
		locals: {
			supabase: client,
			safeGetSession: () => Promise.resolve(session),
			requestId: 'req'
		}
	} as unknown as RequestEvent;
	return { event, signOut };
}

async function lance(event: RequestEvent) {
	const resolve = vi.fn().mockResolvedValue(new Response('ok'));
	try {
		const response = await userProfileHandle({ event, resolve });
		return { resolved: resolve.mock.calls.length === 1, status: response.status, response };
	} catch (e) {
		// redirect() et error() de SvelteKit sont levés
		const thrown = e as { status: number; location?: string; body?: { message: string } };
		return { resolved: false, status: thrown.status, thrown };
	}
}

const found: ProfileQuery = () => Promise.resolve({ data: PROFILE, error: null });
const missing: ProfileQuery = () => Promise.resolve({ data: null, error: null });
const dbError: ProfileQuery = () =>
	Promise.resolve({ data: null, error: { code: '57014', message: 'canceling statement' } });
const never: ProfileQuery = () => new Promise(() => {});

// ============================================================================
// TESTS
// ============================================================================

describe('userProfileHandle', () => {
	it('profil trouvé : la requête continue avec le profil', async () => {
		const { event, signOut } = evenement(
			'/api/grand-prix/x/me',
			{ user: { id: 'compte-1' } },
			found
		);
		const r = await lance(event);
		expect(r.resolved).toBe(true);
		expect(event.locals.profile).toEqual(PROFILE);
		expect(signOut).not.toHaveBeenCalled();
	});

	it('visiteur sans session : la requête continue, sans profil', async () => {
		const { event } = evenement('/', { user: null }, found);
		const r = await lance(event);
		expect(r.resolved).toBe(true);
		expect(event.locals.profile).toBeNull();
	});

	it('erreur de la base sur le profil (API) : 503 JSON, aucune déconnexion', async () => {
		const { event, signOut } = evenement(
			'/api/grand-prix/x/answer',
			{ user: { id: 'compte-1' } },
			dbError
		);
		const r = await lance(event);
		expect(r.status).toBe(503);
		expect(r.resolved).toBe(false);
		expect(signOut).not.toHaveBeenCalled();
		expect(await r.response?.json()).toEqual({
			error: SERVICE_SLOW_MESSAGE,
			message: SERVICE_SLOW_MESSAGE
		});
		expect(r.response?.headers.get('Retry-After')).toBeTruthy();
	});

	describe('délai dépassé', () => {
		beforeEach(() => vi.useFakeTimers());
		afterEach(() => vi.useRealTimers());

		it('lecture du profil trop lente (API) : 503, aucune déconnexion', async () => {
			const { event, signOut } = evenement(
				'/api/grand-prix/x/me',
				{ user: { id: 'compte-1' } },
				never
			);
			const pending = lance(event);
			await vi.advanceTimersByTimeAsync(10_001);
			const r = await pending;
			expect(r.status).toBe(503);
			expect(r.resolved).toBe(false);
			expect(signOut).not.toHaveBeenCalled();
		});

		it('lecture du profil trop lente (page) : page 503 « Réessayer », pas de redirection vers la connexion', async () => {
			const { event, signOut } = evenement('/grand-prix/x', { user: { id: 'compte-1' } }, never);
			const pending = lance(event);
			await vi.advanceTimersByTimeAsync(10_001);
			const r = await pending;
			expect(r.status).toBe(503);
			expect(r.resolved).toBe(false);
			expect(r.thrown).toBeUndefined();
			expect(r.response?.headers.get('Content-Type')).toContain('text/html');
			expect(r.response?.headers.get('Cache-Control')).toBe('no-store');
			const page = await r.response?.text();
			expect(page).toContain('Réessayer');
			expect(page).toContain('Tu es toujours connecté');
			expect(signOut).not.toHaveBeenCalled();
		});
	});

	it('navigation client (`__data.json`) : 503 JSON lisible par SvelteKit', async () => {
		const { event } = evenement('/grand-prix/x', { user: { id: 'compte-1' } }, dbError);
		Object.assign(event, { isDataRequest: true });
		const r = await lance(event);
		expect(r.status).toBe(503);
		expect(r.response?.headers.get('Content-Type')).toContain('application/json');
		expect((await r.response?.json())?.message).toBe(SERVICE_SLOW_MESSAGE);
	});

	it('serveur d’authentification injoignable : 503, aucune déconnexion', async () => {
		const { event, signOut } = evenement(
			'/api/grand-prix/x/me',
			{ user: null, unavailable: true },
			found
		);
		const r = await lance(event);
		expect(r.status).toBe(503);
		expect(r.resolved).toBe(false);
		expect(signOut).not.toHaveBeenCalled();
	});

	it('profil réellement absent : déconnexion et page de connexion', async () => {
		const { event, signOut } = evenement('/dashboard', { user: { id: 'compte-1' } }, missing);
		const r = await lance(event);
		expect(r.status).toBe(303);
		expect(r.thrown?.location).toContain('/auth/login');
		expect(signOut).toHaveBeenCalledOnce();
	});
});

describe('503 et jeton rafraîchi pendant la requête', () => {
	// `getUser()` a rafraîchi le jeton (refresh token consommé côté serveur), puis la base
	// ne répond pas : sans les nouveaux cookies, le navigateur rejouerait l'ancien refresh
	// token (« Already Used ») et la session serait révoquée.
	it('le 503 porte les Set-Cookie posés par le rafraîchissement', async () => {
		ssr.client = {
			from: () => fakeSupabase(dbError).client.from(),
			auth: {
				signOut: vi.fn(),
				getUser: async () => {
					ssr.cookies?.setAll([
						{ name: 'sb-test-auth-token', value: 'ancien', options: { maxAge: 100 } },
						{ name: 'sb-test-auth-token', value: 'neuf', options: { maxAge: 100 } }
					]);
					return { data: { user: { id: 'compte-1' } }, error: null };
				}
			}
		};
		const set = vi.fn();
		const event = {
			url: new URL('http://localhost/api/grand-prix/x/answer'),
			request: new Request('http://localhost/api/grand-prix/x/answer'),
			isDataRequest: false,
			cookies: {
				getAll: () => [],
				set,
				serialize: (name: string, value: string) => `${name}=${value}; Path=/; HttpOnly`
			},
			locals: { requestId: 'req' }
		} as unknown as RequestEvent;

		const response = await supabaseHandle({
			event,
			resolve: async (e) => userProfileHandle({ event: e, resolve: async () => new Response('ok') })
		});

		expect(response.status).toBe(503);
		expect(set).toHaveBeenCalledTimes(2);
		// Un seul cookie par nom : le dernier posé
		expect(response.headers.getSetCookie()).toEqual(['sb-test-auth-token=neuf; Path=/; HttpOnly']);
	});
});

describe('requireAuth', () => {
	it('serveur d’authentification injoignable : 503, pas 401 (« déconnecté »)', async () => {
		const locals = {
			user: null,
			profile: null,
			safeGetSession: () => Promise.resolve({ user: null, unavailable: true })
		} as unknown as App.Locals;
		await expect(requireAuth(locals)).rejects.toMatchObject({ status: 503 });
	});

	it('lecture du profil en panne : 503, pas 403 ni 401', async () => {
		const locals = {
			supabase: fakeSupabase(dbError).client,
			safeGetSession: () => Promise.resolve({ user: { id: 'compte-1' } })
		} as unknown as App.Locals;
		await expect(requireAuth(locals)).rejects.toMatchObject({ status: 503 });
	});

	it('sans session : 401', async () => {
		const locals = {
			user: null,
			profile: null,
			safeGetSession: () => Promise.resolve({ user: null })
		} as unknown as App.Locals;
		await expect(requireAuth(locals)).rejects.toMatchObject({ status: 401 });
	});
});

describe('loadUserProfile', () => {
	it('trois issues : trouvé, absent, indisponible', async () => {
		const run = (q: ProfileQuery) =>
			loadUserProfile(fakeSupabase(q).client as never, 'compte-1', 50);
		expect(await run(found)).toEqual({ status: 'found', profile: PROFILE });
		expect(await run(missing)).toEqual({ status: 'missing' });
		expect((await run(dbError)).status).toBe('unavailable');
		expect(await run(never)).toEqual({ status: 'unavailable', reason: 'Profile fetch timeout' });
		expect((await run(() => Promise.reject(new TypeError('fetch failed')))).status).toBe(
			'unavailable'
		);
	});
});

describe('isAuthServerUnavailable', () => {
	it('réseau, réponse illisible, 5xx de l’API : indisponible', () => {
		expect(isAuthServerUnavailable(new AuthRetryableFetchError('fetch failed', 0))).toBe(true);
		expect(isAuthServerUnavailable(new AuthUnknownError('<html>', null))).toBe(true);
		expect(isAuthServerUnavailable(new AuthApiError('down', 503, undefined))).toBe(true);
	});

	it('jeton refusé, session absente : pas de session (le visiteur n’est pas connecté)', () => {
		expect(isAuthServerUnavailable(new AuthSessionMissingError())).toBe(false);
		expect(isAuthServerUnavailable(new AuthInvalidJwtError('bad jwt'))).toBe(false);
		expect(isAuthServerUnavailable(new AuthApiError('forbidden', 403, undefined))).toBe(false);
		// Code 500, mais le sens est « session ou utilisateur absent »
		expect(isAuthServerUnavailable(new AuthInvalidTokenResponseError())).toBe(false);
		// Un objet qui n'est pas une erreur d'auth-js ne compte pas
		expect(isAuthServerUnavailable({ name: 'AuthRetryableFetchError', status: 0 })).toBe(false);
	});
});

describe('une seule vérification de session par requête', () => {
	// 2026-12-12 (chantier base-lente, décision de David) : le hook vérifie la session, puis
	// pages, layouts et `requireAuth` la redemandaient au serveur d'authentification. Un
	// second appel qui tombait pendant une lenteur rendait « pas connecté » et la page
	// renvoyait l'élève vers la connexion. La première réponse sert désormais à toute la
	// requête.

	/** Requête passée par le handle Supabase ; rend son `locals` */
	async function requete(getUser: () => Promise<unknown>) {
		ssr.client = { from: () => fakeSupabase(found).client.from(), auth: { getUser } };
		const event = {
			url: new URL('http://localhost/series'),
			request: new Request('http://localhost/series'),
			cookies: { getAll: () => [], set: vi.fn(), serialize: () => '' },
			locals: { requestId: 'req' }
		} as unknown as RequestEvent;
		await supabaseHandle({ event, resolve: async () => new Response('ok') });
		return event.locals;
	}

	it('le second appel réutilise la première réponse, sans redemander', async () => {
		const getUser = vi.fn().mockResolvedValue({ data: { user: { id: 'compte-1' } }, error: null });
		const locals = await requete(getUser);

		const premier = await locals.safeGetSession();
		const second = await locals.safeGetSession();

		expect(getUser).toHaveBeenCalledOnce();
		expect(second).toEqual(premier);
		expect(second.user?.id).toBe('compte-1');
	});

	it('une page appelée pendant une lenteur ne conclut pas « pas connecté »', async () => {
		// Le hook a eu sa réponse ; ensuite le serveur d'authentification ne répond plus
		const getUser = vi
			.fn()
			.mockResolvedValueOnce({ data: { user: { id: 'compte-1' } }, error: null })
			.mockResolvedValue({
				data: { user: null },
				error: new AuthRetryableFetchError('fetch failed', 0)
			});
		const locals = await requete(getUser);

		await locals.safeGetSession(); // le hook
		const page = await locals.safeGetSession(); // la page

		expect(page.user?.id).toBe('compte-1');
		expect(page.unavailable).toBeUndefined();
	});

	it('deux appels simultanés ne déclenchent qu’une vérification', async () => {
		const getUser = vi.fn().mockResolvedValue({ data: { user: { id: 'compte-1' } }, error: null });
		const locals = await requete(getUser);

		const [a, b] = await Promise.all([locals.safeGetSession(), locals.safeGetSession()]);

		expect(getUser).toHaveBeenCalledOnce();
		expect(a).toEqual(b);
	});

	it('serveur injoignable : la réponse reste « indisponible » pour toute la requête', async () => {
		// Le hook répond 503 sur cette réponse : on ne retente pas dans la même requête
		const getUser = vi.fn().mockRejectedValue(new Error('Supabase timeout'));
		const locals = await requete(getUser);

		expect(await locals.safeGetSession()).toEqual({ user: null, unavailable: true });
		expect(await locals.safeGetSession()).toEqual({ user: null, unavailable: true });
		expect(getUser).toHaveBeenCalledOnce();
	});

	it('deux requêtes différentes vérifient chacune leur session', async () => {
		const getUser = vi
			.fn()
			.mockResolvedValueOnce({ data: { user: { id: 'compte-1' } }, error: null })
			.mockResolvedValueOnce({ data: { user: null }, error: new AuthSessionMissingError() });

		const a = await requete(getUser);
		const b = await requete(getUser);

		expect((await a.safeGetSession()).user?.id).toBe('compte-1');
		expect((await b.safeGetSession()).user).toBeNull();
		expect(getUser).toHaveBeenCalledTimes(2);
	});
});

describe('jeton en cours de renouvellement pendant une lenteur', () => {
	// 2026-12-12 (chantier base-lente, Q2) : `getUser()` renouvelle le jeton expiré. Si ce
	// renouvellement dépassait 15 s, le 503 partait sans le nouveau cookie ; le renouvellement
	// finissait après la réponse, l'ancien refresh token était déjà consommé, et la requête
	// suivante perdait la session. Décision de David : quand un renouvellement est réellement
	// en cours, attendre jusqu'à 25 s en tout ; sinon le délai reste 15 s.

	const TOKEN_URL = 'https://projet.supabase.co/auth/v1/token?grant_type=refresh_token';
	const USER_URL = 'https://projet.supabase.co/auth/v1/user';

	beforeEach(() => vi.useFakeTimers());
	afterEach(() => {
		vi.useRealTimers();
		vi.unstubAllGlobals();
	});

	/** Réponse du serveur d'authentification après `ms` millisecondes (ou jamais) */
	function serveurAuth(delais: { token?: number; user?: number }) {
		const apres = (ms: number | undefined) =>
			ms === undefined
				? new Promise<Response>(() => {})
				: new Promise<Response>((r) => setTimeout(() => r(new Response('{}')), ms));
		vi.stubGlobal(
			'fetch',
			vi.fn((input: string) => apres(input.includes('/token') ? delais.token : delais.user))
		);
	}

	/** `getUser()` qui renouvelle d'abord le jeton (cookie posé à la fin), puis lit `/user` */
	function getUserAvecRenouvellement() {
		return async () => {
			await ssr.fetch!(TOKEN_URL, { method: 'POST' });
			ssr.cookies?.setAll([{ name: 'sb-test-auth-token', value: 'neuf', options: {} }]);
			await ssr.fetch!(USER_URL);
			return { data: { user: { id: 'compte-1' } }, error: null };
		};
	}

	/** `getUser()` avec un jeton encore valide : `/user` seulement */
	function getUserSansRenouvellement() {
		return async () => {
			await ssr.fetch!(USER_URL);
			return { data: { user: { id: 'compte-1' } }, error: null };
		};
	}

	async function requete(getUser: () => Promise<unknown>) {
		ssr.client = { from: () => fakeSupabase(found).client.from(), auth: { getUser } };
		const set = vi.fn();
		const event = {
			url: new URL('http://localhost/series'),
			request: new Request('http://localhost/series'),
			cookies: {
				getAll: () => [],
				set,
				serialize: (name: string, value: string) => `${name}=${value}; Path=/`
			},
			locals: { requestId: 'req' }
		} as unknown as RequestEvent;
		await supabaseHandle({ event, resolve: async () => new Response('ok') });
		return { locals: event.locals, set };
	}

	/** Lance la vérification ; `faite()` dit si elle a déjà répondu */
	function verifie(locals: App.Locals) {
		let reponse: Awaited<ReturnType<App.Locals['safeGetSession']>> | undefined;
		const promesse = locals.safeGetSession().then((r) => (reponse = r));
		return { promesse, faite: () => reponse !== undefined };
	}

	it('renouvellement fini en 20 s : on l’attend, la session reste, le nouveau cookie part', async () => {
		serveurAuth({ token: 20_000, user: 100 });
		const { locals, set } = await requete(getUserAvecRenouvellement());

		const v = verifie(locals);
		await vi.advanceTimersByTimeAsync(15_001);
		expect(v.faite()).toBe(false);
		await vi.advanceTimersByTimeAsync(5_200);

		const r = await v.promesse;
		expect(r.user?.id).toBe('compte-1');
		expect(r.unavailable).toBeUndefined();
		expect(set).toHaveBeenCalledWith('sb-test-auth-token', 'neuf', expect.anything());
	});

	it('renouvellement qui ne finit pas : indisponible à 25 s, pas avant', async () => {
		serveurAuth({});
		const { locals } = await requete(getUserAvecRenouvellement());

		const v = verifie(locals);
		await vi.advanceTimersByTimeAsync(24_900);
		expect(v.faite()).toBe(false);
		await vi.advanceTimersByTimeAsync(200);

		expect(await v.promesse).toEqual({ user: null, unavailable: true });
	});

	it('sans renouvellement (jeton valide) : le délai reste 15 s', async () => {
		serveurAuth({});
		const { locals } = await requete(getUserSansRenouvellement());

		const v = verifie(locals);
		await vi.advanceTimersByTimeAsync(15_001);

		expect(v.faite()).toBe(true);
		expect(await v.promesse).toEqual({ user: null, unavailable: true });
	});

	it('requête PostgREST dont le filtre contient les mots du renouvellement : 15 s', async () => {
		serveurAuth({});
		const { locals } = await requete(async () => {
			await ssr.fetch!(
				'https://projet.supabase.co/rest/v1/riddles?title=eq./auth/v1/token&q=grant_type=refresh_token'
			).catch(() => {});
			await ssr.fetch!(USER_URL);
			return { data: { user: { id: 'compte-1' } }, error: null };
		});

		const v = verifie(locals);
		await vi.advanceTimersByTimeAsync(15_001);

		expect(v.faite()).toBe(true);
		expect(await v.promesse).toEqual({ user: null, unavailable: true });
	});

	it('renouvellement déjà fini, `/user` lent : 15 s, le nouveau cookie est déjà posé', async () => {
		serveurAuth({ token: 100 });
		const { locals, set } = await requete(getUserAvecRenouvellement());

		const v = verifie(locals);
		await vi.advanceTimersByTimeAsync(15_001);

		expect(v.faite()).toBe(true);
		expect(await v.promesse).toEqual({ user: null, unavailable: true });
		expect(set).toHaveBeenCalledWith('sb-test-auth-token', 'neuf', expect.anything());
	});
});

describe('formulaire envoyé pendant une lenteur', () => {
	// 2026-12-12 (chantier base-lente) : un formulaire (form action) envoyé pendant la lenteur
	// recevait la page HTML « Serveur lent » au lieu d'un ActionResult : erreur illisible ou
	// rien selon la page. Décision : un échec (`failure`) qui porte le message, pour que la
	// page l'affiche et que la saisie reste dans le formulaire (seul un succès la vide).

	// `deserialize` de SvelteKit, comme dans le navigateur : son décodeur (devalue) est posé
	// au démarrage de l'appli par `init_transport` (Chiphre n'a aucun transport à lui)
	beforeAll(async () => {
		const kit = dirname(createRequire(import.meta.url).resolve('@sveltejs/kit/package.json'));
		const transport = (await import(
			/* @vite-ignore */ join(kit, 'src/runtime/app/internal/transport.js')
		)) as { init_transport: (t: object) => void };
		transport.init_transport({});
	});

	function formulaire(headers: Record<string, string>) {
		const { event, signOut } = evenement(
			'/dashboard/teacher/riddles/new',
			{ user: null, unavailable: true },
			found
		);
		const e = event as unknown as { request: Request; isDataRequest: boolean };
		e.request = new Request('http://localhost/dashboard/teacher/riddles/new?/create', {
			method: 'POST',
			headers
		});
		e.isDataRequest = false;
		return { event, signOut };
	}

	it('formulaire amélioré (`use:enhance`) : échec 503 lisible par SvelteKit, avec le message', async () => {
		const { event, signOut } = formulaire({
			accept: 'application/json',
			'x-sveltekit-action': 'true'
		});
		const r = await lance(event);

		expect(r.status).toBe(503);
		expect(r.resolved).toBe(false);
		expect(r.response?.headers.get('Content-Type')).toContain('application/json');
		const result = deserialize(await r.response!.text());
		expect(result).toEqual({
			type: 'failure',
			status: 503,
			data: { error: SERVICE_SLOW_MESSAGE, message: SERVICE_SLOW_MESSAGE }
		});
		expect(signOut).not.toHaveBeenCalled();
	});

	it('envoi par `fetch` sans `accept` (traité en action JSON par SvelteKit) : même échec', async () => {
		const { event } = formulaire({ 'x-sveltekit-action': 'true' });
		const r = await lance(event);

		expect(r.status).toBe(503);
		expect(deserialize(await r.response!.text())).toEqual({
			type: 'failure',
			status: 503,
			data: { error: SERVICE_SLOW_MESSAGE, message: SERVICE_SLOW_MESSAGE }
		});
	});

	it('formulaire sans JavaScript : la page « Réessayer » d’aujourd’hui', async () => {
		const { event } = formulaire({ accept: 'text/html,application/xhtml+xml,*/*;q=0.8' });
		const r = await lance(event);

		expect(r.status).toBe(503);
		expect(r.response?.headers.get('Content-Type')).toContain('text/html');
		expect(await r.response?.text()).toContain('Réessayer');
	});
});
