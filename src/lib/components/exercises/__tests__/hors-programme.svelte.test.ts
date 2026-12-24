/**
 * Case « Hors programme » de l'éditeur d'un exercice (chantier aller-plus-loin, comportements 1 à 3)
 */
import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ExerciseForm from '../ExerciseForm.svelte';
import type { Exercise } from '#lib/exercises/types.ts';

const NODE = '00000000-0000-4000-8000-0000000000aa';

function exercise(fields: Partial<Exercise> = {}): Exercise {
	return {
		id: '00000000-0000-4000-8000-000000000001',
		title: 'Suite et limite',
		slug: 'suite-et-limite',
		category: 'application',
		grades: [],
		extra_grades: [],
		tags: [],
		variations: [{ label: 'guided', statement_md: 'Énoncé', solution_md: 'Correction', hints: [] }],
		level: { basis: 'nodes', computed: [], extra: [], unlinkedNodeIds: [NODE] },
		...fields
	} as unknown as Exercise;
}

const box = () => page.getByRole('checkbox', { name: 'Hors programme' });
const save = () => page.getByRole('button', { name: /Ctrl\+S/ }).click();
const openMetadata = () => page.getByText('Métadonnées').click();

describe('ExerciseForm — hors programme', () => {
	it('cochée : l’avertissement « pas encore relié » disparaît, la note paraît', async () => {
		await render(ExerciseForm, { exercise: exercise(), onsubmit: () => {} });
		await expect.element(page.getByText('Hors programme ou pas encore relié')).toBeInTheDocument();
		await openMetadata();
		await expect.element(page.getByLabelText('Note pour toi')).not.toBeInTheDocument();

		await box().click();
		await expect
			.element(page.getByText('Hors programme ou pas encore relié'))
			.not.toBeInTheDocument();
		await expect.element(page.getByLabelText('Note pour toi')).toBeInTheDocument();
	});

	it('cochée sans niveau : rien n’est envoyé, le message dit quoi faire', async () => {
		const onsubmit = vi.fn();
		await render(ExerciseForm, { exercise: exercise(), onsubmit });
		await openMetadata();
		await box().click();
		await save();
		await expect.element(page.getByText(/choisis au moins un niveau/).first()).toBeInTheDocument();
		expect(onsubmit).not.toHaveBeenCalled();
	});

	it('avec un niveau : la case et la note sont envoyées', async () => {
		const onsubmit = vi.fn();
		await render(ExerciseForm, {
			exercise: exercise({ extra_grades: ['1_SPE'] }),
			onsubmit
		});
		await openMetadata();
		await box().click();
		await page.getByLabelText('Note pour toi').fill('Programme de 2012');
		await save();
		await vi.waitFor(() => expect(onsubmit).toHaveBeenCalledOnce());
		expect(onsubmit.mock.calls[0][0]).toMatchObject({
			off_programme: true,
			off_programme_note: 'Programme de 2012',
			extra_grades: ['1_SPE']
		});
	});

	it('décochée : la note part avec la case', async () => {
		const onsubmit = vi.fn();
		await render(ExerciseForm, {
			exercise: exercise({ extra_grades: ['1_SPE'], off_programme: true }),
			offProgrammeNote: 'Programme de 2012',
			onsubmit
		});
		await openMetadata();
		await expect.element(page.getByLabelText('Note pour toi')).toHaveValue('Programme de 2012');
		await box().click();
		await save();
		await vi.waitFor(() => expect(onsubmit).toHaveBeenCalledOnce());
		expect(onsubmit.mock.calls[0][0]).toMatchObject({
			off_programme: false,
			off_programme_note: null
		});
	});
});
