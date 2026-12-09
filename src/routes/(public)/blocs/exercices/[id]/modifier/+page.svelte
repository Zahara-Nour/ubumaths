<!--
  /blocs/exercices/[id]/modifier — modifier un exercice Blocs (journal `blockly-playground`, PR 2c).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import { TriangleAlert } from '@lucide/svelte';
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
	{#if data.donne}
		<p
			class="flex items-start gap-2 rounded-md border border-border bg-muted px-3 py-2 text-sm"
			role="note"
		>
			<TriangleAlert class="mt-0.5 size-4 shrink-0" aria-hidden="true" />
			<span>
				Cet exercice a déjà été donné à des élèves. Leurs essais passés gardent le verdict qu’ils
				ont reçu alors ; un nouveau programme de départ remet leur éditeur à zéro.
			</span>
		</p>
	{/if}
	{#key data.exercice.id}
		<ExerciceBlocsFormulaire
			{initial}
			libelleEnregistrer="Enregistrer"
			onenregistrer={enregistrer}
		/>
	{/key}
</div>
