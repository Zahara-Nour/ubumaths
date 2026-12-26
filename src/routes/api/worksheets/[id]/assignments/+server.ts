/**
 * Worksheet Assignments API Endpoint
 * ====================================
 *
 * GET: List assignments for a worksheet
 * POST: distribuer la fiche (ADR 0054, points 4-5)
 *
 * - `class_ids[]` : une distribution PAR classe cochée, mêmes réglages ;
 * - `student_ids[]` : une distribution pour ces élèves choisis ;
 * - jamais les deux (400) ; `class_id` seul (ancien champ) est fusionné dans `class_ids` ;
 * - `groups[]` (ADR 0054, point 6) : la distribution à UNE classe est différenciée dès sa création
 *   (groupes recopiés de la classe et ajustés par le formulaire).
 * Réponse : `assignments` (toutes) et `assignment` (la première).
 */

import { error } from '@sveltejs/kit';
import {
	assertAssignableWorksheetVersion,
	latestReadyWorksheetVersionId
} from '#lib/server/worksheets/worksheet-version.ts';
import {
	assertAssignableWorksheetTrack,
	mainWorksheetTrackId
} from '#lib/server/worksheets/worksheet-track.ts';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { z } from 'zod';
import { CORRECTION_RELEASE_MODES, ASSIGNMENT_STATUSES } from '#lib/types/worksheets.ts';
import {
	correctionSwitchFor,
	getCorrectionReleaseStatus
} from '#lib/server/worksheets/correction-release.ts';
import { guidanceLevelSchema } from '#lib/server/validation/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { CLASS_OR_STUDENTS_MESSAGE } from '#lib/server/worksheets/assignment-target.ts';
import {
	assignmentGroupsSchema,
	writeAssignmentGroups
} from '#lib/server/worksheets/assignment-groups.ts';
import {
	isUnreleasedAssessmentWorksheet,
	UNRELEASED_ASSESSMENT_REFUSAL
} from '#lib/server/journal-assessments.ts';

/** Des groupes pour plusieurs classes, ou pour des élèves choisis */
const GROUPS_ONE_CLASS_MESSAGE = 'Les groupes se règlent pour une seule classe à la fois';

const logger = createServerLogger('api/worksheets/[id]/assignments/+server');

// ============================================================================
// TYPES
// ============================================================================

/** Les destinataires d'UNE distribution : une classe, ou des élèves choisis */
interface Target {
	classId: string | null;
	studentIds: string[];
}

// ============================================================================
// VALIDATION SCHEMAS
// ============================================================================

/**
 * Schema for creating a worksheet assignment.
 * Supports both legacy single class_id and new multi-class class_ids.
 *
 * Business Rules:
 * - At least one of class_ids or student_ids must be provided and non-empty
 * - If class_id is provided (legacy), it's converted to class_ids internally
 * - class_ids max 50 classes, student_ids max 500 students
 */
const createAssignmentSchema = z
	.object({
		// Legacy single class (deprecated, backward compat)
		class_id: z.string().uuid().optional(),
		// New multi-class support
		class_ids: z
			.array(z.string().uuid())
			.max(50, '50 classes au maximum par affectation')
			.optional()
			.default([]),
		// Élèves choisis : jamais avec une classe (ADR 0054)
		student_ids: z
			.array(z.string().uuid())
			.max(500, '500 élèves au maximum par affectation')
			.optional()
			.default([]),
		title: z.string().max(255).nullable().optional(),
		instructions: z.string().max(5000).nullable().optional(),
		individualized: z.boolean().optional().default(true),
		// Niveau de guidage des versions distribuées (ADR 0023) : guidé par défaut
		guidance_level: guidanceLevelSchema.optional().default('guided'),
		available_from: z.string().datetime().optional(),
		closes_at: z.string().datetime().nullable().optional(),
		correction_release_mode: z.enum(CORRECTION_RELEASE_MODES).optional().default('manual'),
		correction_release_at: z.string().datetime().nullable().optional(),
		status: z.enum(ASSIGNMENT_STATUSES).optional().default('active'),
		// La version distribuée (ADR 0050, A4) : sans elle, la dernière prête
		worksheet_version_id: z.string().uuid().optional(),
		// La déclinaison distribuée (ADR 0050, point 11, Q31) : sans elle, la principale
		worksheet_track_id: z.string().uuid().optional(),
		// Les groupes de la distribution (ADR 0054, point 6) : une seule classe
		groups: assignmentGroupsSchema.optional().default([])
	})
	.refine(
		(data) => {
			// Convert legacy class_id to class_ids if provided
			const classIds = data.class_id ? [data.class_id, ...data.class_ids] : data.class_ids;
			// At least one recipient is required
			return classIds.length > 0 || data.student_ids.length > 0;
		},
		{
			message: 'Choisir au moins une classe ou un élève',
			path: ['class_ids']
		}
	)
	// Une classe (ou plusieurs : une distribution chacune) OU des élèves choisis (ADR 0054)
	.refine(
		(data) => {
			const classIds = data.class_id ? [data.class_id, ...data.class_ids] : data.class_ids;
			return classIds.length === 0 || data.student_ids.length === 0;
		},
		{ message: CLASS_OR_STUDENTS_MESSAGE, path: ['student_ids'] }
	)
	// Des groupes : une seule classe, pas d'élèves choisis (ADR 0054, points 5 et 9)
	.refine(
		(data) => {
			if (data.groups.length === 0) return true;
			const classIds = new Set([...(data.class_id ? [data.class_id] : []), ...data.class_ids]);
			return classIds.size === 1 && data.student_ids.length === 0;
		},
		{ message: GROUPS_ONE_CLASS_MESSAGE, path: ['groups'] }
	);

