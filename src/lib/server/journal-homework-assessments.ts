/**
 * Les contrôles cités par les travaux à faire (ADR 0053 ; mon-travail PR 6)
 * =========================================================================
 *
 * Une ligne du cahier qui cite un contrôle (`[[assessment:<id de l'évaluation>|…]]`) le met en
 * lien dans « Mon travail ». Rien n'est retenu en base : l'assignation d'un contrôle à une classe
 * ou à un élève existe déjà, tout se lit dans le texte de la ligne.
 *
 * - **Donné** : le contrôle est assigné à la classe de la ligne, ou à l'élève lui-même (lu sous sa
 *   RLS : publié ou archivé, jamais brouillon). Sinon la référence reste du texte.
 * - **Fait** : au moins une tentative terminée (`test_sessions.completed_at`).
 * - **Lien** : le même que la carte du contrôle dans « Mon travail » : résultats s'il est fini et
 *   sans tentative en cours, sinon la page de passation.
 *
 * Ce module dit à l'élève où mène chaque contrôle cité et s'il l'a fait, compte pour le prof les
 * élèves qui l'ont fait, lit l'état de chaque contrôle pour la classe, et donne un contrôle à une
 * classe (`assignEvaluation`, idempotent). Aucun pouvoir nouveau : tout passe sous la RLS.
 *
 * @module server/journal-homework-assessments
 */

