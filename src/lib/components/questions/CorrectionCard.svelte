<!--
	CorrectionCard Component
	========================

	Carte de correction des résultats (Entraînement, Course aux nombres,
	Évaluation), retournable. Lot 2 du résultat attendu (R13, ADR 0017) :

	- Recto : statut global (juste / ½ point / faux, barème de l'évaluation même
	  en entraînement, Q105), énoncé (s'il n'est pas déjà rempli dans le résultat
	  attendu ; comparaison R1 : sa consigne seule, Q104), puis le résultat attendu
	  (`SimpleCorrectionView`) — remplace « Votre réponse » / « Réponse correcte ».
	- Verso : la correction, concise ↔ détaillée (`CorrectionView`) ; étapes
	  générées (mode B) inchangées.

	Verdict : celui du SERVEUR s'il est fourni (évaluation notée, `verdict`),
	sinon recalculé ici depuis l'instance et la réponse (entraînement).

	Props:
	- answerResult: TestAnswerResult - Complete answer data
	- verdict?: CorrectedDetail - verdict détaillé du serveur (évaluation) ; indisponible
	  (Q173) : statut de la question et solution seuls, mention « Détail indisponible »
	- questionNumber: number (optional) - Question number for display
	- size: 'sm' | 'md' | 'lg' - Card size variant
	- own?: boolean - la réponse est celle de l'utilisateur connecté : « Un souci avec cette
	  correction ? » sous la carte, et sa réponse jointe au signalement. Jamais sur la copie
	  d'un élève regardée par le prof
	- reportSource?: QuestionSource - contrôle : où le serveur garde cette question
-->

