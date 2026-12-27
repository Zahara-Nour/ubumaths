/**
 * La fiche d'un aperçu de modèle de chapitre
 * ===========================================
 *
 * La vue élève d'une fiche « comme distribuée sans rien régler », sans affectation ni élève :
 * dernière version prête, déclinaison principale (la fiche commune), guidage par défaut d'une
 * distribution, pas de date, pas de consigne, et AUCUNE correction (carte de visibilité vide).
 *
 * Graine : hors affectation (`assignmentId: null`), comme partout ailleurs (ADR 0023) — les
 * valeurs sont celles de la page de la fiche, et l'ordre reste celui des positions.
 *
 * Tout se lit aux droits du professeur (RLS), sauf la mise en page du style de l'auteur
 * (`loadAuthorStyleTemplate`, client service, après lecture de la fiche). Aucune écriture.
 *
 * @module server/worksheets/preview-worksheet
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { EXERCISE_THEME_LINKS } from '#lib/server/exercise-themes.ts';
import { WORKSHEET_LINE_VERSION, withLineVersion } from '#lib/server/exercise-versions.ts';
import { fetchTagNamesForResources } from '#lib/server/resource-tags.ts';
import { studentWorksheetDetailResponseSchema } from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { DEFAULT_GUIDANCE_LEVEL } from '#lib/worksheets/student-copy.ts';
import { isWorksheetCategory } from '#lib/worksheets/worksheet-title.ts';
import {
	asRowTranslations,
	asWorksheetConfig,
	localizedText,
	viewTypeOptions,
	worksheetLocale,
	type StudentWorksheetView,
	type WorksheetType
} from '#lib/types/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { buildStudentSheetContent, exerciseIdsOfLines } from './student-sheet-content.ts';
import { fetchTrackLabels, keepTrackLines } from './track-labels.ts';
import { loadWorksheetClassifications } from './worksheet-classification.ts';
import { loadAuthorStyleTemplate } from './worksheet-styles.ts';
import { mainWorksheetTrackId } from './worksheet-track.ts';
import {
	readLatestReadyWorksheetVersionId,
	worksheetVersionTotalPoints
} from './worksheet-version.ts';

const logger = createServerLogger('server/worksheets/preview-worksheet');

const translationsSchema = z.record(z.string(), z.record(z.string(), z.string())).nullable();

function unreadable(context: string, cause: unknown): never {
	logger.error(`${context} :`, cause);
	throw error(500, 'Impossible de charger la fiche');
}

/**
 * `null` : la fiche n'est pas distribuable (absente, illisible, pas publiée ou sans version prête).
 * Lecture en échec : 500.
 */
export async function loadPreviewWorksheet(
	supabase: App.Locals['supabase'],
	worksheetId: string
): Promise<StudentWorksheetView | null> {
	const { data: worksheet, error: worksheetError } = await supabase
		.from('worksheets')
		.select(
			'id, title, status, description, type, config, translations, style_id, created_by, estimated_duration_minutes, grades, category, custom_title'
		)
		.eq('id', worksheetId)
		.maybeSingle();
	if (worksheetError) unreadable('Fiche illisible', worksheetError);
	if (!worksheet || worksheet.status !== 'published') return null;

	const versionId = await readLatestReadyWorksheetVersionId(supabase, worksheetId);
	if (!versionId) return null;
	const trackId = await mainWorksheetTrackId(supabase, worksheetId);
	if (!trackId) unreadable('Déclinaison principale illisible', worksheetId);

	const [linesRead, sectionsRead, trackLabels] = await Promise.all([
		supabase
			.from('worksheet_exercises')
			.select(
				`
				id,
				line_id,
				position,
				points,
				custom_instructions,
				translations,
				variation_index,
				section_id,
				is_essential,
				answer_frame_lines,
				exercise:exercises (
					id,
					title,
					translations,
					resources,
					${EXERCISE_THEME_LINKS}
				),
				${WORKSHEET_LINE_VERSION}
			`
			)
			.eq('worksheet_version_id', versionId)
			.order('position', { ascending: true }),
		supabase
			.from('worksheet_sections')
			.select('id, line_id, title, instructions, translations, position')
			.eq('worksheet_version_id', versionId)
			.order('position', { ascending: true }),
		fetchTrackLabels(supabase, {
			worksheet_version_id: versionId,
			worksheet_track_id: trackId
		})
	]);
	if (linesRead.error) unreadable('Exercices illisibles', linesRead.error);
	// Comme chez l'élève : les sections sont facultatives (sauf copie mélangée)
	if (sectionsRead.error) logger.error('Sections illisibles :', sectionsRead.error);

	const lines = keepTrackLines(linesRead.data ?? [], trackLabels).map((line) =>
		withLineVersion(line)
	);
	const locale = worksheetLocale(asWorksheetConfig(worksheet.config));
	const translations = translationsSchema.safeParse(worksheet.translations);

	// Mention « Grand classique » ; illisible : la fiche s'ouvre sans elle
	const tagsByExercise = await fetchTagNamesForResources(
		supabase,
		'exercise',
		exerciseIdsOfLines(lines)
	).catch((): Map<string, string[]> => new Map());

	const { exercises, sectionViews } = buildStudentSheetContent({
		lines,
		sections: sectionsRead.data,
		sectionsUnreadable: !!sectionsRead.error,
		worksheet,
		copyScope: {
			assignmentId: null,
			worksheetId,
			level: DEFAULT_GUIDANCE_LEVEL,
			individualized: false,
			locale
		},
		locale,
		visibility: new Map(),
		trackLabels,
		tagsByExercise
	});

	const view: StudentWorksheetView = {
		// Aucune affectation : l'identifiant de la fiche tient la place (rien ne part avec, aperçu)
		assignment_id: worksheet.id,
		worksheet_id: worksheet.id,
		title:
			localizedText(
				worksheet.title,
				translations.success ? asRowTranslations(translations.data) : null,
				'title',
				locale
			) ?? worksheet.title,
		language: locale,
		...viewTypeOptions(worksheet.config),
		description: worksheet.description,
		type: worksheet.type as WorksheetType,
		instructions: null,
		available_from: null,
		closes_at: null,
		show_corrections: false,
		class_name: null,
		read_only: false,
		exercises,
		sections: sectionViews,
		style_id: worksheet.style_id,
		template: await loadAuthorStyleTemplate(worksheet),
		total_points: await worksheetVersionTotalPoints(supabase, versionId, 'teacher'),
		estimated_duration_minutes: worksheet.estimated_duration_minutes,
		grades: worksheet.grades ?? [],
		category: isWorksheetCategory(worksheet.category) ? worksheet.category : null,
		custom_title: worksheet.custom_title,
		classifications: await loadWorksheetClassifications(supabase, worksheet.id)
	};

	return validateJsonResponse(
		studentWorksheetDetailResponseSchema,
		view,
		'aperçu d’un modèle : fiche'
	);
}
