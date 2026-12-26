<!--
	QuestionCard Component
	======================

	Displays mathematical questions without flip mechanism.
	Simpler alternative to FlashCard for test scenarios.

	Features:
	- Interactive mode (enabled/disabled) for answer validation
	- Type-specific answer inputs (numerical, algebraic, QCM, etc.)
	- Statistics tracking (time spent, attempts)
	- NO visual feedback (no correct/incorrect indicators)
	- NO flip mechanism (single-sided card)

	Props:
	- interactive: boolean (default: false) - Enable answer validation
	- collectOnly: évaluation notée (ADR 0015) → la réponse est COLLECTÉE sans être
	  corrigée (l'instance n'a pas de réponse attendue ; le serveur corrige à l'envoi)
	- unitKeys: touches d'unités fournies (évaluation), cf. FillBlanksInput
	- instance: QuestionInstance (pre-generated)
	- Callbacks: onAnswerSubmit, onAnswerChange
	- Customization: size

	Exports:
	- submitPendingAnswer(): AnswerData | null - valide la réponse en cours
	  (chrono écoulé) ; null si rien n'a été tapé ni coché
	- hasPendingAnswer(): boolean - une réponse tapée ou cochée, pas encore validée
-->

<script lang="ts">
	import type { QuestionInstance } from '#lib/questions/types.ts';
	import { getQuestionType, isCourseQuestion } from '#lib/questions/types.ts';
	import { isWorkFigureBlank } from '#lib/questions/graded-part.ts';
	import {
		isIncompleteRepresentation,
		isLineToRepresentBlank
	} from '#lib/ubumark/utils/number-line-representer.ts';
	import type { AnswerData } from '#lib/types/question-display.ts';
	import { validateAnswer } from '#lib/utils/answer-validator.ts';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import { templateGenericFunctions } from '#lib/questions/generic-functions.ts';
	import { provideCapitalPairs } from '#lib/components/markdown/content-capital-pairs.ts';
	import { provideLawCursorOff } from '#lib/components/markdown/law-cursor.ts';
	import {
		digitGroupingOf,
		provideDigitGrouping
	} from '#lib/components/markdown/content-digit-grouping.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { cn } from '#lib/utils.ts';

	// Input components
	import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
	import QuestionCalculator from '#lib/components/calculator/QuestionCalculator.svelte';
	import { provideAnswerPreparations } from '#lib/components/question-inputs/answer-preparations.ts';
	import { toFrenchDecimal } from '#lib/utils/french-math.ts';
	import CourseCardView from './CourseCardView.svelte';
	import { provideQuestionLexicon } from '#lib/components/markdown/lexicon-context.ts';
	import LexiconToggle from './LexiconToggle.svelte';
	import { provideWorkInProgress } from '#lib/components/bug-reports/work-in-progress.svelte.ts';
	import { questionWork } from '#lib/components/bug-reports/question-work.ts';

	import type { QuestionSource } from '#lib/types/bug-reports.ts';

	// Props
	interface Props {
		interactive?: boolean;
		instance: QuestionInstance;
		onAnswerSubmit?: (answer: AnswerData) => void;
		_onAnswerChange?: (value: string | string[]) => void;
		size?: 'sm' | 'md' | 'lg';
		collectOnly?: boolean;
		unitKeys?: string[];
		/** Bouton « Calculatrice » permis par l'hôte si le modèle la règle (K3) ; défaut : non */
		showCalculator?: boolean;
		/** Séries : cases de réponse centrées sous l'énoncé (`FillBlanksInput`) ; défaut : non */
		centerBlanks?: boolean;
		/** « Un souci ? » : où le serveur garde cette question, s'il en cache le modèle */
		reportSource?: QuestionSource;
	}

	let {
		interactive = false,
		instance,
		onAnswerSubmit,
		_onAnswerChange,
		size = 'md',
		collectOnly = false,
		unitKeys,
		showCalculator = false,
		centerBlanks = false,
		reportSource
	}: Props = $props();

	// La calculatrice y cherche le champ réponse (K3)
	let cardElement = $state<HTMLElement>();

	// Mots cliquables : jamais en évaluation notée (décision de David, 2026-10-08) ;
	// question de cours : seuls les mots marqués `{.def}` (R4, chantier mots-cliquables)
	provideQuestionLexicon(
		() => instance.grades,
		() => !collectOnly,
		() => isCourseQuestion(instance)
	);

	// ============================================================================
	// STATE MANAGEMENT
	// ============================================================================

	// Cases à préparer avant la validation (programme Python : il tourne d'abord)
	const preparations = provideAnswerPreparations();

	// Answer state
	let userAnswer = $state<string | string[]>('');
	let isSubmitted = $state(false);
	let isSubmitting = $state(false);

	// Statistics tracking
	let startTime = $state<number | null>(null);
	let attempts = $state(0);

	// Type-specific state
	let fillBlankValues = $state<string[]>([]);
	let fillBlankValuesLatex = $state<string[]>([]);

	// ============================================================================
	// DERIVED STATE
	// ============================================================================

	const canSubmit = $derived(interactive && !isSubmitted && hasValidInput());

	const isInputDisabled = $derived(!interactive || isSubmitted);

	// Markdown content - instance.statement is now ResolvedMarkdown (string)
	const statementMarkdown = $derived(instance.statement);
	// Fonctions déclarées par le modèle (`P(x)`) : notation des formules `~…~`
	const genericFunctions = $derived(templateGenericFunctions(instance.genericFunctions));
	// Sens de `AB` de l'instance (longueur ou produit) : posé pour toutes les formules
	// en syntaxe maison rendues dans cette carte ; absent (instance d'avant) : produit
	provideCapitalPairs(() => instance.capitalPairs);
	// Curseur des lois coupé : il écrirait P(X ⩽ x), la réponse d'une question (Q-F-1, L1f-b)
	provideLawCursorOff();
	// Seuil des espaces de groupement : « Espaces dès 4 chiffres » du modèle, sinon BIPM
	provideDigitGrouping(() => digitGroupingOf(instance));
	const prefilledGrouping = () => {
		const minDigits = digitGroupingOf(instance);
		return minDigits === undefined ? {} : { minDigits };
	};

	// ============================================================================
	// INITIALIZATION
	// ============================================================================

	// Start timer on mount (interactive mode only)
	$effect(() => {
		if (interactive && !startTime) {
			startTime = Date.now();
		}
	});

	// Initialize type-specific state
	$effect(() => {
		if (getQuestionType(instance) === 'fill_in_blanks' && instance.blanks) {
			fillBlankValues = instance.blanks.map((b) =>
				b.prefilled
					? b.type === 'math'
						? toFrenchDecimal(b.prefilled, prefilledGrouping())
						: b.prefilled
					: ''
			);
			fillBlankValuesLatex = instance.blanks.map((b) =>
				b.prefilled && b.type === 'math' ? toFrenchDecimal(b.prefilled, prefilledGrouping()) : ''
			);
		}
	});

	// ============================================================================
	// HELPER FUNCTIONS
	// ============================================================================

	/**
	 * Check if user has entered a valid input (not empty)
	 */
	function hasValidInput(): boolean {
		switch (getQuestionType(instance)) {
			// Une figure de travail, jamais notée, peut rester vide ; une droite à
			// représenter sans côté ou sans seconde borne compte comme vide
			case 'fill_in_blanks':
				return fillBlankValues.every((v, index) => {
					const blank = instance.blanks?.[index];
					if (isWorkFigureBlank(blank)) return true;
					if (isLineToRepresentBlank(blank) && isIncompleteRepresentation(v)) return false;
					return v.trim().length > 0;
				});

			default:
				return false;
		}
	}

	/**
	 * Calculate time spent (in seconds)
	 */
	function getTimeSpent(): number {
		if (!startTime) return 0;
		return Math.round((Date.now() - startTime) / 1000);
	}

	/**
	 * Prepare answer value based on question type
	 */
	function prepareAnswerValue(): string | string[] {
		return getQuestionType(instance) === 'fill_in_blanks' ? fillBlankValues : userAnswer;
	}

	// ============================================================================
	// EVENT HANDLERS
	// ============================================================================

	/**
	 * L'élève a-t-il commencé à répondre ? Un trou pré-rempli ne compte pas :
	 * il n'a pas été tapé par l'élève.
	 */
	function hasStartedAnswer(): boolean {
		switch (getQuestionType(instance)) {
			case 'fill_in_blanks':
				return fillBlankValues.some(
					(value, index) => !instance.blanks?.[index]?.prefilled && value.trim().length > 0
				);

			default:
				return false;
		}
	}

	// « Un souci ? » : cette question et la réponse commencée, lues à l'ouverture du panneau
	provideWorkInProgress(
		() =>
			questionWork(instance, interactive && hasStartedAnswer() ? fillBlankValues : undefined, {
				source: reportSource
			}),
		() => cardElement
	);

	/**
	 * Valide la réponse en cours (même validation que le bouton « Valider ») et
	 * fige la carte. Ne prévient pas `onAnswerSubmit` : l'appelant décide.
	 */
	function validateCurrentAnswer(): AnswerData {
		attempts += 1;

		const answer = prepareAnswerValue();
		const answerLatex =
			getQuestionType(instance) === 'fill_in_blanks' ? fillBlankValuesLatex : undefined;

		isSubmitted = true;

		// Évaluation : aucune correction ici (le serveur corrige). Une case math
		// porte déjà le LaTeX tapé : c'est lui que le serveur juge, forme comprise
		if (collectOnly) {
			return {
				value: answer,
				isCorrect: false,
				timeSpent: getTimeSpent(),
				attempts,
				submittedAt: new Date().toISOString()
			};
		}

		const validationResult = validateAnswer(answer, instance, answerLatex);

		return {
			value: answer,
			isCorrect: validationResult.isCorrect,
			timeSpent: getTimeSpent(),
			attempts,
			submittedAt: new Date().toISOString()
		};
	}

	/**
	 * Handle answer submission : les cases à préparer (programme Python) d'abord, puis la
	 * validation des valeurs qu'elles ont mises à jour. Évaluation (collectOnly) : rien à
	 * préparer, la réponse est collectée telle quelle.
	 */
	async function handleSubmit() {
		if (!canSubmit || isSubmitting) return;

		isSubmitting = true;
		try {
			// Rien à préparer (question ordinaire) : validée tout de suite, comme toujours
			if (!collectOnly && !preparations.isEmpty()) {
				await preparations.prepareAll();
				// Temps écoulé pendant la préparation : la réponse est déjà partie
				if (isSubmitted) return;
			}
			const answerData = validateCurrentAnswer();
			onAnswerSubmit?.(answerData);
		} finally {
			isSubmitting = false;
		}
	}

	/**
	 * Temps écoulé (Entraînement, Q18) : ce que l'élève a tapé ou coché sans
	 * valider est validé comme par le bouton. Rend `null` si rien n'a été
	 * commencé, ou si la réponse a déjà été validée.
	 * Appelée par le parent via `bind:this`.
	 */
	export function hasPendingAnswer(): boolean {
		return interactive && !isSubmitted && hasStartedAnswer();
	}

	export function submitPendingAnswer(): AnswerData | null {
		if (!interactive || isSubmitted || !hasStartedAnswer()) return null;
		return validateCurrentAnswer();
	}

	/**
	 * Carte de cours : l'auto-évaluation tient lieu de réponse (« Réussi » =
	 * réussite). La trace (source `student_self`) est envoyée par la forme de
	 * série à `/api/skill-attempts`, qui lit la nature « carte » en base.
	 */
	function handleSelfAssess(knew: boolean) {
		if (isSubmitted) return;
		attempts += 1;
		isSubmitted = true;
		onAnswerSubmit?.({
			value: knew ? 'knew' : 'did_not_know',
			isCorrect: knew,
			timeSpent: getTimeSpent(),
			attempts,
			submittedAt: new Date().toISOString()
		});
	}

	// ============================================================================
	// SIZE CLASSES
	// ============================================================================

	const sizeClasses = {
		sm: 'max-w-md',
		md: 'max-w-2xl',
		lg: 'max-w-4xl'
	};
</script>

<!-- Question Display Component -->
<div
	class={cn('question-card-wrapper mx-auto w-full', sizeClasses[size])}
	bind:this={cardElement}
	data-keyboard-zone
>
	<!-- Carte allégée (2026-09-30), comme le recto de la flash-card : ni titre, ni badge,
	     ni intitulés « Énoncé » / « Votre réponse », ni encadré -->
	<Card.Root class="h-full">
		<Card.Content class="space-y-6">
			<!-- Bouton « Mots du dictionnaire » (R6), avant l'énoncé dans l'ordre de tabulation ;
			     carte de cours comprise : sans lui, ses mots masqués seraient hors d'atteinte au doigt -->
			<LexiconToggle class="float-right -mt-2 -mr-2 ml-2" />
			{#if getQuestionType(instance) === 'course_card'}
				<!-- Carte de cours : recto → « Voir la réponse » → verso → auto-évaluation -->
				<CourseCardView
					{instance}
					{interactive}
					{size}
					onSelfAssess={interactive ? handleSelfAssess : undefined}
				/>
			{:else}
				{#if instance.exerciseInstruction}
					<p class="text-base font-medium text-muted-foreground">{instance.exerciseInstruction}</p>
				{/if}
				<!-- Énoncé seul, sauf pour une question à trous en saisie : la zone de saisie
				     porte déjà l'énoncé (sinon il apparaissait deux fois) -->
				{#if !interactive || getQuestionType(instance) !== 'fill_in_blanks'}
					<div class="statement-section statement-content">
						<MarkdownRenderer content={statementMarkdown} {genericFunctions} />
					</div>
				{/if}

				<!-- Calculatrice (K3) : réglée par le modèle, sous l'énoncé -->
				{#if showCalculator && !(interactive && getQuestionType(instance) === 'fill_in_blanks')}
					<QuestionCalculator options={instance.options} answerArea={cardElement} />
				{/if}

				<!-- Answer Input (Interactive Mode Only) -->
				{#if interactive}
					<div class="answer-section">
						<!-- Type-specific inputs -->
						{#if getQuestionType(instance) === 'fill_in_blanks'}
							<FillBlanksInput
								statement={instance.statement}
								blanks={instance.blanks || []}
								expressions={instance.expressions}
								bind:values={fillBlankValues}
								bind:valuesLatex={fillBlankValuesLatex}
								disabled={isInputDisabled}
								validationResults={[]}
								onSubmit={handleSubmit}
								mathModeSpace={(instance.options?.constraints?.spaces ?? 'warn') !== 'off'
									? '\\,'
									: undefined}
								capitalPairs={instance.capitalPairs}
								{unitKeys}
								{genericFunctions}
								grades={instance.grades}
								{centerBlanks}
							/>
						{/if}

						<!-- Question à trous : l'énoncé est la zone de saisie, la calculatrice vient dessous -->
						{#if showCalculator && getQuestionType(instance) === 'fill_in_blanks'}
							<div class="mt-4">
								<QuestionCalculator options={instance.options} answerArea={cardElement} />
							</div>
						{/if}

						<!-- Submit Button -->
						{#if !isSubmitted}
							<!-- Reste au-dessus du clavier de maths avec la case (E102) -->
							<div class="mt-4 flex justify-center" data-keyboard-keep>
								<Button onclick={handleSubmit} disabled={!canSubmit || isSubmitting} size="lg">
									{isSubmitting ? 'Validation...' : 'Valider'}
								</Button>
							</div>
						{/if}
					</div>
				{/if}
			{/if}
		</Card.Content>
	</Card.Root>
</div>

<style>
	/* ============================================================================
	 * CONTENT SECTIONS
	 * ============================================================================ */

	.statement-section,
	.answer-section {
		animation: fadeIn 0.3s ease-in-out;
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

	.question-card-wrapper {
		font-size: calc(1rem * var(--font-scale, 1));
	}
</style>
