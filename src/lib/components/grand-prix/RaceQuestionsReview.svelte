<!--
@component
Après la course ou la bataille contre le Czar (prof) : les questions auxquelles la classe a répondu, avec leur
réussite (« 4 justes sur 11 », sans nom). Deux ordres : les moins réussies
d'abord (idée de David, 2026-12-10), ou l'ordre de la course. La correction se
montre au clic (la carte se retourne) : la classe peut d'abord chercher.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import { hardestFirst, scoreLabel, MIN_ANSWERS_TO_RANK } from '#lib/grand-prix/display.ts';
	import type { QuestionInstance } from '#lib/questions/types.ts';

	// Types
	interface ReviewedQuestion {
		position: number;
		instance: QuestionInstance;
		correctCount: number;
		wrongCount: number;
	}

	interface Props {
		/** Route des questions de la partie finie (`/api/grand-prix/<id>/questions`, `/api/czar/<id>/questions`) */
		questionsUrl: string;
		/** « course » ou « bataille » */
		gameNoun?: string;
		/** Bouton de retour à l'écran de fin */
		backLabel?: string;
		order: 'hardest' | 'race';
		onOrderChange: (order: 'hardest' | 'race') => void;
		onBack: () => void;
	}

	let {
		questionsUrl,
		gameNoun = 'course',
		backLabel = 'Revenir au podium',
		order,
		onOrderChange,
		onBack
	}: Props = $props();

	let questions = $state<ReviewedQuestion[] | null>(null);
	let failure = $state<string | null>(null);

	const split = $derived(questions ? hardestFirst(questions) : { ranked: [], unranked: [] });
	const shown = $derived(order === 'hardest' ? split.ranked : (questions ?? []));

	function isReviewed(value: unknown): value is { questions: ReviewedQuestion[] } {
		return (
			typeof value === 'object' &&
			value !== null &&
			'questions' in value &&
			Array.isArray(value.questions)
		);
	}

	onMount(() => {
		fetch(questionsUrl)
			.then(async (response) => {
				const body: unknown = await response.json().catch(() => null);
				if (!response.ok || !isReviewed(body)) {
					failure =
						body && typeof body === 'object' && 'error' in body && typeof body.error === 'string'
							? body.error
							: 'Questions indisponibles, réessayer dans un instant';
					return;
				}
				questions = body.questions;
			})
			.catch(() => (failure = 'Questions indisponibles, réessayer dans un instant'));
	});
</script>

<div class="flex h-full flex-col gap-4 overflow-y-auto bg-background p-6 text-foreground">
	<div class="flex flex-wrap items-center gap-3">
		<h2 class="gp-display mr-auto text-2xl">
			{order === 'hardest' ? 'Les questions difficiles' : 'Questions et corrections'}
		</h2>
		<Button
			variant={order === 'hardest' ? 'default' : 'outline'}
			aria-pressed={order === 'hardest'}
			onclick={() => onOrderChange('hardest')}
		>
			Les moins réussies d'abord
		</Button>
		<Button
			variant={order === 'race' ? 'default' : 'outline'}
			aria-pressed={order === 'race'}
			onclick={() => onOrderChange('race')}
		>
			Dans l'ordre de la {gameNoun}
		</Button>
		<Button variant="outline" onclick={onBack}>{backLabel}</Button>
	</div>
	<div class="text-sm text-muted-foreground">
		Les mêmes questions pour toute la classe. Retournez une carte pour montrer sa correction.
	</div>

	{#if failure}
		<p role="alert" class="text-destructive">{failure}</p>
	{:else if !questions}
		<p class="text-muted-foreground" aria-busy="true">Chargement des questions…</p>
	{:else if questions.length === 0}
		<p class="text-muted-foreground">Personne n'a répondu pendant cette {gameNoun}.</p>
	{:else}
		{#if order === 'hardest' && shown.length === 0}
			<p class="text-muted-foreground">
				Aucune question n'a reçu {MIN_ANSWERS_TO_RANK} réponses ou plus : rien à classer.
			</p>
		{/if}
		<ol class="grid list-none gap-4 p-0 sm:grid-cols-2 xl:grid-cols-3">
			{#each shown as question (question.position)}
				<li class="min-w-0">
					<p class="mb-2 flex items-baseline justify-between gap-2 font-semibold">
						<span>Question {question.position + 1}</span>
						<span class="text-sm text-muted-foreground">{scoreLabel(question)}</span>
					</p>
					<FlashCard instance={question.instance} interactive={false} size="sm" height="18rem" />
				</li>
			{/each}
		</ol>
		{#if order === 'hardest' && split.unranked.length > 0}
			<div class="text-sm text-muted-foreground">
				Non classées (moins de {MIN_ANSWERS_TO_RANK} réponses) : question{split.unranked.length > 1
					? 's'
					: ''}
				{split.unranked.map((q) => q.position + 1).join(', ')}.
			</div>
		{/if}
	{/if}
</div>
