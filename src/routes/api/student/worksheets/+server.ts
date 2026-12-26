/**
 * GET /api/student/worksheets
 * ============================
 *
 * Returns the list of worksheet assignments available to the logged-in student.
 * Includes both class-based assignments and individual assignments.
 *
 * AUTH: Student only
 *
 * QUERY PARAMS:
 * - class_id (optional): Filter by class UUID
 * - page (default 1): Page number (1-1000)
 * - limit (default 50, max 100): Items per page
 *
 * RESPONSE:
 * {
 *   worksheets: StudentWorksheetListItem[],
 *   pagination: { page, limit, total, totalPages }
 * }
 *
 * SECURITY:
 * - RLS policies ensure students only see active assignments they have access to
 * - Assignments must have status='active' and available_from <= NOW()
 * - Access via class membership or individual assignment
 */

import {
	fetchAssignmentsWithCorrections,
	type ListedLine
} from '#lib/server/worksheets/correction-visibility.ts';
import { fetchStudentAssignmentViews } from '#lib/server/worksheets/student-assignment-view.ts';
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	validateStudentWorksheetsQuery,
	studentWorksheetsListResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { fetchClassesByAssignment } from '#lib/server/worksheets/assignment-classes.ts';
import type { StudentWorksheetListItem } from '#lib/types/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/student/worksheets/+server');

