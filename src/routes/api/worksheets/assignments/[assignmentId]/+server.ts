/**
 * Worksheet Assignment API Endpoint
 * ==================================
 *
 * GET: Get assignment details (includes multi-class and individual students)
 * PATCH: Update assignment settings (including class_ids and student_ids)
 * DELETE: Delete an assignment (draft only)
 *
 * Multi-Class Assignment Support (Dec 2024):
 * - GET returns classes[] and assigned_students[] arrays
 * - PATCH accepts class_ids[] and student_ids[] for updates
 * - Uses worksheet_assignment_classes junction table
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { z } from 'zod';
import type { TablesUpdate } from '#lib/types/database.ts';
import {
	correctionSwitchFor,
	releaseCorrections,
	revokeCorrections,
	getCorrectionReleaseStatus
} from '#lib/server/worksheets/correction-release.ts';
import { CORRECTION_RELEASE_MODES } from '#lib/types/worksheets.ts';
import { guidanceLevelSchema } from '#lib/server/validation/worksheets.ts';
import { assertAssignableWorksheetVersion } from '#lib/server/worksheets/worksheet-version.ts';
import { assertAssignableWorksheetTrack } from '#lib/server/worksheets/worksheet-track.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	CLASS_ASSIGNMENT_STUDENTS_MESSAGE,
	CLASS_OR_STUDENTS_MESSAGE,
	ONE_CLASS_MESSAGE,
	isClassOrStudentsViolation,
	isOneClassViolation,
	targetError
} from '#lib/server/worksheets/assignment-target.ts';
import {
	isUnreleasedAssessmentWorksheet,
	UNRELEASED_ASSESSMENT_REFUSAL
} from '#lib/server/journal-assessments.ts';

const logger = createServerLogger('api/worksheets/assignments/[assignmentId]/+server');

// ============================================================================
// VALIDATION SCHEMAS
// ============================================================================

/**
 * Schema for updating a worksheet assignment.
 * Supports updating class_ids and student_ids for multi-class management.
 */
const updateAssignmentSchema = z.object({
	title: z.string().max(255).nullable().optional(),
	instructions: z.string().max(5000).nullable().optional(),
	available_from: z.string().datetime().optional(),
	closes_at: z.string().datetime().nullable().optional(),
	correction_release_mode: z.enum(CORRECTION_RELEASE_MODES).optional(),
	correction_release_at: z.string().datetime().nullable().optional(),
	status: z.enum(['draft', 'active', 'completed', 'cancelled']).optional(),
	// Niveau de guidage des versions distribuées (ADR 0023)
	guidance_level: guidanceLevelSchema.optional(),
	// Passer à une autre version de la fiche (ADR 0050, A7, D2) : prête, de la même fiche
	worksheet_version_id: z.string().uuid().optional(),
	// Changer de déclinaison (ADR 0050, point 11, Q31) : une déclinaison de la même fiche (B14)
	worksheet_track_id: z.string().uuid().optional(),
	// La classe visée (une au plus, ADR 0054) ; tableau pour l'ancien format
	class_ids: z.array(z.string().uuid()).max(1, ONE_CLASS_MESSAGE).optional(),
	// Les élèves choisis (jamais avec une classe)
	student_ids: z
		.array(z.string().uuid())
		.max(500, '500 élèves au maximum par affectation')
		.optional()
});

const actionSchema = z.object({
	action: z.enum(['release_corrections', 'revoke_corrections'])
});

// ============================================================================
// GET HANDLER - Get assignment details (includes multi-class data)
// ============================================================================

