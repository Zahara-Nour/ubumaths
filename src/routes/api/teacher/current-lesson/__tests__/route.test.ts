/** GET /api/teacher/current-lesson : professeur seulement, jamais en cache (M85). */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const { requireRoles, loadCurrentLesson } = vi.hoisted(() => ({
	requireRoles: vi.fn(),
	loadCurrentLesson: vi.fn()
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles }));
vi.mock('#lib/server/class-lessons.ts', () => ({ loadCurrentLesson }));

import { GET } from '../+server.ts';

const LESSON = { class_id: 'classe', start_time: '17:20:00', end_time: '18:20:00' };

function call() {
	return GET({ locals: { supabase: {} } } as unknown as Parameters<typeof GET>[0]);
}

beforeEach(() => {
	vi.clearAllMocks();
	requireRoles.mockResolvedValue({ user: { id: 'prof' } });
	loadCurrentLesson.mockResolvedValue(LESSON);
});

describe('GET /api/teacher/current-lesson', () => {
	it('rend le cours en cours, sans cache', async () => {
		const response = await call();
		expect(await response.json()).toEqual({ lesson: LESSON });
		expect(response.headers.get('cache-control')).toBe('private, no-store');
		expect(requireRoles).toHaveBeenCalledWith(expect.anything(), ['teacher', 'admin']);
	});

	it('aucun cours : null', async () => {
		loadCurrentLesson.mockResolvedValue(null);
		expect(await (await call()).json()).toEqual({ lesson: null });
	});

	it('élève ou visiteur : rien n’est lu', async () => {
		requireRoles.mockRejectedValue({ status: 403 });
		await expect(call()).rejects.toMatchObject({ status: 403 });
		expect(loadCurrentLesson).not.toHaveBeenCalled();
	});

	it('panne : erreur, jamais « aucun cours »', async () => {
		loadCurrentLesson.mockRejectedValue(new Error('panne'));
		await expect(call()).rejects.toMatchObject({ status: 500 });
	});
});
