/**
 * « Vu en classe » du travail libre (chantier `travail-libre`, PR 3)
 * ==================================================================
 *
 * Nœuds de l'arbre (notions ou sous-notions) travaillés dans les séances du
 * cahier de texte que l'élève connecté peut lire, avec la date de la séance la
 * plus récente.
 *
 * La RLS fait foi (décision 4 de David, 2026-11-30) : un élève lit les points
 * des séances PUBLIÉES et PASSÉES de ses classes ACTIVES, rien d'autre. Les
 * filtres ci-dessous la redisent, ils ne la remplacent pas.
 *
 * Jamais bloquant : une erreur de lecture rend une liste vide, et la page
 * s'affiche sans « vu ».
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface SeenNode {
	nodeId: string;
	/** Date (AAAA-MM-JJ) de la séance la plus récente qui l'a travaillé */
	lastDate: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

// Une année de séances, largement (≈ 200 séances × quelques points)
const MAX_ROWS = 3000;

// ============================================================================
// FUNCTIONS
// ============================================================================

function todayIso(): string {
	return new Date().toISOString().slice(0, 10);
}

export async function getSeenInClassNodes(supabase: SupabaseClient<Database>): Promise<SeenNode[]> {
	const { data, error } = await supabase
		.from('journal_entry_points')
		.select(
			'class_journal_entries!inner(entry_date, is_published), curriculum_points!inner(node_id)'
		)
		.eq('class_journal_entries.is_published', true)
		.lte('class_journal_entries.entry_date', todayIso())
		.not('curriculum_points.node_id', 'is', null)
		.limit(MAX_ROWS);

	if (error || !data) return [];

	const latest = new Map<string, string>();
	for (const row of data) {
		const nodeId = row.curriculum_points.node_id;
		const date = row.class_journal_entries.entry_date;
		if (!nodeId || !date) continue;
		const known = latest.get(nodeId);
		if (!known || date > known) latest.set(nodeId, date);
	}
	return [...latest].map(([nodeId, lastDate]) => ({ nodeId, lastDate }));
}
