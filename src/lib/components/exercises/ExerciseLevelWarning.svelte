<!--
	ExerciseLevelWarning
	====================
	Bandeau de l'éditeur d'un exercice quand il n'a pas de niveau calculé (ADR 0058,
	PR 4) : une notion sans point du programme (« hors programme ou pas encore
	relié »), ou des notions sans niveau commun (des points en ont toujours un). Rien sinon.

	Props:
	- level: niveau calculé lu par la page
	- offProgramme: case « Hors programme » cochée à l'écran (rien à signaler, même avant d'enregistrer)
	- notionLabel: nom d'une notion de l'exercice, d'après son identifiant
-->

<script lang="ts">
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { TriangleAlert } from '@lucide/svelte';
	import { levelProblem, type ExerciseLevel } from '#lib/exercises/level.ts';

	// Types

	interface Props {
		level?: ExerciseLevel | null;
		offProgramme?: boolean;
		notionLabel?: (nodeId: string) => string | undefined;
	}

	// Variables

	let { level = null, offProgramme = false, notionLabel = () => undefined }: Props = $props();

	let problem = $derived(level && !offProgramme ? levelProblem(level) : null);
	let unlinkedNames = $derived(
		(level?.unlinkedNodeIds ?? []).map((id) => notionLabel(id) ?? 'une notion')
	);
</script>

{#if problem === 'unlinked'}
	<Alert.Root
		class="border-amber-300 bg-amber-50 text-amber-900 dark:border-amber-800 dark:bg-amber-950 dark:text-amber-100"
	>
		<TriangleAlert />
		<Alert.Title>Hors programme ou pas encore relié</Alert.Title>
		<Alert.Description class="text-amber-900 dark:text-amber-100">
			{unlinkedNames.length > 1 ? 'Ces notions n’ont' : 'Cette notion n’a'} aucun point du programme :
			{unlinkedNames.map((name) => `« ${name} »`).join(', ')}. Pas de niveau calculé.
		</Alert.Description>
	</Alert.Root>
{:else if problem === 'no_common'}
	<Alert.Root
		class="border-amber-300 bg-amber-50 text-amber-900 dark:border-amber-800 dark:bg-amber-950 dark:text-amber-100"
	>
		<TriangleAlert />
		<Alert.Title>Aucun niveau commun</Alert.Title>
		<Alert.Description class="text-amber-900 dark:text-amber-100">
			Ses notions ne se retrouvent ensemble dans aucune filière (par exemple 1re générale et 1re
			technologique). Pas de niveau calculé.
		</Alert.Description>
	</Alert.Root>
{/if}
