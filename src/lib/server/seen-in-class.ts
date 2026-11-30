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
import type { SeenNode } from '#lib/questions/seen-in-class.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

// Une ligne par SÉANCE (les points sont imbriqués) : le plafond de PostgREST
// (`max_rows`, 1000) porte sur les séances, plusieurs années de cahier.
// Tri du plus récent : si le plafond mord, ce sont les plus anciennes qui
// manquent, jamais la date la plus récente d'une notion.
const MAX_ENTRIES = 1000;

// ============================================================================
// FUNCTIONS
// ============================================================================

function todayIso(): string {
	return new Date().toISOString().slice(0, 10);
}

export async function getSeenInClassNodes(supabase: SupabaseClient<Database>): Promise<SeenNode[]> {
	const { data, error } = await supabase
		.from('class_journal_entries')
		.select('entry_date, journal_entry_points!inner(curriculum_points!inner(node_id))')
		.eq('is_published', true)
		.lte('entry_date', todayIso())
		.order('entry_date', { ascending: false })
		.limit(MAX_ENTRIES);

	if (error || !data) return [];

	const latest = new Map<string, string>();
	for (const entry of data) {
		for (const point of entry.journal_entry_points) {
			const nodeId = point.curriculum_points.node_id;
			if (!nodeId) continue;
			const known = latest.get(nodeId);
			if (!known || entry.entry_date > known) latest.set(nodeId, entry.entry_date);
		}
	}
	return [...latest].map(([nodeId, lastDate]) => ({ nodeId, lastDate }));
}
