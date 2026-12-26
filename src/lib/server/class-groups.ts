/**
 * Groupes d'élèves d'une classe (ADR 0054, points 1 à 3)
 * ======================================================
 *
 * Lecture et écriture des groupes de référence d'une classe, pour la carte « Groupes » de la page
 * « Classes ». Les règles (nom, 12 groupes, un groupe par élève, élèves actifs) sont tenues en
 * base (migration `20261211115426_groupes_de_la_classe.sql`) ; ce module valide les entrées et
 * traduit les refus de la base en messages lisibles.
 *
 * ⚠️ La RLS échoue en silence : chaque mise à jour ou suppression relit les lignes touchées.
 * ⚠️ Le nom d'un groupe n'est jamais rendu à un élève : ce module ne sert que des écrans de prof.
 *
 * @module server/class-groups
 */

import { z } from 'zod';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Un groupe de la classe, tel que l'affiche la carte « Groupes » */
export interface ClassGroup {
	id: string;
	name: string;
	studentIds: string[];
}

/** Élève qui a changé de groupe, et le nom du groupe qu'il quitte */
export interface MovedStudent {
	studentId: string;
	previousGroupName: string;
}

/** Verdict d'une écriture : succès, ou statut HTTP et message pour `fail()` */
export type GroupWriteResult<T = Record<string, never>> =
	{ ok: true; data: T } | { ok: false; status: number; message: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Longueur maximale d'un nom de groupe (même borne que la base) */
export const GROUP_NAME_MAX = 40;

/** Nombre maximal de groupes par classe (même borne que la base) */
export const GROUPS_PER_CLASS_MAX = 12;

/** Nombre maximal d'élèves envoyés en un geste (même borne que la base) */
const STUDENTS_PER_CALL_MAX = 200;

/** Refus de la base, traduits */
const DB_MESSAGES: Record<string, { status: number; message: string }> = {
	GR001: { status: 400, message: `Une classe a ${GROUPS_PER_CLASS_MAX} groupes au plus.` },
	GR002: { status: 400, message: 'Seuls les élèves de la classe peuvent entrer dans un groupe.' },
	GR003: { status: 404, message: 'Groupe introuvable.' },
	GR004: { status: 400, message: 'Trop d’élèves envoyés en une fois.' },
	'23505': { status: 400, message: 'Un groupe de ce nom existe déjà dans la classe.' },
	'23514': {
		status: 400,
		message: `Le nom d’un groupe compte de 1 à ${GROUP_NAME_MAX} caractères.`
	}
};

const logger = createServerLogger('server/class-groups');

// ============================================================================
// SCHEMAS
// ============================================================================

const groupName = z
	.string()
	.trim()
	.min(1, 'Le nom du groupe est vide.')
	.max(GROUP_NAME_MAX, `Le nom d’un groupe compte ${GROUP_NAME_MAX} caractères au plus.`);

export const createGroupSchema = z.object({
	classId: z.string().uuid('UUID invalide'),
	name: groupName
});

export const renameGroupSchema = z.object({
	groupId: z.string().uuid('UUID invalide'),
	name: groupName
});

export const deleteGroupSchema = z.object({
	groupId: z.string().uuid('UUID invalide')
});

/** Les élèves arrivent en une chaîne « id,id,id » (FormData à plat), vide = groupe vidé */
export const setGroupMembersSchema = z.object({
	groupId: z.string().uuid('UUID invalide'),
	studentIds: z
		.string()
		.max(STUDENTS_PER_CALL_MAX * 37)
		.transform((value) =>
			value
				.split(',')
				.map((id) => id.trim())
				.filter((id) => id.length > 0)
		)
		.pipe(z.array(z.string().uuid('UUID invalide')).max(STUDENTS_PER_CALL_MAX))
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Traduit un refus de la base en verdict d'action.
 */
function refusal(
	context: string,
	error: { code?: string; message: string }
): GroupWriteResult<never> {
	const known = error.code ? DB_MESSAGES[error.code] : undefined;
	if (known) return { ok: false, ...known };
	logger.error(`[${context}]`, error);
	return { ok: false, status: 500, message: 'Erreur lors de l’enregistrement du groupe.' };
}

/**
 * Groupes des classes données, rangés par nom, avec leurs élèves.
 *
 * @returns classe → groupes (une classe sans groupe a une liste vide)
 */
export async function loadClassGroups(
	supabase: SupabaseClient<Database>,
	classIds: string[]
): Promise<Record<string, ClassGroup[]>> {
	const byClass: Record<string, ClassGroup[]> = Object.fromEntries(classIds.map((id) => [id, []]));
	if (classIds.length === 0) return byClass;

	const [groupsResult, membersResult, activeResult] = await Promise.all([
		supabase.from('class_groups').select('id, class_id, name').in('class_id', classIds),
		supabase
			.from('class_group_members')
			.select('group_id, class_id, student_id')
			.in('class_id', classIds),
		supabase
			.from('class_members')
			.select('class_id, student_id')
			.in('class_id', classIds)
			.eq('status', 'active')
	]);
	if (groupsResult.error) throw groupsResult.error;
	if (membersResult.error) throw membersResult.error;
	if (activeResult.error) throw activeResult.error;

	// Seuls les élèves ACTIFS de la classe comptent. Un départ concurrent d'un ajout au groupe peut
	// laisser une ligne d'un élève parti (revue du 2026-12-11) : rendue à la carte, elle serait
	// renvoyée à chaque enregistrement et ferait refuser tout le groupe (GR002). Écartée ici, elle
	// disparaît au prochain enregistrement du groupe.
	const active = new Set((activeResult.data ?? []).map((m) => `${m.class_id}:${m.student_id}`));
	const studentsByGroup = new Map<string, string[]>();
	for (const member of membersResult.data ?? []) {
		if (!active.has(`${member.class_id}:${member.student_id}`)) continue;
		const list = studentsByGroup.get(member.group_id) ?? [];
		list.push(member.student_id);
		studentsByGroup.set(member.group_id, list);
	}

	for (const group of groupsResult.data ?? []) {
		byClass[group.class_id]?.push({
			id: group.id,
			name: group.name,
			studentIds: studentsByGroup.get(group.id) ?? []
		});
	}
	for (const groups of Object.values(byClass)) {
		groups.sort((a, b) => a.name.localeCompare(b.name, 'fr'));
	}
	return byClass;
}

/**
 * Crée un groupe vide dans une classe.
 */
export async function createClassGroup(
	supabase: SupabaseClient<Database>,
	input: z.infer<typeof createGroupSchema>
): Promise<GroupWriteResult<{ groupId: string }>> {
	const { data, error } = await supabase
		.from('class_groups')
		.insert({ class_id: input.classId, name: input.name })
		.select('id');
	if (error) return refusal('createClassGroup', error);
	if (!data || data.length === 0) {
		return { ok: false, status: 404, message: 'Classe introuvable : groupe non créé.' };
	}
	return { ok: true, data: { groupId: data[0].id } };
}

/**
 * Renomme un groupe.
 */
export async function renameClassGroup(
	supabase: SupabaseClient<Database>,
	input: z.infer<typeof renameGroupSchema>
): Promise<GroupWriteResult> {
	const { data, error } = await supabase
		.from('class_groups')
		.update({ name: input.name })
		.eq('id', input.groupId)
		.select('id');
	if (error) return refusal('renameClassGroup', error);
	if (!data || data.length === 0) {
		return { ok: false, status: 404, message: 'Groupe introuvable : nom inchangé.' };
	}
	return { ok: true, data: {} };
}

/**
 * Supprime un groupe ; ses élèves rejoignent « le reste de la classe ». Les distributions déjà
 * créées ne bougent pas (elles recopient les groupes, ADR 0054 point 6).
 */
export async function deleteClassGroup(
	supabase: SupabaseClient<Database>,
	input: z.infer<typeof deleteGroupSchema>
): Promise<GroupWriteResult> {
	const { data, error } = await supabase
		.from('class_groups')
		.delete()
		.eq('id', input.groupId)
		.select('id');
	if (error) return refusal('deleteClassGroup', error);
	if (!data || data.length === 0) {
		return { ok: false, status: 404, message: 'Groupe introuvable : rien n’a été supprimé.' };
	}
	return { ok: true, data: {} };
}

/**
 * Fixe les élèves d'un groupe, d'un seul geste : ceux de la liste y sont, les autres n'y sont
 * plus ; un élève d'un autre groupe de la classe en change.
 *
 * @returns les élèves qui ont changé de groupe, avec le nom du groupe quitté
 */
export async function setClassGroupMembers(
	supabase: SupabaseClient<Database>,
	input: z.infer<typeof setGroupMembersSchema>
): Promise<GroupWriteResult<{ moved: MovedStudent[] }>> {
	const { data, error } = await supabase.rpc('set_class_group_members', {
		p_group_id: input.groupId,
		p_student_ids: input.studentIds
	});
	if (error) return refusal('setClassGroupMembers', error);
	return {
		ok: true,
		data: {
			moved: (data ?? []).map((row) => ({
				studentId: row.moved_student_id,
				previousGroupName: row.previous_group_name
			}))
		}
	};
}
