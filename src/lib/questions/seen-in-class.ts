/**
 * « Vu en classe » sur la page de travail libre
 * =============================================
 *
 * Chantier `travail-libre`, PR 3 (décisions de David du 2026-11-30). Les points
 * du programme cochés sur les séances du cahier de texte désignent des nœuds de
 * l'arbre (notion ou sous-notion). Une notion est « vue en classe » si elle-même
 * ou l'une de ses sous-notions l'a été ; sa date est celle de la séance la plus
 * récente.
 *
 * - bulle vue : vive, bordure orange d'autant plus épaisse que la séance est
 *   récente (`seenStrokeWidth`) ; bulles pas vues : pâles, toujours touchables ;
 * - branche qui a une notion vue : pastille orange ;
 * - aucune notion vue (hors classe, cahier vide, visiteur) : page sans « vu ».
 */

import type { CatalogueNode } from './catalogue.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Nœud travaillé en classe, date (AAAA-MM-JJ) de la séance la plus récente */
export interface SeenNode {
	nodeId: string;
	lastDate: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const DAY_MS = 86_400_000;

// Bordure de la maquette validée : 7 px le jour même, 1 px de moins par semaine
// (et un peu), jamais moins de 2 px
const MAX_STROKE = 7;
const MIN_STROKE = 2;
const DAYS_PER_PIXEL = 8;

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Jours entiers entre deux dates AAAA-MM-JJ (jamais négatif) */
function daysBetween(from: string, to: string): number {
	const diff = Date.parse(`${to}T00:00:00Z`) - Date.parse(`${from}T00:00:00Z`);
	return Number.isFinite(diff) ? Math.max(0, Math.round(diff / DAY_MS)) : 0;
}

/**
 * Jours depuis la dernière séance, par notion de l'arbre. Un nœud vu remonte à
 * sa notion (sous-notion → notion) ; une notion vue par plusieurs séances garde
 * la plus récente. Un nœud absent de l'arbre ou une branche est ignoré.
 */
export function seenNotionDays(
	seen: readonly SeenNode[],
	nodes: readonly CatalogueNode[],
	today: string
): Map<string, number> {
	const byId = new Map(nodes.map((n) => [n.id, n]));
	const latest = new Map<string, string>();
	for (const { nodeId, lastDate } of seen) {
		let node = byId.get(nodeId);
		if (node?.kind === 'subnotion' && node.parent_id) node = byId.get(node.parent_id);
		if (node?.kind !== 'notion') continue;
		const known = latest.get(node.id);
		if (!known || lastDate > known) latest.set(node.id, lastDate);
	}
	return new Map([...latest].map(([id, date]) => [id, daysBetween(date, today)]));
}

/** Date du jour (AAAA-MM-JJ) à l'heure du navigateur, pas en UTC */
export function localIsoDate(date: Date = new Date()): string {
	const month = String(date.getMonth() + 1).padStart(2, '0');
	const day = String(date.getDate()).padStart(2, '0');
	return `${date.getFullYear()}-${month}-${day}`;
}

/** Épaisseur de la bordure orange d'une bulle vue, selon l'ancienneté de la séance */
export function seenStrokeWidth(days: number): number {
	return Math.max(MIN_STROKE, MAX_STROKE - days / DAYS_PER_PIXEL);
}

/** « vu en classe aujourd'hui », « hier », « il y a 5 jours » */
export function seenLabel(days: number): string {
	if (days === 0) return "Vu en classe aujourd'hui";
	if (days === 1) return 'Vu en classe hier';
	return `Vu en classe il y a ${days} jours`;
}
