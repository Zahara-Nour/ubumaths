/**
 * V332 : après la connexion, l'élève revient sur la page demandée (`redirectTo`),
 * jamais vers un autre site (lien piégé → tableau de bord).
 */
import { describe, expect, it, vi } from 'vitest';

// Pas d'adresse personnelle dans ce fichier : ce qui est tapé passe tel quel.
vi.mock('#lib/server/student-email.ts', () => ({
	resolveLoginEmail: vi.fn(async (_service: unknown, email: string) => email)
}));

vi.mock('#lib/utils/logger.ts', () => ({
	createServerLogger: () => ({ info: vi.fn(), error: vi.fn(), warn: vi.fn(), debug: vi.fn() })
}));

vi.mock('#lib/server/rateLimiter.ts', () => ({
	checkLoginRateLimitByIP: vi.fn(async () => ({ allowed: true })),
	checkLoginRateLimitByEmail: vi.fn(async () => ({ allowed: true })),
	checkOAuthRateLimitByIP: vi.fn(async () => ({ allowed: true })),
	clearLoginRateLimitByEmail: vi.fn(async () => undefined)
}));

const { actions, load } = await import('../+page.server');

const DUEL = '/games/cache-cache/duel/3f1c2b9e-7a4d-4e8b-9c11-5d2f6a8b0e47';
const PIEGES = [
	'//site-pirate.example',
	'https://site-pirate.example/',
	'/\\site-pirate.example',
	'javascript:alert(1)',
	'/a\nb',
	'http://localhost/exercices',
	'http://localhost//site-pirate.example',
	'http://localhost/\\site-pirate.example',
	'/a\tb',
	'/€',
	'/' + 'a'.repeat(3000)
];

/** Rejoue l'action `login` réussie et rend l'adresse de la redirection. */
async function locationAfterLogin(redirectTo?: string): Promise<string> {
	const form = new FormData();
	form.set('email', 'noelie42');
	form.set('password', 'secret');
	if (redirectTo !== undefined) form.set('redirectTo', redirectTo);
	const signInWithPassword = vi.fn(async () => ({ error: null }));
	try {
		await actions.login({
			request: new Request('http://localhost/auth/login?/login', { method: 'POST', body: form }),
			url: new URL('http://localhost/auth/login?/login'),
			locals: { supabase: { auth: { signInWithPassword } } },
			getClientAddress: () => '203.0.113.7'
		} as never);
	} catch (thrown) {
		return (thrown as { location: string }).location;
	}
	throw new Error('aucune redirection');
}

/** Rejoue `load` pour un élève déjà connecté et rend l'adresse de la redirection. */
async function locationWhenLoggedIn(query: string): Promise<string> {
	try {
		await load({
			url: new URL(`http://localhost/auth/login${query}`),
			locals: { safeGetSession: async () => ({ user: { id: 'u1' } }) }
		} as never);
	} catch (thrown) {
		return (thrown as { location: string }).location;
	}
	throw new Error('aucune redirection');
}

describe('/auth/login — retour à la page demandée (V332)', () => {
	it('connexion réussie : revient sur la page du duel', async () => {
		expect(await locationAfterLogin(DUEL)).toBe(DUEL);
	});

	it('garde la query de la page demandée', async () => {
		expect(await locationAfterLogin('/exercices/blockly?page=2')).toBe('/exercices/blockly?page=2');
	});

	it('sans page demandée : tableau de bord', async () => {
		expect(await locationAfterLogin()).toBe('/dashboard');
		expect(await locationAfterLogin('')).toBe('/dashboard');
	});

	it.each(PIEGES)('lien piégé %s : tableau de bord', async (piege) => {
		expect(await locationAfterLogin(piege)).toBe('/dashboard');
	});

	it('déjà connecté : part sur la page demandée', async () => {
		expect(await locationWhenLoggedIn(`?redirectTo=${encodeURIComponent(DUEL)}`)).toBe(DUEL);
	});

	it('déjà connecté sans page demandée : tableau de bord', async () => {
		expect(await locationWhenLoggedIn('')).toBe('/dashboard');
	});

	it.each(PIEGES)('déjà connecté, lien piégé %s : tableau de bord', async (piege) => {
		expect(await locationWhenLoggedIn(`?redirectTo=${encodeURIComponent(piege)}`)).toBe(
			'/dashboard'
		);
	});
});
