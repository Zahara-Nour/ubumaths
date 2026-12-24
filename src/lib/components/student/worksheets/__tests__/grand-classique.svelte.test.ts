import { page } from 'vitest/browser';
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ExerciseListItem from '../ExerciseListItem.svelte';
import type { StudentExerciseView } from '#lib/types/worksheets.ts';

/** Comportement 6 : l'élève voit la mention sur l'exercice. */
describe('ExerciseListItem — grand classique', () => {
	const exercise = (great_classic?: boolean): StudentExerciseView => ({
		id: 'l1',
		exercise_id: 'e1',
		position: 0,
		points: null,
		custom_instructions: null,
		statement: 'Énoncé',
		correction: null,
		correction_visible: false,
		section_id: null,
		title: 'Suite de Fibonacci',
		great_classic
	});

	it('mention présente', async () => {
		await render(ExerciseListItem, { exercise: exercise(true), index: 1, onclick: () => {} });
		await expect.element(page.getByText('Grand classique')).toBeInTheDocument();
	});

	it('absente sinon', async () => {
		await render(ExerciseListItem, { exercise: exercise(), index: 1, onclick: () => {} });
		await expect.element(page.getByText('Grand classique')).not.toBeInTheDocument();
	});
});
