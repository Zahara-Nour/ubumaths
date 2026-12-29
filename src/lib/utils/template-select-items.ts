import type { TemplateStatus } from '#lib/types/chapter-templates.ts';
import { GRADES, GRADE_CODES, type GradeCode } from '#lib/types/grades.ts';
import { formatGradeShort, getMinGradeOrder } from '#lib/utils/grades.ts';

/** Valeur du choix « Tous les niveaux ». */
export const ALL_GRADES = 'all';
export type TemplateGradeChoice = GradeCode | typeof ALL_GRADES;

// Seul un modèle publié s'instancie (garde serveur de `instantiateTemplate`).
// Les autres restent visibles — le professeur sait qu'ils existent — mais
// grisés, et leur statut est dit dans le libellé.
const STATUS_SUFFIX: Record<TemplateStatus, string> = {
	published: '',
	draft: ' (brouillon)',
	archived: ' (archivé)'
};

/** `withGrade` : dire le niveau devant le titre, quand la liste en mélange plusieurs. */
export function templateSelectItems(
	templates: {
		id: string;
		title: string;
		status: TemplateStatus;
		isOwner: boolean;
		grades?: GradeCode[];
	}[],
	withGrade = false
): { value: string; label: string; disabled: boolean }[] {
	return templates.map((t) => {
		const prefix =
			withGrade && t.grades?.length ? `${t.grades.map(formatGradeShort).join(', ')} · ` : '';
		return {
			value: t.id,
			label: prefix + t.title + (t.isOwner ? '' : ' (public)') + STATUS_SUFFIX[t.status],
			disabled: t.status !== 'published'
		};
	});
}

/** Les niveaux qui ont au moins un modèle, puis « Tous les niveaux ». */
export function templateGradeItems(
	templates: { grades: GradeCode[] }[]
): { value: TemplateGradeChoice; label: string }[] {
	const used = new Set(templates.flatMap((t) => t.grades));
	return [
		...GRADE_CODES.filter((code) => used.has(code)).map((code) => ({
			value: code,
			label: GRADES[code].displayName
		})),
		{ value: ALL_GRADES, label: 'Tous les niveaux' }
	];
}

/** Le niveau de la classe, ou tous les niveaux s'il n'a aucun modèle. */
export function defaultTemplateGrade(
	templates: { grades: GradeCode[] }[],
	classGrade: string | null
): TemplateGradeChoice {
	return (
		GRADE_CODES.find(
			(code) => code === classGrade && templates.some((t) => t.grades.includes(code))
		) ?? ALL_GRADES
	);
}

/**
 * Les modèles d'un niveau, dans l'ordre reçu. Pour tous les niveaux : regroupés
 * par niveau (le tri est stable), les modèles sans niveau à la fin.
 */
export function filterTemplatesByGrade<T extends { grades: GradeCode[] }>(
	templates: T[],
	grade: string
): T[] {
	if (grade !== ALL_GRADES) {
		return templates.filter((t) => t.grades.some((code) => code === grade));
	}
	// Pas de soustraction : deux modèles sans niveau donneraient Infinity - Infinity.
	return [...templates].sort((a, b) => {
		const [rankA, rankB] = [getMinGradeOrder(a.grades), getMinGradeOrder(b.grades)];
		return rankA === rankB ? 0 : rankA < rankB ? -1 : 1;
	});
}
