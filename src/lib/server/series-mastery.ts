/**
 * Maîtrise des séries du bloc « Je vérifie que j'ai compris »
 * ===========================================================
 *
 * Chantier `bilan-chapitre`, PR 3 (phase 0 validée par David le 2026-12-01).
 * On juge chaque MODÈLE de la série, pas la série (elle est tirée à neuf) :
 *
 * - pour un modèle, on garde la dernière réponse de chaque jour (heure de
 *   Paris) ; il est réussi si elle était juste sur les deux derniers jours où
 *   l'élève y a répondu ;
 * - toute réponse compte, d'où qu'elle vienne (série, travail libre, révision,
 *   contrôle, « Réussi » des flash-cards) : un modèle réussi ailleurs compte
 *   dans toutes les séries qui le contiennent (M3) ;
 * - une série est commencée dès qu'un de ses modèles a une réponse (M1).
 *
 * Accès : aucun nouveau. L'élève lit ses propres traces (`skill_attempts`),
 * aux droits de son client (RLS).
 *
 * @module server/series-mastery
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { SeriesMastery } from '#lib/types/chapters.ts';
import { schoolDay } from '#lib/server/course-card-attempts.ts';
import { readInBatches } from '#lib/server/evaluation-breakdown.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types
/** Une réponse jugée à un modèle */
export interface MasteryTrace {
	templateId: string;
	createdAt: string;
	success: boolean;
}

/** Modèles auxquels l'élève a répondu, et ceux qu'il a réussis. */
export interface TemplateMastery {
	answered: Set<string>;
	mastered: Set<string>;
}

type TraceRow = { template_id: string | null; created_at: string; success: boolean | null };
type ClassTraceRow = TraceRow & { student_id: string };

// Constantes
const logger = createServerLogger('server/series-mastery');
/** Nombre de jours justes de suite pour réussir un modèle */
const DAYS_TO_MASTER = 2;

// Functions
/** Applique la règle des deux derniers jours à chaque modèle. */
export function templateMastery(traces: readonly MasteryTrace[]): TemplateMastery {
	// Par modèle, par jour de Paris : la dernière réponse du jour
	const lastOfDay = new Map<string, Map<string, MasteryTrace>>();
	for (const t of traces) {
		const day = schoolDay(new Date(t.createdAt));
		let days = lastOfDay.get(t.templateId);
		if (!days) {
			days = new Map();
			lastOfDay.set(t.templateId, days);
		}
		const kept = days.get(day);
		if (!kept || Date.parse(t.createdAt) >= Date.parse(kept.createdAt)) days.set(day, t);
	}

	const answered = new Set<string>();
	const mastered = new Set<string>();
	for (const [templateId, days] of lastOfDay) {
		answered.add(templateId);
		const latest = [...days.entries()]
			.sort(([a], [b]) => (a < b ? 1 : a > b ? -1 : 0))
			.slice(0, DAYS_TO_MASTER);
		if (latest.length === DAYS_TO_MASTER && latest.every(([, t]) => t.success)) {
			mastered.add(templateId);
		}
	}
	return { answered, mastered };
}

/** Ce que montre la carte d'une série : modèles réussis sur ses modèles (chacun une fois, L2). */
export function seriesMastery(
	templateIds: readonly string[],
	mastery: TemplateMastery
): SeriesMastery {
	const distinct = [...new Set(templateIds)];
	return {
		mastered: distinct.filter((id) => mastery.mastered.has(id)).length,
		total: distinct.length,
		started: distinct.some((id) => mastery.answered.has(id))
	};
}

/**
 * Maîtrise de l'élève sur ces modèles, ou `null` si ses réponses ne se lisent
 * pas (« Progression indisponible », M5). Les traces grossissent sans borne :
 * lues par lots de modèles et par pages, triées sur une colonne unique.
 * `provenOnly` : comme `readClassMastery`.
 */
export async function readStudentMastery(
	supabase: SupabaseClient<Database>,
	studentId: string,
	templateIds: readonly string[],
	{ provenOnly = false }: { provenOnly?: boolean } = {}
): Promise<TemplateMastery | null> {
	const ids = [...new Set(templateIds)];
	if (ids.length === 0) return { answered: new Set(), mastered: new Set() };
	try {
		const rows = await readInBatches<TraceRow>('Réponses', ids, (batch, from, to) => {
			const answers = supabase
				.from('skill_attempts')
				.select('template_id, created_at, success')
				.eq('student_id', studentId)
				.in('template_id', batch)
				.not('success', 'is', null);
			return (provenOnly ? answers.eq('source', 'auto').eq('with_help', false) : answers)
				.order('id')
				.range(from, to);
		});
		const traces: MasteryTrace[] = [];
		for (const r of rows) {
			if (r.template_id === null || r.success === null) continue;
			traces.push({ templateId: r.template_id, createdAt: r.created_at, success: r.success });
		}
		return templateMastery(traces);
	} catch (err) {
		logger.error("Réponses illisibles pour la maîtrise de l'élève", { studentId, err });
		return null;
	}
}

/**
 * Maîtrise de chaque élève de la liste sur ces modèles (tableau du prof, PR 4),
 * ou `null` si les réponses ne se lisent pas. Une seule lecture pour toute la
 * classe ; chaque élève de la liste a son entrée, vide s'il n'a rien fait.
 *
 * Accès : aucun nouveau. Le prof lit les réponses de ses élèves
 * (`skill_attempts_select_teacher`, `is_my_student`) ; un élève qui n'est pas le
 * sien ne rend aucune ligne (case grise), jamais une erreur.
 *
 * `provenOnly` (objectifs, David 2026-12-27) : seules comptent les réponses
 * corrigées par l'application (`source = 'auto'`) et données sans coup de pouce ;
 * les autres sont écartées, justes ou fausses. Les séries, elles, les comptent.
 */
export async function readClassMastery(
	supabase: SupabaseClient<Database>,
	studentIds: readonly string[],
	templateIds: readonly string[],
	{ provenOnly = false }: { provenOnly?: boolean } = {}
): Promise<Map<string, TemplateMastery> | null> {
	const students = [...new Set(studentIds)];
	const ids = [...new Set(templateIds)];
	const empty = () => new Map(students.map((id) => [id, templateMastery([])]));
	if (students.length === 0 || ids.length === 0) return empty();
	try {
		const rows = await readInBatches<ClassTraceRow>(
			'Réponses de la classe',
			ids,
			(batch, from, to) => {
				const answers = supabase
					.from('skill_attempts')
					.select('student_id, template_id, created_at, success')
					.in('student_id', students)
					.in('template_id', batch)
					.not('success', 'is', null);
				return (provenOnly ? answers.eq('source', 'auto').eq('with_help', false) : answers)
					.order('id')
					.range(from, to);
			}
		);
		const byStudent = new Map<string, MasteryTrace[]>(students.map((id) => [id, []]));
		for (const r of rows) {
			if (r.template_id === null || r.success === null) continue;
			byStudent
				.get(r.student_id)
				?.push({ templateId: r.template_id, createdAt: r.created_at, success: r.success });
		}
		return new Map([...byStudent].map(([id, traces]) => [id, templateMastery(traces)]));
	} catch (err) {
		logger.error('Réponses de la classe illisibles pour la maîtrise', err);
		return null;
	}
}
