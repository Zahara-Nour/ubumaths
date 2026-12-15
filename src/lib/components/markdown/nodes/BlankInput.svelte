<!--
	BlankInput Component
	====================

	Renders an inline input field for fill-in-the-blank questions.
	Integrates naturally within text flow (display: inline-block).

	Features:
	- Inline rendering within text flow
	- Validation state styling (correct/unoptimal/incorrect/neutral)
	- Keyboard handling (Enter to submit)
	- Accessibility support (aria-label, aria-invalid)

	@see BlankInputProps in types.ts for prop definitions
	@see ParagraphNode.svelte for rendering context
	@module components/markdown/nodes/BlankInput
-->
<script lang="ts">
	import { cn } from '#lib/utils.ts';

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
		onValueChange,
		onSubmit,
		class: className = ''
	}: Props = $props();

	// Largeur minimale d'une case vide, en caractères
	const MIN_FIELD_SIZE = 4;

	// Identifiant du libellé d'état (lu par aria-describedby)
	const uid = $props.id();
	const stateId = `${uid}-etat`;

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
		onValueChange?.(value);
	}

	/**
	 * Handle keydown - submit on Enter
	 */
	function handleKeydown(event: KeyboardEvent) {
		if (event.key === 'Enter') {
			event.preventDefault();
			onSubmit?.();
		}
	}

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
	type="text"
	{value}
	{disabled}
	oninput={handleInput}
	onkeydown={handleKeydown}
	class={inputClasses}
	size={fieldSize}
	aria-label="Réponse {index}"
	aria-invalid={isCorrect === false ? 'true' : undefined}
	aria-describedby={validationState ? stateId : undefined}
	data-state={validationState}
	autocomplete="off"
	spellcheck="false"
/>{#if validationState}<span id={stateId} class="sr-only">{STATE_LABELS[validationState]}</span
	>{/if}
