/**
 * Les fiches citées par les travaux à faire (ADR 0053, « Fiche citée » ; mon-travail PR 2)
 * =========================================================================================
 *
 * Une ligne du cahier qui cite une fiche RETIENT une distribution de cette fiche à la classe
 * (`journal_homework_worksheets`). Ce module :
 *
 * - calcule, à l'enregistrement d'une séance, ce que chaque ligne retient : la distribution
 *   choisie par le prof si c'en est une de la classe, sinon la plus récente, sinon aucune
 *   (fiche pas encore ouverte) ; et les exercices désignés par `#3,5-7` ;
 * - dit à l'élève où mène chaque fiche citée par ses lignes et s'il l'a faite ;
 * - compte, pour le prof, les élèves dont la fiche est faite (lignes qui ne font que citer).
 *
 * « Faite » : tous les exercices de SA fiche (version et déclinaison de son groupe, ADR 0054)
 * positionnés — ou, si la ligne désigne des exercices, ceux d'entre eux qui sont dans sa fiche.
 * Même règle que « Mon travail » et la page « Progression ».
 *
 * @module server/journal-homework-worksheets
 */

import { resolve } from '$app/paths';
import {
	citedAssessments,
	citedBlocklyExercises,
	citedExercises,
	citedPythonExercises,
	citedSeries,
	citedWorksheets,
	isCitationOnly
} from '#lib/journal/homework-citations.ts';
import { readSolvedPairs } from '#lib/server/journal-homework-blockly.ts';
import { readCompletedAssessmentPairs } from '#lib/server/journal-homework-assessments.ts';
import { readCompletedExercisePairs } from '#lib/server/journal-homework-exercises.ts';
import { readSolvedPythonPairs } from '#lib/server/journal-homework-python.ts';
import { readSeriesDoneStudents } from '#lib/server/journal-homework-series.ts';
import { resolveExercisesAtDisplayNumbers } from '#lib/server/worksheets/display-number.ts';
import { fetchStudentAssignmentViews } from '#lib/server/worksheets/student-assignment-view.ts';
import {
	fetchDistributionTrackLabels,
	fetchStudentTrackLabels,
	keepTrackLines
} from '#lib/server/worksheets/track-labels.ts';
import { groupOfStudent, readAssignmentGroups } from '#lib/server/worksheets/assignment-groups.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassDistribution } from '#lib/types/journal.ts';

/** Taille d'une page de lecture des positionnements (plafond de PostgREST). */
const MASTERY_PAGE = 1000;

const logger = createServerLogger('server/journal-homework-worksheets');

type Sb = App.Locals['supabase'];

// ============================================================================
// TYPES
// ============================================================================

export type { ClassDistribution };

/**
 * Ce qu'une ligne retient pour une fiche citée, prêt pour `set_journal_entry_homework`.
 * Un `type` et non une `interface` : il part en JSON (`Json` exige une signature d'index).
 */
export type HomeworkWorksheetPayload = {
	worksheet_id: string;
	assignment_id: string | null;
	exercise_ids: string[] | null;
};

/** Une fiche citée par une ligne enregistrée, lue par le prof. */
export interface StoredHomeworkWorksheet {
	worksheetId: string;
	assignmentId: string | null;
}

/** Ce que « Mon travail » de l'élève sait des fiches citées par une ligne. */
export interface StudentHomeworkWorksheets {
	/** Où mène chaque fiche citée (id en minuscules) ; `null` : pas encore ouverte à l'élève. */
	links: Record<string, string | null>;
	/** Une fiche citée au moins n'est pas encore ouverte à l'élève (point 10). */
	notOpen: boolean;
	/** Exercices positionnés / exercices demandés, toutes fiches citées ouvertes réunies. */
	progress: { done: number; total: number };
	/**
	 * Toutes les fiches citées sont ouvertes et faites : date de la dernière auto-évaluation ;
	 * sinon `null`.
	 */
	doneAt: string | null;
}

/** Une ligne du cahier, ce qu'il faut pour compter ses élèves. */
export interface HomeworkLineForCount {
	id: string;
	content: string;
	dueDate: string | null;
}

// ============================================================================
// FUNCTIONS — enregistrement (prof)
// ============================================================================

