<!--
	Rejouer la question d'un signalement (admin) : la réponse de l'élève, corrigée de nouveau par le
	code d'aujourd'hui, puis la même question à refaire sous chaque forme.
-->

<script lang="ts">
	import { browser } from '$app/env';
	import type { PageData } from './$types';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import ReportedWork from '#lib/components/bug-reports/ReportedWork.svelte';
	import CorrectionCard from '#lib/components/questions/CorrectionCard.svelte';
	import QuestionPreviewTabs from '#lib/components/questions/QuestionPreviewTabs.svelte';
	import type { TestAnswerResult } from '#lib/types/test.ts';

	let { data }: { data: PageData } = $props();

	const answerResult = $derived.by((): TestAnswerResult | null => {
		const { replay } = data;
		if (!replay.ok || !replay.values) return null;
		return {
			index: 0,
			instance: replay.instance,
			isCorrect: false,
			userAnswer: {
				value: replay.values,
				isCorrect: false,
				timeSpent: 0,
				attempts: 1,
				submittedAt: ''
			}
		};
	});
</script>

<svelte:head>
	<title>Rejouer une question signalée - Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-4xl space-y-6 px-4 py-8">
	<div>
		<BackLink href="/dashboard/admin/bug-reports" label="Retour aux signalements" />
		<h1 class="text-2xl font-bold">Rejouer la question</h1>
		<p class="text-muted-foreground">{data.title}</p>
	</div>

	<ReportedWork work={[data.work]} reportId={data.reportId} replay={false} />

	{#if !data.replay.ok}
		<p role="alert" class="rounded-lg border p-4">{data.replay.message}</p>
	{:else}
		{#if data.replay.warning}
			<p role="status" class="rounded-lg border border-warning p-4 text-sm">
				{data.replay.warning}
			</p>
		{/if}

		<section class="space-y-2">
			<h2 class="text-xl font-bold">Sa réponse, corrigée aujourd’hui</h2>
			<!-- Dans le navigateur seulement : une réponse coûteuse à corriger ne bloque pas le serveur -->
			{#if answerResult && browser}
				{#key answerResult}
					<CorrectionCard {answerResult} />
				{/key}
			{:else if data.replay.unreplayable}
				<p class="text-muted-foreground">
					Sa réponse ne peut pas être rejouée à l’identique : la lire ci-dessus.
				</p>
			{:else if !answerResult}
				<p class="text-muted-foreground">L’élève n’avait pas répondu.</p>
			{/if}
		</section>

		<section class="space-y-2">
			<h2 class="text-xl font-bold">La même question, à refaire</h2>
			<QuestionPreviewTabs instance={data.replay.instance} />
		</section>
	{/if}
</div>
