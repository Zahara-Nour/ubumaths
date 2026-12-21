/**
 * ExerciseForm — éditeur d'un exercice
 *
 * Écart L232 : une version sans `solution_md` (ce que l'API admet) faisait tomber
 * l'éditeur (`countExistingImages` appelait `.match` sur `undefined`).
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ExerciseForm from '../ExerciseForm.svelte';
import type { Exercise } from '#lib/exercises/types.ts';

// Ligne fictive : une version « guidée » enregistrée avec seulement un énoncé
const EXERCISE = {
	id: '00000000-0000-4000-8000-000000000001',
	title: 'Exercice sans correction',
	slug: 'exercice-sans-correction',
	category: 'technique',
	grades: [],
	tags: [],
	variations: [{ label: 'guided', statement_md: 'Calculer $2+3$.', hints: [] }]
} as unknown as Exercise;

describe('ExerciseForm', () => {
	it('L232 : une version sans correction s’ouvre, correction exigée à l’enregistrement', async () => {
		await render(ExerciseForm, { exercise: EXERCISE, onsubmit: () => {} });

		await expect
			.element(page.getByPlaceholder('Ex. : Équations du premier degré'))
			.toHaveValue('Exercice sans correction');
		await page.getByRole('button', { name: /Ctrl\+S/ }).click();
		await expect
			.element(page.getByText('La solution du niveau de guidage 1 est requise').first())
			.toBeInTheDocument();
	});
});
