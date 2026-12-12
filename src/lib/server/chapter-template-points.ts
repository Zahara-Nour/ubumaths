/**
 * Points du programme d'un modèle de chapitre (ADR 0055)
 * ======================================================
 *
 * Ce que la page du modèle affiche pour le balisage : l'arbre du programme de
 * ses niveaux (tous les niveaux s'il n'en a pas), les points déjà reliés, et,
 * pour chaque point, les AUTRES modèles du prof qui le relient déjà.
 *
 * Balisage seulement : rien ici ne touche au suivi du programme d'une classe.
 *
 * @module server/chapter-template-points
 */

import type { ProgrammeBranch } from '#lib/utils/programme-tree.ts';
import { getProgrammeTreeKeeping } from './programme-tree.ts';
import { getGradeSelectItems } from '#lib/utils/grades.ts';

// Types
export interface TemplateProgrammeGrade {
	grade: string;
	tree: ProgrammeBranch[];
}

export interface TemplateProgramme {
	/** Points reliés au modèle. */
	linkedPointIds: string[];
	/** Arbre de chaque niveau proposé, dans l'ordre du programme. */
	grades: TemplateProgrammeGrade[];
	/** Pour un point : titres des autres modèles lisibles (ceux du prof) qui le relient. */
	otherTemplatesByPoint: Record<string, string[]>;
}

// Constantes
/** Taille d'une page de lecture (PostgREST plafonne une réponse). */
const PAGE_SIZE = 1000;

// Functions
async function readLinkedPointIds(
	supabase: App.Locals['supabase'],
	templateId: string
): Promise<string[]> {
	const { data, error } = await supabase
		.from('chapter_template_points')
		.select('point_id')
		.eq('template_id', templateId);
	if (error) throw new Error(`Points du modèle illisibles : ${error.message}`);
	return (data ?? []).map((r) => r.point_id);
}

/** Niveaux des points déjà reliés : un niveau retiré du modèle garde ses points visibles. */
async function readGradesOfPoints(
	supabase: App.Locals['supabase'],
	pointIds: string[]
): Promise<string[]> {
	if (pointIds.length === 0) return [];
	const grades = new Set<string>();
	for (let i = 0; i < pointIds.length; i += 200) {
		const { data, error } = await supabase
			.from('curriculum_points')
			.select('grade')
			.in('id', pointIds.slice(i, i + 200));
		if (error) throw new Error(`Niveaux des points illisibles : ${error.message}`);
		for (const row of data ?? []) if (row.grade) grades.add(row.grade);
	}
	return [...grades];
}

/**
 * Les autres modèles qui relient chaque point. La RLS ne rend au prof que les
 * liens de SES modèles : la mention ne nomme jamais le modèle d'un autre prof.
 * (L'admin, qui lit déjà tous les modèles, verrait ceux de tous les auteurs.)
 */
async function readOtherTemplates(
	supabase: App.Locals['supabase'],
	templateId: string
): Promise<Record<string, string[]>> {
	const byPoint: Record<string, string[]> = {};
	for (let from = 0; ; from += PAGE_SIZE) {
		const { data, error } = await supabase
			.from('chapter_template_points')
			.select('point_id, chapter_templates(title)')
			.neq('template_id', templateId)
			.order('template_id')
			.order('point_id')
			.range(from, from + PAGE_SIZE - 1);
		if (error) throw new Error(`Autres modèles illisibles : ${error.message}`);
		for (const row of data ?? []) {
			const title = row.chapter_templates?.title;
			if (!title) continue;
			(byPoint[row.point_id] ??= []).push(title);
		}
		if (!data || data.length < PAGE_SIZE) break;
	}
	return byPoint;
}

/** Tout ce que le bloc « Points du programme » de la page du modèle affiche. */
export async function loadTemplateProgramme(
	supabase: App.Locals['supabase'],
	templateId: string,
	templateGrades: string[]
): Promise<TemplateProgramme> {
	const linkedPointIds = await readLinkedPointIds(supabase, templateId);

	const baseGrades =
		templateGrades.length > 0 ? templateGrades : getGradeSelectItems().map((g) => g.value);
	const extraGrades = await readGradesOfPoints(supabase, linkedPointIds);
	const gradeList = [...new Set([...baseGrades, ...extraGrades])];

	const [trees, otherTemplatesByPoint] = await Promise.all([
		Promise.all(
			gradeList.map(async (grade) => ({
				grade,
				// Les archivés déjà reliés restent visibles, pour pouvoir les retirer.
				tree: await getProgrammeTreeKeeping(supabase, grade, linkedPointIds)
			}))
		),
		readOtherTemplates(supabase, templateId)
	]);

	return {
		linkedPointIds,
		grades: trees.filter((g) => g.tree.length > 0),
		otherTemplatesByPoint
	};
}
