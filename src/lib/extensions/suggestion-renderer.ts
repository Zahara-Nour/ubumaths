/**
 * Suggestion Popup Renderer
 * =========================
 *
 * Shared utility for rendering autocomplete suggestion popups
 * for hashtags and mentions using tippy.js for positioning.
 *
 * @module extensions/suggestion-renderer
 */

import tippy, { type Instance as TippyInstance } from 'tippy.js';
import type { SuggestionProps, SuggestionKeyDownProps } from '@tiptap/suggestion';

/**
 * Configuration for suggestion items
 */
export interface SuggestionItem {
	/** Unique identifier for the item */
	id: string;
	/** Display label shown in the popup */
	label: string;
	/** Optional secondary text (e.g., display name for mentions) */
	description?: string;
	/**
	 * En-tête de regroupement, affichée au-dessus du premier élément qui la
	 * porte. Sert au sélecteur de ressources : sans elle, 128 exercices noient
	 * les 12 fiches. Les éléments doivent arriver DÉJÀ groupés — la popup ne
	 * réordonne rien, elle ne fait qu'insérer les titres.
	 */
	group?: string;
}

/**
 * Configuration for the suggestion renderer
 */
export interface SuggestionRendererConfig {
	/** Type of suggestion (affects styling) */
	type: 'hashtag' | 'mention' | 'resource' | 'activity';
	/** Prefix character shown before each item */
	prefix: string;
	/** CSS class for the popup container */
	popupClass?: string;
	/** CSS class for each item */
	itemClass?: string;
	/** Text shown when no results match */
	noResultsText?: string;
	/**
	 * Texte de l'état vide, calculé depuis la requête en cours.
	 *
	 * « Aucun résultat » est un MENSONGE quand rien n'a été cherché : une requête
	 * trop courte, ou une recherche en échec, produisent la même liste vide qu'une
	 * recherche aboutie sans correspondance. Ce rappel permet de les distinguer.
	 * À défaut, `noResultsText` s'applique comme avant.
	 */
	emptyText?: (query: string) => string;
}

/**
 * Internal state for the suggestion popup
 */
interface SuggestionState {
	items: SuggestionItem[];
	selectedIndex: number;
	command: (item: SuggestionItem) => void;
	/** Requête en cours, pour que l'état vide puisse dire POURQUOI il est vide. */
	query: string;
}

/**
 * Creates a suggestion renderer factory for TipTap's Suggestion plugin.
 *
 * @param config - Configuration for the renderer
 * @returns Object with render callbacks for Suggestion plugin
 *
 * @example
 * ```typescript
 * const renderer = createSuggestionRenderer({
 *   type: 'hashtag',
 *   prefix: '#',
 *   noResultsText: 'Aucun hashtag trouvé'
 * });
 *
 * Suggestion({
 *   // ... other config
 *   render: () => renderer
 * })
 * ```
 */
