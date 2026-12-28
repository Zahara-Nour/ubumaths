/** Recherche par l'adresse personnelle d'un élève à identifiant : son compte est trouvé. */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { childAccountEmail } from '#lib/utils/child-account.ts';

const { requireAdmin } = vi.hoisted(() => ({ requireAdmin: vi.fn() }));
vi.mock('#lib/server/middleware/auth.ts', () => ({ requireAdmin }));

import { GET } from '../+server';

const rpc = vi.fn();
const maybeSingle = vi.fn();
const eq = vi.fn(() => ({ maybeSingle }));

function chercher(q: string) {
	const url = new URL('http://localhost/api/admin/search-users');
	url.searchParams.set('q', q);
	return GET({ url, locals: {} } as never);
}

beforeEach(() => {
	vi.clearAllMocks();
	rpc.mockResolvedValue({ data: [], error: null });
	maybeSingle.mockResolvedValue({ data: null, error: null });
	requireAdmin.mockResolvedValue({
		supabase: { rpc, from: () => ({ select: () => ({ eq }) }) }
	});
});

describe('GET /api/admin/search-users : adresse d’un élève', () => {
	it('adresse rangée → recherche par l’adresse du compte', async () => {
		maybeSingle
			.mockResolvedValueOnce({ data: { student_id: 'eleve' }, error: null })
			.mockResolvedValueOnce({ data: { email: childAccountEmail('zelie042') }, error: null });
		await chercher(' Zz.Zelie@example.test ');
		expect(eq).toHaveBeenCalledWith('email', 'zz.zelie@example.test');
		expect(rpc.mock.calls[0][1].search_term).toBe(childAccountEmail('zelie042'));
	});

	it('autre adresse, ou un nom : recherche telle quelle', async () => {
		await chercher('autre@example.test');
		expect(rpc.mock.calls[0][1].search_term).toBe('autre@example.test');
		await chercher('Zélie');
		expect(rpc.mock.calls[1][1].search_term).toBe('Zélie');
		expect(maybeSingle).toHaveBeenCalledOnce();
	});

	it('panne : dite, jamais « aucun résultat »', async () => {
		maybeSingle.mockResolvedValue({ data: null, error: { code: 'XX000' } });
		await expect(chercher('zz@example.test')).rejects.toMatchObject({ status: 500 });
	});
});