<script lang="ts">
	import type { TestAnswerResult } from '#lib/types/test.ts';
	import { getQuestionType, isCourseQuestion } from '#lib/questions/types.ts';
	import {
		buildSimpleCorrection,
		showsInstructionOnly,
		withoutBuildCases,
		withoutChoiceCases,
		withoutFigureCases,
		withoutSignTableCases
	} from '#lib/questions/simple-correction.ts';
	import {
		filledMarkdown,
		expectedOnlyMarkdown,
		solutionMarkdown
	} from '#lib/questions/simple-correction-markdown.ts';
	import {
		globalVerdictOf,
		instructionOf,
		studentAnswerFromAnswerData,
		trainingStatus
	} from '#lib/questions/correction-card-verdict.ts';
	import { validateAnswerDetailed, type DetailedVerdict } from '#lib/utils/answer-validator.ts';
	import {
		hasConstructionPositions,
		loadConstructionPositions
	} from '#lib/questions/construction/positions.ts';
	import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import { templateGenericFunctions } from '#lib/questions/generic-functions.ts';
	import { provideCapitalPairs } from '#lib/components/markdown/content-capital-pairs.ts';
	import {
		digitGroupingOf,
		provideDigitGrouping
	} from '#lib/components/markdown/content-digit-grouping.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { RotateCw, Check, X, TriangleAlert } from '@lucide/svelte';
	import { cn } from '#lib/utils.ts';
	import GeneratedStepsCorrection from './GeneratedStepsCorrection.svelte';
	import SimpleCorrectionView from './SimpleCorrectionView.svelte';
	import CorrectionView from './CorrectionView.svelte';
	import { provideChoiceCaseResults } from '#lib/components/markdown/choice-case-results.ts';
	import { provideQuestionLexicon } from '#lib/components/markdown/lexicon-context.ts';
	import LexiconToggle from './LexiconToggle.svelte';
	import LexiconOff from '#lib/components/markdown/LexiconOff.svelte';
	import ReportProblemButton from '#lib/components/bug-reports/ReportProblemButton.svelte';
	import { provideWorkInProgress } from '#lib/components/bug-reports/work-in-progress.svelte.ts';
	import { questionWork } from '#lib/components/bug-reports/question-work.ts';
	import type { QuestionSource } from '#lib/types/bug-reports.ts';

	// Props
	interface Props {
		answerResult: TestAnswerResult;
		/** Verdict détaillé du serveur (évaluation notée) : jamais recalculé ici */
		verdict?: CorrectedDetail;
		questionNumber?: number;
		size?: 'sm' | 'md' | 'lg';
		own?: boolean;
		reportSource?: QuestionSource;
	}

	let {
		answerResult,
		verdict,
		questionNumber,
		size = 'md',
		own = false,
		reportSource
	}: Props = $props();

	// ============================================================================
	// STATE MANAGEMENT
	// ============================================================================

	// Flip state
	let isFlipped = $state(false);

	// Height management (FlipCard-style)
	let frontHeight = $state(0);
	let backHeight = $state(0);
	let maxViewportHeight = $state(0);

	// Element references for height measurement : la fiche de chaque face, pas la
	// face, dont la hauteur est imposée (mesurer la face ne voit plus que le plafond
	// des 80 % et coupe la fin d'une carte trop haute au lieu de la faire défiler)
	let frontElement: HTMLElement | null = $state(null);
	let backElement: HTMLElement | null = $state(null);

	// ============================================================================
	// DERIVED STATE
	// ============================================================================

	const currentHeight = $derived(
		Math.min(Math.max(frontHeight, backHeight), maxViewportHeight || 10000)
	);

	const isScrollable = $derived(Math.max(frontHeight, backHeight) > maxViewportHeight);

	const instance = $derived(answerResult.instance);
	// Mots cliquables dans l'énoncé, évaluation notée comprise ; ni dans le résultat
	// attendu ni au verso (R2), seuls les mots `{.def}` d'une question de cours (R4)
	provideQuestionLexicon(
		() => instance.grades,
		() => true,
		() => isCourseQuestion(instance)
	);
	// Fonctions déclarées par le modèle (`P(x)`) : notation des formules `~…~`
	const genericFunctions = $derived(templateGenericFunctions(instance.genericFunctions));
	// Sens de `AB` de l'instance (longueur ou produit) : posé pour toutes les formules
	// en syntaxe maison rendues dans cette carte ; absent (instance d'avant) : produit
	provideCapitalPairs(() => instance.capitalPairs);
	// Seuil des espaces de groupement : « Espaces dès 4 chiffres » du modèle, sinon BIPM
	provideDigitGrouping(() => digitGroupingOf(instance));
	const isCourseCard = $derived(getQuestionType(instance) === 'course_card');

	// Réponse de l'élève, telle que le validateur la lit (absente : réponse vide)
	const studentAnswer = $derived(studentAnswerFromAnswerData(instance, answerResult.userAnswer));
	// Verdict du serveur, sinon recalculé (entraînement : statut global du barème
	// de l'évaluation, Q105) ; carte de cours : auto-évaluation
	// Détail indisponible (Q173, budget du serveur épuisé) : aucun statut par case
	const detailUnavailable = $derived(verdict !== undefined && 'unavailable' in verdict);
	// Case « figure » jugée ici : positions des points chargées d'abord (la vue de
	// saisie, qui les inscrit, n'a pas tourné sur cette page) ; sans elles, le
	// validateur rendrait « faux » en silence
	// Chargement impossible (réseau, version déployée entre-temps) : la solution
	// seule, sans verdict, comme un détail indisponible
	let positionsLoaded = $state(false);
	let positionsFailed = $state(false);
	const needsPositions = $derived(
		!verdict &&
			!positionsLoaded &&
			!hasConstructionPositions() &&
			(instance.blanks ?? []).some((blank) => blank?.construction && !blank.construction.work)
	);
	const waitsForPositions = $derived(needsPositions && !positionsFailed);
	$effect(() => {
		if (!waitsForPositions) return;
		loadConstructionPositions().then(
			() => (positionsLoaded = true),
			() => (positionsFailed = true)
		);
	});
	const detailedVerdict = $derived.by((): DetailedVerdict | undefined => {
		if (verdict) return 'unavailable' in verdict ? undefined : verdict;
		if (isCourseCard || needsPositions) return undefined;
		return {
			...validateAnswerDetailed(instance, studentAnswer),
			status: trainingStatus(instance, studentAnswer)
		};
	});
	// Indisponible : la solution seule (sans la réponse, rien n'est coloré ni recalculé)
	// En attente des positions : rien (l'attendu recalculerait le verdict sans elles)
	const expected = $derived(
		isCourseCard || waitsForPositions
			? null
			: detailUnavailable || needsPositions
				? buildSimpleCorrection(instance)
				: buildSimpleCorrection(instance, studentAnswer, detailedVerdict)
	);
	// Statut de la question : toujours celui du serveur quand il est fourni
	const globalStatus = $derived(verdict?.status ?? detailedVerdict?.status);
	const globalVerdict = $derived(globalStatus ? globalVerdictOf(globalStatus) : null);

	// Comparaison R1 (Q104) : la consigne seule, sans la formule à case vide
	// Case « figure » : de même, la consigne seule (la figure est dans le résultat
	// attendu), dès l'attente des positions (pas d'énoncé complet qui disparaît)
	const isComparison = $derived(
		waitsForPositions || (expected !== null && showsInstructionOnly(expected.lines))
	);
	const instruction = $derived(isComparison ? instructionOf(instance.statement) : '');
	// L'énoncé rempli tient lieu d'énoncé quand il est ENTIER ; des lignes sans case
	// retirées (décision « une seule carte », 2026-12-15), ou QCM, attendu seul : on le montre
	const contextRemoved = $derived(
		expected?.lines.some((l) => l.kind === 'filled-statement' && l.contextRemoved) ?? false
	);
	const showStatement = $derived(
		!isComparison && (contextRemoved || !expected?.lines.some((l) => l.kind === 'filled-statement'))
	);
	// Énoncé montré au-dessus des lignes à case : sans les blocs déjà rendus dans la
	// correction (choix à leur place, figure, construction, tableau de signes)
	const shownStatement = $derived(
		contextRemoved
			? withoutChoiceCases(
					withoutSignTableCases(withoutBuildCases(withoutFigureCases(instance.statement)))
				)
			: instance.statement
	);

	// Mode A — explicit author-written steps win over Mode B (generated) when both
	// are present, per the design decision : explicit > implicit.
	const hasModeASteps = $derived((instance.correction?.steps?.length ?? 0) > 0);

	const renderedSteps = $derived(instance.correction?._renderedSteps);
	const useGeneratedSteps = $derived(
		!hasModeASteps && renderedSteps !== undefined && renderedSteps.length > 0
	);
	const correctFeedback = $derived(instance.correction?.feedback?.correct);

	// Correction écrite (mode A) : concise ↔ détaillée par CorrectionView (ADR 0017)
	const correctionMarkdown = $derived.by(() => {
		const correction = instance.correction;
		if (!correction) return '';
		return [
			...(correction.steps ?? []),
			...(correction.feedback?.correct ? [correction.feedback.correct] : [])
		].join('\n\n');
	});

	// Réponse attendue seule (R9) : ce que montre la vue concise si tout est détail (D6)
	const solutionResult = $derived(isCourseCard ? null : buildSimpleCorrection(instance));
	// Cases « choix » de la réponse attendue seule : bons choix marqués dans leur bloc
	// (le résultat attendu de l'élève pose les siens, plus près, `ChoiceCasesScope`)
	provideChoiceCaseResults(() =>
		(solutionResult?.lines ?? []).flatMap((line) =>
			line.kind === 'filled-statement' ? (line.choiceCases ?? []) : []
		)
	);
	const expectedAnswerMarkdown = $derived.by(() => {
		if (!solutionResult) return '';
		return solutionResult.lines
			.flatMap((line) => {
				if (line.kind === 'filled-statement') return [filledMarkdown(line.markdown, line.fills)];
				// Calcul R1 : `3 + 5 = 8` encadré
				if (line.kind === 'solution') return [solutionMarkdown(line.lhs, line.latex, true)];
				if (line.kind === 'expected-only') return [expectedOnlyMarkdown(line.value, line.context)];
				return [];
			})
			.join('\n\n');
	});

	// ============================================================================
	// INITIALIZATION
	// ============================================================================

	// Calculate max viewport height
	$effect(() => {
		if (typeof window !== 'undefined') {
			maxViewportHeight = window.innerHeight * 0.8; // 80vh
		}
	});

	// Measure front and back heights using ResizeObserver
	$effect(() => {
		if (!frontElement || !backElement) return;

		const observer = new ResizeObserver((entries) => {
			for (const entry of entries) {
				// Hauteur bordure et marges internes comprises (la fiche a un padding)
				const height = (entry.target as HTMLElement).offsetHeight;
				if (entry.target === frontElement) {
					frontHeight = height;
				} else if (entry.target === backElement) {
					backHeight = height;
				}
			}
		});

		observer.observe(frontElement);
		observer.observe(backElement);

		return () => {
			observer.disconnect();
		};
	});

	// ============================================================================
	// EVENT HANDLERS
	// ============================================================================

	/**
	 * Handle flip button click
	 */
	function handleFlip() {
		isFlipped = !isFlipped;
	}

	// « Un souci ? » : la question corrigée ; réponse et verdict seulement si c'est la sienne
	let cardElement = $state<HTMLElement>();
	function reportedWork() {
		if (!own) return questionWork(instance);
		// Sans case (carte de cours), la « réponse » est une auto-évaluation : rien à joindre
		const value = instance.blanks?.length ? answerResult.userAnswer?.value : undefined;
		return questionWork(instance, value === undefined ? undefined : [value].flat().map(String), {
			source: reportSource,
			correction: { detail: verdict ?? detailedVerdict }
		});
	}
	provideWorkInProgress(reportedWork, () => cardElement);

	// ============================================================================
	// SIZE CLASSES
	// ============================================================================

	const sizeClasses = {
		sm: 'max-w-md',
		md: 'max-w-2xl',
		lg: 'max-w-4xl'
	};
