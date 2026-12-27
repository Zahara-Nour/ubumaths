/**
 * Les exercices et les sections d'une fiche tels que l'élève les reçoit
 * ====================================================================
 *
 * Partagé par l'API élève (`/api/student/worksheets/[assignmentId]`) et par l'aperçu d'un modèle
 * de chapitre (`preview-worksheet.ts`) : une fonction pure sur des lignes DÉJÀ lues (et déjà
 * filtrées par la déclinaison), aucune lecture ici.
 *
 * ⚠️ La correction et les réponses ne sortent que pour les lignes marquées visibles dans
 * `visibility` : une ligne absente de la carte est masquée.
 *
 * @module server/worksheets/student-sheet-content
 */

import { error } from '@sveltejs/kit';
import type { ExerciseResource } from '#lib/exercises/types.ts';
import type { ContentLocale } from '#lib/types/locale.ts';
import { isGreatClassic } from '#lib/exercises/great-classic.ts';
import {
	copyExerciseOrder,
	localizedExerciseTitle,
	resolveWorksheetExerciseCopy,
	type CopyScope,
	type CopySection,
	type ExerciseContentRow,
	type OrderableWorksheetExercise
} from '#lib/worksheets/worksheet-copy.ts';
import {
	asRowTranslations,
	localizedText,
	viewTypeOptions,
	type StudentExerciseView,
	type StudentSectionView,
	type WorksheetType
} from '#lib/types/worksheets.ts';
import { worksheetHeader } from '#lib/worksheets/worksheet-header.ts';
import { estimateAnswerFrames } from '#lib/worksheets/document/answer-frames.ts';
import {
	resolveAnswerFrames,
	toAnswerFrameLines
} from '#lib/worksheets/document/answer-frame-lines.ts';
import type { TrackLabels } from './track-labels.ts';

// Types

/** Ce que les requêtes rendent d'un exercice : son contenu et ce que la vue porte avec lui */
interface SheetExercise extends ExerciseContentRow {
	title: string | null;
	/** Supplementary resources (videos, PDFs, links) */
	resources: ExerciseResource[] | null;
	/** Generic function names for math parsing */
	generic_functions: string[] | null;
}

/** Une ligne de fiche (`worksheet_exercises`), son exercice portant le contenu de SA version */
export type SheetLine = OrderableWorksheetExercise & {
	points: number | null;
	custom_instructions: string | null;
	translations: unknown;
	variation_index: number | null;
	section_id: string | null;
	is_essential: boolean | null;
	answer_frame_lines: unknown;
	/** Jointure PostgREST : objet ou tableau ; `null` pour un exercice orphelin */
	exercise: unknown;
};

/** Une ligne de `worksheet_sections` */
export type SheetSection = CopySection & {
	title: string;
	instructions: string | null;
	translations: unknown;
};

export interface SheetContentInput<L extends SheetLine> {
	lines: readonly L[];
	sections: readonly SheetSection[] | null;
	sectionsUnreadable: boolean;
	worksheet: { type: string; config: unknown };
	copyScope: CopyScope;
	locale: ContentLocale;
	/** Correction visible, par `worksheet_exercises.id` */
	visibility: ReadonlyMap<string, boolean>;
	trackLabels: TrackLabels;
	tagsByExercise: ReadonlyMap<string, string[]>;
}

export interface SheetContent {
	exercises: StudentExerciseView[];
	sectionViews: StudentSectionView[];
	/** Ordre tiré (« mélanger les exercices ») */
	shuffled: boolean;
}

// Functions

function first(value: unknown): SheetExercise | null {
	return ((Array.isArray(value) ? value[0] : value) ?? null) as SheetExercise | null;
}

/** Les exercices cités par les lignes (orphelins écartés) */
export function exerciseIdsOfLines(lines: readonly { exercise: unknown }[]): string[] {
	return lines.flatMap((line) => first(line.exercise)?.id ?? []);
}

