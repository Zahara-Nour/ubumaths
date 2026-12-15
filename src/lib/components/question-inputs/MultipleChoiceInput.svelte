<!--
	Multiple Choice Input Component
	================================

	Displays choices as buttons with selection tracking.
	Supports single or multiple answer selection.

	Props:
	- choices: Array of choices with content (ResolvedMarkdown) and correctness
	- selectedIndexes: Array of selected choice indexes (bindable)
	- multipleAnswers: Whether multiple selections are allowed (affiche la consigne
	  « Coche la ou les bonnes réponses. »)
	- disabled: Whether inputs are disabled
	- showValidation: Whether to show correct/incorrect indicators
	- onSubmit: Callback when a choice is clicked (in single-answer mode)
	- onSelectionChange: positions cochées après chaque clic (case « choix » de
	  `FillBlanksInput`, qui en tire la valeur de la case)
	- label: nom accessible du groupe (« Choix » ; « Case 2 : choix » pour une case)
-->

<script lang="ts">
	import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import { provideFigureInChoice } from '#lib/components/markdown/figure-in-choice.ts';
	import type { GenericFunctionConfig } from '#lib/mathAST/index.ts';
	import { Check, X, Circle, CircleDot, Square, SquareCheck } from '@lucide/svelte';
	import { cn } from '#lib/utils.ts';
	import { MULTIPLE_ANSWERS_INSTRUCTION } from '#lib/questions/feedback.ts';
	import { monnaieChoiceSize } from '#lib/ubumark/utils/monnaie-choix.ts';

	interface Choice {
		/** Choice content as resolved markdown string */
		content: ResolvedMarkdown;
		/** For shuffled choices - original index before shuffling */
		originalIndex?: number;
		/** For validation mode - whether this choice is correct */
		isCorrect?: boolean;
	}

	interface Props {
		choices: Choice[];
		selectedIndexes?: number[];
		multipleAnswers?: boolean;
		disabled?: boolean;
		showValidation?: boolean;
		onSubmit?: (index: number) => void;
		/** Positions cochées (ordre affiché) après chaque clic */
		onSelectionChange?: (indexes: number[]) => void;
		/** Nom accessible du groupe de choix */
		label?: string;
		/** Fonctions déclarées par le modèle (`P(x)`), pour les formules `~…~` ; absent : défauts */
		genericFunctions?: GenericFunctionConfig;
	}

	let {
		choices,
		selectedIndexes = $bindable([]),
		multipleAnswers = false,
		disabled = false,
		showValidation = false,
		onSubmit,
		onSelectionChange,
		label = 'Choix',
		genericFunctions
	}: Props = $props();

	// Une figure dans un choix n'y pose pas de bouton à elle (« Agrandir » du bloc solide)
	provideFigureInChoice();

	// Pièces et billets : tous les choix à la même échelle, d'après le plus large
	let monnaieSize = $derived(monnaieChoiceSize(choices.map((c) => c.content)));

	// Toggle choice selection
	function toggleChoice(index: number) {
		if (disabled) return;

		if (multipleAnswers) {
			// Multiple selection: toggle in array
			if (selectedIndexes.includes(index)) {
				selectedIndexes = selectedIndexes.filter((i) => i !== index);
			} else {
				selectedIndexes = [...selectedIndexes, index];
			}
		} else {
			// Single selection: replace array
			selectedIndexes = [index];
		}
		onSelectionChange?.(selectedIndexes);

		// Trigger submit callback for single-answer mode
		if (!multipleAnswers && onSubmit) {
			onSubmit(index);
		}
	}

	/**
	 * Choix qui est un schéma en barres : la lettre au-dessus, le dessin sur toute la
	 * largeur du bouton (E99 : à côté de la lettre, 8 cases « 88 » tombaient à 9,5 px)
	 */
	function isSchemaBarres(content: string): boolean {
		return content.trimStart().startsWith('```schema-barres');
	}

	// Check if choice is selected
	function isSelected(index: number): boolean {
		return selectedIndexes.includes(index);
	}

	// Flèches : passer d'un choix à l'autre (Espace / Entrée choisissent, bouton natif)
	function handleKeydown(event: KeyboardEvent) {
		const step =
			event.key === 'ArrowDown' || event.key === 'ArrowRight'
				? 1
				: event.key === 'ArrowUp' || event.key === 'ArrowLeft'
					? -1
					: 0;
		if (step === 0) return;
		const grid = event.currentTarget as HTMLElement;
		const buttons = [...grid.querySelectorAll<HTMLButtonElement>('.choice-button')];
		const current = buttons.indexOf(document.activeElement as HTMLButtonElement);
		if (current === -1) return;
		event.preventDefault();
		buttons[(current + step + buttons.length) % buttons.length].focus();
	}

	// Get choice letter (A, B, C, ...)
	function getChoiceLetter(index: number): string {
		return String.fromCharCode(65 + index);
	}
