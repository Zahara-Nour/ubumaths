/**
 * Catalogue des points du programme d'une séance — pastilles `[[point:`
 * =====================================================================
 *
 * Ce que la page d'une séance du cahier de texte fournit à l'éditeur pour
 * proposer des pastilles de points (chantier `cahier-de-texte`, PR 3, validé par
 * David le 2026-12-08) et pour les afficher :
 *
 *   - `[[point:tang` propose d'abord les points des CHAPITRES CITÉS dans la
 *     séance, puis ceux du niveau de la classe, puis la liste d'automatismes
 *     (seule voie pour un point d'un autre niveau) ;
 *   - un point déjà apporté par une ressource citée est marqué (L1) ;
 *   - la pastille montre un intitulé court, l'intitulé complet au survol.
 *
 * Module PUR, sans réseau : la page le remplit, l'éditeur le lit.
 *
 * @module curriculum/point-catalog
 */

import { pointMarkupLabel } from '#lib/resources/references.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface CatalogPoint {
	id: string;
	name: string;
	archived: boolean;
	/** `niveau` : programme de la classe ; `automatismes` : sa liste d'automatismes. */
	group: 'niveau' | 'automatismes';
	/** Notion du point, pour la ligne secondaire de la liste. */
	notion: string;
}

export interface PointCatalog {
	points: CatalogPoint[];
	/** Chapitre de la classe → ses points, déduits de son contenu. */
	chapterPoints: Record<string, string[]>;
	/** Points apportés par une ressource citée (dernier calcul du serveur). */
	autoPointIds: string[];
}

/** Une proposition de la liste, au format de la popup de `[[`. */
export interface PointSuggestion {
	/** La pastille complète à insérer : `[[point:<uuid>|<intitulé>]]`. */
	id: string;
	label: string;
	description: string;
	group: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Au-delà, la pastille coupe l'intitulé (« … ») ; le complet vient au survol. */
export const POINT_LABEL_MAX = 40;

/** Taille de la liste : au-delà, on affine en tapant. */
const MAX_SUGGESTIONS = 12;

/** Préfixe tapé après `[[` pour chercher un point. */
export const POINT_QUERY_PREFIX = 'point:';

// ============================================================================
// FONCTIONS
// ============================================================================

/** `Équation réduite de la tangente à une courbe en un point` → 40 caractères et « … ». */
export function shortPointLabel(name: string): string {
	const clean = name.replace(/\s+/g, ' ').trim();
	if (clean.length <= POINT_LABEL_MAX) return clean;
	return `${clean.slice(0, POINT_LABEL_MAX - 1).trimEnd()}…`;
}

function fold(value: string): string {
	return value.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

/** Repère écrit dans le markdown (caractères retirés : `pointMarkupLabel`), coupé. */
function markupLabel(name: string): string {
	return shortPointLabel(pointMarkupLabel(name)) || 'Point';
}

/**
 * Propositions pour `[[point:<texte>` : points des chapitres cités, puis du
 * niveau, puis des automatismes, sans doublon ni archivé, filtrés sur le texte
 * (accents et casse ignorés).
 */
export function pointSuggestions(
	catalog: PointCatalog,
	text: string,
	citedChapters: readonly string[]
): PointSuggestion[] {
	const wanted = fold(text.trim());
	const byId = new Map(catalog.points.map((p) => [p.id, p]));
	const auto = new Set(catalog.autoPointIds);
	const seen = new Set<string>();
	const out: PointSuggestion[] = [];

	const push = (point: CatalogPoint | undefined, group: string) => {
		if (!point || point.archived || seen.has(point.id)) return;
		if (wanted && !fold(point.name).includes(wanted)) return;
		seen.add(point.id);
		out.push({
			id: `[[point:${point.id}|${markupLabel(point.name)}]]`,
			label: point.name,
			description: auto.has(point.id) ? 'Déjà vu par une ressource citée' : point.notion,
			group
		});
	};

	for (const chapterId of citedChapters) {
		for (const pointId of catalog.chapterPoints[chapterId] ?? []) {
			push(byId.get(pointId), 'Chapitres cités');
		}
	}
	for (const point of catalog.points) if (point.group === 'niveau') push(point, 'Programme');
	for (const point of catalog.points)
		if (point.group === 'automatismes') push(point, 'Automatismes');

	return out.slice(0, MAX_SUGGESTIONS);
}
