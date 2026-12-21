/**
 * Sujets d'examen (ADR 0058, PR 3)
 * ================================
 *
 * Lecture de la liste des sujets (avec leur nom, fabriqué par la base :
 * `exam_paper_label`) et création d'un sujet depuis l'éditeur d'un exercice.
 *
 * La base fait foi sur les droits : lecture pour tous ; création par un prof ou
 * l'admin ; modification et suppression par l'admin seul. Un sujet en double
 * (mêmes six champs, centre sans casse) est refusé par l'index unique (23505) :
 * on rend alors le sujet existant, que l'éditeur choisit.
 */
import { z } from 'zod';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	EXAM_PAPER_CENTRE_MAX,
	EXAM_PAPER_DAYS,
	EXAM_PAPER_VARIANT_VALUES,
	EXAM_PAPER_YEAR_MAX,
	EXAM_PAPER_YEAR_MIN,
	type ExamPaperOption
} from '#lib/exercises/exam-papers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Types
// ============================================================================

export type ExamPaperInput = z.infer<typeof examPaperInputSchema>;

export type ExamPaperCreation =
	| { ok: true; paper: ExamPaperOption; existed: boolean }
	| { ok: false; status: 400 | 403 | 500; message: string };

export interface SourceTypeOption {
	id: string;
	name: string;
}

// ============================================================================
// Constantes
// ============================================================================

export const examPaperInputSchema = z
	.object({
		source_type_id: z.string().uuid(),
		year: z.number().int().min(EXAM_PAPER_YEAR_MIN).max(EXAM_PAPER_YEAR_MAX),
		month: z.number().int().min(1).max(12),
		centre: z
			.string()
			.trim()
			.max(EXAM_PAPER_CENTRE_MAX)
			.nullable()
			.transform((c) => (c ? c : null)),
		day: z
			.number()
			.int()
			.refine((d) => (EXAM_PAPER_DAYS as readonly number[]).includes(d))
			.nullable(),
		variant: z.enum(EXAM_PAPER_VARIANT_VALUES).nullable()
	})
	.strict();

const PAPER_COLUMNS = 'id, year, centre, exam_paper_label' as const;

const logger = createServerLogger('server/exam-papers');

// ============================================================================
// Fonctions
// ============================================================================

function toOption(row: {
	id: string;
	year: number;
	centre: string | null;
	exam_paper_label: string | null;
}): ExamPaperOption {
	return { id: row.id, year: row.year, centre: row.centre, label: row.exam_paper_label ?? '' };
}

/** Tous les sujets, du plus récent au plus ancien, puis par nom. */
export async function listExamPapers(
	supabase: SupabaseClient<Database>
): Promise<ExamPaperOption[]> {
	const { data, error } = await supabase.from('exam_papers').select(PAPER_COLUMNS);
	if (error) throw new Error(`Sujets d'examen illisibles : ${error.message}`);
	return data.map(toOption).sort((a, b) => b.year - a.year || a.label.localeCompare(b.label, 'fr'));
}

/** Types de source actifs (Bac, Concours…), dans leur ordre. */
export async function listSourceTypes(
	supabase: SupabaseClient<Database>
): Promise<SourceTypeOption[]> {
	const { data, error } = await supabase
		.from('source_types')
		.select('id, name')
		.is('archived_at', null)
		.order('position');
	if (error) throw new Error(`Types de source illisibles : ${error.message}`);
	return data;
}

/** Le sujet qui a ces six champs (centre sans casse), s'il existe. */
async function findSamePaper(
	supabase: SupabaseClient<Database>,
	input: ExamPaperInput
): Promise<ExamPaperOption | null> {
	let query = supabase
		.from('exam_papers')
		.select(PAPER_COLUMNS)
		.eq('source_type_id', input.source_type_id)
		.eq('year', input.year)
		.eq('month', input.month);
	query =
		input.centre === null
			? query.is('centre', null)
			: query.ilike('centre', escapeLike(input.centre));
	query = input.day === null ? query.is('day', null) : query.eq('day', input.day);
	query = input.variant === null ? query.is('variant', null) : query.eq('variant', input.variant);
	const { data, error } = await query.limit(1);
	if (error) throw new Error(`Sujets d'examen illisibles : ${error.message}`);
	return data.length > 0 ? toOption(data[0]) : null;
}

/** `ilike` sans joker : un `%` ou un `_` du centre se lit tel quel. */
function escapeLike(text: string): string {
	return text.replace(/[\\%_]/g, (c) => `\\${c}`);
}

/** Crée un sujet ; s'il existe déjà, le rend (`existed: true`). */
export async function createExamPaper(
	supabase: SupabaseClient<Database>,
	input: ExamPaperInput
): Promise<ExamPaperCreation> {
	const { data, error } = await supabase
		.from('exam_papers')
		.insert(input)
		.select(PAPER_COLUMNS)
		.single();
	if (!error) return { ok: true, paper: toOption(data), existed: false };

	if (error.code === '23505') {
		try {
			const same = await findSamePaper(supabase, input);
			if (same) return { ok: true, paper: same, existed: true };
		} catch (e) {
			logger.error('[sujets] double illisible :', e);
		}
		return { ok: false, status: 500, message: 'Ce sujet existe déjà, mais il est illisible.' };
	}
	if (error.code === '42501') {
		return { ok: false, status: 403, message: 'Seuls le prof et l’admin créent un sujet.' };
	}
	// 23503 : type de source inconnu ; 23514 : valeur hors des bornes
	if (error.code === '23503' || error.code === '23514') {
		return { ok: false, status: 400, message: 'Sujet invalide.' };
	}
	logger.error('[sujets] création impossible :', error);
	return { ok: false, status: 500, message: 'Le sujet n’a pas pu être créé.' };
}
