/** Lecture du cours en cours par les écrans : une panne n'est pas « aucun cours » (M85). */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { fetchCurrentLesson } from '../current-lesson.ts';

const LESSON = { class_id: 'classe', start_time: '17:20:00', end_time: '18:20:00' };

function answer(body: unknown, status = 200) {
	vi.stubGlobal('fetch', vi.fn().mockResolvedValue(Response.json(body, { status })));
}

afterEach(() => {
	vi.unstubAllGlobals();
	vi.restoreAllMocks();
});

describe('fetchCurrentLesson', () => {
	it('rend le cours en cours', async () => {
		answer({ lesson: LESSON });
		expect(await fetchCurrentLesson()).toEqual(LESSON);
		expect(fetch).toHaveBeenCalledWith('/api/teacher/current-lesson');
	});

	it('aucun cours : null ; réponse en erreur ou réseau coupé : undefined', async () => {
		const log = vi.spyOn(console, 'error').mockImplementation(() => {});
		answer({ lesson: null });
		expect(await fetchCurrentLesson()).toBeNull();
		expect(log).not.toHaveBeenCalled();
		answer({ message: 'x' }, 500);
		expect(await fetchCurrentLesson()).toBeUndefined();
		vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('réseau')));
		expect(await fetchCurrentLesson()).toBeUndefined();
		expect(log).toHaveBeenCalledTimes(2);
	});
});
