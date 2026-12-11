/**
 * Groupes d'une distribution de fiche (ADR 0054, points 6 à 9)
 * ============================================================
 *
 * Une distribution qui vise une classe peut être différenciée : les groupes de la classe y sont
 * RECOPIÉS à la demande (le formulaire les lit, le prof les ajuste), puis vivent dans cette
 * distribution seulement. Chaque groupe a sa déclinaison et son niveau de guidage ; les élèves
 * sans groupe forment le reste de la classe (réglage de la distribution).
 *
 * Les règles (déclinaison de la fiche, classe seulement, 12 groupes, élèves actifs de la classe,
 * un groupe par élève, noms uniques) sont tenues en base (`set_worksheet_assignment_groups`,
 * migration `20261211125342`) ; ce module valide les entrées, traduit les refus, et demande une
 * confirmation quand des élèves qui ont commencé changent de déclinaison (Q4).
 *
 * ⚠️ Le nom d'un groupe n'est jamais rendu à un élève : ce module ne sert que des écrans de prof.
 *
 * @module server/worksheets/assignment-groups
 */

import { z } from 'zod';
import { guidanceLevelSchema } from '#lib/server/validation/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Un groupe de la distribution, tel que l'éditent le formulaire et l'API */
export interface AssignmentGroup {
	name: string;
	worksheet_track_id: string;
	guidance_level: z.infer<typeof guidanceLevelSchema>;
	student_ids: string[];
}

/** Un groupe lu en base : avec son identifiant (écrans du prof : aperçu, impression, avancement) */
export interface StoredAssignmentGroup extends AssignmentGroup {
	id: string;
}

