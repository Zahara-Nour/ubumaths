import { describe, expect, it, vi } from 'vitest';
import { CHILD_ACCOUNT_DOMAIN } from '#lib/utils/child-account.ts';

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
const { checkLoginRateLimitByEmail } = await import('#lib/server/rateLimiter.ts');

async function login(identifier: string) {
	const signInWithPassword = vi.fn(async () => ({
		error: { message: 'Invalid login credentials' }
	}));
	const form = new FormData();
	form.set('email', identifier);
	form.set('password', 'secret');
	const res = await actions.login({
		request: new Request('http://localhost/auth/login', { method: 'POST', body: form }),
		locals: { supabase: { auth: { signInWithPassword } } },
		getClientAddress: () => '203.0.113.7' // IP publique : chemin de la prod, limiteur actif
	} as never);
	return { res, signInWithPassword };
}

describe('/auth/login — identifiant de l’enfant', () => {
	it('connecte un identifiant par l’adresse du domaine fictif', async () => {
		const { signInWithPassword } = await login('Noélie42');
		expect(signInWithPassword).toHaveBeenCalledWith({
			email: `noelie42@${CHILD_ACCOUNT_DOMAIN}`,
			password: 'secret'
		});
	});

	it('limite le débit sur l’adresse normalisée (variantes de saisie = même compteur)', async () => {
		await login('noélie.42');
		expect(checkLoginRateLimitByEmail).toHaveBeenLastCalledWith(`noelie42@${CHILD_ACCOUNT_DOMAIN}`);
	});

	it('garde le chemin par adresse', async () => {
		const { signInWithPassword } = await login('Eleve@Exemple.fr');
		expect(signInWithPassword).toHaveBeenCalledWith({
			email: 'eleve@exemple.fr',
			password: 'secret'
		});
	});

	it('rend le même message d’échec unique', async () => {
		const { res } = await login('noelie42');
		expect(res).toMatchObject({
			status: 400,
			data: {
				error:
					"Identifiants invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail."
			}
		});
	});

	it('réaffiche ce que l’enfant a tapé, pas l’adresse fictive', async () => {
		const { res } = await login('Noélie42');
		expect(res).toMatchObject({ data: { email: 'Noélie42' } });
	});

	it('refuse un champ vide sans appeler l’auth', async () => {
		const { res, signInWithPassword } = await login(' - ');
		expect(res).toMatchObject({ status: 400 });
		expect(signInWithPassword).not.toHaveBeenCalled();
	});
});
