<!--
	ReviewSession Component
	=======================

	Manages a complete SRS review session for a deck — or for the COMPUTED
	revision deck of a chapter (`source.kind === 'chapter'`, étape 3 des
	questions de cours). La source (`#lib/srs/review-source.ts`) fixe les adresses
	et traduit les cartes du serveur ; l'écran est le même.

	Features:
	- Fetches due cards from API
	- Displays cards one by one using FlashCard
	- Shows « Pas réussi / Réussi » after flip (FSRS Again / Good)
	- Coup de pouce (idée 5 du chantier `idees-format`) : ouvert, « Réussi » devient
	  « Difficile » côté serveur, trace « avec indice »
	- Submits reviews and updates stats
	- Progress tracking
	- Completion summary
	- Réactions du Palotin (chantier `palotins`, partie C) : 5 réussites
	  d'affilée (note ≥ 3) ou 3 erreurs sur une notion → il passe une fois au
	  plus, et la carte suivante attend son départ
	- Mode saisie (`answerMode: 'typing'`, chantier `revision-saisie`) : l'élève
	  tape, « Valider » corrige et retourne la carte, « Suivante » envoie la note
	  (juste → Réussi, fausse ou vide → Pas réussi) ; il ne se note plus, et la
	  trace est « corrigé » (`corrected`). Carte
	  de cours et carte personnelle : rien à taper, elles restent en flash-card.
	- Mode QCM (`answerMode: 'choice'`, chantier `revision-qcm`) : le serveur tire
	  la question en QCM quand elle le peut (sinon en saisie) ; elle se répond
	  comme en saisie. Juste en QCM → demi-réussite (`answeredAsChoice`).

	Props:
	- source: deck (deckId, states, all) ou chapitre (chapterId)
	- answerMode: `flash` (défaut), `typing` ou `choice`
	- onComplete: Callback when session ends
-->

