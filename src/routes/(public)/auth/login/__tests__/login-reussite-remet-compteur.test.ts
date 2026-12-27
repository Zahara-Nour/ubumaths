import { describe, expect, it, vi, beforeEach } from 'vitest';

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

const { actions } = await import('../+page.server');
const { clearLoginRateLimitByEmail } = await import('#lib/server/rateLimiter.ts');

async function login(identifier: string, ok: boolean) {
	const signInWithPassword = vi.fn(async () => ({
		error: ok ? null : { message: 'Invalid login credentials' }
	}));
	const form = new FormData();
	form.set('email', identifier);
	form.set('password', 'secret');
	try {
		return await actions.login({
			request: new Request('http://localhost/auth/login', { method: 'POST', body: form }),
			url: new URL('http://localhost/auth/login'),
			locals: { supabase: { auth: { signInWithPassword } } },
			getClientAddress: () => '203.0.113.7' // IP publique : chemin de la prod, limiteur actif
		} as never);
	} catch (thrown) {
		return thrown; // redirect(303) d'une connexion réussie
	}
}

describe('/auth/login — seuls les échecs comptent pour la limite par adresse', () => {
	beforeEach(() => vi.mocked(clearLoginRateLimitByEmail).mockClear());

	it('connexion réussie : remet à zéro le compteur de l’adresse', async () => {
		const res = await login('Eleve@Exemple.fr', true);
		expect(res).toMatchObject({ status: 303, location: '/dashboard' });
		expect(clearLoginRateLimitByEmail).toHaveBeenCalledWith('eleve@exemple.fr');
	});

	it('connexion ratée : le compteur reste', async () => {
		const res = await login('eleve@exemple.fr', false);
		expect(res).toMatchObject({ status: 400 });
		expect(clearLoginRateLimitByEmail).not.toHaveBeenCalled();
	});
});