export const GET: RequestHandler = async ({ params, locals }) => {
	const { user, profile } = await requireAuth(locals);

	const assignmentId = params.assignmentId;
	if (!assignmentId) {
		throw error(400, 'Identifiant d’affectation requis');
	}

	try {
		// Fetch assignment with relations including multi-class data
		const { data: assignment, error: fetchError } = await locals.supabase
			.from('worksheet_assignments')
			.select(
				`
				*,
				worksheet:worksheets(
					id,
					title,
					type,
					config,
					status
				),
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
			.eq('id', assignmentId)
			.single();

		if (fetchError || !assignment) {
			throw error(404, 'Affectation introuvable');
		}

		const isCreator = assignment.created_by === user.id;
		const isAdmin = profile.role === 'admin';

		if (!isCreator && !isAdmin) {
			throw error(403, 'Accès refusé');
		}

		// Get correction release status
		const correctionStatus = await getCorrectionReleaseStatus(locals.supabase, assignmentId);

		// Transform response to include classes and assigned_students arrays
		const classes = (assignment.worksheet_assignment_classes || [])
			.map((wac: { classes: { id: string; name: string } | null }) => wac.classes)
			.filter(Boolean);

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

		return Response.json({
			success: true,
			assignment: {
				...rest,
				classes, // New: array of all assigned classes
				assigned_students // New: array of individually assigned students
			},
			correctionStatus
		});
	} catch (err) {
		logger.error('Error fetching assignment:', err);

		// `error()` de SvelteKit lève un `HttpError`, qui n'étend PAS `Error` :
		// `err instanceof Error` y est faux, et tout 4xx délibéré ressortait en 500.
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Impossible de charger l’affectation');
	}
};

/**
 * Ce qu'il faut ajouter et retirer pour que la distribution ait exactement `wanted` comme classes
 * (ou comme élèves). L'état courant illisible lève un 500 : vide par accident, l'écart conclurait
 * « rien n'existe encore » et réécrirait tout.
 */
async function recipientsDiff(
	supabase: App.Locals['supabase'],
	table: 'worksheet_assignment_classes' | 'worksheet_assignment_students',
	assignmentId: string,
	wanted: readonly string[]
): Promise<{ toAdd: string[]; toRemove: string[] }> {
	const column = table === 'worksheet_assignment_classes' ? 'class_id' : 'student_id';
	const { data, error: readError } =
		table === 'worksheet_assignment_classes'
			? await supabase.from(table).select('class_id').eq('assignment_id', assignmentId)
			: await supabase.from(table).select('student_id').eq('assignment_id', assignmentId);
	if (readError) {
		logger.error('Affectations courantes illisibles :', readError);
		throw error(500, 'Impossible de lire les affectations existantes');
	}
	const current = new Set((data ?? []).map((row) => (row as Record<string, string>)[column]));
	const wantedSet = new Set(wanted);
	return {
		toAdd: [...wantedSet].filter((id) => !current.has(id)),
		toRemove: [...current].filter((id) => !wantedSet.has(id))
	};
}

/**
 * Retire ces classes (ou ces élèves) de la distribution ; rend ce qui a été retiré. Moins de
 * lignes que demandé (refus RLS silencieux) : 500, rien n'est laissé à moitié sans le dire.
 */
async function removeRecipients(
	supabase: App.Locals['supabase'],
	table: 'worksheet_assignment_classes' | 'worksheet_assignment_students',
	assignmentId: string,
	ids: readonly string[]
): Promise<string[]> {
	if (ids.length === 0) return [];
	const { data, error: deleteError } =
		table === 'worksheet_assignment_classes'
			? await supabase
					.from(table)
					.delete()
					.eq('assignment_id', assignmentId)
					.in('class_id', [...ids])
					.select('id')
			: await supabase
					.from(table)
					.delete()
					.eq('assignment_id', assignmentId)
					.in('student_id', [...ids])
					.select('id');
	if (deleteError || (data ?? []).length !== ids.length) {
		logger.error('Retrait incomplet :', deleteError, table, assignmentId);
		throw error(500, 'Impossible de modifier les destinataires');
	}
	return [...ids];
}

// ============================================================================
// PATCH HANDLER - Update assignment settings (supports class_ids/student_ids)
// ============================================================================

export const PATCH: RequestHandler = async ({ params, locals, request }) => {
	const { user, profile } = await requireAuth(locals);

	const assignmentId = params.assignmentId;
	if (!assignmentId) {
		throw error(400, 'Identifiant d’affectation requis');
	}

	// Parse request body
	const body = await request.json().catch(() => null);
	if (!body) {
		throw error(400, 'Corps de requête invalide');
	}

	// Check if this is an action request
	const actionValidation = actionSchema.safeParse(body);
	if (actionValidation.success) {
		return handleAction(
			params.assignmentId,
			actionValidation.data.action,
			user.id,
			locals.supabase
		);
	}

	// Otherwise, validate as update request
	const validation = updateAssignmentSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { class_ids, student_ids, ...assignmentUpdates } = validation.data;

	// Une classe au plus, et pas de classe avec des élèves (ADR 0054)
	const targetMessage = targetError(class_ids ?? [], student_ids ?? []);
	if (targetMessage) {
		throw error(400, targetMessage);
	}

	// Typé, pas `Record<string, unknown>` : ce dernier désactive la vérification
	// des colonnes, et son seul motif — glisser `class_id` hors du schéma validé —
	// a disparu avec la colonne.
	const updateData: TablesUpdate<'worksheet_assignments'> = { ...assignmentUpdates };
	// Le mode choisi règle l'interrupteur des corrections ; sans mode, on n'y touche pas (L241)
	if (assignmentUpdates.correction_release_mode !== undefined) {
		updateData.show_corrections = correctionSwitchFor(
			assignmentUpdates.correction_release_mode,
			assignmentUpdates.correction_release_at
		);
	}

	try {
		// Verify user is the creator
		const { data: assignment, error: fetchError } = await locals.supabase
			.from('worksheet_assignments')
			.select('id, created_by, worksheet_id, status')
			.eq('id', assignmentId)
			.single();

		if (fetchError || !assignment) {
			throw error(404, 'Affectation introuvable');
		}

		if (assignment.created_by !== user.id && profile.role !== 'admin') {
			throw error(403, 'Modification de cette affectation non autorisée');
		}

		// Activer un brouillon, c'est distribuer : un sujet d'encadré Évaluation pas encore passé
		// serait lu avant l'évaluation (L190). Une distribution déjà active se modifie comme avant.
		if (updateData.status === 'active' && assignment.status !== 'active') {
			const unreleased = await isUnreleasedAssessmentWorksheet(
				locals.supabase,
				assignment.worksheet_id
			).catch(() => {
				throw error(500, 'Impossible de vérifier la fiche à distribuer');
			});
			if (unreleased) {
				throw error(400, UNRELEASED_ASSESSMENT_REFUSAL);
			}
		}

		// La version demandée : prête, de la fiche de l'affectation (ADR 0050, A13), vérifiée avant
		// toute écriture ; les réglages de correction la suivent en base (déclencheur, Q14)
		if (updateData.worksheet_version_id !== undefined) {
			await assertAssignableWorksheetVersion(
				locals.supabase,
				assignment.worksheet_id,
				updateData.worksheet_version_id
			);
		}
		if (updateData.worksheet_track_id !== undefined) {
			await assertAssignableWorksheetTrack(
				locals.supabase,
				assignment.worksheet_id,
				updateData.worksheet_track_id
			);
		}

		// Destinataires (ADR 0054, points 4-5) : une classe au plus, jamais avec des élèves choisis.
		// Les retraits passent AVANT les ajouts : passer d'une classe à des élèves choisis (ou
		// l'inverse) n'a jamais les deux à la fois en base, ce que la base refuserait.
		const classDiff =
			class_ids !== undefined
				? await recipientsDiff(
						locals.supabase,
						'worksheet_assignment_classes',
						assignmentId,
						class_ids
					)
				: null;
		const studentDiff =
			student_ids !== undefined
				? await recipientsDiff(
						locals.supabase,
						'worksheet_assignment_students',
						assignmentId,
						student_ids
					)
				: null;

		if (class_ids !== undefined && class_ids.length > 0) {
			// La classe existe et est lisible par le prof
			const { data: classesData, error: classesError } = await locals.supabase
				.from('classes')
				.select('id, name, is_active')
				.in('id', class_ids);
			if (classesError) {
				logger.error('Error fetching classes:', classesError);
				throw error(500, 'Impossible de vérifier les classes');
			}
			if ((classesData ?? []).length !== class_ids.length) {
				throw error(404, 'Classe introuvable');
			}
			// Une classe fermée ne reçoit plus rien (même garde que le POST) : elle élargirait la
			// relecture rétroactive de ses anciens membres
			const closed = (classesData ?? []).filter((c) => !c.is_active);
			if (closed.length > 0) {
				throw error(
					400,
					`Classe fermée : ${closed.map((c) => c.name).join(', ')} ne peut plus recevoir de fiche`
				);
			}
		}

		if (student_ids !== undefined && student_ids.length > 0) {
			// Des élèves, vraiment
			const { data: studentsData, error: studentsError } = await locals.supabase
				.from('profiles')
				.select('id')
				.in('id', student_ids)
				.eq('role', 'student');
			if (studentsError) {
				logger.error('Error fetching students:', studentsError);
				throw error(500, 'Impossible de vérifier les élèves');
			}
			const foundStudentIds = new Set(studentsData?.map((s) => s.id) || []);
			const invalidStudentIds = student_ids.filter((id) => !foundStudentIds.has(id));
			if (invalidStudentIds.length > 0) {
				throw error(400, `Élèves introuvables : ${invalidStudentIds.length}`);
			}
		}

		// Retraits, vérifiés ligne à ligne (un refus RLS rend zéro ligne, sans erreur)
		const removedClasses = classDiff
			? await removeRecipients(
					locals.supabase,
					'worksheet_assignment_classes',
					assignmentId,
					classDiff.toRemove
				)
			: [];
		const removedStudents = studentDiff
			? await removeRecipients(
					locals.supabase,
					'worksheet_assignment_students',
					assignmentId,
					studentDiff.toRemove
				)
			: [];

		// Un ajout refusé remet ce qui a été retiré : la distribution ne reste jamais sans
		// destinataires (passage d'une classe à des élèves choisis qui échoue, par exemple)
		const restore = async (): Promise<void> => {
			if (removedClasses.length > 0) {
				const { error: restoreError } = await locals.supabase
					.from('worksheet_assignment_classes')
					.insert(removedClasses.map((class_id) => ({ assignment_id: assignmentId, class_id })));
				if (restoreError) logger.error('Classes non remises :', restoreError, assignmentId);
			}
			if (removedStudents.length > 0) {
				const { error: restoreError } = await locals.supabase
					.from('worksheet_assignment_students')
					.insert(
						removedStudents.map((student_id) => ({ assignment_id: assignmentId, student_id }))
					);
				if (restoreError) logger.error('Élèves non remis :', restoreError, assignmentId);
			}
		};

		// Ajouts : la base refuse une seconde classe ou un mélange classe + élèves → 400
		if (classDiff && classDiff.toAdd.length > 0) {
			const { error: insertError } = await locals.supabase
				.from('worksheet_assignment_classes')
				.insert(classDiff.toAdd.map((class_id) => ({ assignment_id: assignmentId, class_id })));
			if (insertError) {
				await restore();
				if (isClassOrStudentsViolation(insertError)) throw error(400, CLASS_OR_STUDENTS_MESSAGE);
				if (isOneClassViolation(insertError)) throw error(400, ONE_CLASS_MESSAGE);
				logger.error('Error adding class assignments:', insertError);
				throw error(500, 'Impossible de modifier les classes');
			}
		}
		if (studentDiff && studentDiff.toAdd.length > 0) {
			const { error: insertError } = await locals.supabase
				.from('worksheet_assignment_students')
				.insert(
					studentDiff.toAdd.map((student_id) => ({ assignment_id: assignmentId, student_id }))
				);
			if (insertError) {
				await restore();
				if (isClassOrStudentsViolation(insertError)) {
					throw error(400, CLASS_ASSIGNMENT_STUDENTS_MESSAGE);
				}
				logger.error('Error adding student assignments:', insertError);
				throw error(500, 'Impossible de modifier les élèves');
			}
		}

		// Update assignment fields (if any besides class/student changes)
		const hasFieldUpdates = Object.keys(updateData).length > 0;
		let updated = null;

		if (hasFieldUpdates) {
			const { data: updatedData, error: updateError } = await locals.supabase
				.from('worksheet_assignments')
				.update({
					...updateData,
					updated_at: new Date().toISOString()
				})
				.eq('id', assignmentId)
				.select()
				.single();

			// Version repassée en préparation entre la vérification et l'écriture (VF006)
			if (updateError?.code === 'VF006') {
				throw error(400, 'Cette version n’est plus prête : rechargez la page');
			}
			if (updateError) {
				logger.error('Error updating assignment:', updateError);
				throw error(500, 'Impossible de modifier l’affectation');
			}
			// La RLS refuse en silence : la ligne rendue doit porter le niveau écrit
			if (
				updateData.guidance_level !== undefined &&
				updatedData?.guidance_level !== updateData.guidance_level
			) {
				logger.error('Niveau de guidage non écrit :', assignmentId);
				throw error(500, 'Impossible de modifier l’affectation');
			}
			if (
				updateData.worksheet_version_id !== undefined &&
				updatedData?.worksheet_version_id !== updateData.worksheet_version_id
			) {
				logger.error('Version non écrite :', assignmentId);
				throw error(500, 'Impossible de modifier l’affectation');
			}
			if (
				updateData.worksheet_track_id !== undefined &&
				updatedData?.worksheet_track_id !== updateData.worksheet_track_id
			) {
				logger.error('Déclinaison non écrite :', assignmentId);
				throw error(500, 'Impossible de modifier l’affectation');
			}
			updated = updatedData;
		} else {
			// Just update timestamp if only class/student changes
			const { data: updatedData, error: updateError } = await locals.supabase
				.from('worksheet_assignments')
				.update({ updated_at: new Date().toISOString() })
				.eq('id', assignmentId)
				.select()
				.single();

			// Cette branche n'était atteignable pour aucune réaffectation de classes
			// tant que `class_id` garnissait `updateData`. Elle l'est désormais : un
			// PATCH ne portant que `class_ids` passe ici, et avaler l'erreur ferait
			// répondre 200 avec `assignment: null` à une réaffectation qui a échoué.
			if (updateError) {
				logger.error('Error updating assignment timestamp:', updateError);
				throw error(500, 'Impossible de modifier l’affectation');
			}
			updated = updatedData;
		}

		// Fetch complete assignment with relations for response
		const { data: fullAssignment, error: fullAssignmentError } = await locals.supabase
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
			.eq('id', assignmentId)
			.single();

		if (fullAssignmentError) {
			logger.error('Lecture impossible :', fullAssignmentError);
			throw error(500, 'Impossible de charger les données');
		}

		if (fullAssignment) {
			// Transform response
			const classes = (fullAssignment.worksheet_assignment_classes || [])
				.map((wac: { classes: { id: string; name: string } | null }) => wac.classes)
				.filter(Boolean);

			const assigned_students = (fullAssignment.worksheet_assignment_students || [])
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
			} = fullAssignment;

			return Response.json({
				success: true,
				message: 'Affectation mise à jour',
				assignment: {
					...rest,
					classes,
					assigned_students
				}
			});
		}

		return Response.json({
			success: true,
			message: 'Affectation mise à jour',
			assignment: updated
		});
	} catch (err) {
		logger.error('Error updating assignment:', err);

		// `error()` de SvelteKit lève un `HttpError`, qui n'étend PAS `Error` :
		// `err instanceof Error` y est faux, et tout 4xx délibéré ressortait en 500.
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Impossible de modifier l’affectation');
	}
};

// ============================================================================
// POST HANDLER - Actions (release/revoke corrections)
// ============================================================================

export const POST: RequestHandler = async ({ params, locals, request }) => {
	const { user } = await requireAuth(locals);

	const assignmentId = params.assignmentId;
	if (!assignmentId) {
		throw error(400, 'Identifiant d’affectation requis');
	}

	// Parse and validate action
	const body = await request.json().catch(() => null);
	const validation = actionSchema.safeParse(body);

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	return handleAction(assignmentId, validation.data.action, user.id, locals.supabase);
};

// ============================================================================
// DELETE HANDLER - Delete assignment
// ============================================================================

export const DELETE: RequestHandler = async ({ params, locals }) => {
	const { user, profile } = await requireAuth(locals);

	const assignmentId = params.assignmentId;
	if (!assignmentId) {
		throw error(400, 'Identifiant d’affectation requis');
	}

	try {
		// Verify user is the creator and assignment is draft
		const { data: assignment, error: fetchError } = await locals.supabase
			.from('worksheet_assignments')
			.select('id, created_by, status')
			.eq('id', assignmentId)
			.single();

		if (fetchError || !assignment) {
			throw error(404, 'Affectation introuvable');
		}

		if (assignment.created_by !== user.id) {
			if (profile.role !== 'admin') {
				throw error(403, 'Suppression de cette affectation non autorisée');
			}
		}

		if (assignment.status !== 'draft') {
			throw error(400, 'Seule une affectation en brouillon peut être supprimée');
		}

		// Delete assignment
		const { error: deleteError } = await locals.supabase
			.from('worksheet_assignments')
			.delete()
			.eq('id', assignmentId);

		if (deleteError) {
			throw error(500, 'Impossible de supprimer l’affectation');
		}

		return Response.json({
			success: true,
			message: 'Affectation supprimée'
		});
	} catch (err) {
		logger.error('Error deleting assignment:', err);

		// `error()` de SvelteKit lève un `HttpError`, qui n'étend PAS `Error` :
		// `err instanceof Error` y est faux, et tout 4xx délibéré ressortait en 500.
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Impossible de supprimer l’affectation');
	}
};

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

async function handleAction(
	assignmentId: string,
	action: string,
	userId: string,
	supabase: App.Locals['supabase']
) {
	switch (action) {
		case 'release_corrections': {
			const result = await releaseCorrections(supabase, assignmentId, userId);
			if (!result.success) {
				throw error(400, result.message);
			}
			return Response.json({
				success: true,
				message: result.message,
				affectedStudents: result.affectedStudents
			});
		}

		case 'revoke_corrections': {
			const result = await revokeCorrections(supabase, assignmentId, userId);
			if (!result.success) {
				throw error(400, result.message);
			}
			return Response.json({
				success: true,
				message: result.message
			});
		}

		default:
			throw error(400, 'Action non reconnue');
	}
}
