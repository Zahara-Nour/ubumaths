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

const { actions } = await import('../+page.server');

describe('/auth/login — saisie refusée par la validation', () => {
	// La page n'affiche que `form.error` : un refus de Zod doit le remplir, sinon le
	// formulaire se recharge sans rien dire.
	it('mot de passe de plus de 72 caractères : message lisible, sans appeler l’auth', async () => {
		const signInWithPassword = vi.fn();
		const form = new FormData();
		form.set('email', 'eleve@exemple.fr');
		form.set('password', 'a'.repeat(73));
		const res = await actions.login({
			request: new Request('http://localhost/auth/login', { method: 'POST', body: form }),
			locals: { supabase: { auth: { signInWithPassword } } },
			getClientAddress: () => '203.0.113.7'
		} as never);

		expect(res).toMatchObject({
			status: 400,
			data: { error: 'Mot de passe trop long', email: 'eleve@exemple.fr' }
		});
		expect(signInWithPassword).not.toHaveBeenCalled();
	});
});
