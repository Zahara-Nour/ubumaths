/**
 * TipTap — pastilles AUTOMATIQUES derrière une référence citée
 * ===========================================================
 *
 * Chantier `cahier-de-texte`, PR 4 (David, 2026-12-09) : après chaque
 * référence `[[series:…|…]]`, `[[worksheet:…#3|…]]`…, l'éditeur du prof montre
 * les points du programme qu'elle apporte, en pastilles POINTILLÉES (A1) :
 * - elles ne sont PAS écrites dans le texte : ce sont des décorations, ni
 *   effacées ni déplacées ; on les retire en retirant la référence (décision 8) ;
 * - deux pastilles au plus, puis « +N » qui déplie le reste au survol ou au
 *   toucher (Q1) ;
 * - une ressource qui pourrait porter des points mais n'en apporte aucun :
 *   « aucun point » (Q2) ; une ressource qui n'en porte jamais : rien ;
 * - seuls les points du catalogue de la séance (niveau de la classe et liste
 *   d'automatismes), non archivés, sont montrés (L2), dans l'ordre du programme.
 *
 * Les points viennent du dernier calcul du serveur (`pointsByReference`, posé
 * par la page dans le stockage). Pas de calcul (pas encore fait, ou en échec) :
 * aucune pastille automatique (E1). Hors du cahier de texte : stockage vide,
 * l'extension ne montre rien.
 *
 * Registrée dans TOUS les éditeurs (jeu d'extensions partagé) ; le réglage est
 * par éditeur, dans le stockage.
 */

import { Extension, type Editor } from '@tiptap/core';
import { Plugin, PluginKey } from '@tiptap/pm/state';
import { Decoration, DecorationSet } from '@tiptap/pm/view';
import type { Node as PmNode } from '@tiptap/pm/model';
import {
	extractResourceReferences,
	referenceKey,
	REFERENCE_REGEX
} from '#lib/resources/references.ts';
import {
	pointLabelParts,
	shortPointLabel,
	type PointCatalog,
	type PointLabelPart
} from '#lib/curriculum/point-catalog.ts';
import { fillPointLabel } from './point-label-dom.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Référence citée (`referenceKey`) → ses points, tels que les rend le serveur. */
export type PointsByReference = Record<string, string[]>;

export interface ReferencePointsStorage {
	/** Dernier calcul du serveur ; `null` = rien à montrer. */
	pointsByReference: PointsByReference | null;
	/** Points de la séance (intitulés, archivés, ordre du programme). */
	catalog: PointCatalog | null;
}

declare module '@tiptap/core' {
	interface Storage {
		referencePoints: ReferencePointsStorage;
	}
}

/** Une pastille automatique : intitulé coupé (`text`), en morceaux pour l'écran (`parts`, V277). */
export interface AutoPill {
	text: string;
	parts: PointLabelPart[];
	title: string;
}

