/**
 * PUT /api/exercises/[id] — sujet d'examen (ADR 0058, PR 3) : numéro déjà pris
 * dans le sujet (409), sujet inconnu (400), sujet sans numéro refusé avant
 * l'écriture. Les contraintes de la base : tests/integration/sujets-examen.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({
	requireRole: vi.fn(),
	updateExercise: vi.fn()
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRole: mocks.requireRole }));
vi.mock('#lib/server/exercises.ts', () => ({
	getExercise: vi.fn(),
	updateExercise: mocks.updateExercise,
	deleteExercise: vi.fn(),
	EXERCISE_NOT_DELETED: 'Exercise not deleted',
	ExerciseInWorksheetError: class extends Error {},
	exerciseInWorksheetMessage: vi.fn()
}));

import { PUT } from '../+server';

const EXERCISE_ID = '22222222-2222-4222-8222-222222222222';
const PAPER = '11111111-1111-4111-8111-111111111111';

function put(body: unknown) {
	const request = new Request(`http://localhost/api/exercises/${EXERCISE_ID}`, {
		method: 'PUT',
		body: JSON.stringify(body)
	});
	return PUT({
		request,
		params: { id: EXERCISE_ID },
		locals: { supabase: {} }
	} as unknown as Parameters<typeof PUT>[0]) as Promise<Response>;
}

function dbError(code: string, message: string) {
	return { data: null, error: Object.assign(new Error(message), { code }) };
}

describe('PUT /api/exercises/[id] — sujet d’examen', () => {
	beforeEach(() => {
		mocks.requireRole.mockResolvedValue({ user: { id: 'u' } });
		mocks.updateExercise.mockReset();
	});

	it('transmet le sujet et le numéro', async () => {
		mocks.updateExercise.mockResolvedValue({ data: { id: EXERCISE_ID }, error: null });
		const response = await put({ exam_paper_id: PAPER, exam_exercise_number: 2 });
		expect(response.status).toBe(200);
		expect(mocks.updateExercise.mock.calls[0][2]).toMatchObject({
			exam_paper_id: PAPER,
			exam_exercise_number: 2
		});
	});

	it('numéro déjà pris dans ce sujet : 409', async () => {
		mocks.updateExercise.mockResolvedValue(
			dbError(
				'23505',
				'duplicate key value violates unique constraint "exercises_exam_exercise_unique"'
			)
		);
		await expect(put({ exam_paper_id: PAPER, exam_exercise_number: 2 })).rejects.toMatchObject({
			status: 409,
			body: { message: 'Ce sujet d’examen a déjà un exercice avec ce numéro' }
		});
	});

	it('sujet inconnu : 400', async () => {
		mocks.updateExercise.mockResolvedValue(
			dbError(
				'23503',
				'insert or update on table "exercises" violates foreign key constraint "exercises_exam_paper_id_fkey"'
			)
		);
		await expect(put({ exam_paper_id: PAPER, exam_exercise_number: 2 })).rejects.toMatchObject({
			status: 400
		});
	});

	it('sujet sans numéro : 400, rien d’écrit', async () => {
		await expect(put({ exam_paper_id: PAPER })).rejects.toMatchObject({ status: 400 });
		expect(mocks.updateExercise).not.toHaveBeenCalled();
	});
});
