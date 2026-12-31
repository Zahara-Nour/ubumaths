<!--
	Sauvegarde des banques
	======================

	Deux cartes de même forme, une par banque : exercices, modèles de questions. Chacune dit ce
	que contient sa sauvegarde, la télécharge, la restaure et montre son bilan. Accès : garde
	admin de `+page.server.ts` (`requireBackupAdmin`).
-->
<script lang="ts">
	import ExerciseBankBackup from '#lib/components/admin/ExerciseBankBackup.svelte';
	import QuestionBankBackup from '#lib/components/admin/QuestionBankBackup.svelte';

	let { data } = $props();
</script>

<svelte:head>
	<title>Sauvegarde des banques — Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-4xl space-y-6 p-6">
	<div>
		<h1 class="text-2xl font-bold">Sauvegarde des banques</h1>
		<p class="text-muted-foreground">
			Exercices et modèles de questions : télécharger une sauvegarde, la restaurer.
		</p>
	</div>

	<ExerciseBankBackup stats={data.stats} imageCount={data.exerciseImageCount} />
	<QuestionBankBackup stats={data.questionStats} imageCount={data.questionImageCount} />
</div>
