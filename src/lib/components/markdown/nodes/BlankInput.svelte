<!--
	BlankInput Component
	====================

	Renders an inline input field for fill-in-the-blank questions.
	Integrates naturally within text flow (display: inline-block).

	Features:
	- Inline rendering within text flow
	- Validation state styling (correct/unoptimal/incorrect/neutral)
	- Keyboard handling (Enter to submit)
	- Mots proposés pendant la frappe (`suggestions`) : liste sous la case dès 2 lettres ;
	  toucher un mot, ou flèches puis Entrée, remplit la case sans valider
	- Accessibility support (aria-label, aria-invalid)

	@see BlankInputProps in types.ts for prop definitions
	@see ParagraphNode.svelte for rendering context
	@module components/markdown/nodes/BlankInput
-->
<script lang="ts">
	import { tick } from 'svelte';
	import { cn } from '#lib/utils.ts';
	import { suggestWords } from '#lib/questions/word-pool.ts';

	interface Props {
		/** 1-based index of the blank */
		index: number;
		/** Current value */
		value?: string;
		/** Disabled (read-only) */
		disabled?: boolean;
		/** Validation state: true=correct, false=incorrect, null=not validated */
		isCorrect?: boolean | null;
		/** Juste mais forme non optimale (ambre) ; seulement avec `isCorrect: true` */
		unoptimal?: boolean;
		/** Mots proposés pendant la frappe ; absents, la case est un champ ordinaire */
		suggestions?: readonly string[];
		/** Callback when value changes */
		onValueChange?: (value: string) => void;
		/** Callback when user submits (Enter key) */
		onSubmit?: () => void;
		/** Additional CSS classes */
		class?: string;
	}

	let {
		index,
		value = $bindable(''),
		disabled = false,
		isCorrect = null,
		unoptimal = false,
		suggestions = [],
		onValueChange,
		onSubmit,
		class: className = ''
	}: Props = $props();

	// Largeur minimale d'une case vide, en caractères
	const MIN_FIELD_SIZE = 4;

	// Identifiant du libellé d'état (lu par aria-describedby)
	const uid = $props.id();
	const stateId = `${uid}-etat`;
	const listId = `${uid}-mots`;

	// Écart entre la case et la liste, et marge au bord de l'écran, en pixels
	const LIST_GAP = 4;
	/** Bordures haute et basse, que `scrollHeight` ne compte pas */
	const LIST_BORDERS = 2;

	let input = $state<HTMLInputElement>();
	let list = $state<HTMLElement>();
	/** Ouverte par la frappe seulement : ni par le focus, ni par une valeur venue d'ailleurs */
	let listOpen = $state(false);
	let highlighted = $state(-1);

	const words = $derived(
		listOpen && !disabled && isCorrect === null ? suggestWords(value, suggestions) : []
	);

	// L'état ne doit pas passer par la seule couleur : libellé pour lecteur d'écran
	const STATE_LABELS = {
		correct: 'réponse juste',
		unoptimal: 'réponse juste, forme à améliorer',
		incorrect: 'réponse fausse'
	} as const;

	/**
	 * Handle input events - update value and notify parent
	 */
	function handleInput(event: Event) {
		const target = event.target as HTMLInputElement;
		value = target.value;
		openList();
		onValueChange?.(value);
	}

	/** Liste rouverte à chaque frappe, sans mot choisi */
	function openList() {
		listOpen = suggestions.length > 0;
		highlighted = -1;
		void placeList();
	}

	function closeList() {
		listOpen = false;
		highlighted = -1;
	}

	/**
	 * Liste collée sous la case, au-dessus si la place manque. Dans la couche du dessus
	 * (`popover`) : ni coupée par une carte, ni déplacée par sa rotation. La partie visible
	 * est celle de `visualViewport` : le clavier du téléphone en cache le bas.
	 */
	async function placeList() {
		await tick();
		if (!input || !list) return;
		// iOS 16 n'a pas `popover` : la liste reste une boîte fixe ordinaire
		if (typeof list.showPopover === 'function' && !list.matches(':popover-open')) {
			list.showPopover();
		}
		const view = window.visualViewport;
		const viewTop = view?.offsetTop ?? 0;
		const viewLeft = view?.offsetLeft ?? 0;
		const viewBottom = viewTop + (view?.height ?? window.innerHeight);
		const viewRight = viewLeft + (view?.width ?? window.innerWidth);
		const box = input.getBoundingClientRect();
		const below = viewBottom - box.bottom - 2 * LIST_GAP;
		const above = box.top - viewTop - 2 * LIST_GAP;
		// Hauteur voulue lue sans lever `maxHeight` : le défilement de la liste est gardé
		const isBelow = list.scrollHeight + LIST_BORDERS <= below || below >= above;
		list.style.maxHeight = `${Math.max(0, isBelow ? below : above)}px`;
		list.style.top = `${isBelow ? box.bottom + LIST_GAP : box.top - LIST_GAP - list.offsetHeight}px`;
		const maxLeft = viewRight - list.offsetWidth - LIST_GAP;
		list.style.left = `${Math.max(viewLeft + LIST_GAP, Math.min(box.left, maxLeft))}px`;
	}

	/** Un lecteur d'écran peut porter le focus sur un mot : la liste reste ouverte */
	function handleBlur(event: FocusEvent) {
		if (event.relatedTarget instanceof Node && list?.contains(event.relatedTarget)) return;
		closeList();
	}

	/** Remplit la case sans valider : l'élève peut encore changer d'avis */
	function chooseWord(word: string) {
		value = word;
		closeList();
		input?.focus();
		onValueChange?.(word);
	}

	/** Touche de la liste ouverte ; `true` si la liste l'a prise */
	function handleListKey(key: string): boolean {
		if (words.length === 0) return false;
		if (key === 'ArrowDown') highlighted = (highlighted + 1) % words.length;
		else if (key === 'ArrowUp') highlighted = highlighted <= 0 ? words.length - 1 : highlighted - 1;
		else if (key === 'Escape') closeList();
		else if (key === 'Enter' && highlighted >= 0) chooseWord(words[highlighted]);
		else return false;
		void tick().then(() =>
			list?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: 'nearest' })
		);
		return true;
	}

	/**
	 * Handle keydown - submit on Enter
	 */
	function handleKeydown(event: KeyboardEvent) {
		// Composition en cours (accents, clavier prédictif) : la touche n'est pas pour nous
		if (event.isComposing) return;
		if (handleListKey(event.key)) {
			event.preventDefault();
			event.stopPropagation();
			return;
		}
		if (event.key === 'Enter') {
			event.preventDefault();
			closeList();
			onSubmit?.();
		}
	}

	// La page défile, ou le clavier du téléphone s'ouvre (`visualViewport` seul le dit sur
	// iPhone) : la liste ouverte suit la case
	$effect(() => {
		if (words.length === 0) return;
		const follow = (event: Event) => {
			// Défiler DANS la liste ne la déplace pas
			if (event.target !== list) void placeList();
		};
		const view = window.visualViewport;
		window.addEventListener('scroll', follow, { capture: true, passive: true });
		window.addEventListener('resize', follow);
		view?.addEventListener('resize', follow);
		view?.addEventListener('scroll', follow);
		return () => {
			window.removeEventListener('scroll', follow, { capture: true });
			window.removeEventListener('resize', follow);
			view?.removeEventListener('resize', follow);
			view?.removeEventListener('scroll', follow);
		};
	});

	// État d'affichage : la forme non optimale (ambre) n'existe que sur une réponse juste
	let validationState: 'correct' | 'unoptimal' | 'incorrect' | undefined = $derived(
		isCorrect === true
			? unoptimal
				? 'unoptimal'
				: 'correct'
			: isCorrect === false
				? 'incorrect'
				: undefined
	);

	/**
	 * Largeur à la mesure du mot (David, 2026-12-15) : sans `size`, un champ texte
	 * fait 20 caractères, et la case encadrée dépasse de loin « isocèle ». `size`
	 * suit la saisie ; `field-sizing: content` (CSS) ajuste au plus près là où il existe.
	 */
	const fieldSize = $derived(Math.max(MIN_FIELD_SIZE, [...value].length + 1));

	/**
	 * Compute CSS classes based on validation state
	 */
	let inputClasses = $derived(
		cn(
			// Base styles
			'inline-block min-w-16 w-auto [field-sizing:content]',
			'px-2 py-0.5',
			'border-2 rounded-md',
			'font-inherit text-inherit leading-normal',
			'align-baseline',
			'bg-background',
			// Focus state
			'focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-1',
			// Désactivée : estompée seulement sans verdict ; après « Valider », la réponse
			// jugée reste lisible (David, 2026-12-15)
			'disabled:cursor-not-allowed',
			!validationState && isCorrect !== false && 'disabled:opacity-50',
			// Validation states
			// Couleurs de la correction (`--color-answer-*`) : mêmes qu'au verso
			validationState === 'correct' && 'border-answer-correct bg-answer-correct/15',
			validationState === 'unoptimal' && 'border-answer-unoptimal bg-answer-unoptimal/15',
			isCorrect === false && 'border-answer-incorrect bg-answer-incorrect/15',
			isCorrect === null && 'border-border',
			// Custom classes
			className
		)
	);
