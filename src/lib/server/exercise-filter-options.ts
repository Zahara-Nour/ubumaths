/**
 * Listes que propose le panneau de filtres des exercices (ADR 0058 point 9) : l'arbre,
 * les thèmes par groupe, les types de source, les sujets d'examen (listes de référence,
 * lisibles par tous) et les classes actives du prof (« Pas encore donné à… »).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ExerciseFilterOptions, ThemeFilterGroup } from '#lib/exercises/filters.ts';
import { loadActiveNodes } from '#lib/server/classification-nodes.ts';
import { listSourceTypes } from '#lib/server/exam-papers.ts';

// ============================================================================
// Functions
// ============================================================================

async function loadThemeGroups(supabase: SupabaseClient<Database>): Promise<ThemeFilterGroup[]> {
	const [groups, themes] = await Promise.all([
		supabase.from('exercise_theme_groups').select('id, name').order('position'),
		supabase
			.from('exercise_themes')
			.select('id, name, group_id')
			.is('archived_at', null)
			.order('position')
	]);
	if (groups.error) throw new Error(`Groupes de thèmes illisibles : ${groups.error.message}`);
	if (themes.error) throw new Error(`Thèmes illisibles : ${themes.error.message}`);
	return groups.data
		.map((group) => ({
			id: group.id,
			name: group.name,
			themes: themes.data
				.filter((theme) => theme.group_id === group.id)
				.map(({ id, name }) => ({ id, name }))
		}))
		.filter((group) => group.themes.length > 0);
}

async function loadExamPapers(
	supabase: SupabaseClient<Database>
): Promise<ExerciseFilterOptions['examPapers']> {
	const { data, error } = await supabase.from('exam_papers').select('source_type_id, year, centre');
	if (error) throw new Error(`Sujets d'examen illisibles : ${error.message}`);
	return data.map((row) => ({
		sourceTypeId: row.source_type_id,
		year: row.year,
		centre: row.centre
	}));
}

async function loadActiveClasses(
	supabase: SupabaseClient<Database>
): Promise<ExerciseFilterOptions['classes']> {
	const { data, error } = await supabase
		.from('classes')
		.select('id, name')
		.eq('is_active', true)
		.order('name');
	if (error) throw new Error(`Classes illisibles : ${error.message}`);
	return data;
}

export async function loadExerciseFilterOptions(
	supabase: SupabaseClient<Database>
): Promise<ExerciseFilterOptions> {
	const [nodes, themeGroups, sourceTypes, examPapers, classes] = await Promise.all([
		loadActiveNodes(supabase),
		loadThemeGroups(supabase),
		listSourceTypes(supabase),
		loadExamPapers(supabase),
		loadActiveClasses(supabase)
	]);
	return { nodes, themeGroups, sourceTypes, examPapers, classes };
}
