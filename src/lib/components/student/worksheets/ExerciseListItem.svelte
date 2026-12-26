<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import InlineMarkdown from '#lib/components/markdown/InlineMarkdown.svelte';
	import GreatClassicBadge from '#lib/components/exercises/GreatClassicBadge.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { CheckCircle, AlertCircle, BookOpen, Star } from '@lucide/svelte';
	import type { StudentExerciseView } from '#lib/types/worksheets.ts';
	import type { MasteryStatus } from '#lib/types/exercise-mastery.ts';

	interface Props {
		exercise: StudentExerciseView;
		/** Numéro affiché : rang, ou numéro d'une déclinaison (« 3+ », ADR 0050) */
		index: number | string;
		masteryStatus?: MasteryStatus;
		onclick: () => void;
	}

	let { exercise, index, masteryStatus, onclick }: Props = $props();

	let hasCorrection = $derived(exercise.correction_visible && exercise.correction !== null);
	let pointsLabel = $derived(
		exercise.points !== null ? `${exercise.points} point${exercise.points !== 1 ? 's' : ''}` : null
	);
</script>

<div
	class="flex w-full items-center gap-3 rounded-lg border bg-card p-4 {exercise.is_essential
		? 'border-l-[3px] border-l-amber-500'
		: ''}"
>
	<!-- Clickable area for opening exercise -->
	<button
		type="button"
		{onclick}
		class="flex flex-1 items-center gap-3 text-left transition-colors hover:opacity-80"
		aria-label="Ouvrir la {lore.learning.exercise} {index}"
	>
		<!-- Essential star indicator -->
		{#if exercise.is_essential}
			<Star
				class="h-5 w-5 flex-shrink-0 fill-amber-500 text-amber-500"
				aria-label="{lore.learning.exercise} indispensable"
			/>
		{/if}

		<div
			class="flex h-10 w-10 flex-shrink-0 items-center justify-center rounded-full bg-primary/10 text-primary"
		>
			<span class="text-sm font-semibold">{index}</span>
		</div>

		<div class="flex-1">
			<div class="flex items-center gap-2">
				<span class="font-medium"
					>{lore.learning.exercise}
					{index}{#if exercise.title}&nbsp;: <InlineMarkdown content={exercise.title} />{/if}</span
				>
				{#if hasCorrection}
					<BookOpen
						class="h-4 w-4 text-green-600 dark:text-green-500"
						aria-label="Correction disponible"
					/>
				{/if}
			</div>
			{#if exercise.great_classic}
				<div class="mt-1"><GreatClassicBadge /></div>
			{/if}
			{#if exercise.custom_instructions}
				<p class="mt-0.5 line-clamp-1 text-sm text-muted-foreground">
					{exercise.custom_instructions}
				</p>
			{/if}
		</div>

		<div class="flex items-center gap-2">
			{#if pointsLabel}
				<Badge variant="outline" class="font-normal">
					{pointsLabel}
				</Badge>
			{/if}

			{#if masteryStatus === 'mastered'}
				<CheckCircle class="h-5 w-5 text-green-600" aria-label="Maîtrisé" />
			{:else if masteryStatus === 'needs_review'}
				<AlertCircle class="h-5 w-5 text-amber-500" aria-label="À retravailler" />
			{/if}
		</div>
	</button>
</div>
