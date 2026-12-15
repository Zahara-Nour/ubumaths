/**
 * Groupes d'une distribution en cours d'édition (ADR 0054, points 6 à 8)
 * ======================================================================
 *
 * Le formulaire de distribution recopie les groupes de la classe (« Différencier par groupes »),
 * puis le prof les ajuste : nom, déclinaison, guidage, élèves. Un élève est dans un groupe au plus :
 * coché dans un autre, il en change. Ces fonctions pures tiennent ces règles côté écran ; la base
 * les tient aussi (`set_worksheet_assignment_groups`).
 *
 * ⚠️ Écran de prof seulement : le nom d'un groupe n'est jamais montré à un élève.
 */

import type { GuidanceLevel } from './student-copy.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Un groupe en cours d'édition ; `key` ne sert qu'à l'affichage (stable pendant l'édition) */
export interface GroupDraft {
	key: string;
	name: string;
	worksheet_track_id: string;
	guidance_level: GuidanceLevel;
	student_ids: string[];
}

/** Un groupe de la classe, tel que le rend `/api/classes/[classId]/groups` */
export interface ClassGroupSource {
	id: string;
	name: string;
	studentIds: string[];
}

/** Ce que le PUT et le POST attendent */
export type GroupPayload = Omit<GroupDraft, 'key'>;

/** Le réglage du reste de la classe : celui que prend un groupe recopié ou ajouté */
export interface RestSetting {
	worksheet_track_id: string;
	guidance_level: GuidanceLevel;
}

// ============================================================================
// CONSTANTES
// ============================================================================

export const GROUP_DRAFT_NAME_MAX = 40;
export const GROUP_DRAFTS_MAX = 12;

// ============================================================================
// FONCTIONS
// ============================================================================

let keySeed = 0;

/** Une clé d'affichage neuve */
function nextKey(): string {
	keySeed += 1;
	return `groupe-${keySeed}`;
}

/**
 * Recopie les groupes de la classe, au réglage du reste de la classe. Seuls les élèves encore
 * dans la classe (`classStudentIds`) sont recopiés.
 */
export function copyClassGroups(
	source: readonly ClassGroupSource[],
	rest: RestSetting,
	classStudentIds: readonly string[]
): GroupDraft[] {
	const inClass = new Set(classStudentIds);
	return source.slice(0, GROUP_DRAFTS_MAX).map((group) => ({
		key: nextKey(),
		name: group.name,
		worksheet_track_id: rest.worksheet_track_id,
		guidance_level: rest.guidance_level,
		student_ids: group.studentIds.filter((id) => inClass.has(id))
	}));
}

/** Les groupes lus de la distribution, prêts à éditer */
export function draftsFromPayload(groups: readonly GroupPayload[]): GroupDraft[] {
	return groups.map((group) => ({ ...group, key: nextKey(), student_ids: [...group.student_ids] }));
}

/** « Groupe 1 », « Groupe 2 »… : le premier nom libre */
export function newGroupName(groups: readonly GroupDraft[]): string {
	const taken = new Set(groups.map((g) => g.name.trim().toLowerCase()));
	let n = groups.length + 1;
	while (taken.has(`groupe ${n}`)) n += 1;
	return `Groupe ${n}`;
}

/** Un groupe vide de plus, au réglage du reste de la classe (12 au plus) */
export function addGroup(groups: readonly GroupDraft[], rest: RestSetting): GroupDraft[] {
	if (groups.length >= GROUP_DRAFTS_MAX) return [...groups];
	return [
		...groups,
		{
			key: nextKey(),
			name: newGroupName(groups),
			worksheet_track_id: rest.worksheet_track_id,
			guidance_level: rest.guidance_level,
			student_ids: []
		}
	];
}

/**
 * Place l'élève dans le groupe `toKey` (il quitte son groupe d'avant), ou dans le reste de la
 * classe (`null`).
 */
export function moveStudent(
	groups: readonly GroupDraft[],
	studentId: string,
	toKey: string | null
): GroupDraft[] {
	return groups.map((group) => {
		const without = group.student_ids.filter((id) => id !== studentId);
		return {
			...group,
			student_ids: group.key === toKey ? [...without, studentId] : without
		};
	});
}

/** Le groupe de l'élève, ou `null` (reste de la classe) */
export function groupKeyOf(groups: readonly GroupDraft[], studentId: string): string | null {
	return groups.find((group) => group.student_ids.includes(studentId))?.key ?? null;
}

/** Les élèves de la classe sans groupe */
export function restStudentIds(
	groups: readonly GroupDraft[],
	classStudentIds: readonly string[]
): string[] {
	const grouped = new Set(groups.flatMap((g) => g.student_ids));
	return classStudentIds.filter((id) => !grouped.has(id));
}

/** Ce qui empêche d'enregistrer, ou `null` */
export function groupDraftsError(groups: readonly GroupDraft[]): string | null {
	if (groups.length > GROUP_DRAFTS_MAX) {
		return `Une distribution a ${GROUP_DRAFTS_MAX} groupes au plus.`;
	}
	const names = groups.map((g) => g.name.trim());
	if (names.some((name) => name.length === 0)) return 'Un groupe n’a pas de nom.';
	if (names.some((name) => name.length > GROUP_DRAFT_NAME_MAX)) {
		return `Le nom d’un groupe compte ${GROUP_DRAFT_NAME_MAX} caractères au plus.`;
	}
	if (new Set(names.map((name) => name.toLowerCase())).size !== names.length) {
		return 'Deux groupes portent le même nom.';
	}
	return null;
}

/** Les groupes à envoyer (noms sans espace en bord, sans clé d'affichage) */
export function groupsPayload(groups: readonly GroupDraft[]): GroupPayload[] {
	return groups.map(({ key: _key, ...group }) => ({ ...group, name: group.name.trim() }));
}

/** Les groupes ont-ils changé depuis `initial` ? (ordre des élèves ignoré) */
export function groupsChanged(
	initial: readonly GroupPayload[],
	groups: readonly GroupDraft[]
): boolean {
	const canon = (list: readonly GroupPayload[]): string =>
		JSON.stringify(list.map((g) => ({ ...g, student_ids: [...g.student_ids].sort() })));
	return canon(initial) !== canon(groupsPayload(groups));
}
