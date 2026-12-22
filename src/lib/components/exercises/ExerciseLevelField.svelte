<!--
	ExerciseLevelField
	==================
	Niveau d'un exercice dans son éditeur (ADR 0058, PR 4) : le niveau CALCULÉ (lu,
	avec d'où il vient : ses points du programme, à défaut ses notions) et l'exception
	à la main « Possible aussi en… ». Le bandeau quand il n'y a pas de niveau :
	`ExerciseLevelWarning`, hors de la carte repliable.

	Props:
	- level: niveau calculé lu par la page
	- saved: l'exercice existe en base (sinon il n'a pas encore de niveau)
	- extraGrades: « Possible aussi en… » (bindable)
-->

<script lang="ts">
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import GradeBadgeSelector from '#lib/components/GradeBadgeSelector.svelte';
	import { levelProblem, type ExerciseLevel } from '#lib/exercises/level.ts';
	import { formatGradeShort } from '#lib/utils/grades.ts';
	import type { GradeCode } from '#lib/types/grades.ts';
	import { lore } from '#lib/config/lore.ts';

	// Types

	interface Props {
		level?: ExerciseLevel | null;
		saved?: boolean;
		extraGrades: GradeCode[];
	}

	// Variables

	let { level = null, saved = false, extraGrades = $bindable() }: Props = $props();

	let problem = $derived(level ? levelProblem(level) : null);
	let basisText = $derived(
		level?.basis === 'points'
			? 'd’après ses points du programme'
			: 'd’après ses notions (aucun point du programme coché)'
	);
</script>

<div class="space-y-3">
	<div class="space-y-2">
		<Label>Niveau</Label>
		{#if level && level.computed.length > 0}
			<div class="flex flex-wrap items-center gap-2">
				{#each level.computed as grade (grade)}
					<Badge variant="secondary">{formatGradeShort(grade)}</Badge>
				{/each}
				<span class="text-sm text-muted-foreground">{basisText}</span>
			</div>
		{:else if !level && saved}
			<p class="text-sm text-muted-foreground">
				Niveau illisible pour l’instant : rechargez la page.
			</p>
		{:else if !level || problem === 'no_basis'}
			<p class="text-sm text-muted-foreground">
				Calculé une fois cette {lore.learning.exercise} rangée dans une notion.
			</p>
		{:else}
			<p class="text-sm text-muted-foreground">Pas de niveau calculé : voir l’avertissement.</p>
		{/if}
	</div>

	<div class="space-y-2">
		<Label>Possible aussi en…</Label>
		<GradeBadgeSelector bind:value={extraGrades} placeholder="Ajouter un niveau" />
		<p class="text-xs text-muted-foreground">
			Rare : un approfondissement voulu, ou un exercice hors programme.
		</p>
	</div>
</div>
