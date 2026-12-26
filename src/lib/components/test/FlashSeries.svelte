<!--
	FlashSeries Component
	=====================
	Forme « Flash-cards » d'une série (spécification de David, 2026-09-30).

	Une carte à la fois, sans chrono : l'élève la retourne, puis dit s'il a
	réussi (« Pas réussi / Réussi », comme en révision). Ce clic enregistre sa réponse (auto-évaluation) et passe à la carte
	suivante. Les cartes de cours suivent la même mécanique.

	Fin : bilan « k cartes trouvées sur n » (cartes de cours à part, comme
	`computeTestScore`), puis revoir les cartes ratées (réponses
	enregistrées aussi, ADR 0060), recommencer avec de nouvelles questions, ou revenir au panier.

	Props:
	- instances: QuestionInstance[] - Cartes de la série
	- isLoggedIn: boolean - Visiteur non connecté : message « Connecte-toi… »
	- loginNote?: boolean - false : pas de message « Connecte-toi… » (vitrine `/demo/questions`)
	- onComplete: (result: TestResult) => void - Appelé une seule fois, à la fin du premier tour
	- onReviewed?: () => void - Appelé à la fin de chaque tour « Revoir » (traces perdues à dire)
	- onRestart: () => void - Nouvelles questions (la page régénère)
	- onBack: () => void - Retour à l'origine de l'entraînement (`practice`)
	- practice: page d'origine (panier par défaut, travail libre) et libellé du retour
	- traceRecorder: élève connecté → une trace par carte, « Revoir » compris, envoyée
	  au clic « Réussi / Pas réussi » (lieu `flash_cards`, trace « déclarée »,
	  ADR 0038) ; `null` → rien (visiteur, vitrine).
	  Coup de pouce ouvert (idée 5 du chantier `idees-format`) : la trace dit
	  « avec indice » ; « Réussi » devient alors « Difficile » pour la révision.
-->

<script lang="ts">
	import { tick } from 'svelte';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import SelfAssessButtons from '#lib/components/questions/SelfAssessButtons.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import EasyReadingToggle from '#lib/components/EasyReadingToggle.svelte';
	import PalotinSeanceBadge from '#lib/components/buddy/PalotinSeanceBadge.svelte';
	import ReportProblemButton from '#lib/components/bug-reports/ReportProblemButton.svelte';
	import { CART_RETURN, type ReturnLink } from '#lib/navigation/return-links.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import { computeTestScore } from '#lib/utils/test-score.ts';
	import type { QuestionInstance } from '#lib/questions/types.ts';
	import type { TestAnswerResult, TestResult } from '#lib/types/test.ts';
	import { ArrowLeft, LogIn, RefreshCw, RotateCcw } from '@lucide/svelte';
	import { buildSeriesTrace, type TraceRecorder } from '#lib/questions/series-trace.ts';

	// Types
	interface Props {
		instances: QuestionInstance[];
		isLoggedIn: boolean;
		loginNote?: boolean;
		onComplete: (result: TestResult) => void;
		onReviewed?: () => void;
		onRestart: () => void;
		/** « Mêmes nombres pour tous » : Recommencer redonne les mêmes questions */
		sameQuestions?: boolean;
		onBack: () => void;
		practice?: ReturnLink;
		traceRecorder?: TraceRecorder | null;
	}

	let {
		instances,
		isLoggedIn,
		loginNote = true,
		onComplete,
		onReviewed,
		onRestart,
		sameQuestions = false,
		onBack,
		practice = CART_RETURN,
		traceRecorder = null
	}: Props = $props();

	// Variables
	// Indices (dans `instances`) des cartes du tour en cours : toutes, puis les ratées
	// svelte-ignore state_referenced_locally
	let round = $state<number[]>(instances.map((_, index) => index));
	let position = $state(0);
	// Réponses du tour en cours
	let roundAnswers = $state<TestAnswerResult[]>([]);
	// La carte a été retournée au moins une fois : la réponse a été vue
	let revealed = $state(false);
	let isFinished = $state(false);
	// « Revoir » laisse ses traces (ADR 0060) mais ne rappelle jamais onComplete
	let isFirstRound = $state(true);
	// Force un nouveau FlashCard (au recto) à chaque carte, même si une carte revient
	let cardKey = $state(0);
	// Coup de pouce ouvert sur la carte affichée (idée 5)
	let helped = $state(false);

	let seriesStart = Date.now();
	let cardStart = Date.now();

	const currentInstance = $derived(instances[round[position]]);
	const summary = $derived(computeTestScore(roundAnswers));
	const missed = $derived(roundAnswers.filter((answer) => !answer.isCorrect));
	const foundSentence = $derived(
		`${summary.correctAnswers} ${plural(summary.correctAnswers, 'carte trouvée', 'cartes trouvées')} sur ${summary.gradedQuestions}`
	);
	const reviewedSentence = $derived(
		`${summary.reviewedCards} ${plural(summary.reviewedCards, 'carte de cours révisée', 'cartes de cours révisées')}`
	);

	// Functions
	function plural(count: number, singular: string, pluralForm: string): string {
		// En français, 0 et 1 s'accordent au singulier
		return count > 1 ? pluralForm : singular;
	}

	// Clavier : le focus suit le déroulé (sinon il retombe sur <body> à chaque carte)
	let root = $state<HTMLElement>();

	async function focusIn(selector: string) {
		await tick();
		root?.querySelector<HTMLElement>(selector)?.focus();
	}

	function handleFlip(isFlipped: boolean) {
		if (isFlipped && !revealed) {
			revealed = true;
			void focusIn('[data-self-assess="found"]');
		}
	}

	function handleSelfAssessment(isCorrect: boolean) {
		if (!revealed || !currentInstance) return;

		const index = round[position];
		roundAnswers.push({
			index,
			instance: currentInstance,
			isCorrect,
			timeSpent: Math.round((Date.now() - cardStart) / 1000),
			attempts: 1
		});
		// Trace « déclarée » de la carte, tout de suite (« Revoir » compris, ADR 0060)
		if (traceRecorder) {
			const trace = buildSeriesTrace({
				place: 'flash_cards',
				instance: currentInstance,
				withHelp: helped,
				answer: {
					value: isCorrect ? 'knew' : 'did_not_know',
					isCorrect,
					timeSpent: 0,
					attempts: 1,
					submittedAt: new Date().toISOString()
				}
			});
			if (trace) traceRecorder.record(trace);
		}

		if (position + 1 < round.length) {
			position += 1;
			showNextCard();
			return;
		}

		isFinished = true;
		void focusIn('[data-summary-title]');
		if (isFirstRound) {
			isFirstRound = false;
			onComplete(buildResult());
		} else {
			onReviewed?.();
		}
	}

	function showNextCard() {
		revealed = false;
		helped = false;
		cardKey += 1;
		cardStart = Date.now();
		void focusIn('.flip-card-front [aria-label="Voir la correction"]');
	}

	function buildResult(): TestResult {
		const timeSpent = Math.round((Date.now() - seriesStart) / 1000);
		const answers = [...roundAnswers];
		const { correctAnswers, reviewedCards, score, scorePercentage } = computeTestScore(answers);
		return {
			mode: 'flash',
			score,
			scorePercentage,
			totalQuestions: answers.length,
			correctAnswers,
			reviewedCards,
			timeSpent,
			averageTime: answers.length > 0 ? timeSpent / answers.length : 0,
			answers,
			completedAt: new Date().toISOString()
		};
	}

	function handleReviewMissed() {
		round = missed.map((answer) => answer.index);
		position = 0;
		roundAnswers = [];
		isFinished = false;
		showNextCard();
	}
