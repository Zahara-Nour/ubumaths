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

/** Un morceau de l'intitulé d'un point : du texte, ou une formule (`$…$`, sans les dollars). */
export type PointLabelPart = { kind: 'text'; text: string } | { kind: 'math'; latex: string };

// ============================================================================
// CONSTANTES
// ============================================================================

/** Au-delà, la pastille coupe l'intitulé (« … ») ; le complet vient au survol. */
export const POINT_LABEL_MAX = 40;

/**
 * Caractères visibles gardés de la FIN d'un intitulé coupé (D52, David 2026-12-18) : deux points
 * au même début (« … par un arbre », « … par un tableau ») restent distincts.
 */
const POINT_LABEL_TAIL = 15;

/**
 * Une formule entre dollars simples, sur une ligne, sans espace juste après le premier dollar ni
 * juste avant le second : « 5 $ et 6 $ » reste du texte (comme KaTeX).
 */
const INLINE_MATH = /\$(?! )([^$\n]*[^$\s])\$/g;

/** Taille de la liste : au-delà, on affine en tapant. */
const MAX_SUGGESTIONS = 12;

/** Préfixe tapé après `[[` pour chercher un point. */
export const POINT_QUERY_PREFIX = 'point:';

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * L'intitulé d'un point en morceaux de texte et de formules, coupé pour une pastille : au-delà de
 * 40 caractères visibles, le début, « … », puis la fin à partir d'un mot entier (D52). Une formule
 * compte pour ce qu'elle montre (`u_n` : 2) et n'est jamais coupée (V277).
 */
export function pointLabelParts(name: string): PointLabelPart[] {
	const parts = splitLabel(name.replace(/\s+/g, ' ').trim());
	const total = parts.reduce((n, p) => n + visibleLength(p), 0);
	if (total <= POINT_LABEL_MAX) return parts;

	const tail = takeTail(parts, POINT_LABEL_TAIL);
	const tailLength = tail.reduce((n, p) => n + visibleLength(p), 0);
	// « … » et l'espace qui le suit
	const head = takeHead(parts, POINT_LABEL_MAX - tailLength - 2);
	const headLength = head.reduce((n, p) => n + visibleLength(p), 0);
	// Une formule trop longue gardée entière peut tout couvrir : rien à couper
	if (headLength + tailLength >= total) return parts;
	return mergeText([...head, { kind: 'text', text: tail.length > 0 ? '… ' : '…' }, ...tail]);
}

/** `Équation réduite de la tangente à une courbe en un point` → « Équation réduite de… en un point ». */
export function shortPointLabel(name: string): string {
	return pointLabelParts(name)
		.map((p) => (p.kind === 'text' ? p.text : `$${p.latex}$`))
		.join('');
}

function splitLabel(name: string): PointLabelPart[] {
	const parts: PointLabelPart[] = [];
	let last = 0;
	for (const match of name.matchAll(INLINE_MATH)) {
		const start = match.index ?? 0;
		if (start > last) parts.push({ kind: 'text', text: name.slice(last, start) });
		parts.push({ kind: 'math', latex: match[1] });
		last = start + match[0].length;
	}
	if (last < name.length) parts.push({ kind: 'text', text: name.slice(last) });
	return parts;
}

/** Ce qu'une formule montre, à peu près : une commande (`\mapsto`) vaut un signe. */
function visibleLength(part: PointLabelPart): number {
	if (part.kind === 'text') return part.text.length;
	return part.latex
		.replace(/\\(left|right)\b/g, '')
		.replace(/\\[a-zA-Z]+/g, '#')
		.replace(/[{}^_\s]/g, '').length;
}

/** Le début, dans `budget` caractères visibles : formules entières, texte coupé. */
function takeHead(parts: readonly PointLabelPart[], budget: number): PointLabelPart[] {
	const out: PointLabelPart[] = [];
	let left = budget;
	for (const part of parts) {
		const length = visibleLength(part);
		if (length <= left) {
			out.push(part);
			left -= length;
			continue;
		}
		if (part.kind === 'text' && left > 0) {
			out.push({ kind: 'text', text: part.text.slice(0, left) });
		} else if (part.kind === 'math' && out.length === 0) {
			// L'intitulé commence par une formule trop longue : entière, quitte à dépasser, plutôt
			// qu'une pastille sans début
			out.push(part);
		}
		break;
	}
	const last = out.at(-1);
	if (last?.kind === 'text') {
		const trimmed = last.text.trimEnd();
		if (trimmed) out[out.length - 1] = { kind: 'text', text: trimmed };
		else out.pop();
	}
	return out;
}

/** La fin, dans `budget` caractères visibles, à partir d'un mot entier ou d'une formule entière. */
function takeTail(parts: readonly PointLabelPart[], budget: number): PointLabelPart[] {
	const out: PointLabelPart[] = [];
	let left = budget;
	for (const part of [...parts].reverse()) {
		const length = visibleLength(part);
		if (length <= left) {
			out.unshift(part);
			left -= length;
			continue;
		}
		if (part.kind === 'text' && left > 0) {
			const start = part.text.length - left;
			const cut = part.text.slice(start);
			// Un mot entier : la coupe tombe déjà au début d'un mot, sinon on part après la première
			// espace, s'il en reste une
			const space = cut.indexOf(' ');
			const atWord = part.text[start - 1] === ' ';
			const fromWord = atWord
				? cut
				: space >= 0 && space < cut.length - 1
					? cut.slice(space + 1)
					: '';
			if (fromWord) out.unshift({ kind: 'text', text: fromWord });
			else if (out.length === 0) out.unshift({ kind: 'text', text: cut });
		}
		break;
	}
	const first = out[0];
	if (first?.kind === 'text') out[0] = { kind: 'text', text: first.text.trimStart() };
	return out;
}

/** Deux morceaux de texte voisins n'en font qu'un ; un texte vide disparaît. */
function mergeText(parts: readonly PointLabelPart[]): PointLabelPart[] {
	const out: PointLabelPart[] = [];
	for (const part of parts) {
		const previous = out.at(-1);
		if (part.kind === 'text' && previous?.kind === 'text') {
			out[out.length - 1] = { kind: 'text', text: previous.text + part.text };
		} else if (part.kind === 'math' || part.text) {
			out.push(part);
		}
	}
	return out;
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