</script>

<input
	bind:this={input}
	type="text"
	{value}
	{disabled}
	oninput={handleInput}
	onkeydown={handleKeydown}
	onblur={handleBlur}
	role={suggestions.length > 0 ? 'combobox' : undefined}
	aria-autocomplete={suggestions.length > 0 ? 'list' : undefined}
	aria-expanded={suggestions.length > 0 ? words.length > 0 : undefined}
	aria-controls={words.length > 0 ? listId : undefined}
	aria-activedescendant={highlighted >= 0 && words.length > 0
		? `${listId}-${highlighted}`
		: undefined}
	class={inputClasses}
	size={fieldSize}
	aria-label="Réponse {index}"
	aria-invalid={isCorrect === false ? 'true' : undefined}
	aria-describedby={validationState ? stateId : undefined}
	data-state={validationState}
	autocomplete="off"
	spellcheck="false"
/>{#if validationState}<span id={stateId} class="sr-only">{STATE_LABELS[validationState]}</span
	>{/if}{#if words.length > 0}<!-- Des `span` : la case vit dans un paragraphe, où `ul` et `div` sont interdits.
	`mousedown` annulé : toucher un mot ne prend pas le focus, le clavier reste ouvert --><span
		bind:this={list}
		id={listId}
		popover="manual"
		role="listbox"
		tabindex="-1"
		aria-label="Mots proposés"
		class="fixed inset-auto m-0 w-max max-w-[calc(100vw-0.5rem)] overflow-y-auto rounded-md border bg-popover p-1 text-base text-popover-foreground shadow-md"
		onmousedown={(event) => event.preventDefault()}
		>{#each words as word, rank (word)}<!-- svelte-ignore a11y_click_events_have_key_events (clavier : flèches et Entrée, dans la case) --><span
				id="{listId}-{rank}"
				role="option"
				tabindex="-1"
				aria-selected={rank === highlighted}
				class="flex min-h-11 cursor-pointer items-center rounded-sm px-3 hover:bg-accent hover:text-accent-foreground aria-selected:bg-accent aria-selected:text-accent-foreground"
				onclick={() => chooseWord(word)}>{word}</span
			>{/each}</span
	>{/if}
