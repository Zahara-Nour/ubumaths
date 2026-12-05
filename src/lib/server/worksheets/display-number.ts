/**
 * Le numéro d'un exercice de fiche, tel que l'élève le lit — côté serveur.
 *
 * `worksheet_exercises.position` n'est PAS ce numéro : elle redémarre à 1 dans
 * chaque section, et une fiche qui mélange ses exercices donne à chaque copie
 * son ordre. Ce module charge la fiche entière et applique la règle partagée
 * (`#lib/worksheets/exercise-numbering.ts`, et pour une copie d'affectation
 * `copyDisplayNumbers`), celle de la page élève et du générateur PDF.
 *
 * Il existe parce qu'un message envoyé à un élève doit nommer l'exercice comme
 * lui le nomme. Annoncer « ton signalement sur l'exercice 4 » quand sa fiche
 * dit 7 est pire que ne rien dire.
 *
 * @module server/worksheets/display-number
 */

import { fetchStudentAssignmentViews } from './student-assignment-view.ts';
import { assignmentCopyScope, copyDisplayNumbers } from '#lib/worksheets/worksheet-copy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { readLatestReadyWorksheetVersionId } from './worksheet-version.ts';
import {
	fetchStudentTrackLabels,
	fetchTrackLabels,
	withTrackLabels,
	type TrackLabels
} from './track-labels.ts';
import { mainWorksheetTrackId } from './worksheet-track.ts';

const logger = createServerLogger('server/worksheets/display-number');

type Sb = App.Locals['supabase'];

/** Le numéro d'un exercice dans la copie d'un élève, pour une affectation */
export interface CopyNumbering {
	/**
	 * Numéro affiché de l'exercice de fiche dans la copie de CET élève pour
	 * CETTE affectation (« 4 », « 3+ » dans une déclinaison, ADR 0050), ou
	 * `null` : fiche ou affectation illisible, affectation d'une autre fiche,
	 * exercice absent de la copie. L'appelant se tait plutôt que d'annoncer un
	 * numéro faux.
	 */
	numberOf(assignmentId: string, studentId: string, worksheetExerciseId: string): string | null;
}

/** Qui lit : le prof (ou l'admin) lit les déclinaisons, l'élève reçoit les numéros de sa copie */
export type CopyNumberingViewer = 'teacher' | 'student';

/**
 * Les numéros des copies d'une fiche, tels que chaque élève les lit (D6).
 *
 * Ordre de la copie compris : une fiche qui mélange ses exercices donne à
 * chaque élève (affectation individualisée) ou à la classe son propre ordre.
 * Même calcul que la copie (`copyDisplayNumbers`), sur les lignes de la
 * déclinaison de l'affectation, avec leurs numéros (« 3+ », trous ; ADR 0050
 * point 10). Appelée par le prof (fiche possédée, routes qui le vérifient) et
 * par l'élève (avec son propre `user.id` : l'appelant garantit l'identité, un
 * élève ne demande jamais le numéro d'un autre) ; lectures soumises à la RLS de
 * l'appelant. L'élève numérote la version et la déclinaison qu'il lit (`student_assignment_views` :
 * un ancien membre garde celles de son départ, ADR 0050 Q30).
 */
