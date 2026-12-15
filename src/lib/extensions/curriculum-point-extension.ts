/**
 * TipTap — pastille de point du programme `[[point:<uuid>|<intitulé>]]`
 * ====================================================================
 *
 * Le prof écrit dans le texte d'une séance (ou d'un travail à faire) qu'un point
 * du programme y a été travaillé (chantier `cahier-de-texte`, PR 3, validé par
 * David le 2026-12-08). Insérée par `[[point:` (extension `resourceLink`).
 *
 * Nœud ATOMIQUE en ligne, comme `hashtag` : on l'efface d'un bloc, on ne
 * l'édite pas lettre à lettre. Markdown : `markdown-import` / `markdown-export`.
 *
 * Affichage, d'après le catalogue de la page (stockage `curriculumPoint.catalog`) :
 * - intitulé ACTUEL du point (l'identifiant fait foi, E2), coupé à 40 caractères,
 *   complet au survol ;
 * - point archivé : marqué « archivé », il ne compte plus (L2) ;
 * - point introuvable : barré, il ne compte pas (E1).
 * Sans catalogue (autre éditeur), le repère écrit dans le markdown.
 *
 * Registré dans TOUS les éditeurs : l'import d'un markdown qui en contient doit
 * réussir partout (un type de nœud inconnu ferait échouer `setContent`).
 */

import { Node, mergeAttributes } from '@tiptap/core';
import { shortPointLabel, type PointCatalog } from '#lib/curriculum/point-catalog.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface CurriculumPointStorage {
	/** Points de la séance, posés par la page ; `null` hors du cahier de texte. */
	catalog: PointCatalog | null;
	/** Vues affichées, redessinées quand le catalogue change. */
	views: Set<() => void>;
	/** À appeler après avoir changé `catalog`. */
	refresh: () => void;
}

declare module '@tiptap/core' {
	interface Storage {
		curriculumPoint: CurriculumPointStorage;
	}
}

type PointState = 'programme' | 'archive' | 'introuvable' | 'inconnu';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Ce que montre la pastille, d'après le catalogue. */
export function describePastille(
	catalog: PointCatalog | null,
	id: string,
	label: string
): { text: string; title: string; state: PointState } {
	if (!catalog) return { text: shortPointLabel(label), title: label, state: 'inconnu' };
	const point = catalog.points.find((p) => p.id === id);
	if (!point) {
		return {
			text: shortPointLabel(label),
			title: `Point introuvable : il ne compte pas (${label})`,
			state: 'introuvable'
		};
	}
	if (point.archived) {
		return {
			text: `${shortPointLabel(point.name)} · archivé`,
			title: `${point.name} — point archivé : il ne compte plus`,
			state: 'archive'
		};
	}
	return { text: shortPointLabel(point.name), title: point.name, state: 'programme' };
}

const STATE_CLASSES: Record<PointState, string> = {
	programme: '',
	inconnu: '',
	archive: 'curriculum-point--archive',
	introuvable: 'curriculum-point--introuvable'
};

// ============================================================================
// EXTENSION
// ============================================================================

export const CurriculumPoint = Node.create<Record<string, never>, CurriculumPointStorage>({
	name: 'curriculumPoint',
	group: 'inline',
	inline: true,
	atom: true,
	selectable: true,

	addStorage() {
		const views = new Set<() => void>();
		return {
			catalog: null,
			views,
			refresh: () => {
				for (const render of views) render();
			}
		};
	},

	addAttributes() {
		return {
			id: { default: '', parseHTML: (el) => el.getAttribute('data-point-id') ?? '' },
			label: { default: '', parseHTML: (el) => el.getAttribute('data-point-label') ?? '' }
		};
	},

	parseHTML() {
		return [{ tag: 'span[data-point-id]' }];
	},

	renderHTML({ node, HTMLAttributes }) {
		return [
			'span',
			mergeAttributes(HTMLAttributes, {
				'data-point-id': node.attrs.id,
				'data-point-label': node.attrs.label,
				class: 'curriculum-point'
			}),
			shortPointLabel(String(node.attrs.label))
		];
	},

	renderText({ node }) {
		return String(node.attrs.label);
	},

	addNodeView() {
		return ({ node, editor }) => {
			const dom = document.createElement('span');
			dom.setAttribute('data-point-id', String(node.attrs.id));
			dom.setAttribute('data-point-label', String(node.attrs.label));
			dom.contentEditable = 'false';

			const storage = editor.storage.curriculumPoint;
			const render = () => {
				const view = describePastille(
					storage.catalog,
					String(node.attrs.id),
					String(node.attrs.label)
				);
				dom.className = `curriculum-point ${STATE_CLASSES[view.state]}`.trim();
				dom.textContent = view.text;
				dom.title = view.title;
				dom.setAttribute('aria-label', `Point du programme : ${view.title}`);
			};
			render();
			storage.views.add(render);

			return {
				dom,
				destroy: () => {
					storage.views.delete(render);
				}
			};
		};
	}
});