/**
 * Les distributions actives de ces fiches à la classe, la plus récente d'abord.
 * Lecture en échec : exception (l'enregistrement ne doit pas retenir une distribution au hasard).
 */
export async function readClassDistributions(
	supabase: Sb,
	classId: string,
	worksheetIds: readonly string[]
): Promise<Map<string, ClassDistribution[]>> {
	// Chaque fiche demandée a sa liste, vide si elle n'est pas ouverte à la classe :
	// l'éditeur distingue « pas encore ouverte » de « pas encore lue ».
	const byWorksheet = new Map<string, ClassDistribution[]>(worksheetIds.map((id) => [id, []]));
	if (worksheetIds.length === 0) return byWorksheet;

	const { data, error } = await supabase
		.from('worksheet_assignments')
		.select(
			'id, title, worksheet_id, available_from, assigned_at, worksheet_assignment_classes!inner(class_id)'
		)
		.in('worksheet_id', [...new Set(worksheetIds)])
		.eq('status', 'active')
		.eq('worksheet_assignment_classes.class_id', classId);

	if (error) {
		logger.error('[fiches citées] Distributions de la classe illisibles :', error.message);
		throw new Error(error.message);
	}

	for (const row of data ?? []) {
		const list = byWorksheet.get(row.worksheet_id) ?? [];
		list.push({ id: row.id, title: row.title, openedAt: row.available_from ?? row.assigned_at });
		byWorksheet.set(row.worksheet_id, list);
	}
	for (const list of byWorksheet.values()) {
		list.sort((a, b) => b.openedAt.localeCompare(a.openedAt));
	}
	return byWorksheet;
}

/**
 * Ce que chaque ligne retient pour chacune des fiches qu'elle cite (points 1, 2, 11).
 *
 * `choices[i]` : distribution choisie par le prof, par fiche, pour la ligne `i` ; ignorée si ce
 * n'est pas une distribution active de la fiche à la classe (la base refuserait de toute façon).
 * Sélection `#3,5-7` : numéros de la fiche telle que le prof la voit, résolus en exercices ; aucun
 * résolu → toute la fiche.
 */
export async function buildHomeworkWorksheets(
	supabase: Sb,
	classId: string,
	items: readonly {
		id?: string | null;
		content: string;
		choices?: Readonly<Record<string, string>>;
	}[]
): Promise<HomeworkWorksheetPayload[][]> {
	const cited = items.map((item) => citedWorksheets(item.content));
	const lineIds = items.map((item) => item.id).filter((id): id is string => Boolean(id));
	const [distributions, stored] = await Promise.all([
		readClassDistributions(
			supabase,
			classId,
			cited.flatMap((list) => list.map((c) => c.worksheetId))
		),
		readStoredChoices(supabase, lineIds)
	]);

	const out: HomeworkWorksheetPayload[][] = [];
	for (const [index, list] of cited.entries()) {
		// Sans choix envoyé (page chargée sans ses liens), la distribution déjà retenue reste
		const lineId = items[index].id;
		const choices = { ...(lineId ? stored.get(lineId) : undefined), ...items[index].choices };
		const payloads: HomeworkWorksheetPayload[] = [];
		const resolvedNumbers = await Promise.all(
			list.map(({ worksheetId, numbers }) =>
				numbers ? resolveExercisesAtDisplayNumbers(supabase, worksheetId, numbers) : null
			)
		);
		for (const [position, { worksheetId }] of list.entries()) {
			const offered = distributions.get(worksheetId) ?? [];
			const chosen = choices[worksheetId];
			const assignmentId =
				(chosen && offered.some((d) => d.id === chosen) ? chosen : offered[0]?.id) ?? null;
			const resolved = resolvedNumbers[position];
			const exerciseIds =
				resolved && resolved.exerciseIds.length > 0 ? [...new Set(resolved.exerciseIds)] : null;
			payloads.push({
				worksheet_id: worksheetId,
				assignment_id: assignmentId,
				exercise_ids: exerciseIds
			});
		}
		out.push(payloads);
	}
	return out;
}

