/** Inscription avec l'adresse personnelle d'un élève à identifiant : aucun second compte. */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { childAccountEmail } from '#lib/utils/child-account.ts';

const { resolveLoginEmail, rpc } = vi.hoisted(() => ({ resolveLoginEmail: vi.fn(), rpc: vi.fn() }));

vi.mock('#lib/server/student-email.ts', () => ({ resolveLoginEmail }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({ rpc }) }));
vi.mock('#lib/server/rateLimiter.ts', () => ({
	checkSignupRateLimitByIP: async () => ({ allowed: true }),
	checkSignupRateLimitByEmail: async () => ({ allowed: true })
}));

import { actions } from '../+page.server';

const EMAIL = 'zz.zelie@example.test';
const signUp = vi.fn();

function inscrire() {
	const champs = {
		firstname: 'Zélie',
		lastname: 'Lebrun',
		email: EMAIL,
		password: 'Zz-Inscription-2026!',
		confirmPassword: 'Zz-Inscription-2026!',
		classCode: '8B237F',
		acceptTerms: 'true'
	};
	const corps = new FormData();
	for (const [cle, valeur] of Object.entries(champs)) corps.set(cle, valeur);
	const action = Object.values(actions)[0] as (event: never) => Promise<unknown>;
	return action({
		request: new Request('http://localhost/', { method: 'POST', body: corps }),
		locals: { supabase: { auth: { signUp } } },
		url: new URL('http://localhost/auth/register'),
		getClientAddress: () => '198.51.100.7'
	} as never);
}

beforeEach(() => {
	vi.clearAllMocks();
	rpc.mockResolvedValue({ data: 'classe-1', error: null });
	signUp.mockResolvedValue({ data: { session: null }, error: null });
});

describe('inscription : adresse d’un élève à identifiant', () => {
	it('même réponse neutre, mais aucun compte créé', async () => {
		resolveLoginEmail.mockResolvedValue(childAccountEmail('zelie042'));
		expect(await inscrire()).toEqual({ success: true, email: EMAIL });
		expect(signUp).not.toHaveBeenCalled();
	});

	it('adresse libre : le compte est créé, réponse identique', async () => {
		resolveLoginEmail.mockResolvedValue(EMAIL);
		expect(await inscrire()).toEqual({ success: true, email: EMAIL });
		expect(signUp).toHaveBeenCalledOnce();
	});
});
