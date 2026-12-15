/**
 * Encadrés dans l'éditeur riche
 * ==============================
 *
 * Une citation TipTap peut porter un type :
 * - `callout` : encadré de détail `> [!rappel|méthode|attention]` (ADR 0017),
 *   gardé dans tous les éditeurs (avant, l'éditeur perdait le marqueur) ;
 * - `activity` : encadré d'activité du cahier de texte `> [!cours]`,
 *   `> [!exercices]`… (chantier cahier-de-texte, PR 2).
 *
 * L'extension n'ajoute pas de nœud : elle donne deux attributs à la citation
 * de StarterKit, une vue (étiquette en tête, menu pour changer de type) et, si
 * l'éditeur l'active (`storage.activityCallout.enabled`, le cahier seulement),
 * le menu `/` en début de ligne et la commande `setActivityCallout` (bouton
 * « Activité ▾ »). Pas de raccourci clavier (décision de David du 2026-12-08).
 *
 * Le stockage, et non une option, active le menu : les extensions sont
 * partagées entre tous les éditeurs de la page (cf. `ResourceLink`).
 *
 * @module extensions/activity-callout-extension
 */

import { Extension, type Editor } from '@tiptap/core';
import Suggestion from '@tiptap/suggestion';
import { Plugin, PluginKey } from '@tiptap/pm/state';
import type { Node as PmNode } from '@tiptap/pm/model';
import type { EditorView, NodeView } from '@tiptap/pm/view';
import {
	ACTIVITY_KINDS,
	ACTIVITY_KIND_LABELS,
	isActivityKind,
	type ActivityKind
} from '#lib/ubumark/utils/activity-kinds.ts';
import { DETAIL_KIND_LABELS, isCalloutKind } from '#lib/ubumark/utils/detail-kinds.ts';
import {
	ACTIVITY_CALLOUT_CLASSES,
	ACTIVITY_LABEL_CLASSES,
	CALLOUT_CLASSES,
	CALLOUT_LABEL_CLASSES
} from '#lib/components/markdown/detail-styles.ts';
import { createSuggestionRenderer, type SuggestionItem } from './suggestion-renderer';

// ============================================================================
// TYPES
// ============================================================================

export interface ActivityCalloutStorage {
	/** Menu `/` et bouton « Activité ▾ » actifs (éditeur du texte de la séance). */
	enabled: boolean;
}

declare module '@tiptap/core' {
	interface Storage {
		activityCallout: ActivityCalloutStorage;
	}
	interface Commands<ReturnType> {
		activityCallout: {
			/**
			 * Encadré d'activité : sélection → ses paragraphes passent dans
			 * l'encadré ; ligne vide → elle devient l'encadré ; curseur dans une
			 * ligne écrite → encadré vide inséré après ; dans un encadré → change
			 * son type (pas d'encadré dans un encadré).
			 */
			setActivityCallout: (kind: ActivityKind) => ReturnType;
		};
	}
}

// ============================================================================
// FONCTIONS
// ============================================================================