export function buildStudentSheetContent<L extends SheetLine>(
	input: SheetContentInput<L>
): SheetContent {
	const { lines, sections, copyScope, locale, visibility, trackLabels, tagsByExercise } = input;
	const exercises: StudentExerciseView[] = [];

	// Option « mélanger les exercices » : l'ordre de CETTE copie, tiré comme
	// celui du PDF du prof (même fonction, même graine), sur les MÊMES lignes
	// que lui — avant d'écarter les exercices orphelins, sinon la permutation
	// de toute la section changerait. `null` : pas de mélange, l'ordre des
	// positions comme avant.
	const shuffledRows = copyExerciseOrder(lines, sections ?? [], copyScope, input.worksheet.config);
	// Sections illisibles : tout tomberait hors section, avec une autre graine.
	// Mieux vaut une erreur qu'un ordre faux ; sans mélange, elles restent facultatives.
	if (input.sectionsUnreadable && shuffledRows) {
		throw error(500, 'Erreur lors de la recuperation des exercices');
	}

	// Réponses sur le sujet (ADR 0030, lots 3 et 4) : les cadres sont résolus
	// ici — réglage du prof, sinon estimation d'après le corrigé de la copie —
	// pour que l'élève dont la correction est masquée ait les mêmes cadres que
	// le prof. N'en partent que les lignes que le PDF imprime (audit S1)
	const typeOptions = viewTypeOptions(input.worksheet.config);
	const answersOnSheet = worksheetHeader(
		input.worksheet.type as WorksheetType,
		typeOptions
	).answersOnSheet;
	const answerFrameMode = typeOptions.answer_frames ?? 'question';

	for (const we of shuffledRows ?? lines) {
		const exerciseData = first(we.exercise);

		if (!exerciseData) {
			// Skip exercises without data (orphaned references)
			continue;
		}

		const copy = resolveWorksheetExerciseCopy(
			{ line_id: we.line_id, variation_index: we.variation_index, exercise: exerciseData },
			copyScope
		);
		const statement = copy.statement;
		const correction = copy.solution || null;
		const hints = copy.hints;

		// Determine if correction should be visible for this exercise
		const correctionVisible = visibility.get(we.id) ?? false;

		// Build exercise view with optional hints and resources
		const exerciseView: StudentExerciseView = {
			id: we.id,
			exercise_id: exerciseData.id,
			title: localizedExerciseTitle(exerciseData, locale),
			position: we.position,
			points: we.points,
			custom_instructions: localizedText(
				we.custom_instructions,
				asRowTranslations(we.translations),
				'custom_instructions',
				locale
			),
			statement,
			correction: correctionVisible ? correction : null,
			correction_visible: correctionVisible,
			// Réponses seules : EXACTEMENT sous la condition de la correction
			answers: correctionVisible ? copy.answers || null : null,
			section_id: we.section_id ?? null,
			// Copie mélangée : numérotation continue (Q18)
			display_label: shuffledRows ? null : (trackLabels.get(we.id) ?? null),
			is_essential: we.is_essential ?? false
		};

		if (answersOnSheet) {
			exerciseView.printed_frame_lines = resolveAnswerFrames(
				estimateAnswerFrames(statement, correction),
				toAnswerFrameLines(we.answer_frame_lines),
				answerFrameMode
			);
		}

		// Fonctions déclarées, lues sur l'exercice : sans elles, le PDF imprime
		// `C'(x)` en erreur.
		if (exerciseData.generic_functions) {
			exerciseView.generic_functions = exerciseData.generic_functions;
		}

		// Sens de `AB` (longueur ou produit) déjà résolu depuis les thèmes (Q-J) :
		// la vue reçoit le sens, pas le thème.
		exerciseView.capital_pairs = exerciseData.capital_pairs;

		if (isGreatClassic(tagsByExercise.get(exerciseData.id))) exerciseView.great_classic = true;

		// Add hints if present (from the version given)
		if (hints && hints.length > 0) {
			exerciseView.hints = hints;
		}

		// Add resources if present (from exercise definition)
		if (exerciseData.resources && exerciseData.resources.length > 0) {
			exerciseView.resources = exerciseData.resources;
		}

		exercises.push(exerciseView);
	}

	const sectionViews: StudentSectionView[] = (sections ?? []).map((s) => ({
		id: s.id,
		title: localizedText(s.title, asRowTranslations(s.translations), 'title', locale) ?? s.title,
		instructions: localizedText(
			s.instructions,
			asRowTranslations(s.translations),
			'instructions',
			locale
		),
		position: s.position
	}));

	return { exercises, sectionViews, shuffled: shuffledRows !== null };
}