export const GET: RequestHandler = async ({ locals, url }) => {
	// Auth check: Must be a student
	await requireRole(locals, 'student');

	// Validate query parameters
	const queryValidation = validateStudentWorksheetsQuery(url.searchParams);
	if (!queryValidation.success) {
		const errorMsg = queryValidation.error.issues
			.map((e) => `${e.path.join('.')}: ${e.message}`)
			.join('; ');
		throw error(400, `Parametres invalides: ${errorMsg}`);
	}

	const { page, limit, class_id, chapter_id } = queryValidation.data;

	try {
		// Build the base query for assignments accessible to this student
		// Note: RLS policies handle the access control, but we add explicit filters
		// for clarity and defense-in-depth
		let query = locals.supabase
			.from('worksheet_assignments')
			.select(
				`
				id,
				worksheet_id,
				available_from,
				closes_at,
				status,
				show_corrections,
				correction_release_mode,
				correction_release_at,
				worksheets!inner (
					id,
					title,
					type
				)
			`,
				{ count: 'exact' }
			)
			.eq('status', 'active')
			// `now` évalué par Postgres (même horloge que la RLS) : une heure de Node
			// en retard cachait la fiche tout juste distribuée.
			.or('available_from.is.null,available_from.lte.now');

		// Restriction à une classe : la JONCTION, pas la colonne historique.
		//
		// `worksheet_assignments.class_id` ne porte que la PREMIÈRE classe de
		// l'affectation. Filtrer dessus renvoyait une liste VIDE à l'élève d'une
		// seconde classe — et la page « Mon cours » d'un chapitre, qui appelle cet
		// endpoint avec `?class_id=`, lui annonçait qu'aucune fiche n'existait.
		if (class_id) {
			const { data: links, error: linksError } = await locals.supabase
				.from('worksheet_assignment_classes')
				.select('assignment_id')
				.eq('class_id', class_id);

			// Ce filtre borne la liste. Vidé par une panne, il affiche un écran vide
			// qui accuse la base plutôt que la lecture.
			if (linksError) {
				logger.error('[API] Classes des affectations illisibles :', linksError);
				throw error(500, 'Erreur lors de la recuperation des fiches');
			}

			query = query.in(
				'id',
				(links ?? []).map((l) => l.assignment_id)
			);
		}

		// Restriction à un chapitre de « Mon cours ».
		//
		// La jonction est lue avec les droits de l'ÉLÈVE, et sa policy exige
		// `student_has_worksheet_access` : une fiche que le professeur a rangée
		// dans le chapitre sans encore la distribuer n'en ressort pas. Le filtre
		// est donc l'intersection « rangée ici » ∩ « distribuée à moi », sans que
		// cette route ait à la calculer.
		if (chapter_id) {
			const { data: liens, error: liensError } = await locals.supabase
				.from('chapter_worksheets')
				.select('worksheet_id')
				.eq('chapter_id', chapter_id);

			// Ce filtre borne la liste. Vidé par une panne, il afficherait un écran
			// vide qui accuse le chapitre plutôt que la lecture.
			if (liensError) {
				logger.error('[API] Fiches du chapitre illisibles :', liensError);
				throw error(500, 'Erreur lors de la recuperation des fiches');
			}

			query = query.in(
				'worksheet_id',
				(liens ?? []).map((l) => l.worksheet_id)
			);
		}

		// Apply pagination
		const from = (page - 1) * limit;
		const to = from + limit - 1;
		query = query.range(from, to).order('available_from', { ascending: false, nullsFirst: false });

		const { data: assignments, error: dbError, count } = await query;

		if (dbError) {
			logger.error('[API] Error fetching student worksheets:', dbError);
			throw error(500, 'Erreur lors de la recuperation des fiches');
		}

		// Helper to extract first element from join result (can be array or object)
		const getFirstOrSelf = <T>(val: T | T[]): T => (Array.isArray(val) ? val[0] : val);

		// La classe rapportée à l'élève est la SIENNE. La RLS ne lui montre de la
		// jonction que les lignes de ses propres classes : lui afficher le nom
		// tiré de la colonne historique désignait une classe dont il pouvait
		// parfaitement ne pas être membre.
		const classesByAssignment = await fetchClassesByAssignment(
			locals.supabase,
			(assignments ?? []).map((a) => a.id)
		);

		// Nombre d'exercices de la version que l'élève lit par chaque affectation (ADR 0050) : un
		// ancien membre garde celle du jour de son départ (Q30)
		const views = await fetchStudentAssignmentViews(
			locals.supabase,
			(assignments ?? []).map((a) => a.id)
		);
		const versionIds = [...new Set([...views.values()].map((v) => v.worksheet_version_id))];

		const linesByVersion = new Map<string, ListedLine[]>();

		if (versionIds.length > 0) {
			const { data: versionLines, error: versionLinesError } = await locals.supabase
				.from('worksheet_exercises')
				.select('id, worksheet_version_id, correction_visible')
				.in('worksheet_version_id', versionIds);

			// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
			// laisse une trace.
			if (versionLinesError) {
				logger.error('Enrichissement illisible :', versionLinesError);
			}

			for (const line of versionLines ?? []) {
				const lines = linesByVersion.get(line.worksheet_version_id) ?? [];
				lines.push(line);
				linesByVersion.set(line.worksheet_version_id, lines);
			}
		}

		const linesOf = (assignmentId: string): ListedLine[] =>
			linesByVersion.get(views.get(assignmentId)?.worksheet_version_id ?? '') ?? [];

		const withCorrections = await fetchAssignmentsWithCorrections(
			locals.supabase,
			assignments ?? [],
			linesOf
		);

		// Transform to response format
		const worksheets: StudentWorksheetListItem[] = (assignments ?? []).map((assignment) => {
			const worksheet = getFirstOrSelf(
				assignment.worksheets as unknown as { id: string; title: string; type: string }
			);
			const studentClass = classesByAssignment.get(assignment.id)?.[0] ?? null;

			return {
				assignment_id: assignment.id,
				worksheet_id: worksheet.id,
				title: worksheet.title,
				type: worksheet.type as StudentWorksheetListItem['type'],
				class_id: studentClass?.id ?? null,
				class_name: studentClass?.name || null,
				available_from: assignment.available_from,
				closes_at: assignment.closes_at,
				show_corrections: withCorrections.has(assignment.id),
				exercise_count: linesOf(assignment.id).length
			};
		});

		const total = count ?? 0;
		const totalPages = Math.ceil(total / limit);

		// Validate response
		const validated = validateJsonResponse(
			studentWorksheetsListResponseSchema,
			{
				worksheets,
				pagination: {
					page,
					limit,
					total,
					totalPages
				}
			},
			'GET /api/student/worksheets'
		);

		return Response.json(validated);
	} catch (err) {
		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error('[API] Unexpected error in GET /api/student/worksheets:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};
