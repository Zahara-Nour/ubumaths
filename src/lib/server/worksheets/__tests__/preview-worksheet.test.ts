/**
 * La fiche d'un aperçu de modèle : comme distribuée sans rien régler. Pas de date, pas de classe,
 * guidage par défaut, et AUCUNE correction dans ce qui part au navigateur.
 */
import { describe, it, expect, vi } from 'vitest';
import { tableMock, twoLevelExercise, versionedLine, type TableResponse } from './table-mock.ts';

vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) =>
	(await import('./track-labels-mock.ts')).allLinesInTrack(await importOriginal())
);
vi.mock('#lib/server/worksheets/worksheet-styles.ts', () => ({
	loadAuthorStyleTemplate: async () => null
}));

const { loadPreviewWorksheet } = await import('../preview-worksheet.ts');

const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const LINE_ID = '550e8400-e29b-41d4-a716-446655440012';

function client(status = 'published', responses: Record<string, TableResponse> = {}) {
	const exercise = twoLevelExercise();
	exercise.variations[0].solution_md = 'SOLUTIONSECRETE {{t}}';
	return tableMock({
		worksheets: {
			data: {
				id: WORKSHEET_ID,
				title: 'Fiche',
				status,
				description: null,
				type: 'worksheet',
				config: {},
				translations: null,
				style_id: null,
				created_by: 'prof',
				estimated_duration_minutes: null,
				grades: [],
				category: null,
				custom_title: false
			},
			error: null
		},
		worksheet_versions: {
			data: { id: 'v1', number: 1, status: 'ready', total_points: null },
			error: null
		},
		worksheet_tracks: { data: { id: 'principale' }, error: null },
		worksheet_exercises: {
			data: [
				versionedLine(
					{
						id: LINE_ID,
						line_id: LINE_ID,
						position: 1,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: true,
						variation_index: null,
						section_id: null,
						is_essential: false,
						answer_frame_lines: null
					},
					exercise
				)
			],
			error: null
		},
		worksheet_sections: { data: [], error: null },
		...responses
	});
}

describe('loadPreviewWorksheet', () => {
	it('ni date, ni classe, ni correction ; la version guidée', async () => {
		const view = await loadPreviewWorksheet(client().client, WORKSHEET_ID);
		expect(view).toMatchObject({
			worksheet_id: WORKSHEET_ID,
			available_from: null,
			closes_at: null,
			instructions: null,
			class_name: null,
			read_only: false,
			show_corrections: false
		});
		expect(view?.exercises).toHaveLength(1);
		expect(view?.exercises[0].statement).toMatch(/^Guidé/);
		expect(view?.exercises[0].correction).toBeNull();
		expect(view?.exercises[0].correction_visible).toBe(false);
		expect(view?.exercises[0].answers).toBeNull();
		expect(JSON.stringify(view)).not.toContain('SOLUTIONSECRETE');
	});

	it('une fiche en brouillon : rien', async () => {
		expect(await loadPreviewWorksheet(client('draft').client, WORKSHEET_ID)).toBeNull();
	});

	it('sans version prête : rien', async () => {
		const mock = client('published', { worksheet_versions: { data: null, error: null } });
		expect(await loadPreviewWorksheet(mock.client, WORKSHEET_ID)).toBeNull();
	});

	it('des lignes illisibles : erreur, pas une fiche vide', async () => {
		const mock = client('published', {
			worksheet_exercises: { data: null, error: { message: 'panne' } }
		});
		await expect(loadPreviewWorksheet(mock.client, WORKSHEET_ID)).rejects.toMatchObject({
			status: 500
		});
	});
});
