/**
 * Erreurs de la classe sur un point du programme (chantier
 * `erreurs-frequentes`, PR 2)
 * ======================================================================
 *
 * Pour le professeur, depuis « Top points à remédier » : pour chaque modèle du
 * point, les mêmes blocs que le bilan d'un contrôle (PR 1, `computeQuestionErrors`),
 * à partir de deux sources (décision Q6 du 2026-11-14) :
 *
 * - **Contrôles** : réponses `test_answers` des élèves de la classe, meilleure
 *   copie de chaque élève **pour chaque contrôle** (`bestCopies`, règle du
 *   bilan). L'énoncé tiré est stocké entier : aucun filtre de date.
 * - **Séries** (Saisie, Contrôle blanc, Course aux nombres) et combats de la
 *   Descente de la Vistule (V361) : traces
 *   `skill_attempts` avec graine, **postérieures à la dernière modification du
 *   modèle** (graine + modèle modifié = relecture fausse, décision du
 *   2026-11-11). L'énoncé est rejoué par `generateInstance` ; réussie = juste,
 *   ratée = faux ; verdict par case = celui stocké (`part_verdicts`), jamais
 *   recalculé. Trace sans réponse tapée = sans réponse. Trace « répondu en QCM »
 *   (idée 4 du chantier `idees-format`) : rejouée en QCM (`asChoiceInstance`,
 *   même graine, mêmes choix) ; un tirage qui ne se pose plus en QCM est écarté.
 *   Trace « avec indice » (idée 5, coup de pouce ouvert) : le nom de l'élève le
 *   dit (« Ada (avec indice) »). Les
 *   `POINT_ERRORS_TRACE_CAP` traces les plus récentes par modèle seulement.
 *
 * Anciennes séries libres (`test_answers` d'une séance sans contrôle) : exclues
 * (Q7, circuit fermé le 2026-11-11). Flash-cards : aucune réponse tapée.
 *
 * Tout se lit avec le client du professeur, sous la RLS existante
 * (`is_my_student`). Une lecture en échec rend une erreur propre, jamais une
 * exception.
 *
 * @module server/stats/point-errors
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { asChoiceInstance } from '#lib/questions/choice-from-errors.ts';
import {
	POINT_ERRORS_MESSAGE,
	POINT_ERRORS_TRACE_CAP,
	type ClassPointErrors,
	type PointTemplateErrors
} from '#lib/types/point-errors.ts';
import {
	computeQuestionErrors,
	displayName,
	type QuestionErrorAnswer,
	type StudentName
} from '../evaluation-question-errors';
import {
	BreakdownReadError,
	bestCopies,
	readInBatches,
	rowsOf,
	type SessionRow
} from '../evaluation-breakdown';
import type { DetailBudget } from '../corrected-detail';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type TypedSupabaseClient = SupabaseClient<Database>;

/** Trace de série telle que lue en base */
export interface SeriesTraceRow {
	id: string;
	student_id: string;
	template_id: string | null;
	success: boolean | null;
	seed: number | null;
	answer_parts: string[] | null;
	part_verdicts: boolean[] | null;
	created_at: string;
	/** Posée en QCM depuis ses erreurs prévues (idée 4) : rejouée en QCM */
	answered_as_choice: boolean;
	/** Coup de pouce ouvert (idée 5) : « avec indice » après le nom */
	with_help: boolean;
}

interface ControlSessionRow extends SessionRow {
	evaluation_id: string | null;
}

interface ControlAnswerRow {
	id: string;
	test_session_id: string;
	template_id: string | null;
	question_instance: unknown;
	user_answer: unknown;
	status: string | null;
}

// Constantes

const logger = createServerLogger('server/stats/point-errors');

/** Lieux où l'élève tape sa réponse (les seuls qui la gardent, CHECK `chk_trace_answer_by_place`) */
const ANSWERED_PLACES = ['typing', 'mock_test', 'number_race', 'descente'];

