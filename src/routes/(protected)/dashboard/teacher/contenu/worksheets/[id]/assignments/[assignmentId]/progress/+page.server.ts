/**
 * Teacher — Avancement d'une fiche assignée
 * ==========================================
 *
 * Rend visible au prof l'auto-évaluation que les élèves posent exercice par
 * exercice dans la vue fiche (`student_exercise_mastery`). C'était jusqu'ici
 * le seul signal pédagogique réellement produit par les élèves, et aucune page
 * enseignante ne le lisait.
 *
 * Les fiches étant en consultation seule (pas de rendu, pas de correction
 * automatique), c'est aussi la seule mesure d'avancement disponible.
 *
 * Périmètre des élèves = membres actifs de la classe ciblée ∪ élèves assignés
 * individuellement. Une assignation peut être l'un, l'autre, ou les deux.
 *
 * Distribution différenciée par groupes (ADR 0054, Q5) : chaque élève est compté sur les exercices
 * de SA fiche (déclinaison de son groupe, sinon celle du reste de la classe) ; son groupe est rendu
 * au prof pour le filtre. Un exercice positionné hors de sa fiche ne compte pas.
 */

import {
	fetchDistributionTrackLabels,
	keepTrackLines,
	type TrackLabels
} from '#lib/server/worksheets/track-labels.ts';
import { groupOfStudent, readAssignmentGroups } from '#lib/server/worksheets/assignment-groups.ts';
import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	fetchAssignmentClasses,
	formatClassNames
} from '#lib/server/worksheets/assignment-classes.ts';
import type { MasteryStatus } from '#lib/types/exercise-mastery.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'(protected)/dashboard/teacher/contenu/worksheets/[id]/assignments/[assignmentId]/progress/+page.server'
);

const uuidSchema = z.string().uuid();

export interface StudentProgressRow {
	studentId: string;
	displayName: string;
	/** Exercices positionnés « maîtrisé ». */
	mastered: number;
	/** Exercices positionnés « à retravailler » — le signal de décrochage. */
	needsReview: number;
	/** Exercices positionnés « non travaillé » (déclaration explicite). */
	notWorked: number;
	/** Exercices jamais positionnés. */
	untouched: number;
	/**
	 * Assigné individuellement, inscrit dans aucune classe : la RLS ne laisse
	 * pas le prof lire son auto-évaluation (`is_teacher_of_student`). Sans ce
	 * drapeau, il apparaîtrait « jamais positionné », ce qui serait faux.
	 */
	masteryHidden: boolean;
	/** Date de la dernière auto-évaluation, ou null si aucune. */
	lastActivityAt: string | null;
	/** Exercices de SA fiche (déclinaison de son groupe, sinon celle du reste de la classe) */
	exerciseCount: number;
	/** Son groupe dans la distribution (ADR 0054) ; null : le reste de la classe */
	groupId: string | null;
}

export interface WorksheetProgressData {
	worksheetTitle: string;
	assignmentTitle: string | null;
	className: string | null;
	/** Exercices de la fiche du reste de la classe (de chaque élève : `StudentProgressRow`) */
	exerciseCount: number;
	/** Groupes de la distribution, dans leur ordre (vide : distribution sans groupe) */
	groups: { id: string; name: string }[];
	students: StudentProgressRow[];
	stats: {
		total: number;
		/** Élèves ayant positionné au moins un exercice. */
		started: number;
		/** Élèves ayant positionné tous les exercices. */
		completed: number;
		/** Élèves avec au moins un « à retravailler ». */
		struggling: number;
	};
}

function formatName(first: string | null, last: string | null): string {
	return [first, last].filter((x): x is string => !!x?.trim()).join(' ') || 'Élève sans nom';
}

