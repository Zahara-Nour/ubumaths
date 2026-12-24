import { page } from 'vitest/browser';
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import Notice from '../OffProgrammeNotice.svelte';
import type { WorksheetExerciseWithExercise } from '#lib/types/worksheets.ts';

/** Comportement 11 : prévenir, sans bloquer, dans une évaluation écrite seulement. */
describe('OffProgrammeNotice', () => {
	const line = (id: string, title: string, off_programme: boolean) =>
		({
			id,
			exercise_id: id,
			exercise: { id, title, off_programme }
		}) as unknown as WorksheetExerciseWithExercise;
	const off = line('1', 'Suites adjacentes', true);
	const usual = line('2', 'Suites arithmétiques', false);

	it('évaluation écrite : nomme l’exercice hors programme, et lui seul', async () => {
		await render(Notice, { exercises: [off, usual], type: 'assessment' });
		await expect.element(page.getByText('1 exercice hors programme')).toBeInTheDocument();
		await expect.element(page.getByText(/Suites adjacentes/)).toBeInTheDocument();
		await expect.element(page.getByText(/Suites arithmétiques/)).not.toBeInTheDocument();
	});

	it('rien sur une fiche d’exercices, ni sans exercice hors programme', async () => {
		const sheet = await render(Notice, { exercises: [off], type: 'worksheet' });
		expect(sheet.container.textContent).toBe('');
		const clean = await render(Notice, { exercises: [usual], type: 'assessment' });
		expect(clean.container.textContent).toBe('');
	});
});
