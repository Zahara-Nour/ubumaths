<!--
	SRS Study Session
	=================

	Student study session page for reviewing cards in a deck.

	Features:
	- Uses ReviewSession component
	- Handles session completion
	- Back navigation
-->

<script lang="ts">
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import PalotinSeanceBadge from '#lib/components/buddy/PalotinSeanceBadge.svelte';
	import ReportProblemButton from '#lib/components/bug-reports/ReportProblemButton.svelte';
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import ReviewSession from '#lib/components/srs/ReviewSession.svelte';
	import { reviewModeOf, studySessionReturnHref } from '#lib/navigation/return-links.ts';

	const deckId = $derived(page.params.id);
	const states = $derived(page.url.searchParams.get('states') ?? undefined);
	// Flash-cards ou saisie (`?mode=saisie`, chantier `revision-saisie`)
	const answerMode = $derived(reviewModeOf(page.url.searchParams));
	// « Quitter » ramène là où la session a commencé : la page du deck, ou le Programme
	const quitHref = $derived(
		deckId ? studySessionReturnHref(deckId, page.url.searchParams) : '/dashboard/revisions'
	);

	/**
	 * Handle session completion
	 */
	function handleComplete(summary: {
		totalCards: number;
		correctCount: number;
		wrongCount: number;
		totalTime: number;
	}) {
		console.log('Session completed:', summary);
		// Could show a completion modal or navigate back
	}

	/**
	 * Navigate back to deck list
	 */
	function goBack() {
		goto('/dashboard/revisions').then(() => {});
	}
</script>

<svelte:head>
	<title>Session de révision - Chiphre</title>
</svelte:head>

<div class="study-session-page">
	<h1 class="sr-only">Session de révision</h1>
	<div class="mb-6 flex items-center gap-2">
		<BackLink href={quitHref} label="Quitter" kind="quit" class="mb-0" />
		<PalotinSeanceBadge />
		<ReportProblemButton place="page" />
	</div>

	<!-- Review Session -->
	{#if deckId}
		<!-- Mode changé dans l'adresse (précédent / suivant) : séance neuve -->
		{#key answerMode}
			<ReviewSession
				source={{ kind: 'deck', deckId, states }}
				{answerMode}
				onComplete={handleComplete}
				onBack={goBack}
			/>
		{/key}
	{:else}
		<p class="text-center text-muted-foreground">ID de deck invalide</p>
	{/if}
</div>

<style>
	.study-session-page {
		max-width: 1200px;
		margin: 0 auto;
		padding: 1rem;
		animation: fadeIn 0.3s ease-out;
	}

	@keyframes fadeIn {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}
</style>
