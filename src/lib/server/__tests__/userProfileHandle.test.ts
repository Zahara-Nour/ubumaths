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
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import type { RequestEvent } from '@sveltejs/kit';

vi.mock('#lib/server/errorMonitoring.ts', () => ({ logError: vi.fn() }));

/** Options de cookies reçues par le client Supabase du handle (`setAll` compris) */
const ssr = vi.hoisted(() => ({
	cookies: null as null | {
		setAll: (c: { name: string; value: string; options: object }[]) => void;
	},
	client: null as unknown
}));
vi.mock('@supabase/ssr', () => ({
	createServerClient: (_url: string, _key: string, opts: { cookies: typeof ssr.cookies }) => {
		ssr.cookies = opts.cookies;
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
