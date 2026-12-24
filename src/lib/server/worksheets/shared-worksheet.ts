/**
 * La fiche d'un lien sans compte (cahier, cours), sans sa correction ni ses formules
 * =================================================================================
 *
 * Ce que la page reçoit se lit dans le navigateur : la correction n'y part que si la base l'a
 * ouverte (`correction_visible`, sujet d'évaluation passée). Les formules des valeurs tirées non
 * plus : « aire = L × l » donne la réponse (L237). Le serveur calcule donc la copie du visiteur et
 * n'envoie que l'énoncé rempli, comme seule version de l'exercice.
 *
 * Les cadres de réponse du PDF se mesurent sur la correction (ADR 0030) : ils sont donc résolus
 * ici, et rangés dans `answer_frame_lines`. Le navigateur les prend comme des réglages du prof, et
 * le visiteur imprime les mêmes cadres que lui.
 *
 * @module server/worksheets/shared-worksheet
 */

import type { PublicWorksheet } from '#lib/server/journal-share-tokens.ts';
import { asWorksheetConfig, worksheetLocale, type WorksheetType } from '#lib/types/worksheets.ts';
import { estimateAnswerFrames } from '#lib/worksheets/document/answer-frames.ts';
import {
	resolveAnswerFrames,
	toAnswerFrameLines
} from '#lib/worksheets/document/answer-frame-lines.ts';
import { writtenOrNull } from '#lib/worksheets/document/numbering.ts';
import { DEFAULT_GUIDANCE_LEVEL } from '#lib/worksheets/student-copy.ts';
import {
	resolveWorksheetExerciseCopy,
	type CopyScope,
	type ExerciseContentRow
} from '#lib/worksheets/worksheet-copy.ts';
import { worksheetHeader } from '#lib/worksheets/worksheet-header.ts';
import { fetchLineContents, withLineCapitalPairs } from './line-contents';

// ============================================================================
// TYPES
// ============================================================================

/** Ce qu'on lit d'une ligne du jsonb rendu par la base */
interface SharedLine {
	id: string;
	line_id: string;
	variation_index?: number | null;
	answer_frame_lines?: unknown;
	exercise?: ExerciseContentRow | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/**
 * Ce que le visiteur reçoit d'un exercice, en plus de l'énoncé rempli : rien d'autre ne part.
 * `capital_pairs` ne vient pas de la base (`without_exercise_content`) : le serveur l'ajoute.
 */
const VISIBLE_KEYS = new Set(['id', 'title', 'generic_functions', 'capital_pairs']);

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * L'exercice réduit à l'énoncé rempli. `solution_md` reste VIDE plutôt qu'absent : sans la clé, la
 * composition du PDF échoue sur cet exercice. Pas d'indices : le PDF ne les imprime pas, et leur
 * texte peut porter une formule.
 */
function filledExercise(exercise: ExerciseContentRow, statement: string): ExerciseContentRow {
	const identity = Object.fromEntries(
		Object.entries(exercise).filter(([key]) => VISIBLE_KEYS.has(key))
	) as unknown as ExerciseContentRow;
	return {
		...identity,
		variations: [{ label: DEFAULT_GUIDANCE_LEVEL, statement_md: statement, solution_md: '' }]
	};
}

/** La fiche telle qu'elle part au navigateur d'un visiteur sans compte */
export async function forVisitor(worksheet: PublicWorksheet): Promise<PublicWorksheet> {
	// jsonb composé par la base, une ligne de fiche par élément
	const lines = await withLineCapitalPairs(worksheet.exercises as SharedLine[]);
	// Sujet d'évaluation passée : la base a ouvert la correction
	if (worksheet.correction_visible === true) return { ...worksheet, exercises: lines };

	const config = asWorksheetConfig(worksheet.config);
	const { answersOnSheet } = worksheetHeader(worksheet.type as WorksheetType, config);
	// La copie que compose la page : hors affectation, niveau par défaut, langue de la fiche ; le
	// lecteur d'un lien ne choisit ni l'un ni l'autre (`PdfPreview`, `variant="reader"`)
	const scope: CopyScope = {
		assignmentId: null,
		worksheetId: worksheet.id,
		level: DEFAULT_GUIDANCE_LEVEL,
		individualized: false,
		locale: worksheetLocale(config)
	};
	const contents = await fetchLineContents(
		lines.filter((line) => line.exercise).map((line) => line.id)
	);

	return {
		...worksheet,
		exercises: lines.map((line) => {
			const content = contents.get(line.id);
			if (!line.exercise || !content) return line;
			const copy = resolveWorksheetExerciseCopy(
				{
					line_id: line.line_id,
					variation_index: line.variation_index ?? null,
					exercise: { ...line.exercise, ...content } as ExerciseContentRow
				},
				scope
			);
			const visible: SharedLine = {
				...line,
				// La version imposée par la fiche est déjà choisie : il n'en reste qu'une
				variation_index: null,
				exercise: filledExercise(line.exercise, copy.statement)
			};
			if (!answersOnSheet) return visible;
			return {
				...visible,
				answer_frame_lines: resolveAnswerFrames(
					estimateAnswerFrames(copy.statement, writtenOrNull(copy.solution)),
					toAnswerFrameLines(line.answer_frame_lines),
					config.answer_frames ?? 'question'
				)
			};
		})
	};
}
