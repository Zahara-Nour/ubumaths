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

import { orderExercisesForDisplay } from '#lib/worksheets/exercise-numbering.ts';
import { assignmentCopyScope, copyDisplayNumbers } from '#lib/worksheets/worksheet-copy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { readLatestReadyWorksheetVersionId } from './worksheet-version.ts';

const logger = createServerLogger('server/worksheets/display-number');

type Sb = App.Locals['supabase'];

/** Le numéro d'un exercice dans la copie d'un élève, pour une affectation */
export interface CopyNumbering {
	/**
	 * Numéro 1-based de l'exercice de fiche dans la copie de CET élève pour
	 * CETTE affectation, ou `null` : fiche ou affectation illisible,
	 * affectation d'une autre fiche, exercice absent. L'appelant se tait
	 * plutôt que d'annoncer un numéro faux.
	 */
	numberOf(assignmentId: string, studentId: string, worksheetExerciseId: string): number | null;
}

/**
 * Les numéros des copies d'une fiche, tels que chaque élève les lit (D6).
 *
 * Ordre de la copie compris : une fiche qui mélange ses exercices donne à
 * chaque élève (affectation individualisée) ou à la classe son propre ordre.
 * Même calcul que la copie (`copyDisplayNumbers`). Quatre lectures pour toute
 * la fiche, quel que soit le nombre de signalements. Appelée par le prof (fiche
 * possédée, routes qui le vérifient) et par l'élève (avec son propre
 * `user.id` : l'appelant garantit l'identité, un élève ne demande jamais le
 * numéro d'un autre) ; lectures soumises à la RLS de l'appelant.
 */
export async function fetchCopyNumbering(
	supabase: Sb,
	worksheetId: string,
	assignmentIds: readonly string[]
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
			.select('id, worksheet_id, worksheet_version_id, guidance_level, individualized')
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
	const byId = new Map(exercises.map((e) => [e.id, e]));
	const cache = new Map<string, Map<string, number>>();

	/** Les numéros de la copie de cet élève dans une version de la fiche */
	function numbersIn(
		assignment: NonNullable<ReturnType<typeof assignments.get>>,
		studentId: string,
		version: string
	): Map<string, number> {
		const key = `${assignment.id}:${studentId}:${version}`;
		let numbers = cache.get(key);
		if (!numbers) {
			numbers = copyDisplayNumbers(
				exercises.filter((e) => e.worksheet_version_id === version),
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
				if (now) return numbersIn(assignment, studentId, current).get(now.id) ?? null;
				return numbersIn(assignment, studentId, line.worksheet_version_id).get(line.id) ?? null;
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

	const [{ data: exercises, error: exercisesError }, { data: sections, error: sectionsError }] =
		await Promise.all([
			supabase
				.from('worksheet_exercises')
				.select('id, section_id, position, exercise_id')
				.eq('worksheet_version_id', versionId),
			supabase
				.from('worksheet_sections')
				.select('id, position')
				.eq('worksheet_version_id', versionId)
		]);

	if (exercisesError || sectionsError) {
		logger.error('[display-number] fiche illisible:', exercisesError ?? sectionsError);
		throw new Error(
			`Numéros de la fiche ${worksheetId} illisibles : ${(exercisesError ?? sectionsError)?.message}`
		);
	}

	const byNumber = new Map(
		orderExercisesForDisplay(exercises ?? [], sections ?? []).map(({ exercise, number }) => [
			number,
			exercise.exercise_id
		])
	);

	const exerciseIds: string[] = [];
	const introuvables: number[] = [];
	for (const numero of numeros) {
		const trouve = byNumber.get(numero);
		if (trouve) exerciseIds.push(trouve);
		else introuvables.push(numero);
	}

	return { exerciseIds, introuvables };
}