</script>

<!-- Correction Card Component -->
<div
	bind:this={cardElement}
	class={cn('correction-card-wrapper mx-auto w-full', sizeClasses[size])}
>
	<!-- Flip container -->
	<div
		class="flip-container"
		class:flipped={isFlipped}
		style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'}; perspective: 1000px;"
	>
		<div
			class="flip-inner"
			data-capture-flip
			class:flipped={isFlipped}
			style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
		>
			<!-- ===================== FRONT FACE ===================== -->
			<div
				class={cn('flip-face flip-front', isScrollable && 'scrollable')}
				data-capture-face={isFlipped ? 'hidden' : 'shown'}
				inert={isFlipped}
				style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
			>
				<Card.Root bind:ref={frontElement} class="min-h-full shrink-0">
					<Card.Header>
						<div class="flex items-center justify-between gap-2">
							<Card.Title>
								{#if questionNumber !== undefined}
									Question {questionNumber}
								{:else}
									Correction
								{/if}
							</Card.Title>

							<!-- Bouton « Mots du dictionnaire » (R6) -->
							<LexiconToggle class="ml-auto" />
							{#if isCourseCard}
								<Badge variant={answerResult.isCorrect ? 'default' : 'secondary'}>
									{answerResult.isCorrect ? 'Réussi' : 'Pas réussi'}
								</Badge>
							{:else if globalVerdict}
								<span
									class="verdict-badge verdict-{globalVerdict.kind}"
									data-testid="global-verdict"
									data-kind={globalVerdict.kind}
								>
									{#if globalVerdict.kind === 'correct'}
										<Check class="h-3.5 w-3.5" aria-hidden="true" />
									{:else if globalVerdict.kind === 'half'}
										<TriangleAlert class="h-3.5 w-3.5" aria-hidden="true" />
									{:else}
										<X class="h-3.5 w-3.5" aria-hidden="true" />
									{/if}
									{globalVerdict.label}
								</span>
							{/if}
						</div>
					</Card.Header>

					<Card.Content class="space-y-4 pb-16">
						{#if showStatement}
							<div
								class="statement-content rounded-lg border bg-muted/30 p-4"
								data-testid="statement"
							>
								<!-- Carte de correction : aucun mot du dictionnaire (R2 des mots cliquables) -->
								<LexiconOff>
									<MarkdownRenderer content={shownStatement} inputsDisabled {genericFunctions} />
								</LexiconOff>
							</div>
						{:else if instruction}
							<div data-testid="instruction">
								<MarkdownRenderer content={instruction} />
							</div>
						{/if}

						{#if isCourseCard}
							<!-- Carte de cours : la « réponse » est une auto-évaluation -->
							<p class="font-medium">
								Auto-évaluation : {answerResult.isCorrect ? 'je savais' : 'je ne savais pas'}
							</p>
						{:else if expected}
							<!-- Résultat attendu : aucun mot du dictionnaire (R2) -->
							<LexiconOff>
								<SimpleCorrectionView result={expected} />
							</LexiconOff>
						{:else if waitsForPositions}
							<!-- Calcul des positions en cours de chargement : cadre de la figure -->
							<div
								class="mx-auto aspect-[5/3] w-full max-w-md rounded-md bg-muted/40"
								aria-busy="true"
								aria-label="Correction en cours de chargement"
								data-testid="figure-chargement"
							></div>
						{/if}

						{#if detailUnavailable}
							<p class="text-xs text-muted-foreground italic" data-testid="detail-unavailable">
								Détail indisponible : seul le résultat de la question est affiché.
							</p>
						{/if}

						<!-- Stats -->
						{#if answerResult.timeSpent !== undefined || answerResult.attempts !== undefined}
							<div class="flex flex-wrap gap-4 text-sm text-muted-foreground">
								{#if answerResult.timeSpent !== undefined}
									<span>Temps : {answerResult.timeSpent} s</span>
								{/if}
								{#if answerResult.attempts !== undefined}
									<span>Tentatives : {answerResult.attempts}</span>
								{/if}
							</div>
						{/if}
					</Card.Content>
				</Card.Root>

				<!-- Flip Button -->
				<button
					class="flip-button"
					onclick={handleFlip}
					aria-label="Voir la correction"
					title="Voir la correction"
				>
					<RotateCw class="h-5 w-5" />
				</button>
			</div>

			<!-- ===================== BACK FACE ===================== -->
			<div
				class={cn('flip-face flip-back', isScrollable && 'scrollable')}
				data-capture-face={isFlipped ? 'shown' : 'hidden'}
				inert={!isFlipped}
				style="height: {currentHeight > 0 ? currentHeight + 'px' : 'auto'};"
			>
				<Card.Root bind:ref={backElement} class="min-h-full shrink-0">
					<Card.Header>
						<Card.Title>Correction</Card.Title>
					</Card.Header>

					<Card.Content class="pb-16">
						<!-- Correction : aucun mot du dictionnaire (R2, chantier mots-cliquables) -->
						<LexiconOff>
							{#if useGeneratedSteps && renderedSteps}
								<div class="space-y-3 rounded-lg border bg-muted/50 p-4">
									<GeneratedStepsCorrection steps={renderedSteps} />
									{#if correctFeedback}
										<div class="mt-3 border-t pt-3">
											<MarkdownRenderer content={correctFeedback} {genericFunctions} />
										</div>
									{/if}
								</div>
							{:else if correctionMarkdown}
								<div class="rounded-lg border bg-muted/50 p-4">
									<CorrectionView
										markdown={correctionMarkdown}
										expectedAnswer={expectedAnswerMarkdown}
										{genericFunctions}
									/>
								</div>
							{:else}
								<div
									class="flex flex-col items-center justify-center gap-3 rounded-lg border-2 border-dashed border-muted-foreground/30 bg-muted/20 p-8 text-center"
								>
									<p class="text-muted-foreground">Aucune correction disponible.</p>
								</div>
							{/if}
						</LexiconOff>
					</Card.Content>
				</Card.Root>

				<!-- Flip Button (Back) -->
				<button
					class="flip-button"
					onclick={handleFlip}
					aria-label="Retour au résultat"
					title="Retour au résultat"
				>
					<RotateCw class="h-5 w-5" />
				</button>
			</div>
		</div>
	</div>
	{#if own}
		<div class="flex justify-end">
			<ReportProblemButton place="correction" work={reportedWork} />
		</div>
	{/if}
</div>

<style>
	/* ============================================================================
	 * FLIP CONTAINER (3D Transforms)
	 * ============================================================================ */

	.flip-container {
		position: relative;
		width: 100%;
		perspective: 1000px;
	}

	.flip-inner {
		position: relative;
		width: 100%;
		transform-style: preserve-3d;
		transition:
			transform 0.6s cubic-bezier(0.33, 1, 0.68, 1),
			height 0.6s cubic-bezier(0.33, 1, 0.68, 1);
	}

	.flip-inner.flipped {
		transform: rotateY(180deg);
	}

	.flip-face {
		position: absolute;
		width: 100%;
		backface-visibility: hidden;
		-webkit-backface-visibility: hidden;
		box-sizing: border-box;
		overflow: hidden;
		display: flex;
		flex-direction: column;
	}

	.flip-front {
		transform: rotateY(0deg);
	}

	.flip-back {
		transform: rotateY(180deg);
	}

	.flip-face.scrollable {
		overflow-y: auto;
		scrollbar-width: thin;
		scrollbar-color: var(--color-muted) transparent;
	}

	.flip-face.scrollable::-webkit-scrollbar {
		width: 8px;
	}

	.flip-face.scrollable::-webkit-scrollbar-track {
		background: transparent;
	}

	.flip-face.scrollable::-webkit-scrollbar-thumb {
		background: var(--color-muted);
		border-radius: 4px;
	}

	.flip-face.scrollable::-webkit-scrollbar-thumb:hover {
		background: color-mix(in srgb, var(--color-muted-foreground) 50%, transparent);
	}

	/* ============================================================================
	 * FLIP BUTTON (Bottom-Right Corner)
	 * ============================================================================ */

	.flip-button {
		position: absolute;
		bottom: calc(1rem * var(--font-scale, 1));
		right: calc(1rem * var(--font-scale, 1));
		z-index: 10;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: calc(3rem * var(--font-scale, 1));
		height: calc(3rem * var(--font-scale, 1));
		border-radius: 50%;
		background: var(--color-primary);
		color: var(--color-primary-foreground);
		border: none;
		cursor: pointer;
		box-shadow:
			0 4px 6px rgba(0, 0, 0, 0.1),
			0 2px 4px rgba(0, 0, 0, 0.06);
		transition: all 0.3s ease;
	}

	.flip-button:hover:not(:disabled) {
		transform: scale(1.1) rotate(180deg);
		box-shadow:
			0 10px 15px rgba(0, 0, 0, 0.1),
			0 4px 6px rgba(0, 0, 0, 0.05);
	}

	.flip-button:active:not(:disabled) {
		transform: scale(1.05) rotate(180deg);
	}

	.flip-button:disabled {
		opacity: 0.5;
		cursor: not-allowed;
		background: var(--color-muted);
		color: var(--color-muted-foreground);
	}

	/* ============================================================================
	 * CONTENT SECTIONS
	 * ============================================================================ */

	.statement-content {
		animation: fadeIn 0.3s ease-in-out;
	}

	/* Statut global : icône + texte (jamais la couleur seule) ; ambre pour ½ */
	.verdict-badge {
		display: inline-flex;
		align-items: center;
		gap: 0.25rem;
		border: 1px solid currentColor;
		border-radius: 9999px;
		padding: 0.125rem 0.625rem;
		font-size: 0.8125rem;
		font-weight: 600;
		white-space: nowrap;
	}

	.verdict-correct {
		color: light-dark(var(--color-green-700, #15803d), var(--color-green-400, #4ade80));
	}

	.verdict-half {
		color: light-dark(var(--color-amber-700, #b45309), var(--color-amber-400, #fbbf24));
	}

	.verdict-incorrect {
		color: light-dark(var(--color-red-700, #b91c1c), var(--color-red-400, #f87171));
	}

	@keyframes fadeIn {
		from {
			opacity: 0;
			transform: translateY(10px);
		}
		to {
			opacity: 1;
			transform: translateY(0);
		}
	}

	/* ============================================================================
	 * FONT SCALING
	 * ============================================================================ */

	.correction-card-wrapper {
		font-size: calc(1rem * var(--font-scale, 1));
	}

	/* ============================================================================
	 * RESPONSIVE DESIGN
	 * ============================================================================ */

	@media (max-width: 640px) {
		.flip-button {
			width: calc(2.5rem * var(--font-scale, 1));
			height: calc(2.5rem * var(--font-scale, 1));
			bottom: calc(0.75rem * var(--font-scale, 1));
			right: calc(0.75rem * var(--font-scale, 1));
		}
	}
</style>
