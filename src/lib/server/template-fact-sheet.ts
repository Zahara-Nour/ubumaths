/**
 * Fiche du modèle — lectures
 * ==========================
 *
 * Réutilise les lectures de l'éditeur : `loadNodesWithAncestors` pour le chemin dans l'arbre,
 * `loadTemplateProgrammeTags` pour les points. Comme elles, lève si une lecture échoue :
 * l'appelant en fait un message, jamais une fiche « sans point ».
 */

import { getQuestionType, QUESTION_TYPE_LABELS } from '#lib/questions/types.ts';
import { readIntent, TEMPLATE_INTENT_LABELS } from '#lib/questions/template-intent.ts';
import {
	describeValidationSettings,
	gradeLabel,
	lowestGradeLabel,
	nodePath,
	type FactSheetPoints,
	type TemplateFactSheet
} from '#lib/questions/template-fact-sheet.ts';
import {
	loadTemplateProgrammeTags,
	type TemplateProgrammeTags
} from '#lib/server/programme-tags.ts';
import { loadNodesWithAncestors } from '#lib/server/programme-tree.ts';
import type { ClassificationNode } from '#lib/types/database-helpers.ts';

// Types

/** Colonnes de `question_templates` lues par la fiche (`FACT_SHEET_TEMPLATE_COLS`). */
export interface FactSheetTemplateRow {
	id: string;
	title: string;
	status: string;
	grades: string[];
	options: unknown;
	shared: unknown;
	variations: unknown;
	classification_node_id: string | null;
}

// Constantes

export const FACT_SHEET_TEMPLATE_COLS =
	'id, title, status, grades, options, shared, variations, classification_node_id';

const STATUS_LABELS: Record<string, string> = {
	published: 'Publié',
	draft: 'Brouillon'
};

// Functions

function factSheetPoints(row: FactSheetTemplateRow, tags: TemplateProgrammeTags): FactSheetPoints {
	if (tags.nodeMissing) return { state: 'unranked' };

	const tagged = tags.programmes.flatMap((programme) => {
		const chosen = programme.points.find((p) => p.id === programme.selectedPointId);
		return chosen
			? [
					{
						grade: gradeLabel(programme.grade),
						code: chosen.code,
						name: chosen.name,
						archived: chosen.archived
					}
				]
			: [];
	});
	if (tagged.length > 0) return { state: 'tagged', points: tagged };

	return {
		state: 'none',
		availableCount: tags.programmes.reduce((sum, p) => sum + p.points.length, 0),
		fromGrade: lowestGradeLabel(row.grades ?? [])
	};
}

/** Assemble la fiche à partir de lectures déjà faites (l'éditeur a déjà les tags). */
export function buildTemplateFactSheet(
	row: FactSheetTemplateRow,
	nodes: readonly ClassificationNode[],
	tags: TemplateProgrammeTags
): TemplateFactSheet {
	const type = getQuestionType({ options: row.options });
	return {
		title: row.title,
		statusLabel: STATUS_LABELS[row.status] ?? row.status,
		published: row.status === 'published',
		typeLabel: QUESTION_TYPE_LABELS[type],
		intentLabel: readIntentLabel(row.options),
		grades: (row.grades ?? []).map(gradeLabel),
		path: row.classification_node_id === null ? null : nodePath(row.classification_node_id, nodes),
		points: factSheetPoints(row, tags),
		settings: describeValidationSettings(row.options)
	};
}

/** Lit l'arbre et les points du modèle, puis assemble sa fiche. Lève si une lecture échoue. */
export async function loadTemplateFactSheet(
	supabase: App.Locals['supabase'],
	row: FactSheetTemplateRow
): Promise<TemplateFactSheet> {
	const [nodes, tags] = await Promise.all([
		row.classification_node_id === null
			? Promise.resolve([])
			: loadNodesWithAncestors(supabase, [row.classification_node_id]),
		loadTemplateProgrammeTags(supabase, row)
	]);
	return buildTemplateFactSheet(row, nodes, tags);
}

/** Intention du modèle en clair, `null` pour une application. */
function readIntentLabel(options: unknown): string | null {
	const intent = readIntent({ options });
	return intent ? TEMPLATE_INTENT_LABELS[intent] : null;
}
