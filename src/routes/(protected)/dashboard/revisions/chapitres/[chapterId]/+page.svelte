<!--
	Séance de révision d'un chapitre
	================================

	Paquet CALCULÉ du chapitre (questions de cours, étape 3) : dues + au plus
	10 nouvelles. Même écran de séance que les paquets (`ReviewSession`), avec
	la source « chapitre ». `?mode=saisie` : séance en saisie (`revision-saisie`).
-->

<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import PalotinSeanceBadge from '#lib/components/buddy/PalotinSeanceBadge.svelte';
	import ReportProblemButton from '#lib/components/bug-reports/ReportProblemButton.svelte';
	import { goto } from '$app/navigation';
	import { resolve } from '$app/paths';
	import { page } from '$app/state';
	import { reviewModeOf } from '#lib/navigation/return-links.ts';
	import ReviewSession from '#lib/components/srs/ReviewSession.svelte';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	const answerMode = $derived(reviewModeOf(page.url.searchParams));

	function handleBack() {
		goto(
			resolve('/(protected)/dashboard/student/cours/[chapterId]', { chapterId: data.chapter.id })
		).then(() => {});
	}
</script>

<svelte:head>
	<title>Réviser {data.chapter.title} - Chiphre</title>
</svelte:head>

<div class="mx-auto max-w-6xl p-4">
	<div class="mb-6">
		<div class="mb-2 flex items-center gap-2">
			<BackLink
				href={resolve('/(protected)/dashboard/student/cours/[chapterId]', {
					chapterId: data.chapter.id
				})}
				label="Quitter"
				kind="quit"
				class="mb-0"
			/>
			<PalotinSeanceBadge />
			<ReportProblemButton place="page" />
		</div>
		<h1 class="text-xl font-semibold">Réviser : {data.chapter.title}</h1>
	</div>

	{#key `${data.chapter.id}-${answerMode}`}
		<ReviewSession
			source={{ kind: 'chapter', chapterId: data.chapter.id }}
			{answerMode}
			emptyTitle="Rien à revoir aujourd'hui"
			backLabel="Retour au chapitre"
			onBack={handleBack}
		/>
	{/key}
</div>
