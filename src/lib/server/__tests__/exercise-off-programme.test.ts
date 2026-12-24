import { describe, it, expect } from 'vitest';
import {
	OFF_PROGRAMME_HAS_POINTS_MESSAGE,
	OFF_PROGRAMME_TAKES_NO_POINT_MESSAGE,
	offProgrammeWriteRefusal
} from '../exercise-off-programme.ts';
import { worksheetExerciseWithDataResponseSchema } from '../validation/worksheets.ts';
import { OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE } from '#lib/exercises/off-programme.ts';
import {
	createExerciseSchema,
	exerciseResponseSchema,
	updateExerciseSchema
} from '../validation/exercises.ts';

describe('offProgrammeWriteRefusal', () => {
	// Messages de la migration 20261224070502
	it.each([
		[
			'new row violates check constraint "exercises_off_programme_requires_grade"',
			OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE
		],
		[
			'exercise has curriculum points: remove them before off programme',
			OFF_PROGRAMME_HAS_POINTS_MESSAGE
		],
		['off programme exercise takes no curriculum point', OFF_PROGRAMME_TAKES_NO_POINT_MESSAGE]
	])('%s', (message, expected) => {
		expect(offProgrammeWriteRefusal({ code: '23514', message })).toBe(expected);
	});

	it('les autres erreurs ne sont pas reconnues', () => {
		expect(offProgrammeWriteRefusal({ code: '23514', message: 'autre contrainte' })).toBeNull();
		expect(offProgrammeWriteRefusal({ code: '42501', message: 'off programme' })).toBeNull();
		expect(offProgrammeWriteRefusal(null)).toBeNull();
	});
});

describe('validation de la case « Hors programme »', () => {
	const off = { off_programme: true, extra_grades: ['1_SPE'], off_programme_note: ' De 2012 ' };

	it('acceptée avec un niveau ; la note est rognée', () => {
		const result = updateExerciseSchema.safeParse(off);
		expect(result.success && result.data).toMatchObject({ ...off, off_programme_note: 'De 2012' });
	});

	it('refusée sans niveau, à la création comme à la mise à jour', () => {
		for (const extra_grades of [[], undefined]) {
			const update = updateExerciseSchema.safeParse({ ...off, extra_grades });
			expect(update.error?.issues[0].message).toBe(OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE);
		}
		const create = createExerciseSchema.safeParse({
			category: 'application',
			statement_md: 'Énoncé',
			solution_md: 'Correction',
			off_programme: true
		});
		expect(create.error?.issues[0].message).toBe(OFF_PROGRAMME_REQUIRES_GRADE_MESSAGE);
	});

	it('une mise à jour qui n’en parle pas ne touche ni la case ni la note', () => {
		const result = updateExerciseSchema.safeParse({ title: 'Titre' });
		expect(Object.keys(result.data ?? {})).not.toContain('off_programme');
		expect(Object.keys(result.data ?? {})).not.toContain('off_programme_note');
	});

	it('note trop longue refusée', () => {
		expect(
			updateExerciseSchema.safeParse({ ...off, off_programme_note: 'x'.repeat(501) }).success
		).toBe(false);
	});

	it('la réponse de l’API garde la case, seule et dans le niveau', () => {
		const shape = exerciseResponseSchema.shape;
		expect(shape.off_programme.parse(true)).toBe(true);
		expect(
			shape.level.parse({
				basis: null,
				computed: [],
				extra: ['1_SPE'],
				unlinkedNodeIds: [],
				offProgramme: true
			})
		).toMatchObject({ offProgramme: true });
	});

	it('la réponse d’une fiche garde la case (avertissement d’une évaluation écrite)', () => {
		const exercise = {
			id: '00000000-0000-4000-8000-000000000001',
			title: null,
			variables: null,
			shared: null,
			variations: null,
			off_programme: true
		};
		expect(worksheetExerciseWithDataResponseSchema.shape.exercise.parse(exercise)).toMatchObject({
			off_programme: true
		});
	});
});