export async function fetchCopyNumbering(
	supabase: Sb,
	worksheetId: string,
	assignmentIds: readonly string[],
	viewer: CopyNumberingViewer
): Promise<CopyNumbering> {
	const none: CopyNumbering = { numberOf: () => null };
	const ids = [...new Set(assignmentIds)];
	if (ids.length === 0) return none;

	const [worksheetResult, exercisesResult, sectionsResult, assignmentsResult] = await Promise.all([
		supabase.from('worksheets').select('config').eq('id', worksheetId).single(),
		// Toutes les versions : chaque affectation numérote celle qu'elle désigne (ADR 0050)
		supabase
			.from('worksheet_exercises')
			.select('id, line_id, section_id, position, worksheet_version_id')
			.eq('worksheet_id', worksheetId),
		supabase
			.from('worksheet_sections')
			.select('id, line_id, position, worksheet_version_id')
			.eq('worksheet_id', worksheetId),
		supabase
			.from('worksheet_assignments')
			.select(
				'id, worksheet_id, worksheet_version_id, worksheet_track_id, guidance_level, individualized'
			)
			.eq('worksheet_id', worksheetId)
			.in('id', ids)
	]);

	const failure =
		worksheetResult.error ??
		exercisesResult.error ??
		sectionsResult.error ??
		assignmentsResult.error;
	if (failure || !worksheetResult.data) {
		logger.error('[display-number] fiche illisible:', failure);
		return none;
	}

	const config = worksheetResult.data.config;
	const exercises = exercisesResult.data ?? [];
	const sections = sectionsResult.data ?? [];
	const assignments = new Map((assignmentsResult.data ?? []).map((a) => [a.id, a]));
	// L'élève numérote la version et la déclinaison qu'IL lit : un ancien membre garde celles du
	// jour de son départ (ADR 0050, Q30), pas celles de l'affectation aujourd'hui
	if (viewer === 'student') {
		try {
			const views = await fetchStudentAssignmentViews(supabase, [...assignments.keys()]);
			for (const [id, assignment] of assignments) {
				const view = views.get(id);
				if (view) assignments.set(id, { ...assignment, ...view });
				else assignments.delete(id);
			}
		} catch (cause) {
			logger.error('[display-number] vues de l’élève illisibles:', cause);
			return none;
		}
	}
	const byId = new Map(exercises.map((e) => [e.id, e]));

	// Les lignes de chaque déclinaison, avec leurs numéros : par version et déclinaison pour le prof
	// (quelques lectures, quel que soit le nombre d'affectations) ; par affectation pour l'élève
	const trackLabels = new Map<string, TrackLabels>();
	try {
		if (viewer === 'teacher') {
			// Toutes les versions de la fiche (elles sont peu nombreuses) : un signalement peut citer une
			// ligne d'une version qu'une affectation a quittée
			const versions = [...new Set(exercises.map((e) => e.worksheet_version_id))];
			const tracks = [...new Set([...assignments.values()].map((a) => a.worksheet_track_id))];
			const pairs = versions.flatMap((version) => tracks.map((track) => ({ version, track })));
			const read = await Promise.all(
				pairs.map(({ version, track }) =>
					fetchTrackLabels(supabase, { worksheet_version_id: version, worksheet_track_id: track })
				)
			);
			pairs.forEach(({ version, track }, i) => trackLabels.set(`${version}:${track}`, read[i]));
		} else {
			const read = await Promise.all(
				[...assignments.values()].map((a) => fetchStudentTrackLabels(supabase, a.id))
			);
			[...assignments.values()].forEach((a, i) =>
				trackLabels.set(`${a.worksheet_version_id}:${a.worksheet_track_id}`, read[i])
			);
		}
	} catch (cause) {
		logger.error('[display-number] numéros des déclinaisons illisibles:', cause);
		return none;
	}

	const cache = new Map<string, Map<string, string>>();

	/** Les numéros de la copie de cet élève dans une version de la fiche */
	function numbersIn(
		assignment: NonNullable<ReturnType<typeof assignments.get>>,
		studentId: string,
		version: string
	): Map<string, string> {
		const key = `${assignment.id}:${studentId}:${version}`;
		let numbers = cache.get(key);
		if (!numbers) {
			const labels = trackLabels.get(`${version}:${assignment.worksheet_track_id}`) ?? new Map();
			numbers = copyDisplayNumbers(
				withTrackLabels(
					exercises.filter((e) => e.worksheet_version_id === version),
					labels,
					false
				),
				sections.filter((s) => s.worksheet_version_id === version),
				assignmentCopyScope(assignment, { studentId }),
				config
			);
			cache.set(key, numbers);
		}
		return numbers;
	}

	return {
		numberOf(assignmentId, studentId, worksheetExerciseId) {
			const assignment = assignments.get(assignmentId);
			if (!assignment) return null;
			const current = assignment.worksheet_version_id;
			const line = byId.get(worksheetExerciseId);
			// Une ligne d'une AUTRE version (signalement fait avant que l'affectation change de
			// version, ADR 0050 A10) : son numéro dans la version actuelle si l'exercice y est
			// encore (même référence fixe), sinon celui qu'il avait dans sa version
			if (line && line.worksheet_version_id !== current) {
				const now = exercises.find(
					(e) => e.worksheet_version_id === current && e.line_id === line.line_id
				);
				// Encore là mais hors de la déclinaison de l'affectation : le numéro d'avant
				const inCurrent = now ? numbersIn(assignment, studentId, current).get(now.id) : undefined;
				return (
					inCurrent ??
					numbersIn(assignment, studentId, line.worksheet_version_id).get(line.id) ??
					null
				);
			}
			return numbersIn(assignment, studentId, current).get(worksheetExerciseId) ?? null;
		}
	};
}

