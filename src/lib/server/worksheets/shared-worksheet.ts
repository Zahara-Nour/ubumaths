/**
 * La fiche d'un lien sans compte (cahier, cours), sans sa correction
 * =================================================================
 *
 * Ce que la page reçoit se lit dans le navigateur : la correction n'y part que si la base l'a
 * ouverte (`correction_visible`, sujet d'évaluation passée). Sinon elle est retirée ici.
 *
 * Les cadres de réponse du PDF se mesurent sur la correction (ADR 0030) : ils sont donc résolus
 * ici, avant de la retirer, et rangés dans `answer_frame_lines`. Le navigateur les prend comme des
 * réglages du prof, et le visiteur imprime les mêmes cadres que lui.
 *
 * @module server/worksheets/shared-worksheet
 */

import type { PublicWorksheet } from '#lib/server/journal-share-tokens.ts';
import {
	asWorksheetConfig,
	worksheetLocale,
	type PrintedAnswerFrames,
	type WorksheetType
} from '#lib/types/worksheets.ts';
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
import { fetchLineContents } from './line-contents';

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

/** Clés qui portent la correction, à la racine d'une version comme dans ses traductions */
const CORRECTION_KEYS = new Set(['solution_md', 'solution_ast', 'answers_md']);

// ============================================================================
// FONCTIONS
// ============================================================================

/** La valeur sans aucune clé de correction, à toute profondeur */
function stripCorrection(value: unknown): unknown {
	if (Array.isArray(value)) return value.map(stripCorrection);
	if (typeof value !== 'object' || value === null) return value;
	return Object.fromEntries(
		Object.entries(value)
			.filter(([key]) => !CORRECTION_KEYS.has(key))
			.map(([key, child]) => [key, stripCorrection(child)])
	);
}

/**
 * La ligne sans correction. Chaque niveau de guidage garde un `solution_md` VIDE : sans la clé, le
 * tirage des valeurs échoue et le PDF imprime `{{a}}` au lieu d'un nombre.
 */
function withoutCorrection(line: SharedLine): SharedLine {
	const visible = stripCorrection(line) as SharedLine;
	if (!visible.exercise?.variations) return visible;
	return {
		...visible,
		exercise: {
			...visible.exercise,
			variations: visible.exercise.variations.map((v) => ({ ...v, solution_md: '' }))
		}
	};
}

/** Les cadres imprimés de chaque ligne ; carte vide si la fiche n'en imprime pas */
async function printedFrames(
	worksheet: PublicWorksheet,
	lines: readonly SharedLine[]
): Promise<Map<string, PrintedAnswerFrames>> {
	const frames = new Map<string, PrintedAnswerFrames>();
	const config = asWorksheetConfig(worksheet.config);
	if (!worksheetHeader(worksheet.type as WorksheetType, config).answersOnSheet) return frames;

	// La copie que compose la page : hors affectation, niveau par défaut (`PdfPreview`, lecteur)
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
	for (const line of lines) {
		const content = contents.get(line.id);
		if (!line.exercise || !content) continue;
		const copy = resolveWorksheetExerciseCopy(
			{
				line_id: line.line_id,
				variation_index: line.variation_index ?? null,
				exercise: { ...line.exercise, ...content } as ExerciseContentRow
			},
			scope
		);
		frames.set(
			line.id,
			resolveAnswerFrames(
				estimateAnswerFrames(copy.statement, writtenOrNull(copy.solution)),
				toAnswerFrameLines(line.answer_frame_lines),
				config.answer_frames ?? 'question'
			)
		);
	}
	return frames;
}

/** La fiche telle qu'elle part au navigateur d'un visiteur sans compte */
export async function forVisitor(worksheet: PublicWorksheet): Promise<PublicWorksheet> {
	// Sujet d'évaluation passée : la base a ouvert la correction
	if (worksheet.correction_visible === true) return worksheet;

	// jsonb composé par la base, une ligne de fiche par élément
	const lines = worksheet.exercises as SharedLine[];
	const frames = await printedFrames(worksheet, lines);
	return {
		...worksheet,
		exercises: lines.map((line) => {
			const visible = withoutCorrection(line);
			const printed = frames.get(line.id);
			return printed ? { ...visible, answer_frame_lines: printed } : visible;
		})
	};
}