/** Distribution retenue par ligne et par fiche (enregistrement : échec → exception). */
async function readStoredChoices(
	supabase: Sb,
	homeworkIds: readonly string[]
): Promise<Map<string, Record<string, string>>> {
	const out = new Map<string, Record<string, string>>();
	if (homeworkIds.length === 0) return out;
	const { data, error } = await supabase
		.from('journal_homework_worksheets')
		.select('homework_id, worksheet_id, assignment_id')
		.in('homework_id', [...homeworkIds]);
	if (error) throw new Error(error.message);
	for (const row of data ?? []) {
		if (!row.assignment_id) continue;
		out.set(row.homework_id, {
			...out.get(row.homework_id),
			[row.worksheet_id.toLowerCase()]: row.assignment_id
		});
	}
	return out;
}

/** Les fiches retenues par ces lignes (lecture du prof). Échec : table vide, journalisé. */
export async function readStoredHomeworkWorksheets(
	supabase: Sb,
	homeworkIds: readonly string[]
): Promise<Record<string, StoredHomeworkWorksheet[]>> {
	const out: Record<string, StoredHomeworkWorksheet[]> = {};
	if (homeworkIds.length === 0) return out;
	const { data, error } = await supabase
		.from('journal_homework_worksheets')
		.select('homework_id, worksheet_id, assignment_id')
		.in('homework_id', [...homeworkIds]);
	if (error) {
		logger.error('[fiches citées] Liens illisibles :', error.message);
		return out;
	}
	for (const row of data ?? []) {
		(out[row.homework_id] ??= []).push({
			worksheetId: row.worksheet_id,
			assignmentId: row.assignment_id
		});
	}
	return out;
}

// ============================================================================
// FUNCTIONS — « Mon travail » de l'élève
// ============================================================================

/**
 * Élève connecté : les exercices de SA copie pour chacune de ces distributions (version que la base
 * lui fait lire, déclinaison de son groupe). Une distribution qu'il n'atteint pas (pas ouverte, pas
 * la sienne) est absente. Lecture en échec : exception.
 */
export async function fetchStudentCopies(
	supabase: Sb,
	assignmentIds: readonly string[]
): Promise<Map<string, Set<string>>> {
	const copyOf = new Map<string, Set<string>>();
	if (assignmentIds.length === 0) return copyOf;
	const views = await fetchStudentAssignmentViews(supabase, assignmentIds);
	const openIds = [...views.keys()];
	const versionIds = [...new Set([...views.values()].map((v) => v.worksheet_version_id))];
	if (versionIds.length === 0) return copyOf;
	const [{ data: lines, error: linesError }, labels] = await Promise.all([
		supabase
			.from('worksheet_exercises')
			.select('id, exercise_id, worksheet_version_id')
			.in('worksheet_version_id', versionIds),
		Promise.all(openIds.map((id) => fetchStudentTrackLabels(supabase, id)))
	]);
	if (linesError) throw new Error(linesError.message);
	openIds.forEach((assignmentId, i) => {
		const versionId = views.get(assignmentId)?.worksheet_version_id;
		const versionLines = (lines ?? []).filter((l) => l.worksheet_version_id === versionId);
		copyOf.set(
			assignmentId,
			new Set(keepTrackLines(versionLines, labels[i]).map((l) => l.exercise_id))
		);
	});
	return copyOf;
}

/** Les exercices demandés dans une copie : la sélection de la ligne qui y est, sinon toute la copie */
function requiredExercises(
	copy: ReadonlySet<string>,
	selection: readonly string[] | null
): string[] {
	if (!selection) return [...copy];
	const kept = selection.filter((id) => copy.has(id));
	return kept.length > 0 ? kept : [...copy];
}

