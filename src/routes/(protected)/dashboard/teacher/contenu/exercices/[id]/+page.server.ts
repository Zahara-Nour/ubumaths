import type { PageServerLoad } from './$types';
import { error, redirect } from '@sveltejs/kit';
import { getExercise } from '#lib/server/exercises.ts';
import {
	fetchVersion,
	listVersionsWithUsage,
	withVersionContent,
	worksheetVersionIdOf
} from '#lib/server/exercise-versions.ts';
import { pickEditedVersion, requestedVersionNumber } from '#lib/exercises/edited-version.ts';
import { WORKSHEET_RETURN_PARAM } from '#lib/worksheets/exercise-edit-link.ts';
import { z } from 'zod';
import { getProgrammeTreeKeeping, loadNodesWithAncestors } from '#lib/server/programme-tree.ts';
import {
	filterTreePoints,
	taggableNodeIds,
	type ProgrammeBranch
} from '#lib/utils/programme-tree.ts';
import { loadActiveNodes } from '#lib/server/classification-nodes.ts';
import { listExerciseNotions } from '#lib/server/exercise-notions.ts';
import { listExerciseThemeIds, loadThemeCatalog } from '#lib/server/exercise-themes.ts';
import { fetchOffProgrammeNote } from '#lib/server/exercise-off-programme.ts';
import { listExamPapers, listSourceTypes } from '#lib/server/exam-papers.ts';
import { GEOMETRY_BRANCH_NAME, nodesUnderBranch, proposeThemes } from '#lib/exercises/themes.ts';
import type { ExerciseNotionView } from '#lib/types/exercise-notion-view.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { GRADE_CODES, type GradeCode } from '#lib/types/grades.ts';

const logger = createServerLogger(
	'(protected)/dashboard/teacher/contenu/exercices/[id]/+page.server'
);

/**
 * Niveaux dont on montre les points (ADR 0058) : ceux des points que l'exercice
 * peut prendre (posés sur ses nœuds ou leur notion), puis ceux de ses points déjà
 * tagués (un nœud retiré de l'exercice laisse ses tags, qu'il faut pouvoir
 * retirer). Plus d'après les niveaux cochés : le niveau se calcule depuis les points.
 */
async function gradesToShow(
	supabase: App.Locals['supabase'],
	allowedNodeIds: string[],
	taggedPointIds: string[]
): Promise<GradeCode[]> {
	const [byNode, byTag] = await Promise.all([
		allowedNodeIds.length === 0
			? { data: [], error: null }
			: supabase
					.from('curriculum_points')
					.select('grade')
					.in('node_id', allowedNodeIds)
					.not('grade', 'is', null),
		taggedPointIds.length === 0
			? { data: [], error: null }
			: supabase.from('curriculum_points').select('grade').in('id', taggedPointIds)
	]);
	const pointsError = byNode.error ?? byTag.error;
	if (pointsError) {
		logger.error('Lecture impossible :', pointsError);
		throw error(500, 'Impossible de charger les données');
	}
	const found = new Set([...(byNode.data ?? []), ...(byTag.data ?? [])].map((p) => p.grade));
	return GRADE_CODES.filter((g) => found.has(g));
}

const worksheetIdSchema = z.string().uuid();

/** Les versions de l'exercice et celle que la page ouvre, avec son contenu. */
async function loadEditedVersion<E extends { id: string }>(
	supabase: App.Locals['supabase'],
	exercise: E,
	searchParams: URLSearchParams
) {
	try {
		const versions = await listVersionsWithUsage(supabase, exercise.id);
		const worksheet = worksheetIdSchema.safeParse(searchParams.get(WORKSHEET_RETURN_PARAM));
		const worksheetVersionId = worksheet.success
			? await worksheetVersionIdOf(supabase, worksheet.data, exercise.id)
			: null;
		const edited = pickEditedVersion(versions, {
			number: requestedVersionNumber(searchParams),
			worksheetVersionId
		});
		if (!edited) throw new Error(`Exercice ${exercise.id} sans version`);
		const content = await fetchVersion(supabase, exercise.id, edited.id);
		if (!content) throw new Error(`Version ${edited.id} illisible`);
		return { versions, edited, exercise: withVersionContent(exercise, content) };
	} catch (e) {
		logger.error('Versions illisibles :', e);
		throw error(500, 'Impossible de charger les versions');
	}
}

/**
 * Load exercise for editing and view assignments
 */