/** Verdict d'une écriture des groupes */
export type AssignmentGroupsWriteResult =
	| { ok: true }
	/** Des élèves qui ont commencé changent de déclinaison : à confirmer (Q4) */
	| { ok: false; status: 409; startedCount: number; message: string }
	| { ok: false; status: number; message: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Longueur maximale d'un nom de groupe (même borne que la base) */
export const ASSIGNMENT_GROUP_NAME_MAX = 40;

/** Nombre maximal de groupes par distribution (même borne que la base) */
export const ASSIGNMENT_GROUPS_MAX = 12;

/** Nombre maximal d'élèves par groupe (même borne que la base) */
const STUDENTS_PER_GROUP_MAX = 200;

/** Refus de la base, traduits */
const DB_MESSAGES: Record<string, { status: number; message: string }> = {
	WG001: { status: 400, message: 'Cette déclinaison n’est pas une déclinaison de la fiche.' },
	WG002: {
		status: 400,
		message: 'Seule une distribution à une classe se différencie par groupes.'
	},
	WG003: {
		status: 400,
		message: `Une distribution a ${ASSIGNMENT_GROUPS_MAX} groupes au plus.`
	},
	WG004: { status: 400, message: 'Seuls les élèves de la classe peuvent entrer dans un groupe.' },
	WG005: { status: 404, message: 'Distribution introuvable.' },
	WG006: { status: 400, message: 'Trop d’élèves dans un groupe.' },
	'23505': {
		status: 400,
		message: 'Deux groupes portent le même nom, ou un élève est dans deux groupes.'
	},
	'23514': {
		status: 400,
		message: `Le nom d’un groupe compte de 1 à ${ASSIGNMENT_GROUP_NAME_MAX} caractères.`
	}
};

const logger = createServerLogger('server/worksheets/assignment-groups');

// ============================================================================
// SCHEMAS
// ============================================================================

const groupSchema = z.object({
	name: z
		.string()
		.trim()
		.min(1, 'Le nom du groupe est vide.')
		.max(
			ASSIGNMENT_GROUP_NAME_MAX,
			`Le nom d’un groupe compte ${ASSIGNMENT_GROUP_NAME_MAX} caractères au plus.`
		),
	worksheet_track_id: z.string().uuid('UUID invalide'),
	guidance_level: guidanceLevelSchema,
	student_ids: z
		.array(z.string().uuid('UUID invalide'))
		.max(STUDENTS_PER_GROUP_MAX, 'Trop d’élèves dans un groupe.')
});

/** Les groupes d'une distribution : noms distincts (casse ignorée), un groupe par élève */
export const assignmentGroupsSchema = z
	.array(groupSchema)
	.max(ASSIGNMENT_GROUPS_MAX, `Une distribution a ${ASSIGNMENT_GROUPS_MAX} groupes au plus.`)
	.refine(
		(groups) => new Set(groups.map((g) => g.name.toLowerCase())).size === groups.length,
		'Deux groupes portent le même nom.'
	)
	.refine((groups) => {
		const ids = groups.flatMap((g) => g.student_ids);
		return new Set(ids).size === ids.length;
	}, 'Un élève est dans deux groupes.');

/**
 * Corps du PUT : les groupes, et la confirmation quand des élèves ont commencé. `dry_run` : vérifier
 * seulement (rien n'est écrit), avant d'enregistrer le reste du formulaire ; `rest_track_id` : la
 * déclinaison du reste de la classe APRÈS l'enregistrement, si le formulaire la change aussi.
 */
export const putAssignmentGroupsSchema = z.object({
	groups: assignmentGroupsSchema,
	confirm: z.boolean().optional().default(false),
	dry_run: z.boolean().optional().default(false),
	rest_track_id: z.string().uuid('UUID invalide').optional()
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/** « 1 élève a commencé », « 3 élèves ont commencé » ; suite de la phrase de confirmation (Q4) */
export function startedMessage(count: number): string {
	const who = count > 1 ? `${count} élèves ont commencé` : '1 élève a commencé';
	return `${who} ; les exercices absents de leur nouvelle fiche disparaîtront pour eux.`;
}

/** Les groupes de la distribution, dans leur ordre. Lecture en échec : exception (500) */
export async function readAssignmentGroups(
	supabase: Sb,
	assignmentId: string
): Promise<StoredAssignmentGroup[]> {
	const [groupsResult, membersResult] = await Promise.all([
		supabase
			.from('worksheet_assignment_groups')
			.select('id, name, worksheet_track_id, guidance_level, position')
			.eq('assignment_id', assignmentId)
			.order('position'),
		supabase
			.from('worksheet_assignment_group_members')
			.select('group_id, student_id')
			.eq('assignment_id', assignmentId)
	]);
	const failure = groupsResult.error ?? membersResult.error;
	if (failure) {
		logger.error('Groupes de la distribution illisibles :', failure);
		throw new Error(`Groupes illisibles : ${failure.message}`);
	}
	const membersOf = new Map<string, string[]>();
	for (const m of membersResult.data ?? []) {
		membersOf.set(m.group_id, [...(membersOf.get(m.group_id) ?? []), m.student_id]);
	}
	return (groupsResult.data ?? []).map((g) => ({
		id: g.id,
		name: g.name,
		worksheet_track_id: g.worksheet_track_id,
		guidance_level: guidanceLevelSchema.catch('guided').parse(g.guidance_level),
		student_ids: membersOf.get(g.id) ?? []
	}));
}

/** Le groupe de l'élève dans la distribution ; `null` : il est dans le reste de la classe */
export function groupOfStudent<G extends AssignmentGroup>(
	groups: readonly G[],
	studentId: string
): G | null {
	return groups.find((g) => g.student_ids.includes(studentId)) ?? null;
}

/**
 * Le groupe demandé par l'écran du prof : `null` sans identifiant (reste de la classe),
 * `undefined` s'il n'est pas un groupe de la distribution (l'appelant refuse en 400).
 */
export function findGroup<G extends StoredAssignmentGroup>(
	groups: readonly G[],
	groupId: string | undefined
): G | null | undefined {
	if (groupId === undefined) return null;
	return groups.find((g) => g.id === groupId);
}

/**
 * La distribution vue depuis un groupe : sa déclinaison et son guidage remplacent ceux de la
 * distribution (la règle de `student_assignment_view`, côté prof). Sans groupe : la distribution.
 */
export function withGroupSetting<
	A extends { worksheet_track_id: string; guidance_level: string | null }
>(assignment: A, group: AssignmentGroup | null): A {
	if (!group) return assignment;
	return {
		...assignment,
		worksheet_track_id: group.worksheet_track_id,
		guidance_level: group.guidance_level
	};
}

/**
 * Les élèves dont la déclinaison change quand les groupes `before` deviennent `after` : un élève
 * sans groupe lit la déclinaison du reste de la classe (`restBefore`, puis `restAfter` si le même
 * enregistrement la change). Le guidage ne compte pas : il ne retire aucun exercice. Un élève du
 * reste dans les deux états change avec la déclinaison du reste : c'est la confirmation de
 * déclinaison du formulaire qui le couvre, pas celle-ci.
 */
export function studentsChangingTrack(
	before: readonly AssignmentGroup[],
	after: readonly AssignmentGroup[],
	restBefore: string,
	restAfter: string = restBefore
): string[] {
	const trackOf = (groups: readonly AssignmentGroup[]): Map<string, string> =>
		new Map(groups.flatMap((g) => g.student_ids.map((id) => [id, g.worksheet_track_id])));
	const old = trackOf(before);
	const next = trackOf(after);
	const concerned = new Set([...old.keys(), ...next.keys()]);
	return [...concerned].filter((id) => (old.get(id) ?? restBefore) !== (next.get(id) ?? restAfter));
}

/**
 * Parmi ces élèves, ceux qui ont commencé la fiche : une auto-évaluation (autre que « pas
 * travaillé ») sur un exercice de la version distribuée. Approché : un même exercice évalué dans
 * une autre fiche compte aussi (une confirmation de trop, jamais une de moins). Lecture en échec : exception (mieux vaut un 500 qu'un changement sans
 * confirmation).
 */
async function countStarted(
	supabase: Sb,
	versionId: string,
	studentIds: readonly string[]
): Promise<number> {
	if (studentIds.length === 0) return 0;
	const { data: lines, error: linesError } = await supabase
		.from('worksheet_exercises')
		.select('exercise_id')
		.eq('worksheet_version_id', versionId);
	if (linesError) throw new Error(`Exercices illisibles : ${linesError.message}`);
	const exerciseIds = [...new Set((lines ?? []).map((l) => l.exercise_id))];
	if (exerciseIds.length === 0) return 0;
	const { data: mastery, error: masteryError } = await supabase
		.from('student_exercise_mastery')
		.select('student_id')
		.in('student_id', [...studentIds])
		.in('exercise_id', exerciseIds)
		.neq('status', 'not_worked');
	if (masteryError) throw new Error(`Travail des élèves illisible : ${masteryError.message}`);
	return new Set((mastery ?? []).map((m) => m.student_id)).size;
}

/**
 * Remplace les groupes de la distribution (tout ou rien). Sans `confirm`, refuse en 409 si des
 * élèves qui ont commencé changent de déclinaison (Q4). `dryRun` : vérifie seulement, n'écrit rien.
 * `restTrackAfter` : déclinaison du reste de la classe après l'enregistrement en cours.
 * `assignment` : la distribution déjà lue et autorisée par l'appelant.
 */
export async function writeAssignmentGroups(
	supabase: Sb,
	assignment: { id: string; worksheet_version_id: string; worksheet_track_id: string },
	groups: readonly AssignmentGroup[],
	options: { confirm: boolean; dryRun?: boolean; restTrackAfter?: string }
): Promise<AssignmentGroupsWriteResult> {
	if (!options.confirm) {
		const before = await readAssignmentGroups(supabase, assignment.id);
		const changing = studentsChangingTrack(
			before,
			groups,
			assignment.worksheet_track_id,
			options.restTrackAfter ?? assignment.worksheet_track_id
		);
		const started = await countStarted(supabase, assignment.worksheet_version_id, changing);
		if (started > 0) {
			return {
				ok: false,
				status: 409,
				startedCount: started,
				message: startedMessage(started)
			};
		}
	}

	if (options.dryRun) return { ok: true };

	const { error } = await supabase.rpc('set_worksheet_assignment_groups', {
		p_assignment_id: assignment.id,
		p_groups: groups.map((g) => ({
			name: g.name,
			worksheet_track_id: g.worksheet_track_id,
			guidance_level: g.guidance_level,
			student_ids: g.student_ids
		}))
	});
	if (error) {
		const known = error.code ? DB_MESSAGES[error.code] : undefined;
		if (known) return { ok: false, ...known };
		logger.error('Groupes non écrits :', error, assignment.id);
		return { ok: false, status: 500, message: 'Impossible d’enregistrer les groupes.' };
	}
	return { ok: true };
}
