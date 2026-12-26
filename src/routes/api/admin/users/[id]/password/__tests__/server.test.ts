/**
 * POST /api/admin/users/[id]/password — mot de passe provisoire (PR 3, Q3, R3, R4)
 *
 * Prof ou admin, sur un ÉLÈVE seulement (jamais un prof ni un admin) ; le mot de passe est
 * rendu une fois, jamais mis en cache. Élève APPROUVÉ seulement (L212) : un compte en attente
 * ou refusé ne reçoit pas de mot de passe, même par appel direct.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const { requireRoles, verifyTeacherStudent, setProvisionalPassword } = vi.hoisted(() => ({
	requireRoles: vi.fn(),
	verifyTeacherStudent: vi.fn(),
	setProvisionalPassword: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles }));
vi.mock('#lib/server/middleware/student-access.ts', () => ({ verifyTeacherStudent }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({}) }));
vi.mock('#lib/server/child-password.ts', () => ({ setProvisionalPassword }));

import { POST } from '../+server';

const STUDENT = '22222222-2222-4222-8222-222222222222';
type PostEvent = Parameters<typeof POST>[0];
type LectureStatut = { data: { status: string } | null; error: { message: string } | null };

let lectureStatut: LectureStatut;

/** Faux client : `from('profiles').select('status').eq('id', …).maybeSingle()`. */
const lecture = {
	from: vi.fn(),
	select: vi.fn(),
	eq: vi.fn()
};

function fauxClient() {
	const maybeSingle = vi.fn(async () => lectureStatut);
	lecture.eq.mockReturnValue({ maybeSingle });
	lecture.select.mockReturnValue({ eq: lecture.eq });
	lecture.from.mockReturnValue({ select: lecture.select });
	return { from: lecture.from };
}

function evenement(id = STUDENT): PostEvent {
	return {
		params: { id },
		locals: { supabase: fauxClient() }
	} as unknown as PostEvent;
}

beforeEach(() => {
	vi.clearAllMocks();
	requireRoles.mockResolvedValue({ user: { id: 'prof' }, profile: { role: 'teacher' } });
	verifyTeacherStudent.mockResolvedValue(true);
	setProvisionalPassword.mockResolvedValue({ ok: true, password: 'Tigre-Lune-47' });
	lectureStatut = { data: { status: 'approved' }, error: null };
});

describe('POST /api/admin/users/[id]/password', () => {
	it('élève du prof → mot de passe provisoire rendu, sans cache', async () => {
		const res = await POST(evenement());
		expect(res.status).toBe(200);
		expect(await res.json()).toEqual({ password: 'Tigre-Lune-47' });
		expect(res.headers.get('Cache-Control')).toBe('no-store');
		expect(requireRoles).toHaveBeenCalledWith(expect.anything(), ['teacher', 'admin']);
		expect(setProvisionalPassword).toHaveBeenCalledWith(expect.anything(), STUDENT);
		expect(lecture.from).toHaveBeenCalledWith('profiles');
		expect(lecture.select).toHaveBeenCalledWith('status');
		expect(lecture.eq).toHaveBeenCalledWith('id', STUDENT);
	});

	it('cible qui n’est pas un élève (prof, admin, soi-même, inconnu) → 403, rien ne change', async () => {
		verifyTeacherStudent.mockResolvedValue(false);
		await expect(POST(evenement())).rejects.toMatchObject({ status: 403 });
		expect(setProvisionalPassword).not.toHaveBeenCalled();
	});

	it.each(['pending', 'rejected'])(
		'élève au statut %s → 409, rien ne change (L212)',
		async (status) => {
			lectureStatut = { data: { status }, error: null };
			await expect(POST(evenement())).rejects.toMatchObject({ status: 409 });
			expect(setProvisionalPassword).not.toHaveBeenCalled();
		}
	);

	it('statut illisible (ligne masquée ou erreur) → refus, rien ne change', async () => {
		lectureStatut = { data: null, error: null };
		await expect(POST(evenement())).rejects.toMatchObject({ status: 403 });
		lectureStatut = { data: null, error: { message: 'boom' } };
		await expect(POST(evenement())).rejects.toMatchObject({ status: 500 });
		expect(setProvisionalPassword).not.toHaveBeenCalled();
	});

	it('identifiant mal formé → 400', async () => {
		await expect(POST(evenement('pas-un-uuid'))).rejects.toMatchObject({ status: 400 });
		expect(setProvisionalPassword).not.toHaveBeenCalled();
	});

	it('appelant ni prof ni admin → refusé par requireRoles', async () => {
		requireRoles.mockRejectedValue({ status: 403 });
		await expect(POST(evenement())).rejects.toMatchObject({ status: 403 });
		expect(setProvisionalPassword).not.toHaveBeenCalled();
	});

	it('échec de GoTrue → 500', async () => {
		setProvisionalPassword.mockResolvedValue({ ok: false, reason: 'server_error' });
		await expect(POST(evenement())).rejects.toMatchObject({ status: 500 });
	});
});
