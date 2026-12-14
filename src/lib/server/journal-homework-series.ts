/**
 * Les séries citées par les travaux à faire (ADR 0053 ; mon-travail PR 10)
 * ========================================================================
 *
 * Une ligne du cahier qui cite une série (`[[series:…]]`) la met dans « Mon travail » avec
 * l'échéance de la ligne. Rien n'est retenu en base : tout se lit dans le texte de la ligne.
 *
 * - **Ouverte** : toujours. Une série se lance par son lien, pour tous (décision 17 du chantier
 *   `cahier-de-texte`) : le lien de la carte est celui du catalogue, rien à ouvrir.
 * - **Composition** : relue au moment de juger (`get_series_items_for_launch`), version du jour
 *   (point 6). Série supprimée, ou sans modèle lisible : « introuvable », la ligne garde une case
 *   pour que l'élève s'en sorte (point 6), le prof compte les coches.
 * - **Fait** (Q43 A, Q44) : chaque modèle de la série a une réponse juste (`skill_attempts`)
 *   donnée le jour de la séance ou après (jour de Paris), d'où qu'elle vienne. `doneAt` = la plus
 *   récente des premières réussites.
 *
 * Aucun pouvoir nouveau : l'élève lit ses réponses, le prof celles de ses élèves
 * (`skill_attempts_select_teacher`) ; la composition, tout le monde la lit déjà par le lien.
 *
 * @module server/journal-homework-series
 */

