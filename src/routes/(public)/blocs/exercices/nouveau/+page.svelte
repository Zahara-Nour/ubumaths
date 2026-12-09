<!--
  /blocs/exercices/nouveau — créer un exercice Blocs (journal `blockly-playground`, PR 2c).
-->
<script lang="ts">
	import { goto } from '$app/navigation';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import ExerciceBlocsFormulaire from '#lib/components/blockly/ExerciceBlocsFormulaire.svelte';
	import {
		formulaireDepuisExercice,
		formulaireVide,
		type CorpsExercice
	} from '#lib/shared/blockly/exercices/formulaire.ts';
	import { envoyerExercice } from '#lib/components/blockly/envoyer-exercice.ts';

	let { data } = $props();

	// Refait si l'exercice copié change ; le formulaire est remonté par le {#key}
	const initial = $derived(
		data.copie ? formulaireDepuisExercice(data.copie, { copie: true }) : formulaireVide()
	);

	async function creer(corps: CorpsExercice): Promise<void> {
		const id = await envoyerExercice('/api/blockly-exercises', 'POST', corps);
		await goto(`/blocs/exercices/${id}`);
	}
</script>

<svelte:head>
	<title>Nouvel exercice Blocs – Chiphre</title>
</svelte:head>

<div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-6">
	<div class="flex flex-col gap-2">
		<BackLink href="/blocs/exercices/mes-exercices" label="Retour à mes exercices Blocs" />
		<h1 class="text-2xl font-bold">
			{data.copie ? `Copie de « ${data.copie.title} »` : 'Nouvel exercice Blocs'}
		</h1>
	</div>
	{#key data.copie?.id}
		<ExerciceBlocsFormulaire
			{initial}
			libelleEnregistrer="Créer l’exercice"
			onenregistrer={creer}
		/>
	{/key}
</div>