/**
 * Pour l'élève connecté : où mène chaque fiche citée par ces lignes, et où il en est.
 *
 * Les lignes sans fiche citée sont absentes. Échec de lecture : journalisé, les lignes concernées
 * restent sans lien ni avancement (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkWorksheets(
	supabase: Sb,
	studentId: string,
	homeworkIds: readonly string[]
): Promise<Map<string, StudentHomeworkWorksheets>> {
	const out = new Map<string, StudentHomeworkWorksheets>();
	if (homeworkIds.length === 0) return out;

	const { data: rows, error } = await supabase.rpc('get_my_journal_homework_worksheets', {
		p_homework_ids: [...homeworkIds]
	});
	if (error) {
		logger.error('[fiches citées] Fiches des lignes illisibles :', error.message);
		return out;
	}
	if (!rows || rows.length === 0) return out;

	try {
		const assignmentIds = [
			...new Set(rows.map((r) => r.assignment_id as string | null).filter((id) => id !== null))
		];
		const copyOf = await fetchStudentCopies(supabase, assignmentIds);

		const allExercises = [...new Set([...copyOf.values()].flatMap((s) => [...s]))];
		const masteredAt = new Map<string, string>();
		if (allExercises.length > 0) {
			const { data: mastery, error: masteryError } = await supabase
				.from('student_exercise_mastery')
				.select('exercise_id, updated_at')
				.eq('student_id', studentId)
				.in('exercise_id', allExercises);
			if (masteryError) throw new Error(masteryError.message);
			for (const m of mastery ?? []) masteredAt.set(m.exercise_id, m.updated_at);
		}

		for (const row of rows) {
			const entry = out.get(row.homework_id) ?? {
				links: {},
				notOpen: false,
				progress: { done: 0, total: 0 },
				doneAt: null as string | null
			};
			const assignmentId = row.assignment_id as string | null;
			const copy = assignmentId ? copyOf.get(assignmentId) : undefined;
			const worksheetKey = row.worksheet_id.toLowerCase();
			if (!assignmentId || !copy) {
				entry.links[worksheetKey] = null;
				entry.notOpen = true;
			} else {
				entry.links[worksheetKey] = resolve(
					'/(protected)/dashboard/student/worksheets/[assignmentId]',
					{
						assignmentId
					}
				);
				const required = requiredExercises(copy, row.exercise_ids as string[] | null);
				entry.progress.total += required.length;
				for (const id of required) {
					const at = masteredAt.get(id);
					if (!at) continue;
					entry.progress.done += 1;
					if (entry.doneAt === null || at > entry.doneAt) entry.doneAt = at;
				}
			}
			out.set(row.homework_id, entry);
		}
		// « Faite » seulement si tout est ouvert et tout positionné
		for (const entry of out.values()) {
			const complete =
				!entry.notOpen && entry.progress.total > 0 && entry.progress.done === entry.progress.total;
			if (!complete) entry.doneAt = null;
		}
	} catch (cause) {
		logger.error('[fiches citées] Avancement illisible :', cause);
		return new Map();
	}
	return out;
}

// ============================================================================
// FUNCTIONS — compte du prof
// ============================================================================

/**
 * Pour chaque ligne qui ne fait que citer (fiches, exercices Blocs, contrôles) : le nombre d'élèves
 * dont TOUTES les fiches citées sont faites, TOUS les exercices Blocs cités réussis et TOUS les
 * contrôles cités faits (point 6 ; PR 4, point 5 ; PR 6 : au moins une tentative terminée), et,
 * pour les séries citées, tous leurs modèles réussis depuis la séance (PR 10).
 * Élèves comptés : membres actifs de la classe arrivés au plus tard à l'échéance (à défaut, à la
 * séance) — ceux qui voient la ligne, comme pour les coches.
 *
 * Échec de lecture : ligne absente du résultat (l'appelant garde le compte des coches).
 */