/** Ce que montre l'éditeur derrière une référence. */
export interface AutoPointsView {
	/** Pastilles visibles d'emblée (deux au plus). */
	shown: AutoPill[];
	/** Pastilles dépliées au survol / toucher. */
	hidden: AutoPill[];
	/** Aucun point : texte de la pastille « aucun point » et son explication. */
	empty: { text: string; title: string } | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Q1 : au-delà, « +N ». */
export const AUTO_POINTS_SHOWN = 2;

const pluginKey = new PluginKey<DecorationSet>('referencePoints');

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Pastilles d'une référence, d'après ses points et le catalogue de la séance.
 * `null` : rien à montrer (pas de calcul, ou ressource qui ne porte jamais de
 * points).
 */
export function describeAutoPoints(
	key: string,
	pointsByReference: PointsByReference | null,
	catalog: PointCatalog | null
): AutoPointsView | null {
	if (!pointsByReference || !catalog) return null;
	const ids = pointsByReference[key];
	if (!ids) return null;

	// L2 : seulement les points du catalogue, non archivés, dans son ordre.
	const wanted = new Set(ids);
	const points = catalog.points.filter((p) => wanted.has(p.id) && !p.archived);
	// Un point dans deux groupes du catalogue (niveau et automatismes) : une fois.
	const seen = new Set<string>();
	const pills = points
		.filter((p) => (seen.has(p.id) ? false : (seen.add(p.id), true)))
		.map((p) => ({
			text: shortPointLabel(p.name),
			parts: pointLabelParts(p.name),
			title: `${p.name} — apporté par la ressource`
		}));

	if (pills.length === 0) {
		const ficheSansExercices = key.startsWith('worksheet:') && !key.includes('#');
		return {
			shown: [],
			hidden: [],
			empty: {
				text: 'aucun point',
				title: ficheSansExercices
					? 'Fiche citée sans exercices choisis : elle n’apporte aucun point du programme'
					: 'Cette ressource n’apporte aucun point du programme de la classe'
			}
		};
	}
	return {
		shown: pills.slice(0, AUTO_POINTS_SHOWN),
		hidden: pills.slice(AUTO_POINTS_SHOWN),
		empty: null
	};
}

/**
 * Positions (fin de la référence) et clés des références d'un document.
 *
 * Lues sur le texte de chaque PARAGRAPHE entier, pas morceau de texte par morceau : un libellé en
 * partie mis en forme (`[[exercise:…|**Ex** 3]]`) coupe la référence en plusieurs nœuds texte
 * (V278). Un nœud en ligne sans texte (pastille, saut de ligne) y compte pour un caractère, comme
 * dans les positions de ProseMirror.
 */
export function referencePositions(doc: PmNode): { pos: number; key: string }[] {
	const out: { pos: number; key: string }[] = [];
	doc.descendants((node, pos) => {
		if (!node.isTextblock) return true;
		const text = node.textBetween(0, node.content.size, undefined, '\ufffc');
		for (const match of text.matchAll(REFERENCE_REGEX)) {
			const [reference] = extractResourceReferences(match[0]);
			if (!reference) continue; // type inconnu, ou pastille `[[point:`
			const end = (match.index ?? 0) + match[0].length;
			out.push({ pos: pos + 1 + end, key: referenceKey(reference) });
		}
		return false;
	});
	return out;
}

function pill(
	content: string | readonly PointLabelPart[],
	title: string,
	extraClass = ''
): HTMLElement {
	const span = document.createElement('span');
	span.className = `curriculum-point curriculum-point--auto ${extraClass}`.trim();
	if (typeof content === 'string') span.textContent = content;
	else fillPointLabel(span, content);
	span.title = title;
	return span;
}

/** Le DOM des pastilles automatiques d'une référence. */
function renderAutoPoints(view: AutoPointsView): HTMLElement {
	const dom = document.createElement('span');
	dom.className = 'reference-points';
	dom.contentEditable = 'false';
	dom.setAttribute('data-reference-points', '');
	// Sans rôle, un `aria-label` sur un `<span>` est ignoré des lecteurs d'écran.
	dom.setAttribute('role', 'note');

	if (view.empty) {
		dom.append(pill(view.empty.text, view.empty.title, 'curriculum-point--vide'));
		dom.setAttribute('aria-label', view.empty.title);
		return dom;
	}

	const all = [...view.shown, ...view.hidden];
	dom.setAttribute('aria-label', `Points apportés : ${all.map((p) => p.title).join(' ; ')}`);
	for (const p of view.shown) dom.append(pill(p.parts, p.title));
	if (view.hidden.length > 0) {
		const extra = document.createElement('span');
		extra.className = 'reference-points__extra';
		for (const p of view.hidden) extra.append(pill(p.parts, p.title));
		const more = pill(
			`+${view.hidden.length}`,
			all.map((p) => p.title).join('\n'),
			'reference-points__more'
		);
		// Au toucher, pas de survol : un appui déplie, un autre replie.
		more.addEventListener('mousedown', (event) => {
			event.preventDefault();
			dom.classList.toggle('reference-points--ouvert');
		});
		dom.append(more, extra);
	}
	return dom;
}

function buildDecorations(doc: PmNode, storage: ReferencePointsStorage): DecorationSet {
	if (!storage.pointsByReference || !storage.catalog) return DecorationSet.empty;
	const decorations: Decoration[] = [];
	for (const { pos, key } of referencePositions(doc)) {
		const view = describeAutoPoints(key, storage.pointsByReference, storage.catalog);
		if (!view) continue;
		decorations.push(
			Decoration.widget(pos, () => renderAutoPoints(view), {
				side: 1,
				// Ce qu'elle montre dans la clé : un nouveau calcul qui ne change rien
				// garde la pastille (et son « +N » déplié) ; un calcul qui change la redessine.
				key: `${key}@${JSON.stringify(view)}`,
				ignoreSelection: true,
				stopEvent: () => true
			})
		);
	}
	return DecorationSet.create(doc, decorations);
}

/**
 * À appeler après avoir changé le stockage : redessine les pastilles
 * automatiques. Sans vue (éditeur pas encore monté ou détruit) : rien.
 */
export function refreshReferencePoints(editor: Editor): void {
	const storage = editor.storage.referencePoints;
	if (!storage || editor.isDestroyed) return;
	editor.view.dispatch(editor.state.tr.setMeta(pluginKey, true));
}

// ============================================================================
// EXTENSION
// ============================================================================

export const ReferencePoints = Extension.create<Record<string, never>, ReferencePointsStorage>({
	name: 'referencePoints',

	addStorage() {
		return { pointsByReference: null, catalog: null };
	},

	addProseMirrorPlugins() {
		const storage = this.storage;
		return [
			new Plugin<DecorationSet>({
				key: pluginKey,
				state: {
					init: (_, state) => buildDecorations(state.doc, storage),
					apply: (tr, old, _oldState, newState) =>
						tr.docChanged || tr.getMeta(pluginKey) ? buildDecorations(newState.doc, storage) : old
				},
				props: {
					decorations: (state) => pluginKey.getState(state)
				}
			})
		];
	}
});