/** « Affectation créée » ou « 3 affectations créées » */
function createdMessage(count: number): string {
	return count > 1 ? `${count} affectations créées` : 'Affectation créée';
}

// ============================================================================
// GET HANDLER - List assignments for worksheet
// ============================================================================

export const GET: RequestHandler = async ({ params, locals, url }) => {
	const { user, profile } = await requireAuth(locals);

	const worksheetId = params.id;
	if (!worksheetId) {
		throw error(400, 'Identifiant de fiche requis');
	}

	// Optional filters
	const status = url.searchParams.get('status');
	const classId = url.searchParams.get('classId');

	try {
		// Verify user owns the worksheet or is admin
		const { data: worksheet, error: worksheetError } = await locals.supabase
			.from('worksheets')
			.select('id, created_by')
			.eq('id', worksheetId)
			.single();

		if (worksheetError || !worksheet) {
			throw error(404, 'Fiche introuvable');
		}

		if (worksheet.created_by !== user.id && profile.role !== 'admin') {
			throw error(403, 'Accès refusé');
		}

		// Build query - include multi-class data
		let query = locals.supabase
			.from('worksheet_assignments')
			.select(
				`
				*,
				worksheet:worksheets(id, title, type),
				worksheet_assignment_classes(
					id,
					class_id,
					classes(id, name)
				),
				worksheet_assignment_students(
					id,
					student_id,
					profiles(id, firstname, lastname)
				)
			`
			)
			.eq('worksheet_id', worksheetId)
			.order('created_at', { ascending: false });

		if (status) {
			query = query.eq('status', status);
		}

		// Filter by class_id in junction table if provided
		if (classId) {
			// Need to filter assignments that have this class in the junction table
			const { data: assignmentIds, error: assignmentIdsError } = await locals.supabase
				.from('worksheet_assignment_classes')
				.select('assignment_id')
				.eq('class_id', classId);

			// Cette liste borne la portée du classement. Vidée par une panne, elle
			// affiche un classement amputé sans le dire.
			if (assignmentIdsError) {
				logger.error('Périmètre illisible :', assignmentIdsError);
				throw error(500, 'Impossible de déterminer le périmètre');
			}

			// Aucun repli sur la colonne historique : la jonction est la seule source.
			// Le repli renvoyait les affectations dont cette classe était la PREMIÈRE
			// — un sous-ensemble de ce que la jonction dit déjà.
			query = query.in(
				'id',
				(assignmentIds ?? []).map((a) => a.assignment_id)
			);
		}

		const { data: assignments, error: fetchError } = await query;

		if (fetchError) {
			logger.error('[API] Fetch error:', fetchError);
			throw error(500, 'Impossible de charger les affectations');
		}

		// Transform assignments to include classes array
		const transformedAssignments = (assignments || []).map((assignment) => {
			// Extract classes from junction table
			const classes = (assignment.worksheet_assignment_classes || [])
				.map((wac: { classes: { id: string; name: string } | null }) => wac.classes)
				.filter(Boolean);

			// Extract individual students
			const assigned_students = (assignment.worksheet_assignment_students || [])
				.map(
					(was: {
						profiles: { id: string; firstname: string | null; lastname: string | null } | null;
					}) =>
						was.profiles
							? {
									id: was.profiles.id,
									first_name: was.profiles.firstname,
									last_name: was.profiles.lastname
								}
							: null
				)
				.filter(Boolean);

			// Clean up the response
			const {
				worksheet_assignment_classes: _wac,
				worksheet_assignment_students: _was,
				...rest
			} = assignment;

			return {
				...rest,
				classes, // New: array of all assigned classes
				assigned_students // New: array of individually assigned students
			};
		});

		// Get correction status for each assignment
		const assignmentsWithStatus = [];
		for (const assignment of transformedAssignments) {
			try {
				const correctionStatus = await getCorrectionReleaseStatus(locals.supabase, assignment.id);
				assignmentsWithStatus.push({
					...assignment,
					correctionStatus
				});
			} catch (statusErr) {
				logger.error('[API] Error getting correction status for', assignment.id, statusErr);
				assignmentsWithStatus.push({
					...assignment,
					correctionStatus: null
				});
			}
		}

		return Response.json({
			success: true,
			assignments: assignmentsWithStatus
		});
	} catch (err) {
		logger.error('Error fetching assignments:', err);
		if (err instanceof Error) {
			logger.error('Error message:', err.message);
			logger.error('Error stack:', err.stack);
		}

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Impossible de charger les affectations');
	}
};