import { resolve } from '$app/paths';
import { citedAssessments } from '#lib/journal/homework-citations.ts';
import { assignEvaluation, EvaluationError } from '#lib/server/evaluations.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassAssessmentState } from '#lib/types/journal.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des contrôles cités par une ligne. */
export interface StudentHomeworkAssessments {
	/** Où mène chaque contrôle cité (id en minuscules) ; `null` : pas encore donné à l'élève. */
	links: Record<string, string | null>;
	/** Un contrôle cité au moins n'est pas encore donné à l'élève. */
	notGiven: boolean;
	/** Contrôles faits / contrôles cités. */
	done: number;
	total: number;
	/** Tous faits : date de la dernière première tentative terminée ; sinon `null`. */
	doneAt: string | null;
	/**
	 * Chaque contrôle cité est donné, publié ET a sa date limite : sa propre carte, datée, est
	 * dans « Mon travail » (`fetchAssessmentItems` ne montre que les contrôles publiés) et
	 * suffit ; la ligne qui ne fait que le citer n'a pas de carte à part (Q29, PR 7 (b)).
	 */
	cardsShown: boolean;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses contrôles. */
export interface StudentHomeworkLine {
	homeworkId: string;
	classId: string;
	content: string;
}

export type GiveAssessmentResult =
	| { ok: true; created: boolean; title: string }
	| { ok: false; status: 400 | 403 | 404 | 409 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Taille d'une page de lecture des tentatives (plafond de PostgREST). */
const SESSIONS_PAGE = 1000;

const GIVE_ERROR = 'Le contrôle n’a pas pu être donné à la classe';

const logger = createServerLogger('server/journal-homework-assessments');

// ============================================================================
// FUNCTIONS — élève
// ============================================================================

/**
 * Pour l'élève connecté : où mène chaque contrôle cité par ces lignes, et s'il l'a fait.
 *
 * Les lignes sans contrôle cité sont absentes. Échec de lecture : journalisé, lignes rendues sans
 * ces informations (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkAssessments(
	supabase: Sb,
	studentId: string,
	lines: readonly StudentHomeworkLine[]
): Promise<Map<string, StudentHomeworkAssessments>> {
	const out = new Map<string, StudentHomeworkAssessments>();
	const cited = lines.map((line) => ({ line, ids: citedAssessments(line.content) }));
	const allIds = [...new Set(cited.flatMap((c) => c.ids))];
	if (allIds.length === 0) return out;

	// Sous la RLS de l'élève : ses assignations (à son nom, ou à une classe dont il est membre
	// actif), contrôle publié ou archivé ; un brouillon n'est jamais lisible
	const [assignments, sessions] = await Promise.all([
		supabase
			.from('evaluation_assignments')
			.select('id, evaluation_id, class_id, student_id, evaluation:evaluations(status, deadline)')
			.in('evaluation_id', allIds),
		supabase
			.from('test_sessions')
			.select('evaluation_id, completed_at')
			.eq('user_id', studentId)
			.in('evaluation_id', allIds)
	]);
	const failed = assignments.error ?? sessions.error;
	if (failed) {
		logger.error('[contrôles cités] Assignations ou tentatives illisibles :', failed.message);
		return out;
	}

	// Première tentative terminée de chaque contrôle ; tentative ouverte (reprise possible)
	const firstDone = new Map<string, string>();
	const resumable = new Set<string>();
	for (const session of sessions.data ?? []) {
		if (!session.evaluation_id) continue;
		const id = session.evaluation_id.toLowerCase();
		if (!session.completed_at) {
			resumable.add(id);
			continue;
		}
		const known = firstDone.get(id);
		if (known === undefined || session.completed_at < known)
			firstDone.set(id, session.completed_at);
	}

	for (const { line, ids } of cited) {
		if (ids.length === 0) continue;
		const entry: StudentHomeworkAssessments = {
			links: {},
			notGiven: false,
			done: 0,
			total: ids.length,
			doneAt: null,
			cardsShown: true
		};
		let lastDone: string | null = null;
		for (const id of ids) {
			const mine = (assignments.data ?? []).filter(
				(a) => a.evaluation_id.toLowerCase() === id && a.student_id === studentId
			);
			const ofClass = (assignments.data ?? []).filter(
				(a) => a.evaluation_id.toLowerCase() === id && a.class_id === line.classId
			);
			const assignment = ofClass[0] ?? mine[0];
			const doneAt = firstDone.get(id);
			if (!assignment) {
				entry.links[id] = null;
				entry.notGiven = true;
				entry.cardsShown = false;
			} else {
				entry.links[id] =
					doneAt && !resumable.has(id)
						? resolve('/(protected)/dashboard/student/assessments/[id]/results', {
								id: assignment.id
							})
						: `/automaths/test?assignment=${assignment.id}`;
				// La carte du contrôle ne remplace la ligne que si elle porte une date (PR 7 (b)) :
				// sans date limite, elle tomberait dans « Sans échéance » et la date de la ligne serait perdue
				if (assignment.evaluation?.status !== 'published' || !assignment.evaluation.deadline) {
					entry.cardsShown = false;
				}
			}
			if (doneAt) {
				entry.done += 1;
				if (lastDone === null || doneAt > lastDone) lastDone = doneAt;
			}
		}
		entry.doneAt = entry.done === entry.total ? lastDone : null;
		out.set(line.homeworkId, entry);
	}
	return out;
}

// ============================================================================
// FUNCTIONS — prof
// ============================================================================

/**
 * Prof : les couples élève × contrôle faits (`"<élève>:<évaluation>"`, évaluation en minuscules) :
 * au moins une tentative terminée. Par pages : 1 000 lignes au plus par lecture.
 * Lecture en échec : exception (l'appelant garde le compte des coches).
 */
export async function readCompletedAssessmentPairs(
	supabase: Sb,
	studentIds: readonly string[],
	evaluationIds: readonly string[]
): Promise<Set<string>> {
	const done = new Set<string>();
	if (studentIds.length === 0 || evaluationIds.length === 0) return done;
	for (let from = 0; ; from += SESSIONS_PAGE) {
		const { data, error } = await supabase
			.from('test_sessions')
			.select('user_id, evaluation_id')
			.not('completed_at', 'is', null)
			.in('user_id', [...studentIds])
			.in('evaluation_id', [...evaluationIds])
			.order('id')
			.range(from, from + SESSIONS_PAGE - 1);
		if (error) throw new Error(error.message);
		for (const row of data ?? []) {
			if (row.evaluation_id) done.add(`${row.user_id}:${row.evaluation_id.toLowerCase()}`);
		}
		if ((data ?? []).length < SESSIONS_PAGE) break;
	}
	return done;
}

/**
 * Prof : l'état de chaque contrôle cité pour la classe (éditeur du cahier).
 * `unknown` : contrôle illisible (supprimé, ou d'un autre professeur). Lecture en échec : exception.
 */
export async function readClassAssessmentStates(
	supabase: Sb,
	classId: string,
	assessmentIds: readonly string[]
): Promise<Record<string, ClassAssessmentState>> {
	const ids = [...new Set(assessmentIds.map((id) => id.toLowerCase()))];
	const out: Record<string, ClassAssessmentState> = {};
	if (ids.length === 0) return out;

	const [evaluations, assignments] = await Promise.all([
		supabase.from('evaluations').select('id, status').in('id', ids),
		supabase
			.from('evaluation_assignments')
			.select('evaluation_id')
			.eq('class_id', classId)
			.in('evaluation_id', ids)
	]);
	if (evaluations.error || assignments.error) {
		throw new Error((evaluations.error ?? assignments.error)?.message);
	}

	const givenIds = new Set((assignments.data ?? []).map((a) => a.evaluation_id.toLowerCase()));
	const statusById = new Map((evaluations.data ?? []).map((e) => [e.id.toLowerCase(), e.status]));
	for (const id of ids) {
		const status = statusById.get(id);
		// Donné d'abord : un contrôle archivé déjà donné reste donné
		if (givenIds.has(id)) out[id] = 'given';
		else if (status === undefined) out[id] = 'unknown';
		else if (status === 'published') out[id] = 'not_given';
		else if (status === 'archived') out[id] = 'archived';
		else out[id] = 'draft';
	}
	return out;
}

/**
 * « Le donner à la classe » : assigne le contrôle à la classe (`assignEvaluation`). Idempotent :
 * déjà donné à la classe → `created: false`, sans doublon.
 *
 * Le contrôle doit être au prof (ou l'acteur est admin) et publié ; la classe, active.
 */
export async function giveAssessmentToClass(
	supabase: Sb,
	actor: { id: string; isAdmin: boolean },
	classId: string,
	assessmentId: string
): Promise<GiveAssessmentResult> {
	const [evaluation, classe] = await Promise.all([
		supabase
			.from('evaluations')
			.select('id, created_by, status, series:series(title)')
			.eq('id', assessmentId)
			.maybeSingle(),
		supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle()
	]);
	if (evaluation.error || classe.error) {
		logger.error(
			'[contrôles cités] Contrôle ou classe illisible :',
			(evaluation.error ?? classe.error)?.message
		);
		return { ok: false, status: 500, error: GIVE_ERROR };
	}
	if (!classe.data) return { ok: false, status: 404, error: 'Classe introuvable' };
	const row = evaluation.data;
	if (!row) return { ok: false, status: 404, error: 'Contrôle introuvable' };
	if (row.created_by !== actor.id && !actor.isAdmin) {
		return { ok: false, status: 403, error: 'Ce contrôle appartient à un autre professeur' };
	}
	const title = row.series?.title ?? 'Contrôle';

	const { data: existing, error: existingError } = await supabase
		.from('evaluation_assignments')
		.select('id')
		.eq('evaluation_id', assessmentId)
		.eq('class_id', classId)
		.limit(1);
	if (existingError) {
		logger.error('[contrôles cités] Assignation illisible :', existingError.message);
		return { ok: false, status: 500, error: GIVE_ERROR };
	}
	if ((existing ?? []).length > 0) return { ok: true, created: false, title };

	if (row.status === 'draft') {
		return { ok: false, status: 400, error: 'Publie le contrôle d’abord' };
	}
	if (row.status !== 'published') {
		return {
			ok: false,
			status: 409,
			error: 'Ce contrôle est archivé : il ne se donne plus à une classe.'
		};
	}

	try {
		await assignEvaluation(supabase, assessmentId, { class_ids: [classId] }, actor);
	} catch (cause) {
		// Donné entre-temps (autre onglet, raccourci) : la base a refusé le doublon
		if (cause instanceof EvaluationError && cause.status === 409) {
			return { ok: true, created: false, title };
		}
		if (cause instanceof EvaluationError) {
			const status = [400, 403, 404].includes(cause.status) ? cause.status : 500;
			logger.error('[contrôles cités] Assignation refusée :', cause.message);
			return {
				ok: false,
				status: status as 400 | 403 | 404 | 500,
				error: status === 500 ? GIVE_ERROR : cause.message
			};
		}
		throw cause;
	}
	return { ok: true, created: true, title };
}