/** Élèves par requête (l'adresse porte chaque identifiant) */
const STUDENT_BATCH_SIZE = 100;

/**
 * Budget de temps de TOUTE la requête (rejeu des énoncés + verdicts recalculés),
 * partagé entre les modèles du point : au-delà, plus aucun énoncé rejoué (le
 * modèle le dit, comme au plafond) ni verdict recalculé (détail indisponible).
 */
const REQUEST_BUDGET_MS = 5_000;

// Functions

/** Verdict d'une trace : statut de la trace, case par case selon `part_verdicts` */
function traceVerdict(trace: SeriesTraceRow, parts: string[]): CorrectedDetail {
	const status = trace.success ? 'correct' : 'incorrect';
	const verdicts = trace.part_verdicts;
	if (!verdicts || verdicts.length !== parts.length) return { unavailable: true, status };
	return {
		status,
		blanks: verdicts.map((ok, index) => ({
			index,
			status: ok ? 'correct' : 'incorrect',
			remarks: [],
			answer: parts[index]
		}))
	};
}

/**
 * Trace de série → réponse comparable à une réponse de contrôle ; null quand
 * l'énoncé ne peut pas être rejoué (graine absente, génération en échec).
 *
 * @param replay - énoncé rejoué d'une graine (mis en cache par l'appelant)
 */
export function seriesTraceAnswer(
	trace: SeriesTraceRow,
	studentName: string,
	replay: (seed: number) => QuestionInstance | null
): QuestionErrorAnswer | null {
	if (trace.seed === null) return null;
	const replayed = replay(trace.seed);
	if (!replayed) return null;
	// Idée 4 : la question vue en QCM, mêmes choix dans le même ordre (même graine)
	const instance = trace.answered_as_choice ? asChoiceInstance(replayed, trace.seed) : replayed;
	if (!instance) return null;
	const parts = trace.answer_parts;
	// Idée 5 : le professeur voit qui avait ouvert le coup de pouce
	const name = trace.with_help ? `${studentName} (avec indice)` : studentName;
	// Rien de tapé : sans réponse, comme une question de contrôle laissée vide
	if (!parts || parts.length === 0) {
		return { studentName: name, instance, userAnswer: null, status: null };
	}
	return {
		studentName: name,
		instance,
		userAnswer: { value: parts },
		status: trace.success ? 'correct' : 'incorrect',
		verdict: traceVerdict(trace, parts)
	};
}

/** Énoncés rejoués d'un modèle, un par graine ; aucun au-delà du budget (`expired`) */
function replayer(
	template: QuestionTemplate,
	expired: () => boolean
): (seed: number) => QuestionInstance | null {
	const cache = new Map<number, QuestionInstance | null>();
	return (seed) => {
		if (!cache.has(seed)) {
			if (expired()) return null;
			const result = generateInstance(template, seed);
			cache.set(seed, result.success && result.instance ? result.instance : null);
		}
		return cache.get(seed) ?? null;
	};
}

/**
 * Modèles du point → leurs erreurs, ceux sans aucune réponse écartés ; du plus
 * de réponses fausses au moins, puis par titre.
 */
export function buildPointErrors(
	templates: ReadonlyArray<{ id: string; title: string; capped: boolean }>,
	answersByTemplate: ReadonlyMap<string, QuestionErrorAnswer[]>,
	budget: DetailBudget & { remainingMs?: () => number } = {}
): PointTemplateErrors[] {
	const { remainingMs, ...detailBudget } = budget;
	return templates
		.flatMap((t) => {
			const rows = answersByTemplate.get(t.id) ?? [];
			if (rows.length === 0) return [];
			return [
				{
					templateId: t.id,
					title: t.title,
					capped: t.capped,
					// Budget partagé : chaque modèle n'a que ce qu'il reste
					errors: computeQuestionErrors(
						rows,
						remainingMs ? { ...detailBudget, budgetMs: remainingMs() } : detailBudget
					)
				}
			];
		})
		.sort((a, b) => {
			const wrong = (e: PointTemplateErrors) =>
				e.errors.groups.reduce((n, g) => n + g.students.length, 0);
			return wrong(b) - wrong(a) || a.title.localeCompare(b.title, 'fr');
		});
}

