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
	sortPapers,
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
			// Ni caractère de contrôle ni renversement de sens (contrainte en base)
			.refine((c) => !CENTRE_FORBIDDEN.test(c))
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

// eslint-disable-next-line no-control-regex
const CENTRE_FORBIDDEN = /[\u0000-\u001f\u007f-\u009f\u200e\u200f\u202a-\u202e\u2066-\u2069]/;

const PAPER_COLUMNS = 'id, year, month, centre, exam_paper_label' as const;

const logger = createServerLogger('server/exam-papers');

// ============================================================================
// Fonctions
// ============================================================================

function toOption(row: {
	id: string;
	year: number;
	month: number;
	centre: string | null;
	exam_paper_label: string | null;
}): ExamPaperOption {
	return {
		id: row.id,
		year: row.year,
		month: row.month,
		centre: row.centre,
		label: row.exam_paper_label ?? ''
	};
}

/** Tous les sujets, du plus récent au plus ancien (année, mois), puis par nom. */
export async function listExamPapers(
	supabase: SupabaseClient<Database>
): Promise<ExamPaperOption[]> {
	const { data, error } = await supabase.from('exam_papers').select(PAPER_COLUMNS);
	if (error) throw new Error(`Sujets d'examen illisibles : ${error.message}`);
	return sortPapers(data.map(toOption));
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

/**
 * Refus de la base sur le sujet d'un exercice, à l'écriture de l'exercice : numéro déjà pris
 * dans ce sujet (23505 sur `exercises_exam_exercise_unique`) ou sujet inconnu (23503).
 */
export function examPaperWriteRefusal(
	err: { code?: string; message?: string } | null | undefined
): { status: 400 | 409; message: string } | null {
	const message = err?.message ?? '';
	if (err?.code === '23505' && message.includes('exercises_exam_exercise_unique')) {
		return { status: 409, message: 'Ce sujet d’examen a déjà un exercice avec ce numéro' };
	}
	if (err?.code === '23503' && message.includes('exam_paper')) {
		return { status: 400, message: 'Sujet d’examen introuvable' };
	}
	return null;
}
