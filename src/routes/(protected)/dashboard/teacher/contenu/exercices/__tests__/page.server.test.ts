/**
 * Action « delete » de la liste des exercices du professeur
 *
 * Une suppression que la base refuse (0 ligne, refus RLS silencieux) rend un
 * échec, jamais `success: true`. L'identifiant est validé (UUID) avant tout appel.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440001';
const EXERCISE_ID = '550e8400-e29b-41d4-a716-446655440003';

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRoles: vi.fn().mockResolvedValue({
		user: { id: '550e8400-e29b-41d4-a716-446655440001' },
		profile: { role: 'teacher' }
	})
}));

// Listes du panneau de filtres : lues en base, hors sujet ici.
vi.mock('#lib/server/exercise-filter-options.ts', () => ({
	loadExerciseFilterOptions: vi.fn().mockResolvedValue({
		nodes: [],
		themeGroups: [],
		sourceTypes: [],
		examPapers: [],
		classes: [{ id: '30000000-0000-4000-8000-000000000001', name: '1re A' }]
	})
}));

vi.mock('#lib/server/exercises.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/exercises.ts')>()),
	getTeacherExercises: vi.fn(),
	deleteExercise: vi.fn(),
	worksheetsLosingExercise: vi.fn()
}));

const {
	deleteExercise,
	EXERCISE_NOT_DELETED,
	ExerciseInWorksheetError,
	getTeacherExercises,
	worksheetsLosingExercise
} = await import('#lib/server/exercises.ts');
const { actions, load } = await import('../+page.server');

type DeleteAction = (event: unknown) => Promise<unknown>;

function deleteEvent(exerciseId: string) {
	const formData = new FormData();
	formData.set('exercise_id', exerciseId);
	return {
		locals: { supabase: {} },
		request: new Request('http://localhost/dashboard/teacher/contenu/exercices?/delete', {
			method: 'POST',
			body: formData
		})
	};
}

beforeEach(() => {
	vi.clearAllMocks();
});

describe('action delete', () => {
	it('0 ligne supprimée → échec 403, pas de succès', async () => {
		vi.mocked(deleteExercise).mockResolvedValue({ error: new Error(EXERCISE_NOT_DELETED) });

		const result = await (actions.delete as DeleteAction)(deleteEvent(EXERCISE_ID));

		expect(result).toMatchObject({ status: 403 });
		expect(result).not.toMatchObject({ success: true });
	});

	it('L144 : exercice d’une fiche publiée → 409, le message nomme la fiche', async () => {
		vi.mocked(deleteExercise).mockResolvedValue({
			error: new ExerciseInWorksheetError(['Équations du premier degré'])
		});

		const result = await (actions.delete as DeleteAction)(deleteEvent(EXERCISE_ID));

		expect(result).toMatchObject({
			status: 409,
			data: {
				message:
					'Cet exercice fait partie d’une version prête de la fiche « Équations du premier degré » : il ne peut plus être supprimé.'
			}
		});
	});

	it('L144 : plusieurs fiches, ou aucune lisible', async () => {
		vi.mocked(deleteExercise).mockResolvedValue({
			error: new ExerciseInWorksheetError(['Fiche A', 'Fiche B'])
		});
		expect(await (actions.delete as DeleteAction)(deleteEvent(EXERCISE_ID))).toMatchObject({
			status: 409,
			data: {
				message: expect.stringContaining(
					'fait partie de versions prêtes des fiches « Fiche A », « Fiche B » :'
				)
			}
		});

		vi.mocked(deleteExercise).mockResolvedValue({ error: new ExerciseInWorksheetError([]) });
		expect(await (actions.delete as DeleteAction)(deleteEvent(EXERCISE_ID))).toMatchObject({
			status: 409,
			data: { message: expect.stringContaining('fait partie d’une version prête d’une fiche :') }
		});
	});

	it('suppression effective → succès', async () => {
		vi.mocked(deleteExercise).mockResolvedValue({ error: null });

		const result = await (actions.delete as DeleteAction)(deleteEvent(EXERCISE_ID));

		expect(result).toMatchObject({ success: true });
		expect(deleteExercise).toHaveBeenCalledWith(expect.anything(), EXERCISE_ID, TEACHER_ID);
	});

	it('identifiant non UUID → 400 sans appel à la base', async () => {
		const result = await (actions.delete as DeleteAction)(deleteEvent('pas-un-uuid'));

		expect(result).toMatchObject({ status: 400 });
		expect(deleteExercise).not.toHaveBeenCalled();
	});
});

describe('action deletePreview (L198)', () => {
	it('fiche au brouillon → la phrase la nomme', async () => {
		vi.mocked(worksheetsLosingExercise).mockResolvedValue({
			data: { drafts: ['Fractions'], preparing: [] },
			error: null
		});

		const result = await (actions.deletePreview as DeleteAction)(deleteEvent(EXERCISE_ID));

		expect(result).toEqual({
			warning: 'Elle sera aussi retirée de la fiche au brouillon « Fractions ».'
		});
	});

	it('lecture en échec → 500, la confirmation ne s’ouvre pas', async () => {
		vi.mocked(worksheetsLosingExercise).mockResolvedValue({
			data: null,
			error: new Error('boom')
		});

		const result = await (actions.deletePreview as DeleteAction)(deleteEvent(EXERCISE_ID));

		expect(result).toMatchObject({ status: 500 });
	});

	it('identifiant non UUID → 400 sans appel à la base', async () => {
		const result = await (actions.deletePreview as DeleteAction)(deleteEvent('pas-un-uuid'));

		expect(result).toMatchObject({ status: 400 });
		expect(worksheetsLosingExercise).not.toHaveBeenCalled();
	});
});

describe('load : filtres de l’adresse (ADR 0058)', () => {
	it('une ancienne adresse ?category=automatisme filtre sur « technique »', async () => {
		vi.mocked(getTeacherExercises).mockResolvedValue({
			data: [],
			error: null,
			count: 0,
			page: 1,
			limit: 50,
			totalPages: 0
		} as never);
		const result = (await (load as unknown as (e: unknown) => Promise<unknown>)({
			locals: {
				supabase: {},
				safeGetSession: async () => ({ user: { id: TEACHER_ID } })
			},
			url: new URL('http://localhost/dashboard/teacher/contenu/exercices?category=automatisme')
		})) as { filters: { category: string | null } };

		expect(vi.mocked(getTeacherExercises).mock.calls[0][2]).toMatchObject({
			category: 'technique'
		});
		expect(result.filters.category).toBe('technique');
	});

	it('une valeur invalide est ignorée, jamais une erreur', async () => {
		vi.mocked(getTeacherExercises).mockResolvedValue({
			data: [],
			error: null,
			count: 0,
			page: 1,
			limit: 50,
			totalPages: 0
		} as never);
		await (load as unknown as (e: unknown) => Promise<unknown>)({
			locals: {
				supabase: {},
				safeGetSession: async () => ({ user: { id: TEACHER_ID } })
			},
			url: new URL(
				'http://localhost/dashboard/teacher/contenu/exercices?level=CE7&nodes=faux&format=mcq'
			)
		});

		expect(vi.mocked(getTeacherExercises).mock.lastCall?.[2]).toMatchObject({
			level: null,
			nodeIds: [],
			format: 'mcq'
		});
	});
});

describe('load : « Pas encore donné à »', () => {
	const KNOWN = '30000000-0000-4000-8000-000000000001';

	async function loadedFilters(classId: string) {
		vi.mocked(getTeacherExercises).mockResolvedValue({
			data: [],
			error: null,
			count: 0,
			page: 1,
			limit: 50,
			totalPages: 0,
			sortBy: 'updated_at',
			sortOrder: 'desc'
		});
		const result = await (load as (event: unknown) => Promise<unknown>)({
			locals: { supabase: {}, safeGetSession: async () => ({ user: { id: 'prof' } }) },
			url: new URL(`http://localhost/exercices?not_given_to=${classId}`)
		});
		return (result as { filters: { notGivenTo: string | null } }).filters;
	}

	it('garde une classe proposée, retire une classe absente de la liste', async () => {
		expect((await loadedFilters(KNOWN)).notGivenTo).toBe(KNOWN);
		expect((await loadedFilters(EXERCISE_ID)).notGivenTo).toBeNull();
	});
});