<script lang="ts">
	import { onDestroy, onMount, tick } from 'svelte';
	import FlashCard from '#lib/components/questions/FlashCard.svelte';
	import CustomFlashCard from './CustomFlashCard.svelte';
	import SelfAssessButtons from '#lib/components/questions/SelfAssessButtons.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Progress } from '#lib/components/ui/progress/index.ts';
	import { CheckCircle2, Trophy, ArrowLeft, ArrowRight, RotateCcw } from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		dueUrl,
		submitRequest,
		toSessionPayload,
		type ReviewSource,
		type SessionCard
	} from '#lib/srs/review-source.ts';
	import BuddyGainCard from '#lib/components/buddy/BuddyGainCard.svelte';
	import MathouNewsCard from '#lib/components/mathoux/MathouNewsCard.svelte';
	import { fetchMathouNews } from '#lib/components/mathoux/mathou-news.ts';
	import type { MathouNews } from '#lib/mathoux/news.ts';
	import { receiveBuddyGain, type BuddyGainView } from '#lib/components/buddy/buddy-gain.ts';
	import { createSeanceReactions } from '#lib/components/buddy/seance-reactions.ts';
	import { isCourseCard } from '#lib/questions/types.ts';
	import type { AnswerData } from '#lib/types/question-display.ts';
	import type { ReviewAnswerMode } from '#lib/navigation/return-links.ts';

	interface Props {
		/**
		 * D'où viennent les cartes. Deck : `states` filtre les états FSRS (sections
		 * du Programme) ; `all` = révision forcée, échéance ignorée (veille d'un
		 * contrôle — même carte, mêmes boutons, même soumission). Chapitre : le
		 * paquet calculé du chapitre.
		 */
		source: ReviewSource;
		/** Flash-cards (l'élève se note), saisie (« Valider » corrige) ou QCM */
		answerMode?: ReviewAnswerMode;
		/** Titre affiché quand rien n'est à revoir */
		emptyTitle?: string;
		/** Libellé du bouton de retour */
		backLabel?: string;
		onComplete?: (summary: SessionSummary) => void;
		onBack?: () => void;
	}

	interface SessionSummary {
		totalCards: number;
		correctCount: number;
		wrongCount: number;
		totalTime: number;
	}

	let {
		source,
		answerMode = 'flash',
		emptyTitle = 'Aucune carte à réviser',
		backLabel = 'Retour aux decks',
		onComplete,
		onBack
	}: Props = $props();

	// State
	let cards = $state<SessionCard[]>([]);
	let currentIndex = $state(0);
	let isFlipped = $state(false);
	let isLoading = $state(true);
	let isSubmitting = $state(false);
	let sessionComplete = $state(false);
	/** Chargement en échec (500, 404, réseau) : ni état vide, ni félicitations */
	let loadError = $state(false);
	/** Cartes que le serveur (ou la traduction) a écartées à ce chargement */
	let skippedCount = $state(0);
	/** Gain du Palotin renvoyé par le serveur en fin de séance (null : rien à montrer) */
	let buddyGain = $state<BuddyGainView | null>(null);
	/** Gidouilles de la révision du jour (`review_gidouilles`, avec le forfait du Palotin) */
	let reviewGidouilles = $state(0);
	// Nouveautés de la Chatterie, demandées une fois la dernière carte enregistrée
	let mathouNews = $state<MathouNews | null>(null);

	// Session stats
	let correctCount = $state(0);
	let wrongCount = $state(0);
	let sessionStartTime = $state<number>(0);
	let cardStartTime = $state<number>(0);
	// Coup de pouce ouvert sur la carte affichée (idée 5)
	let helped = $state(false);
	// Mode saisie : réponse validée de la carte affichée (null : pas encore validée)
	let typedAnswer = $state<AnswerData | null>(null);
	let reviewRoot = $state<HTMLElement>();

	// Derived state
	const currentCard = $derived(cards[currentIndex]);
	// Réactions du Palotin : une séance par composant
	const seanceReactions = createSeanceReactions();
	// Séance quittée pendant le passage du Palotin : rien ne continue
	let destroyed = false;
	const totalCards = $derived(cards.length);
	const progressPercent = $derived(totalCards > 0 ? (currentIndex / totalCards) * 100 : 0);
	const remainingCards = $derived(totalCards - currentIndex);
	// Saisie ou QCM : la carte affichée se répond-elle ? (carte de cours ou personnelle : non)
	const typesAnswer = $derived(
		answerMode !== 'flash' &&
			currentCard?.kind === 'template' &&
			!isCourseCard(currentCard.instance)
	);
	const showGradeButtons = $derived(isFlipped && !isSubmitting && !typesAnswer);

	// ============================================================================
	// INITIALIZATION
	// ============================================================================

	onDestroy(() => {
		destroyed = true;
	});

	onMount(async () => {
		sessionStartTime = Date.now();
		await fetchDueCards();
	});

	/**
	 * Fetch due cards from API
	 */
	async function fetchDueCards() {
		isLoading = true;
		loadError = false;

		try {
			const response = await fetch(dueUrl(source, answerMode === 'choice'));

			if (!response.ok) {
				throw new Error('Impossible de charger les cartes à réviser');
			}

			// Cartes PLATES du serveur → cartes de séance (une carte mal formée est
			// écartée et comptée, l'écran ne plante pas)
			const payload = toSessionPayload(source, await response.json());
			cards = payload.cards;

			// Cartes que le serveur n'a pas pu générer : le dire plutôt que
			// raccourcir la session en silence
			skippedCount = payload.skipped;
			if (skippedCount > 0 && cards.length > 0) {
				toaster.warning(
					`${skippedCount} carte(s) n'ont pas pu être générées et ont été mises de côté.`
				);
			}

			// Rien à revoir : l'état vide, pas un « Session terminée » à 0 carte
			if (cards.length > 0) {
				cardStartTime = Date.now();
			}
		} catch (error) {
			console.error('Error fetching due cards:', error);
			cards = [];
			loadError = true;
		} finally {
			isLoading = false;
		}
	}

	// ============================================================================
	// EVENT HANDLERS
	// ============================================================================

	/**
	 * Handle card flip
	 */
	function handleFlip(flipped: boolean) {
		isFlipped = flipped;
	}

	/** Mode saisie : « Valider » corrige ; la note part à « Suivante » */
	async function handleAnswerSubmit(answer: AnswerData) {
		if (typedAnswer) return;
		typedAnswer = answer;
		// Clavier : le focus passe sur « Suivante » (comme dans `TypingSeries`)
		await tick();
		reviewRoot?.querySelector<HTMLElement>('[data-review-next]')?.focus();
	}

	/** Mode saisie : « Suivante » note la carte d'après la correction */
	function handleTypedNext() {
		if (!typedAnswer) return;
		// `timeSpent` de `FlashCard` : secondes, de l'affichage à « Valider »
		void handleAssess(typedAnswer.isCorrect, typedAnswer.timeSpent);
	}

	/**
	 * Auto-évaluation : deux boutons (N7), FSRS reçoit Good (3) ou Again (1)
	 */
	async function handleAssess(succeeded: boolean, answerTime?: number) {
		if (!currentCard || isSubmitting) return;

		isSubmitting = true;
		const grade = succeeded ? 3 : 1;

		// Temps passé sur la carte (s) ; en saisie, celui de la réponse, sans la lecture de la correction
		const timeSpent = answerTime ?? Math.round((Date.now() - cardStartTime) / 1000);

		try {
			const request = submitRequest(
				source,
				currentCard,
				grade,
				timeSpent,
				helped,
				typedAnswer !== null
			);
			const response = await fetch(request.url, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(request.body)
			});

			if (!response.ok) {
				throw new Error('Impossible d’enregistrer la révision');
			}

			// Compté une fois enregistré : un envoi en échec puis réessayé ne compte pas double
			if (succeeded) {
				correctCount++;
			} else {
				wrongCount++;
			}

			// Fin de séance : le serveur peut joindre le gain du Palotin (`buddy_xp`)
			await readBuddyGain(response);

			// Le Palotin peut réagir : la carte suivante attend son départ
			const waiting = reactTo(currentCard, grade);
			if (waiting) await waiting;
			if (destroyed) return;

			// Move to next card
			await moveToNextCard();
		} catch (error) {
			console.error('Error submitting review:', error);
			toaster.error('Erreur lors de la soumission');
			isSubmitting = false;
		}
	}

	/**
	 * Gain du Palotin joint à une réponse. Champ absent, corps illisible ou
	 * adresse qui n'en renvoie pas (paquet de chapitre) : rien, sans erreur.
	 * La révision est déjà enregistrée : aucune panne du Palotin (lecture du
	 * corps, cache, relecture) ne doit remonter comme un échec de soumission,
	 * sinon l'élève renoterait la carte.
	 */
	async function readBuddyGain(response: Response) {
		try {
			const payload: unknown = await response.json();
			const amount = reviewGidouillesOf(payload);
			if (amount > 0) reviewGidouilles = amount;
			const gain = await receiveBuddyGain(payload);
			if (gain) buddyGain = gain;
		} catch (error) {
			console.error('Gain du Palotin illisible (révision enregistrée) :', error);
		}
	}

	/** `review_gidouilles` de la réponse : un entier positif borné, sinon 0. */
	function reviewGidouillesOf(payload: unknown): number {
		if (typeof payload !== 'object' || payload === null) return 0;
		const value: unknown = (payload as Record<string, unknown>).review_gidouilles;
		return typeof value === 'number' && Number.isInteger(value) && value > 0 && value <= 100
			? value
			: 0;
	}

	/**
	 * Le Palotin réagit-il à cette note ? Réussite = note ≥ 3, comme le compte
	 * de la séance ; notion du modèle (carte personnelle : aucune). Jamais sur
	 * une carte de cours (hors score) ni sur la dernière carte. `null` : non.
	 */
	function reactTo(card: SessionCard, grade: 1 | 2 | 3 | 4): Promise<void> | null {
		if (card.kind === 'template' && isCourseCard(card.instance)) return null;
		return seanceReactions.afterAnswer({
			correct: grade >= 3,
			notionId: card.kind === 'template' ? card.notionId : null,
			isLast: currentIndex + 1 >= totalCards
		});
	}

	/**
	 * Move to next card or complete session
	 */
	async function moveToNextCard() {
		if (currentIndex + 1 >= totalCards) {
			// Session complete
			completeSession();
		} else {
			// Next card
			currentIndex++;
			isFlipped = false;
			helped = false;
			typedAnswer = null;
			isSubmitting = false;
			cardStartTime = Date.now();
		}
	}

	/**
	 * Complete session and show summary
	 */
	function completeSession() {
		sessionComplete = true;
		// Toutes les révisions sont enregistrées : la Chatterie a-t-elle du nouveau ?
		void fetchMathouNews().then((news) => (mathouNews = news));

		const totalTime = Math.round((Date.now() - sessionStartTime) / 1000);

		const summary: SessionSummary = {
			totalCards,
			correctCount,
			wrongCount,
			totalTime
		};

		onComplete?.(summary);
	}

	/**
	 * Format time (seconds to mm:ss)
	 */
	function _formatTime(seconds: number): string {
		const minutes = Math.floor(seconds / 60);
		const secs = seconds % 60;
		return `${minutes}:${secs.toString().padStart(2, '0')}`;
	}