import { citedSeries } from '#lib/journal/homework-citations.ts';
import { schoolDay } from '#lib/server/course-card-attempts.ts';
import { readInBatches } from '#lib/server/evaluation-breakdown.ts';
import { parseStoredSeries } from '#lib/server/series-lines.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des séries citées par une ligne. */
export interface StudentHomeworkSeries {
	/** Une série citée au moins est introuvable (supprimée, ou sans modèle lisible). */
	missing: boolean;
	/** Modèles réussis depuis la séance / modèles des séries citées (chacun une fois). */
	mastered: number;
	total: number;
	/** Toutes réussies : date de la plus récente des premières réussites ; sinon `null`. */
	doneAt: string | null;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses séries. */
export interface StudentHomeworkSeriesLine {
	homeworkId: string;
	content: string;
	/** Jour de la séance (AAAA-MM-JJ) : les réponses comptent à partir de ce jour. */
	entryDate: string;
}

/** Une réponse juste à un modèle. */
export interface SeriesSuccess {
	templateId: string;
	createdAt: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/journal-homework-series');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Où en sont ces modèles : réussis (une réponse juste le jour `sinceDay` ou après, jour de
 * Paris) et date de la plus récente des premières réussites quand tous le sont. Pure.
 */
export function seriesProgress(
	templateIds: readonly string[],
	successes: readonly SeriesSuccess[],
	sinceDay: string
): { mastered: number; total: number; doneAt: string | null } {
	const wanted = new Set(templateIds.map((id) => id.toLowerCase()));
	const first = new Map<string, string>();
	for (const s of successes) {
		const id = s.templateId.toLowerCase();
		if (!wanted.has(id)) continue;
		if (schoolDay(new Date(s.createdAt)) < sinceDay) continue;
		const known = first.get(id);
		if (!known || s.createdAt < known) first.set(id, s.createdAt);
	}
	let last: string | null = null;
	for (const at of first.values()) if (last === null || at > last) last = at;
	const total = wanted.size;
	return {
		mastered: first.size,
		total,
		doneAt: total > 0 && first.size === total ? last : null
	};
}

/**
 * Le premier instant UTC qui peut tomber le jour `day` à Paris (la veille à 00 h UTC suffit :
 * Paris a au plus 2 h d'avance). Le tri fin se fait par `schoolDay`.
 */
function earliestInstantOf(day: string): string {
	const d = new Date(`${day}T00:00:00.000Z`);
	d.setUTCDate(d.getUTCDate() - 1);
	return d.toISOString();
}

/**
 * Les modèles de chaque série (id en minuscules) ; `null` : série introuvable ou sans modèle
 * lisible. Lecture en échec : exception (panne, pas une série absente).
 */
export async function readSeriesTemplates(
	supabase: Sb,
	seriesIds: readonly string[]
): Promise<Map<string, string[] | null>> {
	const out = new Map<string, string[] | null>();
	await Promise.all(
		[...new Set(seriesIds)].map(async (seriesId) => {
			const { data, error } = await supabase.rpc('get_series_items_for_launch', {
				p_series_id: seriesId
			});
			if (error) throw new Error(error.message);
			const items =
				data === null || (Array.isArray(data) && data.length === 0)
					? null
					: parseStoredSeries(seriesId, data);
			out.set(
				seriesId,
				items ? [...new Set(items.map((item) => item.templateId.toLowerCase()))] : null
			);
		})
	);
	return out;
}

/** Les modèles des séries d'une ligne, réunis (chacun une fois) ; `null` si une série manque. */
function lineTemplates(
	seriesIds: readonly string[],
	templatesOf: ReadonlyMap<string, string[] | null>
): string[] | null {
	const all = new Set<string>();
	for (const id of seriesIds) {
		const templates = templatesOf.get(id);
		if (!templates) return null;
		for (const t of templates) all.add(t);
	}
	return [...all];
}

/**
 * Pour l'élève connecté : où il en est des séries citées par ces lignes.
 *
 * Les lignes sans série citée sont absentes. Échec de lecture : journalisé, lignes absentes
 * (carte rendue sans ces informations, « à faire »).
 */
export async function readStudentHomeworkSeries(
	supabase: Sb,
	studentId: string,
	lines: readonly StudentHomeworkSeriesLine[]
): Promise<Map<string, StudentHomeworkSeries>> {
	const out = new Map<string, StudentHomeworkSeries>();
	const cited = lines
		.map((line) => ({ line, ids: citedSeries(line.content) }))
		.filter((c) => c.ids.length > 0);
	if (cited.length === 0) return out;

	try {
		const templatesOf = await readSeriesTemplates(
			supabase,
			cited.flatMap((c) => c.ids)
		);
		const allTemplates = [...new Set([...templatesOf.values()].flatMap((t) => t ?? []))];
		const since = cited.map((c) => c.line.entryDate).sort()[0];
		const successes =
			allTemplates.length === 0
				? []
				: await readSuccessRows(supabase, [studentId], allTemplates, since);

		for (const { line, ids } of cited) {
			const templates = lineTemplates(ids, templatesOf);
			if (templates === null) {
				out.set(line.homeworkId, { missing: true, mastered: 0, total: 0, doneAt: null });
				continue;
			}
			out.set(line.homeworkId, {
				missing: false,
				...seriesProgress(templates, successes, line.entryDate)
			});
		}
	} catch (cause) {
		logger.error('[séries citées] Composition ou réponses illisibles :', cause);
		return new Map();
	}
	return out;
}

/**
 * Prof : pour chaque ligne (séries citées, jour de la séance), les élèves qui ont réussi tous les
 * modèles depuis la séance. Ligne dont une série est introuvable : absente du résultat
 * (l'appelant garde le compte des coches, comme l'élève garde sa case). Lecture en échec :
 * exception.
 */
export async function readSeriesDoneStudents(
	supabase: Sb,
	studentIds: readonly string[],
	lines: readonly { id: string; seriesIds: readonly string[] }[],
	entryDate: string
): Promise<Map<string, Set<string>>> {
	const out = new Map<string, Set<string>>();
	const withSeries = lines.filter((l) => l.seriesIds.length > 0);
	if (withSeries.length === 0) return out;

	const templatesOf = await readSeriesTemplates(
		supabase,
		withSeries.flatMap((l) => l.seriesIds)
	);
	const allTemplates = [...new Set([...templatesOf.values()].flatMap((t) => t ?? []))];
	const rows =
		studentIds.length === 0 || allTemplates.length === 0
			? []
			: await readSuccessRows(supabase, studentIds, allTemplates, entryDate);
	const byStudent = new Map<string, SeriesSuccess[]>();
	for (const r of rows) {
		const list = byStudent.get(r.studentId) ?? [];
		list.push(r);
		byStudent.set(r.studentId, list);
	}

	for (const line of withSeries) {
		const templates = lineTemplates(line.seriesIds, templatesOf);
		if (templates === null) continue;
		const done = new Set<string>();
		for (const studentId of studentIds) {
			const progress = seriesProgress(templates, byStudent.get(studentId) ?? [], entryDate);
			if (progress.doneAt !== null) done.add(studentId);
		}
		out.set(line.id, done);
	}
	return out;
}

/** Réponses justes (élève, modèle, instant), par lots de modèles et par pages. */
async function readSuccessRows(
	supabase: Sb,
	studentIds: readonly string[],
	templateIds: readonly string[],
	sinceDay: string
): Promise<(SeriesSuccess & { studentId: string })[]> {
	type Row = { student_id: string; template_id: string | null; created_at: string };
	const rows = await readInBatches<Row>('Réponses', templateIds, (batch, from, to) =>
		supabase
			.from('skill_attempts')
			.select('student_id, template_id, created_at')
			.in('student_id', [...studentIds])
			.in('template_id', batch)
			.eq('success', true)
			.gte('created_at', earliestInstantOf(sinceDay))
			.order('id')
			.range(from, to)
	);
	return rows.flatMap((r) =>
		r.template_id === null
			? []
			: [{ studentId: r.student_id, templateId: r.template_id, createdAt: r.created_at }]
	);
}
