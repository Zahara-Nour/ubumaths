/**
 * requireAuth : le profil déjà lu par le hook `userProfileHandle` (même client,
 * même `select('*')`, même utilisateur vérifié) n'est pas relu. Sans profil du
 * hook, ou pour un autre utilisateur, la lecture de secours a lieu.
 */
import { describe, it, expect, vi } from 'vitest';
import { requireAuth, requireRole } from '../auth';

const USER = '44444444-4444-4444-8444-444444444444';

function faux(profilDuHook: unknown, lu: unknown = { id: USER, role: 'student' }) {
	const from = vi.fn(() => ({
		select: () => ({
			eq: () => ({ single: () => Promise.resolve({ data: lu, error: null }) })
		})
	}));
	const locals = {
		supabase: { from },
		profile: profilDuHook,
		safeGetSession: vi.fn().mockResolvedValue({ user: { id: USER } })
	};
	return { locals: locals as unknown as App.Locals, from };
}

describe('requireAuth : profil du hook', () => {
	it('ne relit pas le profil que le hook a chargé pour le même utilisateur', async () => {
		const { locals, from } = faux({ id: USER, role: 'teacher' });
		const { profile } = await requireAuth(locals);
		expect(profile.role).toBe('teacher');
		expect(from).not.toHaveBeenCalled();
	});

	it('requireRole refuse toujours un rôle différent, sans lecture', async () => {
		const { locals, from } = faux({ id: USER, role: 'student' });
		await expect(requireRole(locals, 'teacher')).rejects.toMatchObject({ status: 403 });
		expect(from).not.toHaveBeenCalled();
	});

	it("lit le profil quand le hook n'en a pas posé", async () => {
		const { locals, from } = faux(null);
		const { profile } = await requireAuth(locals);
		expect(profile.id).toBe(USER);
		expect(from).toHaveBeenCalledWith('profiles');
	});

	it("lit le profil quand celui du hook est d'un autre utilisateur", async () => {
		const { locals, from } = faux({ id: 'autre', role: 'admin' });
		const { profile } = await requireAuth(locals);
		expect(profile.role).toBe('student');
		expect(from).toHaveBeenCalledTimes(1);
	});
});