export function createSuggestionRenderer(config: SuggestionRendererConfig) {
	const {
		type,
		prefix,
		popupClass = 'suggestion-popup',
		itemClass = 'suggestion-item',
		noResultsText = 'Aucun résultat',
		emptyText = () => noResultsText
	} = config;

	let popup: HTMLDivElement | null = null;
	let tippyInstance: TippyInstance | null = null;
	/**
	 * Les boutons rendus, dans l'ordre de `state.items`.
	 *
	 * Gardés pour pouvoir changer la SÉLECTION sans reconstruire le DOM : c'est
	 * la reconstruction au survol qui rendait le clic impossible (cf.
	 * `refreshSelection`).
	 */
	let itemElements: HTMLButtonElement[] = [];
	let state: SuggestionState = {
		items: [],
		selectedIndex: 0,
		command: () => {},
		query: ''
	};

	/**
	 * Creates the popup DOM structure
	 */
	function createPopupElement(): HTMLDivElement {
		const el = document.createElement('div');
		el.classList.add(popupClass, `suggestion-popup-${type}`);
		el.setAttribute('role', 'listbox');
		el.setAttribute(
			'aria-label',
			type === 'hashtag'
				? 'Suggestions de hashtags'
				: type === 'mention'
					? 'Suggestions de mentions'
					: type === 'activity'
						? 'Types d’encadré'
						: 'Suggestions de ressources'
		);
		return el;
	}

	/**
	 * Renders items in the popup
	 */
	function renderItems(): void {
		const currentPopup = popup;
		if (!currentPopup) return;

		// Clear existing content
		currentPopup.innerHTML = '';
		itemElements = [];

		if (state.items.length === 0) {
			// Show no results message
			const noResults = document.createElement('div');
			noResults.classList.add('suggestion-no-results');
			noResults.textContent = emptyText(state.query);
			currentPopup.appendChild(noResults);
			return;
		}

		// Render each item, en insérant un titre quand le groupe change.
		let currentGroup: string | undefined;
		state.items.forEach((item, index) => {
			if (item.group && item.group !== currentGroup) {
				currentGroup = item.group;
				const heading = document.createElement('div');
				heading.classList.add('suggestion-group');
				heading.setAttribute('role', 'presentation');
				heading.textContent = item.group;
				currentPopup.appendChild(heading);
			}

			const itemEl = document.createElement('button');
			itemEl.classList.add(itemClass);
			itemEl.setAttribute('role', 'option');
			itemEl.setAttribute('aria-selected', String(index === state.selectedIndex));

			if (index === state.selectedIndex) {
				itemEl.classList.add('selected');
			}

			// Create content
			const labelSpan = document.createElement('span');
			labelSpan.classList.add('suggestion-item-label');
			labelSpan.textContent = `${prefix}${item.label}`;
			itemEl.appendChild(labelSpan);

			// Add description if present (for mentions)
			if (item.description) {
				const descSpan = document.createElement('span');
				descSpan.classList.add('suggestion-item-description');
				descSpan.textContent = item.description;
				itemEl.appendChild(descSpan);
			}

			// Garder le focus dans l'éditeur : un bouton qui le vole ferait perdre la
			// position d'insertion entre le `mousedown` et le `click`.
			itemEl.addEventListener('mousedown', (e) => {
				e.preventDefault();
			});

			// Click handler
			itemEl.addEventListener('click', (e) => {
				e.preventDefault();
				e.stopPropagation();
				selectItem(index);
			});

			// Survol : on met à jour la SÉLECTION, jamais le DOM.
			itemEl.addEventListener('mouseenter', () => {
				state.selectedIndex = index;
				refreshSelection();
			});

			itemElements.push(itemEl);
			currentPopup.appendChild(itemEl);
		});
	}

	/**
	 * Met à jour la surbrillance sans reconstruire la liste.
	 *
	 * ⚠️ NE PAS remplacer par `renderItems()`. Le survol appelait cette
	 * reconstruction, qui vide `innerHTML` : le bouton visé était donc détruit et
	 * recréé sous le curseur, entre le `mousedown` et le `mouseup`. Or un
	 * navigateur n'émet un `click` que si les deux tombent sur le MÊME nœud —
	 * cliquer un résultat ne faisait donc rien du tout, et la popup ne se fermait
	 * même pas. Le nœud recréé recevait de surcroît un nouveau `mouseenter`,
	 * relançant la reconstruction en boucle.
	 */
	function refreshSelection(): void {
		itemElements.forEach((element, index) => {
			const selected = index === state.selectedIndex;
			element.classList.toggle('selected', selected);
			element.setAttribute('aria-selected', String(selected));
		});
	}

	/**
	 * Selects an item and executes the command
	 */
	function selectItem(index: number): void {
		const item = state.items[index];
		if (item) {
			state.command(item);
		}
	}

	/**
	 * Updates the selected index with bounds checking
	 */
	function updateSelectedIndex(delta: number): void {
		if (state.items.length === 0) return;

		let newIndex = state.selectedIndex + delta;

		// Wrap around
		if (newIndex < 0) {
			newIndex = state.items.length - 1;
		} else if (newIndex >= state.items.length) {
			newIndex = 0;
		}

		state.selectedIndex = newIndex;
		refreshSelection();

		// Scroll selected item into view
		itemElements[newIndex]?.scrollIntoView({ block: 'nearest' });
	}

	return {
		/**
		 * Called when suggestion popup should appear
		 */
		onStart: (props: SuggestionProps<SuggestionItem>) => {
			popup = createPopupElement();

			state = {
				items: props.items,
				selectedIndex: 0,
				command: props.command,
				query: props.query
			};

			renderItems();

			// Create tippy instance for positioning
			tippyInstance = tippy(document.body, {
				getReferenceClientRect: props.clientRect as () => DOMRect,
				appendTo: () => document.body,
				content: popup,
				showOnCreate: true,
				interactive: true,
				trigger: 'manual',
				placement: 'bottom-start',
				offset: [0, 8],
				// Prevent tippy from stealing focus
				popperOptions: {
					modifiers: [
						{
							name: 'preventOverflow',
							options: {
								boundary: 'viewport',
								padding: 8
							}
						},
						{
							name: 'flip',
							options: {
								fallbackPlacements: ['top-start', 'bottom-end', 'top-end']
							}
						}
					]
				}
			});
		},

		/**
		 * Called when suggestion items change (user types more)
		 */
		onUpdate: (props: SuggestionProps<SuggestionItem>) => {
			state.items = props.items;
			state.query = props.query;
			state.selectedIndex = 0;
			state.command = props.command;

			renderItems();

			// Update position
			if (tippyInstance) {
				tippyInstance.setProps({
					getReferenceClientRect: props.clientRect as () => DOMRect
				});
			}
		},

		/**
		 * Called for keyboard events when popup is open
		 * Returns true if the event was handled
		 */
		onKeyDown: (props: SuggestionKeyDownProps) => {
			const { event } = props;

			// Arrow Down - next item
			if (event.key === 'ArrowDown') {
				updateSelectedIndex(1);
				return true;
			}

			// Arrow Up - previous item
			if (event.key === 'ArrowUp') {
				updateSelectedIndex(-1);
				return true;
			}

			// Enter - select current item
			if (event.key === 'Enter') {
				if (state.items.length > 0) {
					selectItem(state.selectedIndex);
					return true;
				}
			}

			// Escape - close popup (handled by Suggestion plugin)
			if (event.key === 'Escape') {
				return true;
			}

			return false;
		},

		/**
		 * Called when popup should close
		 */
		onExit: () => {
			if (tippyInstance) {
				tippyInstance.destroy();
				tippyInstance = null;
			}
			popup = null;
		}
	};
}
