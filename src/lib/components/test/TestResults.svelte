<!--
	TestResults Component
	=====================
	Display test results with score and corrections

	Features:
	- Score display (on 10 scale) with color coding
	- Statistics (time, average, percentage)
	- List of questions with accordion for corrections
	- Status badges (✓ Correct / ✗ Incorrect)
	- Buttons: Restart, Back to cart

	Props:
	- result: TestResult - Test result data
	- onRestart: () => void - Callback to restart test
	- sameQuestions: « Mêmes nombres pour tous » (lien avec graine) → Recommencer redonne les mêmes questions
	- onBackToCart: () => void - Callback to return to cart
	- inEvaluation: évaluation assignée → ni « Recommencer » ni « Retour à ma série »,
	  seulement « Mes évaluations » (une nouvelle tentative passe par la vérification
	  des tentatives et de la date limite)
	- buddyGain: gain du Palotin pour cette séance (`null` / absent → rien)
	- mathouNews: nouveautés de la Chatterie, arrivées après la sauvegarde (`null` → rien ;
	  jamais en évaluation)
-->

<script lang="ts">
	import type { TestResult } from '#lib/types/test.ts';
	import CorrectionCard from '#lib/components/questions/CorrectionCard.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { ArrowLeft, RotateCw, Clock, TrendingUp } from '@lucide/svelte';
	import { cn } from '#lib/utils.ts';
	import BuddyGainCard from '#lib/components/buddy/BuddyGainCard.svelte';
	import type { BuddyGainView } from '#lib/components/buddy/buddy-gain.ts';
	import MathouNewsCard from '#lib/components/mathoux/MathouNewsCard.svelte';
	import type { MathouNews } from '#lib/mathoux/news.ts';

	interface Props {
		result: TestResult;
		onRestart: () => void;
		onBackToCart: () => void;
		/** Libellé du retour à l'origine de l'entraînement */
		backLabel?: string;
		sameQuestions?: boolean;
		inEvaluation?: boolean;
		buddyGain?: BuddyGainView | null;
		mathouNews?: MathouNews | null;
	}

	let {
		result,
		onRestart,
		onBackToCart,
		backLabel = 'Retour à ma série',
		sameQuestions = false,
		inEvaluation = false,
		buddyGain = null,
		mathouNews = null
	}: Props = $props();

	// Cartes de cours (#617) : comptées à part, hors score
	const reviewedCards = $derived(result.reviewedCards ?? 0);
	const gradedQuestions = $derived(result.totalQuestions - reviewedCards);

	// Derived values
	let scoreColor = $derived(
		result.score >= 8
			? 'text-green-600 dark:text-green-400'
			: result.score >= 5
				? 'text-yellow-600 dark:text-yellow-400'
				: 'text-red-600 dark:text-red-400'
	);

	let scoreBgColor = $derived(
		result.score >= 8
			? 'bg-green-100 dark:bg-green-950'
			: result.score >= 5
				? 'bg-yellow-100 dark:bg-yellow-950'
				: 'bg-red-100 dark:bg-red-950'
	);

	let timeDisplay = $derived.by(() => {
		const minutes = Math.floor(result.timeSpent / 60);
		const seconds = result.timeSpent % 60;
		return minutes > 0 ? `${minutes}min ${seconds}s` : `${seconds}s`;
	});

	let averageTimeDisplay = $derived.by(() => {
		const seconds = Math.round(result.averageTime);
		return `${seconds}s`;
	});
</script>

<div class="space-y-6">
	<!-- Header -->
	<div class="text-center">
		<h1 class="text-3xl font-bold">Résultats du test</h1>
		<p class="mt-2 text-muted-foreground">
			{result.mode === 'interactive' ? 'Contrôle blanc' : 'Course aux nombres'}
		</p>
	</div>

	<!-- Score card (hero) -->
	<Card.Root class={cn('border-2', scoreBgColor)}>
		<Card.Content class="py-8">
			<div class="text-center">
				<div class={cn('mb-4 text-6xl font-bold', scoreColor)}>{result.score}/10</div>

				<div class="space-y-2">
					<p class="text-lg">
						<span class="font-semibold">{result.correctAnswers}</span> sur
						<span class="font-semibold">{gradedQuestions}</span> bonnes réponses
					</p>
					{#if reviewedCards > 0}
						<!-- Cartes de cours : auto-évaluées, hors score -->
						<p class="text-muted-foreground">{reviewedCards} carte(s) révisée(s)</p>
					{/if}
					<p class="text-muted-foreground">({Math.round(result.scorePercentage)}%)</p>
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Gain du Palotin (élève connecté, séance qui rapporte) -->
	<BuddyGainCard gain={buddyGain} />

	<!-- Nouveautés de la Chatterie (jamais en évaluation : sobre, la bulle du Palotin les dira) -->
	{#if !inEvaluation}
		<MathouNewsCard news={mathouNews} />
	{/if}

	<!-- Statistics -->
	<div class="grid gap-4 sm:grid-cols-2">
		<!-- Time spent -->
		<Card.Root>
			<Card.Content class="flex items-center gap-4 p-6">
				<div class="rounded-lg bg-blue-100 p-3 dark:bg-blue-950">
					<Clock class="h-6 w-6 text-blue-600 dark:text-blue-400" />
				</div>
				<div>
					<p class="text-sm text-muted-foreground">Temps total</p>
					<p class="text-2xl font-bold">{timeDisplay}</p>
				</div>
			</Card.Content>
		</Card.Root>

		<!-- Average time -->
		<Card.Root>
			<Card.Content class="flex items-center gap-4 p-6">
				<div class="rounded-lg bg-purple-100 p-3 dark:bg-purple-950">
					<TrendingUp class="h-6 w-6 text-purple-600 dark:text-purple-400" />
				</div>
				<div>
					<p class="text-sm text-muted-foreground">Temps moyen</p>
					<p class="text-2xl font-bold">{averageTimeDisplay}/question</p>
				</div>
			</Card.Content>
		</Card.Root>
	</div>

	<!-- Questions and corrections -->
	<div>
		<div class="mb-4">
			<h2 class="text-2xl font-bold">Détail des réponses</h2>
			<p class="text-sm text-muted-foreground">
				Cliquez sur le bouton de rotation pour voir la correction détaillée
			</p>
		</div>

		<!-- Grid of correction cards -->
		<div class="grid gap-6 lg:grid-cols-2">
			{#each result.answers as answerResult, index (index)}
				<CorrectionCard {answerResult} questionNumber={index + 1} size="md" own />
			{/each}
		</div>
	</div>

	<!-- Actions -->
	<div class="flex flex-col gap-4 sm:flex-row sm:justify-center">
		{#if inEvaluation}
			<Button href="/dashboard/student/assessments">
				<ArrowLeft class="mr-2 h-4 w-4" />
				Mes contrôles
			</Button>
		{:else}
			<Button variant="outline" onclick={onBackToCart}>
				<ArrowLeft class="mr-2 h-4 w-4" />
				{backLabel}
			</Button>
			<Button onclick={onRestart}>
				<RotateCw class="mr-2 h-4 w-4" />
				{sameQuestions
					? 'Recommencer les mêmes questions'
					: 'Recommencer avec de nouvelles questions'}
			</Button>
		{/if}
	</div>
</div>
