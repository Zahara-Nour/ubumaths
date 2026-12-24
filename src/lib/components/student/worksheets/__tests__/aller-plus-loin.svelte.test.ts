/**
 * Fiche de l'élève — mention d'une fiche « Pour aller plus loin »
 * ===============================================================
 *
 * ADR 0041, amendé le 2026-12-24 : la fiche est ouverte à toute la classe,
 * l'élève doit lire qu'elle n'est pas exigible. Aucune mention ailleurs.
 */
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { StudentWorksheetView } from '#lib/types/worksheets.ts';
import WorksheetHeader from '../WorksheetHeader.svelte';

function worksheet(category: string | null): StudentWorksheetView {
	return {
		assignment_id: '4f2b1c8e-0d6a-4b7e-9a3c-2e5d7f9a1b3c',
		worksheet_id: '808e2eee-162a-4493-81f6-8a945c81db3c',
		title: 'Suites',
		description: null,
		type: 'worksheet',
		class_name: '1re Lune',
		show_corrections: false,
		read_only: false,
		category,
		exercises: [],
		sections: []
	} as unknown as StudentWorksheetView;
}

describe('WorksheetHeader : mention « Facultatif »', () => {
	it('fiche « Pour aller plus loin » : la mention est affichée', async () => {
		await render(WorksheetHeader, { worksheet: worksheet('going_further') });
		await expect.element(page.getByText('Facultatif : pas exigible cette année')).toBeVisible();
	});

	it.each(['applications', null])('catégorie %s : aucune mention', async (category) => {
		await render(WorksheetHeader, { worksheet: worksheet(category) });
		await expect.element(page.getByText('Suites')).toBeVisible();
		expect(page.getByText('Facultatif').elements()).toHaveLength(0);
	});
});
