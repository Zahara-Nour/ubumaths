/**
 * Page d'un duel du Polonais masqué (lot 3c) : elle ne rend jamais plus que l'API
 * GET. Visiteur → connexion ; autre rôle ou compte non approuvé → refus fixe, sans
 * lire la partie ; refus du serveur repris tel quel (autre école = partie inconnue).
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const readDuel = vi.fn();

vi.mock('#lib/server/polonais-masque/duel.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/polonais-masque/duel.ts')>()),
	readDuel: (...args: unknown[]) => readDuel(...args)
}));
vi.mock('#lib/server/polonais-masque/http.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/polonais-masque/http.ts')>()),
	duelActors: (userId: string) => ({ userId })
}));
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit: vi.fn(async () => {}) }));

const { load } = await import('../+page.server.ts');
const { DUEL_NOT_FOUND, DuelError } = await import('#lib/server/polonais-masque/duel.ts');

const ID = '00000000-0000-4000-8000-0000000000dd';
const STUDENT = {
	role: 'student',
	status: 'approved',
	school_id: 'école-1',
	consent_required: false,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

function event(profile: Record<string, unknown> | null, id = ID) {
	return {
		locals: { user: profile ? { id: 'élève-1' } : null, profile },
		params: { id },
		url: new URL(`http://localhost/games/polonais-masque/duel/${id}`)
	} as unknown as Parameters<typeof load>[0];
}

beforeEach(() => readDuel.mockReset());

describe('load de la page de duel', () => {
	it('visiteur : connexion, avec retour au lien', async () => {
		await expect(load(event(null))).rejects.toMatchObject({
			status: 303,
			location: `/auth/login?redirectTo=${encodeURIComponent(`/games/polonais-masque/duel/${ID}`)}`
		});
	});

	it('prof : refus fixe, la partie n’est pas lue', async () => {
		const data = await load(event({ ...STUDENT, role: 'teacher' }));
		expect(data).toEqual({
			failure: { message: 'Seuls les élèves jouent en duel.', canRetry: false }
		});
		expect(readDuel).not.toHaveBeenCalled();
	});

	it('élève dont le compte n’est plus approuvé : même refus, la partie n’est pas lue', async () => {
		const data = await load(event({ ...STUDENT, status: 'rejected' }));
		expect(data).toEqual({
			failure: { message: 'Seuls les élèves jouent en duel.', canRetry: false }
		});
		expect(readDuel).not.toHaveBeenCalled();
	});

	it('identifiant qui n’est pas un UUID : partie inconnue', async () => {
		const data = await load(event(STUDENT, 'pas-un-uuid'));
		expect(data).toEqual({ failure: { message: DUEL_NOT_FOUND, canRetry: false } });
		expect(readDuel).not.toHaveBeenCalled();
	});

	it('élève : exactement ce que rend le serveur, plus son droit de jouer', async () => {
		const view = { kind: 'invitation', duelId: ID, creatorFirstName: 'Léa', expiresAt: 'x' };
		readDuel.mockResolvedValue(view);
		const data = await load(event(STUDENT));
		expect(data).toEqual({ state: view, canPlay: true, userId: 'élève-1' });
		expect(readDuel).toHaveBeenCalledWith({ userId: 'élève-1' }, ID);
	});

	it('autre école : le refus du serveur, tel quel', async () => {
		readDuel.mockRejectedValueOnce(new DuelError(404, DUEL_NOT_FOUND));
		expect(await load(event(STUDENT))).toEqual({
			failure: { message: DUEL_NOT_FOUND, canRetry: false }
		});
	});
});