export async function countAutoDoneStudents(
	supabase: Sb,
	entry: { classId: string; entryDate: string },
	lines: readonly HomeworkLineForCount[]
): Promise<Record<string, number>> {
	const out: Record<string, number> = {};
	const autoLines = lines.filter((l) => isCitationOnly(l.content));
	if (autoLines.length === 0) return out;

	try {
		const [{ data: members, error: membersError }, stored] = await Promise.all([
			supabase
				.from('class_members')
				.select('student_id, joined_at')
				.eq('class_id', entry.classId)
				.eq('status', 'active'),
			supabase
				.from('journal_homework_worksheets')
				.select('homework_id, worksheet_id, assignment_id, exercise_ids')
				.in(
					'homework_id',
					autoLines.map((l) => l.id)
				)
		]);
		if (membersError) throw new Error(membersError.message);
		if (stored.error) throw new Error(stored.error.message);

		// Les fiches viennent du TEXTE de la ligne (une ligne écrite avant la PR 2
		// n'a pas de lien) ; le lien enregistré choisit distribution et exercices,
		// sinon repli de l'élève : la plus récente distribution active de la classe.
		const storedBy = new Map(
			(stored.data ?? []).map((r) => [`${r.homework_id}:${r.worksheet_id.toLowerCase()}`, r])
		);
		const cited = autoLines.flatMap((line) =>
			citedWorksheets(line.content).map(({ worksheetId }) => ({
				homeworkId: line.id,
				worksheetId,
				row: storedBy.get(`${line.id}:${worksheetId}`)
			}))
		);
		const fallback = await readClassDistributions(supabase, entry.classId, [
			...new Set(cited.filter((c) => !c.row?.assignment_id).map((c) => c.worksheetId))
		]);
		const links = cited.map((c) => ({
			homeworkId: c.homeworkId,
			assignmentId: c.row?.assignment_id ?? fallback.get(c.worksheetId)?.[0]?.id ?? null,
			exerciseIds: c.row?.exercise_ids ?? null
		}));

		// Copie de chaque élève, par distribution : exercices de la déclinaison de son groupe
		const copies = new Map<string, (studentId: string) => Set<string>>();
		const assignmentIds = [
			...new Set(links.map((l) => l.assignmentId).filter((id): id is string => id !== null))
		];
		const allExercises = new Set<string>();
		await Promise.all(
			assignmentIds.map(async (assignmentId) => {
				const { data: assignment, error: assignmentError } = await supabase
					.from('worksheet_assignments')
					.select('worksheet_version_id, worksheet_track_id')
					.eq('id', assignmentId)
					.single();
				if (assignmentError) throw new Error(assignmentError.message);
				const groups = await readAssignmentGroups(supabase, assignmentId);
				const [labelsByTrack, { data: versionLines, error: linesError }] = await Promise.all([
					fetchDistributionTrackLabels(supabase, assignment, groups),
					supabase
						.from('worksheet_exercises')
						.select('id, exercise_id')
						.eq('worksheet_version_id', assignment.worksheet_version_id)
				]);
				if (linesError) throw new Error(linesError.message);
				const byTrack = new Map(
					[...labelsByTrack].map(([trackId, labels]) => [
						trackId,
						new Set(keepTrackLines(versionLines ?? [], labels).map((l) => l.exercise_id))
					])
				);
				for (const set of byTrack.values()) for (const id of set) allExercises.add(id);
				copies.set(assignmentId, (studentId) => {
					const group = groupOfStudent(groups, studentId);
					return (
						byTrack.get(group?.worksheet_track_id ?? assignment.worksheet_track_id) ?? new Set()
					);
				});
			})
		);

		const studentIds = (members ?? []).map((m) => m.student_id);
		const blocksOf = new Map(
			autoLines.map((line) => [line.id, citedBlocklyExercises(line.content)])
		);
		// Essais Blocs illisibles : seules les lignes qui citent des Blocs perdent leur compte
		// (elles gardent celui des coches) ; les lignes de fiches seules restent comptées
		let solvedBlocks: Set<string> | null;
		try {
			solvedBlocks = await readSolvedPairs(supabase, studentIds, [
				...new Set([...blocksOf.values()].flat())
			]);
		} catch (cause) {
			logger.error('[blocs cités] Essais réussis illisibles :', cause);
			solvedBlocks = null;
		}
		const assessmentsOf = new Map(
			autoLines.map((line) => [line.id, citedAssessments(line.content)])
		);
		// Tentatives illisibles : même repli que les Blocs (les lignes qui citent un contrôle
		// gardent le compte des coches)
		let doneAssessments: Set<string> | null;
		try {
			doneAssessments = await readCompletedAssessmentPairs(supabase, studentIds, [
				...new Set([...assessmentsOf.values()].flat())
			]);
		} catch (cause) {
			logger.error('[contrôles cités] Tentatives terminées illisibles :', cause);
			doneAssessments = null;
		}
		const exercisesOf = new Map(autoLines.map((line) => [line.id, citedExercises(line.content)]));
		// « Complété » illisible : même repli (les lignes qui citent un exercice gardent les coches)
		let doneExercises: Set<string> | null;
		try {
			doneExercises = await readCompletedExercisePairs(supabase, studentIds, [
				...new Set([...exercisesOf.values()].flat())
			]);
		} catch (cause) {
			logger.error('[exercices cités] « Complété » illisibles :', cause);
			doneExercises = null;
		}
		const pythonOf = new Map(
			autoLines.map((line) => [line.id, citedPythonExercises(line.content)])
		);
		// Essais Python illisibles : même repli (les lignes qui citent un exercice Python gardent
		// les coches)
		let solvedPython: Set<string> | null;
		try {
			solvedPython = await readSolvedPythonPairs(supabase, studentIds, [
				...new Set([...pythonOf.values()].flat())
			]);
		} catch (cause) {
			logger.error('[python cité] Essais réussis illisibles :', cause);
			solvedPython = null;
		}
		const seriesOf = new Map(autoLines.map((line) => [line.id, citedSeries(line.content)]));
		// Réponses ou compositions illisibles : même repli (les lignes qui citent une série gardent
		// les coches). Une ligne dont une série est introuvable est absente : coches aussi (PR 10).
		let seriesDone: Map<string, Set<string>> | null;
		try {
			seriesDone = await readSeriesDoneStudents(
				supabase,
				studentIds,
				autoLines.map((line) => ({ id: line.id, seriesIds: seriesOf.get(line.id) ?? [] })),
				entry.entryDate
			);
		} catch (cause) {
			logger.error('[séries citées] Réponses illisibles :', cause);
			seriesDone = null;
		}
		const positioned = new Set<string>();
		if (studentIds.length > 0 && allExercises.size > 0) {
			// Par pages : PostgREST rend 1 000 lignes au plus (30 élèves × 40 exercices les dépassent)
			for (let from = 0; ; from += MASTERY_PAGE) {
				const { data: mastery, error: masteryError } = await supabase
					.from('student_exercise_mastery')
					.select('student_id, exercise_id')
					.in('student_id', studentIds)
					.in('exercise_id', [...allExercises])
					.order('student_id')
					.order('exercise_id')
					.range(from, from + MASTERY_PAGE - 1);
				if (masteryError) throw new Error(masteryError.message);
				for (const m of mastery ?? []) positioned.add(`${m.student_id}:${m.exercise_id}`);
				if ((mastery ?? []).length < MASTERY_PAGE) break;
			}
		}

		for (const line of autoLines) {
			const lineLinks = links.filter((l) => l.homeworkId === line.id);
			const lineBlocks = blocksOf.get(line.id) ?? [];
			const lineAssessments = assessmentsOf.get(line.id) ?? [];
			if (lineBlocks.length > 0 && solvedBlocks === null) continue;
			if (lineAssessments.length > 0 && doneAssessments === null) continue;
			const linePlain = exercisesOf.get(line.id) ?? [];
			if (linePlain.length > 0 && doneExercises === null) continue;
			const linePython = pythonOf.get(line.id) ?? [];
			if (linePython.length > 0 && solvedPython === null) continue;
			const lineSeries = seriesOf.get(line.id) ?? [];
			const seriesDoneBy = seriesDone?.get(line.id);
			if (lineSeries.length > 0 && !seriesDoneBy) continue;
			const limit = line.dueDate ?? entry.entryDate;
			const seeing = (members ?? []).filter((m) => m.joined_at.slice(0, 10) <= limit);
			out[line.id] =
				lineLinks.length +
					lineBlocks.length +
					lineAssessments.length +
					linePlain.length +
					linePython.length +
					lineSeries.length ===
				0
					? 0
					: seeing.filter(
							(m) =>
								lineLinks.every((link) => {
									const copyFor = link.assignmentId ? copies.get(link.assignmentId) : undefined;
									if (!copyFor) return false;
									const required = requiredExercises(copyFor(m.student_id), link.exerciseIds);
									return (
										required.length > 0 &&
										required.every((id) => positioned.has(`${m.student_id}:${id}`))
									);
								}) &&
								lineBlocks.every((id) => solvedBlocks?.has(`${m.student_id}:${id}`)) &&
								lineAssessments.every((id) => doneAssessments?.has(`${m.student_id}:${id}`)) &&
								linePlain.every((id) => doneExercises?.has(`${m.student_id}:${id}`)) &&
								linePython.every((id) => solvedPython?.has(`${m.student_id}:${id}`)) &&
								(lineSeries.length === 0 || Boolean(seriesDoneBy?.has(m.student_id)))
						).length;
		}
	} catch (cause) {
		logger.error('[fiches citées] Compte des fiches faites illisible :', cause);
		return {};
	}
	return out;
}
