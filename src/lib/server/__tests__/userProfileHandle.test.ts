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

import { userProfileHandle, SERVICE_SLOW_MESSAGE } from '../userProfileHandle';
import { loadUserProfile } from '../auth';
import { isAuthServerUnavailable } from '../supabase';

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
			expect(signOut).not.toHaveBeenCalled();
		});

		it('lecture du profil trop lente (page) : erreur 503, pas de redirection vers la connexion', async () => {
			const { event, signOut } = evenement('/grand-prix/x', { user: { id: 'compte-1' } }, never);
			const pending = lance(event);
			await vi.advanceTimersByTimeAsync(10_001);
			const r = await pending;
			expect(r.status).toBe(503);
			expect(r.thrown?.location).toBeUndefined();
			expect(signOut).not.toHaveBeenCalled();
		});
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
		expect(isAuthServerUnavailable({ name: 'AuthRetryableFetchError', status: 0 })).toBe(true);
		expect(isAuthServerUnavailable({ name: 'AuthUnknownError' })).toBe(true);
		expect(isAuthServerUnavailable({ name: 'AuthApiError', status: 503 })).toBe(true);
	});

	it('jeton refusé, session absente : pas de session (le visiteur n’est pas connecté)', () => {
		expect(isAuthServerUnavailable({ name: 'AuthSessionMissingError', status: 400 })).toBe(false);
		expect(isAuthServerUnavailable({ name: 'AuthInvalidJwtError', status: 400 })).toBe(false);
		expect(isAuthServerUnavailable({ name: 'AuthApiError', status: 403 })).toBe(false);
		// Code 500, mais le sens est « session ou utilisateur absent »
		expect(isAuthServerUnavailable({ name: 'AuthInvalidTokenResponseError', status: 500 })).toBe(
			false
		);
	});
});