</script>

<div class="multiple-choice-container">
	<!-- Consigne d'un QCM à plusieurs réponses (V2, Q107 b) : sous l'énoncé, avant
	     les choix, partout (entraînement, flash-cards, en classe, après correction) -->
	{#if multipleAnswers}
		<p class="multiple-answers-instruction">{MULTIPLE_ANSWERS_INSTRUCTION}</p>
	{/if}

	<!-- Choice buttons -->
	<!-- Réponse unique : groupe radio ; plusieurs réponses : groupe de cases (Q109 a) -->
	<div
		class="choices-grid"
		role={multipleAnswers ? 'group' : 'radiogroup'}
		aria-label={label}
		onkeydown={handleKeydown}
	>
		{#each choices as choice, i (i)}
			{@const selected = isSelected(i)}
			{@const correct = showValidation && choice.isCorrect}
			{@const incorrect = showValidation && !choice.isCorrect && selected}

			<button
				type="button"
				class={cn(
					'choice-button',
					selected && !showValidation && 'selected',
					correct && 'correct',
					incorrect && 'incorrect',
					disabled && 'disabled',
					isSchemaBarres(choice.content) && 'figure-dessous'
				)}
				role={multipleAnswers ? 'checkbox' : 'radio'}
				aria-checked={selected}
				onclick={() => toggleChoice(i)}
				{disabled}
			>
				<!-- Indicateur décoratif : case ☐ / ☑ (plusieurs réponses), rond ○ / ● (une seule) -->
				<span class="choice-indicator">
					{#if multipleAnswers}
						{#if selected}
							<SquareCheck class="h-5 w-5" aria-hidden="true" data-indicator="square-check" />
						{:else}
							<Square class="h-5 w-5" aria-hidden="true" data-indicator="square" />
						{/if}
					{:else if selected}
						<CircleDot class="h-5 w-5" aria-hidden="true" data-indicator="circle-dot" />
					{:else}
						<Circle class="h-5 w-5" aria-hidden="true" data-indicator="circle" />
					{/if}
				</span>

				<!-- Choice letter badge -->
				<span class="choice-letter">{getChoiceLetter(i)}</span>

				<!-- Choice content - now a ResolvedMarkdown string rendered directly -->
				<!-- Pas de mot cliquable : le choix est déjà un bouton, un clic sur le mot
				     enverrait la réponse (revue du 2026-10-09) -->
				<div class="choice-content" style:--monnaie-taille={monnaieSize}>
					<MarkdownRenderer content={choice.content} {genericFunctions} lexiconGrade={null} />
				</div>

				<!-- Validation indicator -->
				{#if showValidation}
					<span class="validation-icon">
						{#if correct}
							<Check class="h-5 w-5" />
						{:else if incorrect}
							<X class="h-5 w-5" />
						{/if}
					</span>
				{/if}
			</button>
		{/each}
	</div>

	<!-- Aide de la réponse unique (la consigne « plusieurs réponses » est au-dessus) -->
	{#if !multipleAnswers && !disabled && !showValidation}
		<div class="helper-text">
			<span class="text-xs text-muted-foreground"> Choisis une réponse. </span>
		</div>
	{/if}
</div>

<style>
	.multiple-choice-container {
		width: 100%;
	}

	.multiple-answers-instruction {
		margin-bottom: calc(0.75rem * var(--font-scale, 1));
		font-size: calc(0.875rem * var(--font-scale, 1));
		font-weight: 600;
	}

	.choices-grid {
		display: grid;
		gap: calc(0.75rem * var(--font-scale, 1));
		grid-template-columns: repeat(1, 1fr);
	}

	.choice-button {
		position: relative;
		display: flex;
		align-items: center;
		gap: calc(0.75rem * var(--font-scale, 1));
		padding: calc(1rem * var(--font-scale, 1));
		font-size: calc(1rem * var(--font-scale, 1));
		text-align: left;
		border: 2px solid var(--color-border);
		border-radius: calc(0.5rem * var(--font-scale, 1));
		background: var(--color-background);
		cursor: pointer;
		transition: all 0.2s ease;
	}

	.choice-button:hover:not(.disabled) {
		border-color: var(--color-primary);
		background: color-mix(in srgb, var(--color-muted) 50%, transparent);
		transform: translateY(-2px);
		box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
	}

	.choice-button:active:not(.disabled) {
		transform: translateY(0);
	}

	.choice-button.selected {
		border-color: var(--color-primary);
		background: color-mix(in srgb, var(--color-primary) 10%, transparent);
	}

	.choice-button.correct {
		border-color: rgb(34, 197, 94); /* green-600 */
		background: rgb(220, 252, 231); /* green-100 */
		color: rgb(22, 101, 52); /* green-900 */
	}

	:global(.dark) .choice-button.correct {
		border-color: rgb(34, 197, 94);
		background: rgb(20, 83, 45); /* green-950 */
		color: rgb(187, 247, 208); /* green-200 */
	}

	.choice-button.incorrect {
		border-color: rgb(220, 38, 38); /* red-600 */
		background: rgb(254, 226, 226); /* red-100 */
		color: rgb(127, 29, 29); /* red-900 */
	}

	:global(.dark) .choice-button.incorrect {
		border-color: rgb(220, 38, 38);
		background: rgb(69, 10, 10); /* red-950 */
		color: rgb(254, 202, 202); /* red-200 */
	}

	.choice-button.disabled {
		opacity: 0.5;
		cursor: not-allowed;
	}

	.choice-indicator {
		display: inline-flex;
		flex-shrink: 0;
		color: var(--color-muted-foreground);
	}

	.choice-button.selected .choice-indicator {
		color: var(--color-primary);
	}

	.choice-letter {
		display: inline-flex;
		align-items: center;
		justify-content: center;
		min-width: calc(2rem * var(--font-scale, 1));
		min-height: calc(2rem * var(--font-scale, 1));
		padding: calc(0.25rem * var(--font-scale, 1));
		font-weight: 700;
		font-size: calc(0.875rem * var(--font-scale, 1));
		border-radius: calc(0.375rem * var(--font-scale, 1));
		background: var(--color-muted);
		color: var(--color-foreground);
	}

	.choice-button.selected .choice-letter {
		background: var(--color-primary);
		color: var(--color-primary-foreground);
	}

	.choice-button.correct .choice-letter {
		background: rgb(34, 197, 94); /* green-600 */
		color: white;
	}

	.choice-button.incorrect .choice-letter {
		background: rgb(220, 38, 38); /* red-600 */
		color: white;
	}

	.choice-content {
		flex: 1;
		min-width: 0;
		/* Horloge d'un choix (bloc ```horloge sans taille:) : 3 cm au lieu de 4 */
		--horloge-taille: 3cm;
		/* Collection d'un choix (bloc ```collection sans taille:) : 3 cm pleine largeur */
		--collection-taille: 3cm;
		/* Assemblage de cubes d'un choix (bloc ```cubes) : 3 cm au plus */
		--espace-taille: 3cm;
		/* Monnaie d'un choix (bloc ```monnaie sans taille:) : 10 cm, réduits ensemble si la colonne
		   est trop étroite (`monnaieChoiceSize`, qui mesure la colonne en `cqw`) */
		container-type: inline-size;
	}

	/* Schéma en barres : lettre et indicateur sur une ligne, le dessin dessous, pleine largeur */
	.choice-button.figure-dessous {
		flex-wrap: wrap;
	}

	.choice-button.figure-dessous .choice-content {
		order: 1;
		flex-basis: 100%;
	}

	.choice-button.figure-dessous .validation-icon {
		margin-left: auto;
	}

	/* Images within choice content (rendered by MarkdownRenderer) */
	.choice-content :global(img) {
		max-width: 100%;
		max-height: calc(12rem * var(--font-scale, 1));
		border-radius: calc(0.375rem * var(--font-scale, 1));
		object-fit: contain;
	}

	.validation-icon {
		display: inline-flex;
		align-items: center;
	}

	.helper-text {
		margin-top: calc(0.5rem * var(--font-scale, 1));
		font-size: calc(0.75rem * var(--font-scale, 1));
		color: var(--color-muted-foreground);
	}

	/* Responsive: 2 columns on medium screens */
	@media (min-width: 640px) {
		.choices-grid {
			grid-template-columns: repeat(2, 1fr);
		}
	}
</style>
