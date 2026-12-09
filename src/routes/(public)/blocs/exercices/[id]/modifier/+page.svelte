<!--
  /blocs/exercices/[id]/modifier — modifier un exercice Blocs (journal `blockly-playground`, PR 2c).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import ExerciceBlocsFormulaire from '#lib/components/blockly/ExerciceBlocsFormulaire.svelte';
	import {
		formulaireDepuisExercice,
		type CorpsExercice
	} from '#lib/shared/blockly/exercices/formulaire.ts';
	import { envoyerExercice } from '#lib/components/blockly/envoyer-exercice.ts';

	let { data } = $props();

	// Refait si l'exercice change ; le formulaire est remonté par le {#key}
	const initial = $derived(formulaireDepuisExercice(data.exercice));

	async function enregistrer(corps: CorpsExercice): Promise<void> {
		const id = await envoyerExercice(`/api/blockly-exercises/${data.exercice.id}`, 'PUT', corps);
		await goto(`/blocs/exercices/${id}`);
	}
</script>

<svelte:head>
	<title>Modifier « {data.exercice.title} » – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices/mes-exercices" label="Retour à mes exercices Blocs" />
		<h1 class="text-2xl font-bold">Modifier « {data.exercice.title} »</h1>
	</div>
	{#key data.exercice.id}
		<ExerciceBlocsFormulaire
			{initial}
			libelleEnregistrer="Enregistrer"
			onenregistrer={enregistrer}
		/>
	{/key}
</div>