// ============================================================================
// POST HANDLER - Create new assignment (supports multi-class)
// ============================================================================

export const POST: RequestHandler = async ({ params, locals, request }) => {
	const { user, profile } = await requireAuth(locals);

	const worksheetId = params.id;
	if (!worksheetId) {
		throw error(400, 'Identifiant de fiche requis');
	}

	// Parse and validate body
	const body = await request.json().catch(() => null);
	const validation = createAssignmentSchema.safeParse(body);

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const data = validation.data;

	// Merge legacy class_id into class_ids array (deduplicate)
	// Sans doublon : une classe cochée deux fois ne reçoit pas deux distributions
	const classIds = [...new Set([...(data.class_id ? [data.class_id] : []), ...data.class_ids])];
	const studentIds = data.student_ids;

	try {
		// Verify worksheet exists and user owns it
		const { data: worksheet, error: worksheetError } = await locals.supabase
			.from('worksheets')
			.select('id, created_by, status')
			.eq('id', worksheetId)
			.single();

		if (worksheetError || !worksheet) {
			throw error(404, 'Fiche introuvable');
		}

		if (worksheet.created_by !== user.id && profile.role !== 'admin') {
			throw error(403, 'Accès refusé');
		}

		// Verify worksheet is published
		if (worksheet.status !== 'published') {
			throw error(400, 'La fiche doit être publiée avant d’être distribuée');
		}

		// Sujet d'un encadré Évaluation pas encore passé : distribuée, ses élèves la liraient
		// avant l'évaluation (L190, même règle que L188). Un brouillon n'atteint personne : permis.
		if (data.status === 'active') {
			const unreleased = await isUnreleasedAssessmentWorksheet(locals.supabase, worksheetId).catch(
				() => {
					throw error(500, 'Impossible de vérifier la fiche à distribuer');
				}
			);
			if (unreleased) {
				throw error(400, UNRELEASED_ASSESSMENT_REFUSAL);
			}
		}

		// Verify all classes exist and user has access to them
		if (classIds.length > 0) {
			const { data: classesData, error: classesError } = await locals.supabase
				.from('classes')
				.select('id, name, is_active')
				.in('id', classIds);

			if (classesError) {
				logger.error('Error fetching classes:', classesError);
				throw error(500, 'Impossible de vérifier les classes');
			}

			// Verify all classes were found
			const foundIds = new Set(classesData?.map((c) => c.id) || []);
			const missingIds = classIds.filter((id) => !foundIds.has(id));
			if (missingIds.length > 0) {
				throw error(404, `Classes introuvables : ${missingIds.length}`);
			}

			// Une classe fermée ne reçoit plus rien. Personne n'y est en cours
			// d'année, donc la distribution ne servirait aucun élève actif — mais
			// elle ÉLARGIRAIT la lecture rétroactive de ses anciens membres, qui
			// se relit sur la fenêtre de l'année et non sur la date de fermeture.
			// L'interface ne propose que des classes actives
			// (`get_teacher_classes_with_data` filtre sur `is_active`) : ce garde
			// ne ferme rien d'atteignable, il empêche la dérive.
			const fermees = (classesData ?? []).filter((c) => !c.is_active);
			if (fermees.length > 0) {
				throw error(
					400,
					`Classe fermée : ${fermees.map((c) => c.name).join(', ')} ne peut plus recevoir de fiche`
				);
			}
		}

		// Verify all students exist and are actually students
		if (studentIds.length > 0) {
			const { data: studentsData, error: studentsError } = await locals.supabase
				.from('profiles')
				.select('id')
				.in('id', studentIds)
				.eq('role', 'student');

			if (studentsError) {
				logger.error('Error fetching students:', studentsError);
				throw error(500, 'Impossible de vérifier les élèves');
			}

			const foundStudentIds = new Set(studentsData?.map((s) => s.id) || []);
			const invalidStudentIds = studentIds.filter((id) => !foundStudentIds.has(id));
			if (invalidStudentIds.length > 0) {
				throw error(400, `Élèves introuvables : ${invalidStudentIds.length}`);
			}
		}

		// La version distribuée : celle choisie (prête, de cette fiche), sinon la dernière prête
		// (ADR 0050, A4, Q1)
		const versionId = data.worksheet_version_id
			? (
					await assertAssignableWorksheetVersion(
						locals.supabase,
						worksheetId,
						data.worksheet_version_id
					)
				).id
			: await latestReadyWorksheetVersionId(locals.supabase, worksheetId);
		if (!versionId) {
			throw error(409, 'Aucune version prête de cette fiche à distribuer');
		}
		// La déclinaison distribuée : celle choisie (de cette fiche, B14), sinon la principale (Q31)
		if (data.worksheet_track_id) {
			await assertAssignableWorksheetTrack(locals.supabase, worksheetId, data.worksheet_track_id);
		}
		const trackId =
			data.worksheet_track_id ?? (await mainWorksheetTrackId(locals.supabase, worksheetId));
		if (!trackId) {
			throw error(500, 'Impossible de lire la fiche à distribuer');
		}

		// Une distribution par classe cochée, ou une pour les élèves choisis (ADR 0054, points 4-5).
		// Chacune naît en BROUILLON, avec ses destinataires, puis toutes passent au statut demandé :
		// la seule policy DELETE ne laisse supprimer que des brouillons, donc un échec en route se
		// défait vraiment (une distribution active ne se supprimerait pas, en silence).
		const targets: Target[] =
			classIds.length > 0
				? classIds.map((classId) => ({ classId, studentIds: [] }))
				: [{ classId: null, studentIds }];

		const createdIds: string[] = [];
		const undo = async (): Promise<void> => {
			if (createdIds.length === 0) return;
			// Une activation partielle a pu en passer en actif : retour au brouillon, seul supprimable
			const { error: draftError } = await locals.supabase
				.from('worksheet_assignments')
				.update({ status: 'draft' })
				.in('id', createdIds)
				.neq('status', 'draft');
			if (draftError) logger.error('Retour au brouillon impossible :', draftError, createdIds);
			const { data: removed, error: undoError } = await locals.supabase
				.from('worksheet_assignments')
				.delete()
				.in('id', createdIds)
				.select('id');
			if (undoError || (removed ?? []).length !== createdIds.length) {
				logger.error('Ménage des distributions incomplet :', undoError, createdIds);
			}
		};

		// Une distribution en brouillon, réglages communs
		const insertDraft = () =>
			locals.supabase
				.from('worksheet_assignments')
				.insert({
					worksheet_id: worksheetId,
					worksheet_version_id: versionId,
					worksheet_track_id: trackId,
					title: data.title,
					instructions: data.instructions,
					individualized: data.individualized,
					guidance_level: data.guidance_level,
					available_from: data.available_from || new Date().toISOString(),
					closes_at: data.closes_at,
					correction_release_mode: data.correction_release_mode,
					correction_release_at: data.correction_release_at,
					show_corrections: correctionSwitchFor(
						data.correction_release_mode,
						data.correction_release_at
					),
					status: 'draft',
					created_by: user.id
				})
				.select('id, guidance_level, worksheet_track_id')
				.single();

		for (const target of targets) {
			const { data: assignment, error: createError } = await insertDraft();

			// Version repassée en préparation entre la vérification et l'écriture (VF006)
			if (createError?.code === 'VF006') {
				await undo();
				throw error(400, 'Cette version n’est plus prête : rechargez la page');
			}
			// La RLS refuse en silence : la ligne rendue doit porter ce qu'on a écrit
			if (
				createError ||
				!assignment ||
				assignment.guidance_level !== data.guidance_level ||
				assignment.worksheet_track_id !== trackId
			) {
				logger.error('Affectation non écrite telle que demandée :', createError, assignment?.id);
				await undo();
				throw error(500, 'Impossible de créer l’affectation');
			}
			const assignmentId: string = assignment.id;
			createdIds.push(assignmentId);

			const { error: recipientsError } = target.classId
				? await locals.supabase
						.from('worksheet_assignment_classes')
						.insert({ assignment_id: assignmentId, class_id: target.classId })
				: await locals.supabase
						.from('worksheet_assignment_students')
						.insert(
							target.studentIds.map((student_id) => ({ assignment_id: assignmentId, student_id }))
						);
			if (recipientsError) {
				logger.error('Destinataires non écrits :', recipientsError);
				await undo();
				throw error(500, 'Impossible d’affecter la fiche');
			}

			// Les groupes (une seule classe, vérifié par le schéma) : personne n'a encore commencé
			if (data.groups.length > 0) {
				const groupsResult = await writeAssignmentGroups(
					locals.supabase,
					{ id: assignmentId, worksheet_version_id: versionId, worksheet_track_id: trackId },
					data.groups,
					{ confirm: true }
				).catch((cause: unknown) => {
					logger.error('Groupes non écrits :', cause);
					return {
						ok: false as const,
						status: 500,
						message: 'Impossible d’enregistrer les groupes'
					};
				});
				if (!groupsResult.ok) {
					await undo();
					throw error(groupsResult.status, groupsResult.message);
				}
			}
		}

		// Toutes prêtes : elles passent ensemble au statut demandé
		if (data.status !== 'draft') {
			const { data: activated, error: activationError } = await locals.supabase
				.from('worksheet_assignments')
				.update({ status: data.status })
				.in('id', createdIds)
				.select('id');
			if (activationError || (activated ?? []).length !== createdIds.length) {
				logger.error('Activation incomplète :', activationError, createdIds);
				await undo();
				throw error(500, 'Impossible de créer l’affectation');
			}
		}

		// Les distributions créées, avec leurs destinataires
		const { data: created, error: fetchError } = await locals.supabase
			.from('worksheet_assignments')
			.select(
				`
				*,
				worksheet_assignment_classes(
					id,
					class_id,
					classes(id, name)
				),
				worksheet_assignment_students(
					id,
					student_id,
					profiles(id, firstname, lastname)
				)
			`
			)
			.in('id', createdIds);

		if (fetchError || !created) {
			logger.error('Error fetching created assignments:', fetchError);
			// Créées : on rend au moins leurs identifiants
			return Response.json({
				success: true,
				message: createdMessage(createdIds.length),
				assignments: createdIds.map((id) => ({ id })),
				assignment: { id: createdIds[0] }
			});
		}

		// Dans l'ordre des classes cochées
		const order = new Map(createdIds.map((id, index) => [id, index]));
		const assignments = [...created]
			.sort((a, b) => (order.get(a.id) ?? 0) - (order.get(b.id) ?? 0))
			.map((full) => {
				const classes = (full.worksheet_assignment_classes || [])
					.map((wac: { classes: { id: string; name: string } | null }) => wac.classes)
					.filter(Boolean);
				const assigned_students = (full.worksheet_assignment_students || [])
					.map(
						(was: {
							profiles: { id: string; firstname: string | null; lastname: string | null } | null;
						}) =>
							was.profiles
								? {
										id: was.profiles.id,
										first_name: was.profiles.firstname,
										last_name: was.profiles.lastname
									}
								: null
					)
					.filter(Boolean);
				const {
					worksheet_assignment_classes: _wac,
					worksheet_assignment_students: _was,
					...rest
				} = full;
				return { ...rest, classes, assigned_students };
			});

		return Response.json({
			success: true,
			message: createdMessage(assignments.length),
			assignments,
			// La première, pour les appelants qui n'en attendent qu'une
			assignment: assignments[0]
		});
	} catch (err) {
		logger.error('Error creating assignment:', err);

		// `error()` de SvelteKit lève un `HttpError`, qui n'étend PAS `Error` :
		// `err instanceof Error` y est faux, et tout 4xx délibéré ressortait en 500.
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Impossible de créer l’affectation');
	}
};
