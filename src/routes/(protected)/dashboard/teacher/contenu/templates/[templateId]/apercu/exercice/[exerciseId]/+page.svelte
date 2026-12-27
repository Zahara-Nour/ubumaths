<script lang="ts">
	import StudentExerciseScreen from '#lib/components/student/exercises/StudentExerciseScreen.svelte';
	import { templatePreviewHref } from '#lib/navigation/return-links.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<!-- Un exercice par composant : son état (« complété ») ne passe pas au suivant -->
{#key data.exercise.id}
	<StudentExerciseScreen {data} backHref={templatePreviewHref(data.templateId)} preview />
{/key}