export const load: PageServerLoad = async ({ locals, params }): Promise<WorksheetProgressData> => {
	await requireRoles(locals, ['teacher', 'admin']);

	if (!uuidSchema.safeParse(params.id).success) throw error(400, 'ID de fiche invalide');
	if (!uuidSchema.safeParse(params.assignmentId).success) {
		throw error(400, "ID d'assignation invalide");
	}

	const { data: worksheet, error: worksheetError } = await locals.supabase
		.from('worksheets')
		.select('id, title')
		.eq('id', params.id)
		.maybeSingle();

	// Élément de contexte : le repli d'affichage existe déjà, mais son absence ne
	// doit pas se confondre avec une donnée réellement vide.
	if (worksheetError && worksheetError.code !== 'PGRST116') {
		logger.error('Contexte illisible :', worksheetError);
	}
	if (!worksheet) throw error(404, 'Fiche non trouvée');

	const { data: assignment, error: assignmentError } = await locals.supabase
		.from('worksheet_assignments')
		.select('id, title, worksheet_id, worksheet_version_id, worksheet_track_id')
		.eq('id', params.assignmentId)
		.eq('worksheet_id', params.id)
		.maybeSingle();

	// Élément de contexte : le repli d'affichage existe déjà, mais son absence ne
	// doit pas se confondre avec une donnée réellement vide.
	if (assignmentError && assignmentError.code !== 'PGRST116') {
		logger.error('Contexte illisible :', assignmentError);
	}
	if (!assignment) throw error(404, 'Assignation non trouvée');

	// --- Périmètre élèves : classe ciblée ∪ assignés individuellement ---------
	const studentIds = new Set<string>();
	let className: string | null = null;

	// TOUTES les classes visées, lues dans la jonction. La colonne historique
	// `worksheet_assignments.class_id` n'en portait que la première : les élèves
	// des suivantes étaient absents du suivi, et le professeur croyait pourtant
	// lire l'avancement de tout le monde.
	const targetClasses = await fetchAssignmentClasses(locals.supabase, params.assignmentId);
	className = formatClassNames(targetClasses);

	if (targetClasses.length > 0) {
		const { data: members, error: membersError } = await locals.supabase
			.from('class_members')
			.select('student_id')
			.in(
				'class_id',
				targetClasses.map((c) => c.id)
			)
			.eq('status', 'active');

		// Cette liste borne le périmètre du suivi. Vidée par une panne, elle
		// affiche un suivi amputé sans le dire.
		if (membersError) {
			logger.error('Périmètre illisible :', membersError);
			throw error(500, 'Impossible de déterminer le périmètre');
		}
		for (const m of members ?? []) studentIds.add(m.student_id);
	}

	const { data: individual, error: individualError } = await locals.supabase
		.from('worksheet_assignment_students')
		.select('student_id')
		.eq('assignment_id', params.assignmentId);

	// Cette liste borne la portée du classement. Vidée par une panne, elle
	// affiche un classement amputé sans le dire.
	if (individualError) {
		logger.error('Périmètre illisible :', individualError);
		throw error(500, 'Impossible de déterminer le périmètre');
	}
	for (const row of individual ?? []) studentIds.add(row.student_id);

	// Un assigné individuel inscrit dans AUCUNE classe : son auto-évaluation est
	// invisible au prof (RLS). On le signale au lieu de l'afficher « jamais positionné ».
	const individualIds = (individual ?? []).map((r) => r.student_id);
	const outsideClass = new Set<string>();
	if (individualIds.length > 0) {
		const { data: anyMembership, error: anyMembershipError } = await locals.supabase
			.from('class_members')
			.select('student_id')
			.in('student_id', individualIds);
		if (anyMembershipError) {
			logger.error('Périmètre illisible :', anyMembershipError);
			throw error(500, 'Impossible de déterminer le périmètre');
		}
		const enrolled = new Set((anyMembership ?? []).map((m) => m.student_id));
		for (const id of individualIds) if (!enrolled.has(id)) outsideClass.add(id);
	}

	// --- Groupes de la distribution (ADR 0054) --------------------------------
	// Illisibles : 500 plutôt qu'un avancement compté sur la mauvaise fiche
	const groups = await readAssignmentGroups(locals.supabase, assignment.id).catch((err) => {
		logger.error('Groupes illisibles :', err);
		throw error(500, 'Impossible de charger les groupes de la distribution');
	});
	const groupViews = groups.map((g) => ({ id: g.id, name: g.name }));

	// --- Exercices de chaque fiche ----------------------------------------------
	const [{ data: exercises, error: exercisesError }, labelsByTrack] = await Promise.all([
		locals.supabase
			.from('worksheet_exercises')
			.select('id, exercise_id')
			// Les exercices de la version que désigne l'affectation (ADR 0050)
			.eq('worksheet_version_id', assignment.worksheet_version_id),
		fetchDistributionTrackLabels(locals.supabase, assignment, groups)
	]);

	if (exercisesError) {
		logger.error('Lecture impossible :', exercisesError);
		throw error(500, 'Impossible de charger les données');
	}
	// …et de chaque déclinaison employée (ADR 0050, B10)
	const exercisesOf = (labels: TrackLabels | undefined): Set<string> =>
		new Set(keepTrackLines(exercises ?? [], labels ?? new Map()).map((e) => e.exercise_id));
	const exercisesByTrack = new Map(
		[...labelsByTrack].map(([trackId, labels]) => [trackId, exercisesOf(labels)])
	);
	const restExercises = exercisesByTrack.get(assignment.worksheet_track_id) ?? new Set<string>();
	const exerciseIds = [...new Set([...exercisesByTrack.values()].flatMap((set) => [...set]))];

	const ids = [...studentIds];
	if (ids.length === 0 || exerciseIds.length === 0) {
		return {
			worksheetTitle: worksheet.title,
			assignmentTitle: assignment.title,
			className,
			exerciseCount: restExercises.size,
			groups: groupViews,
			students: [],
			stats: { total: 0, started: 0, completed: 0, struggling: 0 }
		};
	}

	// --- Profils + auto-évaluations ------------------------------------------
	const [{ data: profiles, error: profilesError }, { data: mastery, error: masteryError }] =
		await Promise.all([
			locals.supabase.from('profiles').select('id, firstname, lastname, full_name').in('id', ids),
			locals.supabase
				.from('student_exercise_mastery')
				.select('student_id, exercise_id, status, updated_at')
				.in('student_id', ids)
				.in('exercise_id', exerciseIds)
		]);

	// Une panne ici s'afficherait « personne n'a rien fait » : le même symptôme
	// muet que l'absence de règle RLS corrigée le 2026-10-12.
	if (profilesError || masteryError) {
		logger.error('Lecture impossible :', profilesError ?? masteryError);
		throw error(500, 'Impossible de charger les données');
	}

	const nameById = new Map(
		(profiles ?? []).map((p) => [p.id, p.full_name?.trim() || formatName(p.firstname, p.lastname)])
	);

	type Bucket = { mastered: number; needsReview: number; notWorked: number; last: string | null };
	const byStudent = new Map<string, Bucket>();
	const groupOf = new Map(ids.map((id) => [id, groupOfStudent(groups, id)]));
	const exercisesOfStudent = (id: string): Set<string> => {
		const group = groupOf.get(id);
		return group ? (exercisesByTrack.get(group.worksheet_track_id) ?? new Set()) : restExercises;
	};

	for (const row of mastery ?? []) {
		// Un exercice hors de SA fiche (celle d'un autre groupe) ne compte pas
		if (!exercisesOfStudent(row.student_id).has(row.exercise_id)) continue;
		const b = byStudent.get(row.student_id) ?? {
			mastered: 0,
			needsReview: 0,
			notWorked: 0,
			last: null
		};
		const status = row.status as MasteryStatus;
		if (status === 'mastered') b.mastered += 1;
		else if (status === 'needs_review') b.needsReview += 1;
		else b.notWorked += 1;
		if (b.last === null || row.updated_at > b.last) b.last = row.updated_at;
		byStudent.set(row.student_id, b);
	}

	const students: StudentProgressRow[] = ids
		.map((id) => {
			const b = byStudent.get(id) ?? { mastered: 0, needsReview: 0, notWorked: 0, last: null };
			const positioned = b.mastered + b.needsReview + b.notWorked;
			const exerciseCount = exercisesOfStudent(id).size;
			return {
				studentId: id,
				displayName: nameById.get(id) ?? 'Élève sans nom',
				mastered: b.mastered,
				needsReview: b.needsReview,
				notWorked: b.notWorked,
				untouched: Math.max(0, exerciseCount - positioned),
				masteryHidden: outsideClass.has(id),
				lastActivityAt: b.last,
				exerciseCount,
				groupId: groupOf.get(id)?.id ?? null
			};
		})
		// Ceux qui ont le plus besoin d'attention d'abord : « à retravailler »
		// décroissant, puis les moins avancés, puis alphabétique.
		.sort(
			(a, b) =>
				b.needsReview - a.needsReview ||
				b.untouched - a.untouched ||
				a.displayName.localeCompare(b.displayName, 'fr')
		);

	return {
		worksheetTitle: worksheet.title,
		assignmentTitle: assignment.title,
		className,
		exerciseCount: restExercises.size,
		groups: groupViews,
		students,
		stats: {
			total: students.length,
			started: students.filter((s) => s.untouched < s.exerciseCount).length,
			// Une fiche sans exercice n'est jamais « terminée »
			completed: students.filter((s) => s.exerciseCount > 0 && s.untouched === 0).length,
			struggling: students.filter((s) => s.needsReview > 0).length
		}
	};
};