/** Ce qu'une sélection a permis de désigner, et ce qu'elle a raté. */
export interface ResolvedSelection {
	/** Identifiants d'exercices (`exercises.id`) désignés par les numéros. */
	exerciseIds: string[];
	/** Numéros demandés qui n'existent pas dans la fiche. */
	introuvables: number[];
}

/**
 * Les exercices désignés par des NUMÉROS AFFICHÉS dans une fiche.
 *
 * C'est la résolution dont dépend `[[worksheet:<uuid>#3,5-7]]` : la référence
 * porte des numéros, la couverture du programme a besoin d'exercices.
 *
 * Les numéros absents sont RENDUS plutôt qu'ignorés en silence : citer un
 * exercice qui n'existe pas est une faute de frappe qu'il vaut mieux signaler
 * au professeur au moment où il enregistre.
 */
export async function resolveExercisesAtDisplayNumbers(
	supabase: Sb,
	worksheetId: string,
	numeros: readonly number[]
): Promise<ResolvedSelection> {
	if (numeros.length === 0) return { exerciseIds: [], introuvables: [] };

	// Les numéros de la fiche telle qu'on la montre hors affectation : la dernière version prête
	// (Q7). Aucune version prête : aucun numéro n'existe hors affectation. Une panne de lecture, elle,
	// lève : la présenter en numéros introuvables ferait croire au prof à une faute de frappe.
	const versionId = await readLatestReadyWorksheetVersionId(supabase, worksheetId);
	if (!versionId) return { exerciseIds: [], introuvables: [...numeros] };

	// Numéros de la déclinaison principale (ADR 0050 point 10) : un exercice en plus (« 3+ ») n'a
	// pas de numéro qu'une référence puisse citer
	const mainTrackId = await mainWorksheetTrackId(supabase, worksheetId);
	if (!mainTrackId) {
		throw new Error(`Déclinaison principale de la fiche ${worksheetId} illisible`);
	}
	const [labels, { data: exercises, error: exercisesError }] = await Promise.all([
		fetchTrackLabels(supabase, {
			worksheet_version_id: versionId,
			worksheet_track_id: mainTrackId
		}).catch((cause: unknown) => {
			throw new Error(`Numéros de la fiche ${worksheetId} illisibles`, { cause });
		}),
		supabase
			.from('worksheet_exercises')
			.select('id, exercise_id')
			.eq('worksheet_version_id', versionId)
	]);

	if (exercisesError) {
		logger.error('[display-number] fiche illisible:', exercisesError);
		throw new Error(`Numéros de la fiche ${worksheetId} illisibles : ${exercisesError.message}`);
	}

	const exerciseOf = new Map((exercises ?? []).map((e) => [e.id, e.exercise_id]));
	const byNumber = new Map<number, string>();
	for (const [lineId, label] of labels) {
		const exerciseId = exerciseOf.get(lineId);
		if (exerciseId) byNumber.set(Number(label), exerciseId);
	}

	const exerciseIds: string[] = [];
	const introuvables: number[] = [];
	for (const numero of numeros) {
		const trouve = byNumber.get(numero);
		if (trouve) exerciseIds.push(trouve);
		else introuvables.push(numero);
	}

	return { exerciseIds, introuvables };
}