</script>

<div class="mx-auto w-full max-w-4xl space-y-6" bind:this={root}>
	{#if !isLoggedIn && loginNote}
		<div
			class="flex items-center gap-3 rounded-lg border border-border bg-muted/50 p-4 text-sm"
			role="note"
		>
			<LogIn class="h-5 w-5 flex-shrink-0 text-primary" aria-hidden="true" />
			<p>Connecte-toi pour que tes réponses comptent dans tes révisions.</p>
		</div>
	{/if}

	{#if isFinished}
		<Card.Root data-testid="flash-summary">
			<Card.Header>
				<Card.Title class="text-2xl" tabindex={-1} data-summary-title>Série terminée</Card.Title>
			</Card.Header>
			<Card.Content class="space-y-6">
				<div class="space-y-2">
					{#if summary.gradedQuestions > 0}
						<p class="text-xl font-semibold">{foundSentence}</p>
						<Progress value={summary.scorePercentage} class="h-3" />
					{/if}
					{#if summary.reviewedCards > 0}
						<p class="text-sm text-muted-foreground">{reviewedSentence}</p>
					{/if}
				</div>

				<div class="flex flex-col gap-3 sm:flex-row sm:flex-wrap">
					{#if missed.length > 0}
						<Button onclick={handleReviewMissed}>
							<RotateCcw class="mr-2 h-4 w-4" aria-hidden="true" />
							Revoir celles que je n'avais pas trouvées
						</Button>
					{/if}
					<Button variant="outline" onclick={onRestart}>
						<RefreshCw class="mr-2 h-4 w-4" aria-hidden="true" />
						{sameQuestions
							? 'Recommencer les mêmes questions'
							: 'Recommencer avec de nouvelles questions'}
					</Button>
					<Button variant="ghost" onclick={onBack}>
						<ArrowLeft class="mr-2 h-4 w-4" aria-hidden="true" />
						{practice.label}
					</Button>
				</div>
			</Card.Content>
		</Card.Root>
	{:else if currentInstance}
		<!-- Flash-cards : entraînement seulement, jamais en contrôle → sa page d'origine -->
		<div class="flex items-center gap-2">
			<BackLink href={practice.href} label="Quitter" kind="quit" class="mb-0" />
			<!-- L'en-tête du site est couvert : lecture facilitée ici (E103) -->
			<EasyReadingToggle />
			<PalotinSeanceBadge />
			<ReportProblemButton place="page" />
		</div>
		<div class="space-y-2">
			<p class="text-sm text-muted-foreground" data-testid="flash-position">
				Carte {position + 1} / {round.length}
			</p>
			<Progress value={(position / round.length) * 100} class="h-2" />
		</div>

		<div data-testid="flash-card">
			{#key cardKey}
				<FlashCard
					instance={currentInstance}
					interactive={false}
					size="lg"
					showHint
					showCalculator
					onHintOpen={() => (helped = true)}
					onFlip={handleFlip}
				/>
			{/key}
		</div>

		{#if revealed}
			<SelfAssessButtons onAssess={handleSelfAssessment} keyboard />
		{:else}
			<p class="text-center text-sm text-muted-foreground">
				Retourne la carte pour voir la réponse.
			</p>
		{/if}
	{:else}
		<!-- Série vide (aucun modèle généré) : jamais un écran blanc -->
		<Card.Root>
			<Card.Content class="space-y-4 p-6 text-center">
				<p class="text-muted-foreground">Aucune carte à afficher pour cette série.</p>
				<Button variant="ghost" onclick={onBack}>
					<ArrowLeft class="mr-2 h-4 w-4" aria-hidden="true" />
					{practice.label}
				</Button>
			</Card.Content>
		</Card.Root>
	{/if}
</div>