/** Élèves actifs de la classe, avec leur nom */
async function readStudents(
	supabase: TypedSupabaseClient,
	classId: string
): Promise<StudentName[]> {
	type MemberRow = {
		student_id: string;
		profiles: { firstname: string | null; lastname: string | null } | null;
	};
	const members = rowsOf(
		'Élèves',
		await supabase
			.from('class_members')
			.select('student_id, profiles!class_members_student_id_fkey(firstname, lastname)')
			.eq('class_id', classId)
			.eq('status', 'active')
	) as unknown as MemberRow[];
	return members.map((m) => ({
		id: m.student_id,
		firstname: m.profiles?.firstname ?? null,
		lastname: m.profiles?.lastname ?? null
	}));
}

/** Réponses de contrôle des élèves aux modèles, copies comptées seulement */
async function readControlAnswers(
	supabase: TypedSupabaseClient,
	studentIds: string[],
	templateIds: string[]
): Promise<{ answer: ControlAnswerRow; userId: string }[]> {
	const sessions: ControlSessionRow[] = await readInBatches(
		'Copies',
		studentIds,
		(batch, from, to) =>
			supabase
				.from('test_sessions')
				.select('id, user_id, grade, completed_at, evaluation_id')
				.in('user_id', batch)
				.not('evaluation_id', 'is', null)
				.not('completed_at', 'is', null)
				.order('id')
				.range(from, to)
	);
	if (sessions.length === 0) return [];

	// Copies avec réponses, TOUS modèles confondus : même règle que le bilan
	const answered = await readInBatches(
		'Copies avec réponses',
		sessions.map((s) => s.id),
		(batch, from, to) =>
			supabase
				.from('test_answers')
				.select('id, test_session_id')
				.in('test_session_id', batch)
				.order('id')
				.range(from, to)
	);
	const answeredSessions = new Set(answered.map((a) => a.test_session_id));

	// Meilleure copie de chaque élève, contrôle par contrôle
	const byEvaluation = new Map<string, ControlSessionRow[]>();
	for (const s of sessions) {
		if (!s.evaluation_id) continue;
		const list = byEvaluation.get(s.evaluation_id) ?? [];
		list.push(s);
		byEvaluation.set(s.evaluation_id, list);
	}
	const counted = new Map<string, string>();
	for (const list of byEvaluation.values()) {
		for (const copy of bestCopies(list, answeredSessions)) {
			if (answeredSessions.has(copy.id) && copy.user_id) counted.set(copy.id, copy.user_id);
		}
	}
	if (counted.size === 0) return [];

	const answers: ControlAnswerRow[] = await readInBatches(
		'Réponses',
		[...counted.keys()],
		(batch, from, to) =>
			supabase
				.from('test_answers')
				.select('id, test_session_id, template_id, question_instance, user_answer, status')
				.in('test_session_id', batch)
				.in('template_id', templateIds)
				.order('id')
				.range(from, to)
	);
	return answers.flatMap((answer) => {
		const userId = counted.get(answer.test_session_id);
		return userId ? [{ answer, userId }] : [];
	});
}

/**
 * Traces de séries d'un modèle, postérieures à sa modification, les plus
 * récentes d'abord. Plafond appliqué PAR LA BASE : chaque lot d'élèves rend au
 * plus `POINT_ERRORS_TRACE_CAP + 1` lignes (la dernière dit qu'il y en a plus).
 */
