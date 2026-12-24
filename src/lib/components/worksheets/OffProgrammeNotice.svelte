<!--
	OffProgrammeNotice
	==================
	Prévient, sans bloquer, qu'une évaluation écrite contient des exercices hors
	programme (`exercises.off_programme`, ADR 0058). Rien sur les autres types de fiche.

	Props:
	- exercises: exercices de la version affichée
	- type: type de la fiche
-->

<script lang="ts">
	import type { WorksheetExerciseWithExercise, WorksheetType } from '#lib/types/worksheets.ts';

	// Types

	interface Props {
		exercises?: WorksheetExerciseWithExercise[];
		type: WorksheetType;
		class?: string;
	}

	// Variables

	let { exercises = [], type, class: className = '' }: Props = $props();

	const titles = $derived(
		type === 'assessment'
			? exercises
					.filter((line) => line.exercise?.off_programme)
					.map((line) => line.exercise?.title ?? 'sans titre')
			: []
	);
</script>

{#if titles.length > 0}
	<div class="rounded-md border border-amber-500/50 bg-amber-500/10 px-4 py-3 text-sm {className}">
		<p class="font-medium text-foreground">
			{titles.length}
			{titles.length > 1 ? 'exercices' : 'exercice'} hors programme
		</p>
		<p class="mt-1 text-muted-foreground">
			Une évaluation écrite ne devrait porter que sur le programme : {titles.join(', ')}
		</p>
	</div>
{/if}