</script>

<!-- Loading State -->
{#if isLoading}
	<div class="flex min-h-[400px] items-center justify-center">
		<div class="text-center">
			<div
				class="mb-4 h-12 w-12 animate-spin rounded-full border-4 border-primary border-t-transparent"
			></div>
			<p class="text-muted-foreground">Chargement des cartes...</p>
		</div>
	</div>

	<!-- Load Error : jamais confondu avec « rien à revoir » -->
{:else if loadError}
	<Card.Root class="mx-auto max-w-2xl" role="alert">
		<Card.Header>
			<Card.Title>Impossible de charger les cartes</Card.Title>
			<Card.Description
				>Le chargement a échoué. Vérifie ta connexion puis réessaie.</Card.Description
			>
		</Card.Header>
		<Card.Content>
			<div class="flex flex-wrap gap-3">
				<Button onclick={fetchDueCards}>
					<RotateCcw class="mr-2 h-4 w-4" aria-hidden="true" />
					Réessayer
				</Button>
				{#if onBack}
					<Button onclick={onBack} variant="outline">
						<ArrowLeft class="mr-2 h-4 w-4" />
						{backLabel}
					</Button>
				{/if}
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Toutes les cartes écartées : le dire, ne pas féliciter -->
{:else if totalCards === 0 && skippedCount > 0}
	<Card.Root class="mx-auto max-w-2xl" role="alert">
		<Card.Header>
			<Card.Title>Aucune carte affichable</Card.Title>
			<Card.Description>
				{skippedCount} carte{skippedCount > 1 ? 's' : ''} à revoir n'ont pas pu être affichées. Réessaie
				plus tard ou préviens ton professeur.
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<div class="flex flex-wrap gap-3">
				<Button onclick={fetchDueCards}>
					<RotateCcw class="mr-2 h-4 w-4" aria-hidden="true" />
					Réessayer
				</Button>
				{#if onBack}
					<Button onclick={onBack} variant="outline">
						<ArrowLeft class="mr-2 h-4 w-4" />
						{backLabel}
					</Button>
				{/if}
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Empty State -->
{:else if !isLoading && totalCards === 0 && !sessionComplete}
	<Card.Root class="mx-auto max-w-2xl">
		<Card.Header>
			<Card.Title>{emptyTitle}</Card.Title>
			<Card.Description>Félicitations ! Toutes vos cartes sont à jour.</Card.Description>
		</Card.Header>
		<Card.Content>
			<div class="flex flex-col items-center gap-4 py-8">
				<CheckCircle2 class="h-16 w-16 text-green-600" />
				<p class="text-center text-muted-foreground">
					Revenez plus tard pour continuer vos révisions.
				</p>
				{#if onBack}
					<Button onclick={onBack} variant="outline" class="mt-4">
						<ArrowLeft class="mr-2 h-4 w-4" />
						{backLabel}
					</Button>
				{/if}
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Session Complete -->
{:else if sessionComplete}
	<Card.Root class="mx-auto max-w-2xl">
		<Card.Header>
			<div class="flex flex-col items-center gap-4">
				<Trophy class="h-16 w-16 text-yellow-500" />
				<Card.Title class="text-center text-2xl">Session terminée !</Card.Title>
				<Card.Description class="text-center">
					Excellent travail ! Voici ton résumé.
				</Card.Description>
			</div>
		</Card.Header>
		<Card.Content>
			<!-- Summary Stats -->
			<div class="grid grid-cols-3 gap-4 rounded-lg border bg-muted/50 p-6">
				<div class="text-center">
					<p class="text-3xl font-bold">{totalCards}</p>
					<p class="text-sm text-muted-foreground">Cartes révisées</p>
				</div>
				<div class="text-center">
					<p class="text-3xl font-bold text-green-600">{correctCount}</p>
					<p class="text-sm text-muted-foreground">Réussies</p>
				</div>
				<div class="text-center">
					<p class="text-3xl font-bold text-red-600">{wrongCount}</p>
					<p class="text-sm text-muted-foreground">Ratées</p>
				</div>
			</div>

			<!-- Accuracy Rate -->
			<div class="mt-6">
				<div class="mb-2 flex justify-between text-sm">
					<span>Taux de réussite</span>
					<span class="font-semibold">
						{totalCards > 0 ? Math.round((correctCount / totalCards) * 100) : 0}%
					</span>
				</div>
				<Progress value={totalCards > 0 ? (correctCount / totalCards) * 100 : 0} class="h-3" />
			</div>

			<!-- Gain du Palotin -->
			{#if buddyGain}
				<div class="mt-6">
					<BuddyGainCard gain={buddyGain} />
				</div>
			{/if}

			<!-- Gidouilles de la révision du jour -->
			{#if reviewGidouilles > 0}
				<p class="mt-6 text-center text-sm font-medium" data-testid="review-gidouilles">
					+{reviewGidouilles} gidouilles pour ta révision du jour.
				</p>
			{/if}

			<!-- Nouveautés de la Chatterie -->
			{#if mathouNews}
				<div class="mt-6">
					<MathouNewsCard news={mathouNews} />
				</div>
			{/if}

			<!-- Actions -->
			<div class="mt-6 flex gap-3">
				{#if onBack}
					<Button onclick={onBack} variant="outline" class="flex-1">
						<ArrowLeft class="mr-2 h-4 w-4" />
						{backLabel}
					</Button>
				{/if}
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Active Review -->
{:else if currentCard}
	<div class="review-session mx-auto w-full max-w-4xl" bind:this={reviewRoot}>
		<!-- Progress Header -->
		<div class="mb-6 space-y-3">
			<div class="flex items-center justify-between text-sm text-muted-foreground">
				<span>Carte {currentIndex + 1} sur {totalCards}</span>
				<span>{remainingCards} restante{remainingCards > 1 ? 's' : ''}</span>
			</div>
			<Progress value={progressPercent} class="h-2" />
		</div>

		<!-- FlashCard Display -->
		<div class="mb-6">
			{#key currentCard.key}
				{#if typesAnswer && currentCard.kind === 'template'}
					<FlashCard
						instance={currentCard.instance}
						interactive
						flipOnSubmit
						flippable={typedAnswer !== null}
						size="lg"
						showHint
						showCalculator
						centerBlanks
						onHintOpen={() => (helped = true)}
						onAnswerSubmit={handleAnswerSubmit}
					/>
				{:else if currentCard.kind === 'template'}
					<FlashCard
						interactive={false}
						instance={currentCard.instance}
						size="lg"
						showHint
						showCalculator
						onHintOpen={() => (helped = true)}
						onFlip={handleFlip}
					/>
				{:else}
					<CustomFlashCard
						frontContent={currentCard.frontContent}
						backContent={currentCard.backContent}
						size="lg"
						onFlip={handleFlip}
					/>
				{/if}
			{/key}
		</div>

		<!-- Mode saisie : la correction décide, « Suivante » envoie la note -->
		{#if typesAnswer}
			{#if typedAnswer}
				<div class="flex justify-center">
					<Button size="lg" onclick={handleTypedNext} disabled={isSubmitting} data-review-next>
						{currentIndex + 1 < totalCards ? 'Suivante' : 'Terminer'}
						<ArrowRight class="ml-2 h-4 w-4" aria-hidden="true" />
					</Button>
				</div>
			{/if}
		{:else if showGradeButtons}
			<!-- Auto-évaluation (après retournement) -->
			<div class="grade-section animate-fadeIn">
				<SelfAssessButtons onAssess={handleAssess} disabled={isSubmitting} keyboard size="lg" />
			</div>
		{:else if !isFlipped}
			<div class="text-center text-sm text-muted-foreground">
				<p>Retourne la carte pour voir la correction, puis dis si tu avais réussi.</p>
			</div>
		{/if}
	</div>
{/if}

<style>
	.review-session {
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

	.animate-fadeIn {
		animation: fadeIn 0.3s ease-out;
	}
</style>