/** Minuscules et accents retirés, pour filtrer le menu à la frappe. */
function fold(text: string): string {
	return text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

/** Types proposés par le menu `/` pour la frappe `query` (`ex` → Exercices). */
export function activityItemsForQuery(query: string): SuggestionItem[] {
	const typed = fold(query.trim());
	return ACTIVITY_KINDS.filter((kind) => fold(ACTIVITY_KIND_LABELS[kind]).startsWith(typed)).map(
		(kind) => ({ id: kind, label: ACTIVITY_KIND_LABELS[kind] })
	);
}

/** Le curseur est-il dans une citation (encadré ou non) ? */
function isInsideBlockquote(editor: Editor): boolean {
	const { $from } = editor.state.selection;
	for (let depth = $from.depth; depth > 0; depth--) {
		if ($from.node(depth).type.name === 'blockquote') return true;
	}
	return false;
}

/**
 * Vue d'une citation : étiquette non éditable en tête si elle porte un type ;
 * pour un encadré d'activité dans un éditeur modifiable, l'étiquette ouvre un
 * menu (changer de type, retirer l'encadré).
 */
function createBlockquoteView(
	editor: Editor,
	node: PmNode,
	view: EditorView,
	getPos: () => number | undefined
): NodeView {
	const activity = isActivityKind(node.attrs.activity) ? node.attrs.activity : null;
	const callout = !activity && isCalloutKind(node.attrs.callout) ? node.attrs.callout : null;

	if (!activity && !callout) {
		const quote = document.createElement('blockquote');
		return { dom: quote, contentDOM: quote };
	}

	const dom = document.createElement('div');
	dom.className = `relative my-3 rounded-md border-l-4 px-4 py-2 ${
		activity ? ACTIVITY_CALLOUT_CLASSES : CALLOUT_CLASSES[callout!]
	}`;
	if (activity) dom.dataset.activity = activity;
	else dom.dataset.callout = callout!;

	const labelText = activity ? ACTIVITY_KIND_LABELS[activity] : DETAIL_KIND_LABELS[callout!];
	const labelClasses = `text-sm font-semibold ${
		activity ? ACTIVITY_LABEL_CLASSES : CALLOUT_LABEL_CLASSES[callout!]
	}`;

	// Lu une fois : la vue est reconstruite si l'éditeur change de mode (`update`)
	const editable = editor.isEditable;
	const header = document.createElement('div');
	header.contentEditable = 'false';
	header.className = 'relative mb-1 select-none';
	let menu: HTMLDivElement | null = null;

	function closeMenu(): void {
		menu?.remove();
		menu = null;
		document.removeEventListener('mousedown', onOutside, true);
	}

	function onOutside(event: MouseEvent): void {
		if (!header.contains(event.target as Node)) closeMenu();
	}

	function setKind(kind: ActivityKind): void {
		const pos = getPos();
		if (pos === undefined) return;
		const current = view.state.doc.nodeAt(pos);
		if (!current) return;
		view.dispatch(
			view.state.tr.setNodeMarkup(pos, undefined, {
				...current.attrs,
				activity: kind,
				callout: null
			})
		);
		editor.commands.focus();
	}

	function unwrap(): void {
		const pos = getPos();
		if (pos === undefined) return;
		const current = view.state.doc.nodeAt(pos);
		if (!current) return;
		editor
			.chain()
			.focus()
			.setTextSelection({ from: pos + 1, to: pos + current.nodeSize - 1 })
			.lift('blockquote')
			.run();
	}

	function menuButton(text: string, onclick: () => void, current = false): HTMLButtonElement {
		const button = document.createElement('button');
		button.type = 'button';
		button.setAttribute('role', 'menuitem');
		button.textContent = text;
		button.className = `block w-full rounded px-3 py-1.5 text-left text-sm hover:bg-accent ${
			current ? 'font-semibold text-primary' : ''
		}`;
		button.addEventListener('mousedown', (e) => e.preventDefault());
		button.addEventListener('click', (e) => {
			e.preventDefault();
			closeMenu();
			onclick();
		});
		return button;
	}

	function openMenu(): void {
		if (menu) return closeMenu();
		menu = document.createElement('div');
		menu.setAttribute('role', 'menu');
		menu.setAttribute('aria-label', 'Type de l’encadré');
		menu.className =
			'absolute top-full left-0 z-50 mt-1 min-w-44 rounded-md border border-border bg-popover p-1 text-popover-foreground shadow-md';
		for (const kind of ACTIVITY_KINDS) {
			menu.appendChild(
				menuButton(ACTIVITY_KIND_LABELS[kind], () => setKind(kind), kind === activity)
			);
		}
		const separator = document.createElement('div');
		separator.className = 'my-1 h-px bg-border';
		menu.appendChild(separator);
		menu.appendChild(menuButton('Retirer l’encadré', unwrap));
		header.appendChild(menu);
		document.addEventListener('mousedown', onOutside, true);
	}

	if (activity && editable) {
		const label = document.createElement('button');
		label.type = 'button';
		label.className = `${labelClasses} cursor-pointer rounded px-1 -mx-1 hover:bg-primary/10`;
		label.textContent = `${labelText} ▾`;
		label.title = 'Changer de type ou retirer l’encadré';
		label.setAttribute('aria-haspopup', 'menu');
		label.addEventListener('mousedown', (e) => e.preventDefault());
		label.addEventListener('click', (e) => {
			e.preventDefault();
			openMenu();
		});
		header.appendChild(label);
	} else {
		const label = document.createElement('span');
		label.className = labelClasses;
		label.textContent = labelText;
		header.appendChild(label);
	}

	const content = document.createElement('div');
	// Pas de marge au-dessus du premier paragraphe : l'étiquette le touche, comme à l'affichage
	content.className = '[&>*:first-child]:mt-0 [&>*:last-child]:mb-0';
	dom.append(header, content);

	return {
		dom,
		contentDOM: content,
		// Changement de type : vue reconstruite
		update: (next) =>
			editor.isEditable === editable &&
			next.type === node.type &&
			next.attrs.activity === node.attrs.activity &&
			next.attrs.callout === node.attrs.callout,
		stopEvent: (event) => header.contains(event.target as Node),
		ignoreMutation: (mutation) =>
			mutation.type !== 'selection' && !content.contains(mutation.target),
		destroy: closeMenu
	};
}

// ============================================================================
// EXTENSION
// ============================================================================

export const ActivityCallout = Extension.create<Record<string, never>, ActivityCalloutStorage>({
	name: 'activityCallout',

	addStorage() {
		return { enabled: false };
	},

	addGlobalAttributes() {
		return [
			{
				types: ['blockquote'],
				attributes: {
					callout: {
						default: null,
						parseHTML: (element) => element.getAttribute('data-callout'),
						renderHTML: (attrs) => (attrs.callout ? { 'data-callout': attrs.callout } : {})
					},
					activity: {
						default: null,
						parseHTML: (element) => element.getAttribute('data-activity'),
						renderHTML: (attrs) => (attrs.activity ? { 'data-activity': attrs.activity } : {})
					}
				}
			}
		];
	},

	addCommands() {
		return {
			setActivityCallout:
				(kind) =>
				({ state, tr, dispatch, chain }) => {
					const { $from, empty } = state.selection;
					// Dans une citation : son type change (pas d'encadré dans un encadré)
					for (let depth = $from.depth; depth > 0; depth--) {
						const quote = $from.node(depth);
						if (quote.type.name === 'blockquote') {
							if (dispatch) {
								tr.setNodeMarkup($from.before(depth), undefined, {
									...quote.attrs,
									activity: kind,
									callout: null
								});
							}
							return true;
						}
					}
					// Curseur dans une ligne écrite : encadré vide inséré juste après elle
					// (dans un élément de liste : après l'élément, pas après la liste)
					if (empty && $from.parent.content.size > 0) {
						const after = $from.after($from.depth);
						return chain()
							.insertContentAt(after, {
								type: 'blockquote',
								attrs: { activity: kind },
								content: [{ type: 'paragraph' }]
							})
							.setTextSelection(after + 2)
							.run();
					}
					// Ligne vide ou sélection : elle passe dans l'encadré
					return chain().wrapIn('blockquote', { activity: kind }).run();
				}
		};
	},

	addProseMirrorPlugins() {
		const editor = this.editor;
		return [
			new Plugin({
				key: new PluginKey('activityCalloutView'),
				props: {
					nodeViews: {
						blockquote: (node, view, getPos) => createBlockquoteView(editor, node, view, getPos)
					}
				}
			}),
			Suggestion<SuggestionItem>({
				editor,
				char: '/',
				pluginKey: new PluginKey('activityCalloutSuggestion'),
				// `/` en début de ligne seulement : au milieu d'une phrase, c'est un `/`
				startOfLine: true,
				allowSpaces: false,
				allow: () => editor.storage.activityCallout.enabled && !isInsideBlockquote(editor),
				items: ({ query }) => activityItemsForQuery(query),
				command: ({ editor: ed, range, props }) => {
					if (!isActivityKind(props.id)) return;
					ed.chain().focus().deleteRange(range).wrapIn('blockquote', { activity: props.id }).run();
				},
				render: () =>
					createSuggestionRenderer({
						type: 'activity',
						prefix: '',
						noResultsText: 'Aucun type d’encadré (Échap pour écrire un « / »)'
					})
			})
		];
	}
});