export const load: PageServerLoad = async ({ locals, params, fetch, url }) => {
	const { user } = await locals.safeGetSession();
	if (!user) {
		throw redirect(303, '/auth/login');
	}

	const { id } = params;

	// Fetch exercise
	const result = await getExercise(locals.supabase, id);

	if (result.error || !result.data) {
		logger.error('Error fetching exercise:', result.error);
		throw error(404, 'Exercice non trouvé');
	}

	// Check ownership
	if (result.data.created_by !== user.id) {
		throw error(403, 'Modification de cet exercice non autorisée');
	}

	// Version ouverte (ADR 0044) : `?version=`, sinon celle de la fiche d'où l'on vient, sinon la
	// plus récente. Son contenu remplace celui de la plus récente, lu par `getExercise`.
	const { versions, edited, exercise } = await loadEditedVersion(
		locals.supabase,
		result.data,
		url.searchParams
	);

	// Fetch assignments count via API
	const assignmentsResponse = await fetch(`/api/exercises/${id}/assign`);
	let assignmentCount = 0;
	if (assignmentsResponse.ok) {
		const assignments = await assignmentsResponse.json();
		assignmentCount = assignments.length;
	}

	const { data: tagRows, error: tagRowsError } = await locals.supabase
		.from('exercise_curriculum_points')
		.select('point_id')
		.eq('exercise_id', id);

	if (tagRowsError) {
		logger.error('Lecture impossible :', tagRowsError);
		throw error(500, 'Impossible de charger les données');
	}
	const taggedPointIds = (tagRows ?? []).map((r) => r.point_id);

	// Illisible → erreur : enregistrer la page avec une note vide l'effacerait
	const offProgrammeNote = await fetchOffProgrammeNote(locals.supabase, id).catch((e: unknown) => {
		logger.error('Lecture impossible :', e);
		throw error(500, 'Impossible de charger les données');
	});

	// Rangement de l'exercice (D41) : ses notions, principale d'abord, et l'arbre
	// pour en ajouter. La base n'accepte que les points posés sur l'un de ses
	// nœuds ou sur leur notion (règle 1) ; non rangé, il n'en reçoit aucun.
	// Thèmes (ADR 0058) : ceux choisis, et ceux que ses nœuds proposent.
	let placements: Awaited<ReturnType<typeof listExerciseNotions>>;
	let activeNodes: Awaited<ReturnType<typeof loadActiveNodes>>;
	let themeCatalog: Awaited<ReturnType<typeof loadThemeCatalog>>;
	let themeIds: string[];
	let examPapers: Awaited<ReturnType<typeof listExamPapers>>;
	let sourceTypes: Awaited<ReturnType<typeof listSourceTypes>>;
	try {
		[placements, activeNodes, themeCatalog, themeIds, examPapers, sourceTypes] = await Promise.all([
			listExerciseNotions(locals.supabase, id),
			loadActiveNodes(locals.supabase),
			loadThemeCatalog(locals.supabase),
			listExerciseThemeIds(locals.supabase, id),
			// Sujets d'examen (ADR 0058) : la source de l'exercice se choisit parmi eux
			listExamPapers(locals.supabase),
			listSourceTypes(locals.supabase)
		]);
	} catch (e) {
		logger.error('Lecture impossible :', e);
		throw error(500, 'Impossible de charger les données');
	}
	const placementIds = placements.map((r) => r.node_id);
	const themeProposals = proposeThemes(
		placementIds,
		themeCatalog,
		nodesUnderBranch(activeNodes, GEOMETRY_BRANCH_NAME)
	);
	const exerciseUnranked = placementIds.length === 0;
	// Noms lus avec les ancêtres : une notion archivée garde son nom (on peut la retirer).
	const placementNodes = await loadNodesWithAncestors(locals.supabase, placementIds);
	const placementNodesById = new Map(placementNodes.map((n) => [n.id, n]));
	const notions: ExerciseNotionView[] = placements.map((p) => {
		const node = placementNodesById.get(p.node_id);
		const parent = node?.parent_id ? placementNodesById.get(node.parent_id) : undefined;
		const name = node?.name ?? 'Notion inconnue';
		return {
			node_id: p.node_id,
			is_primary: p.is_primary,
			label: node?.kind === 'subnotion' && parent ? `${parent.name} › ${name}` : name
		};
	});

	// Arbre du programme de chaque niveau de l'exercice, réduit aux points qu'il
	// peut prendre ; un archivé déjà tagué reste visible pour pouvoir le retirer.
	const curriculumByGrade: { grade: string; tree: ProgrammeBranch[] }[] = [];
	if (!exerciseUnranked) {
		const allowed = taggableNodeIds(placementNodes.filter((n) => placementIds.includes(n.id)));
		const grades = await gradesToShow(locals.supabase, [...allowed], taggedPointIds);
		const tagged = new Set(taggedPointIds);
		// Un arbre par niveau, lus ensemble (jusqu'à 9 niveaux pour un nœud large)
		const trees = await Promise.all(
			grades.map((g) => getProgrammeTreeKeeping(locals.supabase, g, taggedPointIds))
		);
		grades.forEach((g, i) => {
			const tree = filterTreePoints(trees[i], (p) => allowed.has(p.node_id) || tagged.has(p.id));
			if (tree.length > 0) curriculumByGrade.push({ grade: g, tree });
		});
	}

	return {
		exercise,
		versions,
		editedVersionId: edited.id,
		assignmentCount,
		curriculumByGrade,
		exerciseUnranked,
		taggedPointIds,
		offProgrammeNote,
		notions,
		nodes: activeNodes,
		themeGroups: themeCatalog.groups,
		themes: themeCatalog.themes,
		themeIds,
		themeProposals,
		examPapers,
		sourceTypes
	};
};