async function readSeriesTraces(
	supabase: TypedSupabaseClient,
	studentIds: string[],
	template: QuestionTemplate
): Promise<{ traces: SeriesTraceRow[]; capped: boolean }> {
	const traces: SeriesTraceRow[] = [];
	for (let start = 0; start < studentIds.length; start += STUDENT_BATCH_SIZE) {
		const batch = studentIds.slice(start, start + STUDENT_BATCH_SIZE);
		let query = supabase
			.from('skill_attempts')
			.select(
				'id, student_id, template_id, success, seed, answer_parts, part_verdicts, created_at, answered_as_choice, with_help'
			)
			.eq('template_id', template.id)
			.in('student_id', batch)
			.in('place', ANSWERED_PLACES)
			.not('seed', 'is', null);
		if (template.updated_at) query = query.gt('created_at', template.updated_at);
		traces.push(
			...rowsOf(
				'Traces',
				await query
					.order('created_at', { ascending: false })
					.order('id')
					.range(0, POINT_ERRORS_TRACE_CAP)
			)
		);
	}
	const recent = traces.sort((a, b) => (a.created_at < b.created_at ? 1 : -1));
	return {
		traces: recent.slice(0, POINT_ERRORS_TRACE_CAP),
		capped: recent.length > POINT_ERRORS_TRACE_CAP
	};
}

/**
 * Erreurs de la classe sur les modèles d'un point du programme.
 */
export async function getClassPointErrors(
	supabase: TypedSupabaseClient,
	classId: string,
	pointId: string,
	clock: () => number = () => performance.now()
): Promise<ClassPointErrors> {
	const startedAt = clock();
	const remainingMs = () => Math.max(0, REQUEST_BUDGET_MS - (clock() - startedAt));
	try {
		const students = await readStudents(supabase, classId);
		const links = rowsOf(
			'Modèles du point',
			await supabase.from('question_template_points').select('template_id').eq('point_id', pointId)
		);
		const linkedIds = [...new Set(links.map((l) => l.template_id))];
		if (students.length === 0 || linkedIds.length === 0) return { status: 'ok', templates: [] };

		const templateRows = rowsOf(
			'Modèles',
			await supabase.from('question_templates').select('*').in('id', linkedIds)
		) as QuestionTemplateRow[];
		const templates = templateRows.map(toQuestionTemplate);
		const templateIds = templates.map((t) => t.id);
		if (templateIds.length === 0) return { status: 'ok', templates: [] };

		const studentIds = students.map((s) => s.id);
		const names = new Map(students.map((s) => [s.id, displayName(s)]));
		const answersByTemplate = new Map<string, QuestionErrorAnswer[]>();
		const push = (templateId: string, row: QuestionErrorAnswer) => {
			const list = answersByTemplate.get(templateId) ?? [];
			list.push(row);
			answersByTemplate.set(templateId, list);
		};

		for (const { answer, userId } of await readControlAnswers(supabase, studentIds, templateIds)) {
			if (!answer.template_id) continue;
			push(answer.template_id, {
				studentName: names.get(userId) ?? displayName(undefined),
				instance: answer.question_instance,
				userAnswer: answer.user_answer,
				status: answer.status
			});
		}

		const capped = new Map<string, boolean>();
		for (const template of templates) {
			const read = await readSeriesTraces(supabase, studentIds, template);
			const replay = replayer(template, () => remainingMs() === 0);
			let skipped = false;
			for (const trace of read.traces) {
				const row = seriesTraceAnswer(
					trace,
					names.get(trace.student_id) ?? displayName(undefined),
					replay
				);
				if (row) push(template.id, row);
				else if (remainingMs() === 0) skipped = true;
			}
			capped.set(template.id, read.capped || skipped);
		}

		return {
			status: 'ok',
			templates: buildPointErrors(
				templates.map((t) => ({ id: t.id, title: t.title, capped: capped.get(t.id) ?? false })),
				answersByTemplate,
				{ clock, remainingMs }
			)
		};
	} catch (e) {
		if (!(e instanceof BreakdownReadError)) {
			logger.error('[getClassPointErrors] Échec inattendu :', e);
		}
		return { status: 'error', message: POINT_ERRORS_MESSAGE };
	}
}
