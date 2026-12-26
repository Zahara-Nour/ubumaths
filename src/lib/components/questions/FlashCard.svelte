<!--
	FlashCard Component
	===================

	Displays mathematical questions as interactive flashcards.
	Uses FlipCard for the flip mechanics and height measurement.
	Handles answer validation, statistics, and type-specific inputs.

	La carte unique (chantier `corrections-modeles`, 3c) : recto = l'énoncé,
	verso = la correction, jamais l'énoncé répété.
	- Verso sans réponse d'élève (flash-cards, révision, En classe, aperçus) : le
	  résultat attendu seul (`ExpectedResultView`, 3b).
	- Verso avec réponse (après « Valider », ou `answer` déjà enregistrée) : la
	  correction simple (`SimpleCorrectionView`, 3a) — calcul en comparaison
	  alignée `≠` / `=` —, statut global du barème de l'entraînement (Q105).
	- Bouton « Correction » / « Réponse » : la correction écrite (concise ↔
	  détaillée, ADR 0017), sinon générée, REMPLACE la réponse sans retourner ;
	  absent sans correction. Le titre suit la vue ; le statut reste en haut ; la
	  vue est gardée en revenant du recto, une nouvelle question repart sur la réponse.
	  Question sans case : la correction directement, sans bouton.
	- Recto avec réponse : l'énoncé, la réponse dans ses cases, grisées et colorées.
	Carte de cours : verso inchangé (`CourseCardBack`).

	Aucune trace envoyée d'ici : la forme de série qui l'affiche s'en charge
	(`series-trace.ts`, ADR 0038). `flipOnSubmit` (forme Saisie) : la carte se
	retourne d'elle-même après « Valider », juste ou faux.

	Coup de pouce (idée 5 du chantier `idees-format`) : `showHint` (Saisie,
	Flash-cards, révision ; jamais en évaluation, Contrôle blanc, Course aux
	nombres ni combat) montre le bouton « Coup de pouce » sous l'énoncé quand la
	variation a un indice (`instance.hint`, hors carte de cours). Un clic l'ouvre,
	il reste ouvert ; `onHintOpen` prévient la forme (trace « avec indice »,
	demi-réussite). Rendu comme une étape de correction, version détaillée.

	Props:
	- interactive: boolean (default: false) - Enable answer validation
	- instance: QuestionInstance (pre-generated)
	- Callbacks: onAnswerSubmit, onAnswerChange, onComplete, onFlip
	- Customization: size, showCorrectionOnWrong, maxAttempts, flippable, etc.
-->

<script lang="ts">
	import type { QuestionInstance } from '#lib/questions/types.ts';
	import { getQuestionType, isCourseQuestion } from '#lib/questions/types.ts';
	import type { AnswerData, QuestionStats } from '#lib/types/question-display.ts';
	import {
		validateAnswer,
		validateAnswerDetailed,
		type DetailedVerdict,
		type StudentAnswer
	} from '#lib/utils/answer-validator.ts';
	import { buildSimpleCorrection } from '#lib/questions/simple-correction.ts';
	import { buildExpectedResult } from '#lib/questions/expected-result.ts';
	import { globalVerdictOf, trainingStatus } from '#lib/questions/correction-card-verdict.ts';
	import { computeBlankColors } from './blank-verdicts';
	import { provideAnswerPreparations } from '#lib/components/question-inputs/answer-preparations.ts';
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
	import { RotateCw, Check, X, TriangleAlert, Lightbulb } from '@lucide/svelte';
	import { splitCorrectionDetail } from '#lib/questions/correction-detail.ts';
	import { cn } from '#lib/utils.ts';
	import FlipCard from '#lib/components/FlipCard.svelte';

	// Input components
	import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
	import QuestionCalculator from '#lib/components/calculator/QuestionCalculator.svelte';
	import { toFrenchDecimal } from '#lib/utils/french-math.ts';
	import CourseCardBack from './CourseCardBack.svelte';
	import CorrectionView from './CorrectionView.svelte';
	import SimpleCorrectionView from './SimpleCorrectionView.svelte';
	import ExpectedResultView from './ExpectedResultView.svelte';
	import GeneratedStepsCorrection from './GeneratedStepsCorrection.svelte';
	import { provideQuestionLexicon } from '#lib/components/markdown/lexicon-context.ts';
	import LexiconToggle from './LexiconToggle.svelte';
	import { provideWorkInProgress } from '#lib/components/bug-reports/work-in-progress.svelte.ts';
	import { questionWork } from '#lib/components/bug-reports/question-work.ts';
	import LexiconOff from '#lib/components/markdown/LexiconOff.svelte';
	import type { QuestionSource } from '#lib/types/bug-reports.ts';
	import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';

	// Props
	interface Props {
		interactive?: boolean;
		instance: QuestionInstance;
		onAnswerSubmit?: (answer: AnswerData) => void;
		_onAnswerChange?: (value: string | string[]) => void;
		onComplete?: (stats: QuestionStats) => void;
		onFlip?: (isFlipped: boolean) => void;
		size?: 'sm' | 'md' | 'lg';
		showCorrectionOnWrong?: boolean;
		showValidationFeedback?: boolean;
		maxAttempts?: number;
		/**
		 * Hauteur imposée (ex. '16rem') : recto et verso à cette hauteur, le contenu
		 * défile dans la carte. Absente : hauteur de la plus haute des deux faces.
		 */
		height?: string;
		/**
		 * Bouton de retournement affiché (défaut true). false : la réponse ne peut
		 * pas être montrée (projection « En classe » devant les élèves).
		 */
		flippable?: boolean;
		/** Carte présentée côté verso dès l'affichage (grille des corrections) */
		startFlipped?: boolean;
		/** Forme Saisie : la carte se retourne après « Valider », juste ou faux (N2) */
		flipOnSubmit?: boolean;
		/** Bouton « Coup de pouce » permis par la forme (idée 5) ; défaut : non */
		showHint?: boolean;
		/** Coup de pouce ouvert (une fois par question) */
		onHintOpen?: () => void;
		/** Bouton de retournement réduit à 32 px (tuiles du catalogue et de Ma série) */
		compactFlip?: boolean;
		/** Bouton « Calculatrice » permis par la forme si le modèle la règle (K3) ; défaut : non */
		showCalculator?: boolean;
		/** Séries : cases de réponse centrées sous l'énoncé (`FillBlanksInput`) ; défaut : non */
		centerBlanks?: boolean;
		/**
		 * Réponse déjà enregistrée (résultats d'un contrôle, 3d) : recto avec la
		 * réponse dans ses cases, verso avec la correction simple ; rien à valider.
		 * Ignorée si `interactive` (la réponse est alors celle tapée sur la carte)
		 */
		answer?: StudentAnswer;
		/** « Un souci ? » : où le serveur garde cette question, s'il en cache la graine */
		reportSource?: QuestionSource;
		/**
		 * « Un souci ? » : la réponse que l'utilisateur connecté vient de donner ailleurs que sur
		 * cette carte, et son verdict (question ratée d'un jeu). Jamais affichée ici.
		 */
		ownAnswer?: { values?: string[]; detail: CorrectedDetail };
	}

	let {
		interactive = false,
		instance,
		onAnswerSubmit,
		_onAnswerChange,
		onComplete,
		onFlip,
		size = 'md',
		showCorrectionOnWrong = false,
		showValidationFeedback = true,
		maxAttempts = 0,
		height = undefined,
		flippable = true,
		startFlipped = false,
		flipOnSubmit = false,
		showHint = false,
		onHintOpen,
		compactFlip = false,
		showCalculator = false,
		centerBlanks = false,
		answer = undefined,
		reportSource,
		ownAnswer
	}: Props = $props();

	// Recto : la calculatrice y cherche le champ réponse (K3)
	let frontCard = $state<HTMLElement>();
	let cardElement = $state<HTMLElement>();

	// Mots cliquables dans l'énoncé du recto ; le verso n'en a aucun (R2, `LexiconOff`)
	// Question de cours : seuls les mots marqués `{.def}` (R4, chantier mots-cliquables)
	provideQuestionLexicon(
		() => instance.grades,
		() => true,
		() => isCourseQuestion(instance)
	);

	// ============================================================================
	// STATE MANAGEMENT
	// ============================================================================

	// Answer state
	let userAnswer = $state<string | string[]>('');
	let isSubmitted = $state(false);
	let isSubmitting = $state(false);
	// Cases à préparer avant la validation (programme Python : il tourne d'abord)
	const preparations = provideAnswerPreparations();
	let isCorrect = $state(false);

	// Statistics tracking
	let startTime = $state<number | null>(null);
	let attempts = $state(0);
	let answerHistory = $state<AnswerData[]>([]);

	// Flip state
	// Valeur initiale seulement : la carte reste retournable ensuite (si `flippable`)
	// svelte-ignore state_referenced_locally
	let isFlipped = $state(startFlipped);

	// Type-specific state
	let fillBlankValues = $state<string[]>([]);
	let fillBlankValuesLatex = $state<string[]>([]);
	/** Cases commencées mais incomplètes (opération posée, E113) : pour le verso seulement */
	let fillBlankIncomplete = $state<number[]>([]);
	let blankValidationResults = $state<(boolean | null)[]>([]);
	let blankUnoptimalResults = $state<boolean[]>([]);
	let blankFeedback = $state<(string | undefined)[]>([]);
	// Réponse validée, rattachée à SON instance : une autre instance (aperçu
	// régénéré) retrouve un verso sans réponse (R9). `raw` : comparée par identité
	// à l'instance reçue (un proxy profond ne lui serait jamais égal)
	let submitted = $state.raw<{ instance: QuestionInstance; answer: StudentAnswer } | null>(null);
	// Coup de pouce ouvert, rattaché à SON instance (comme `submitted`) : une autre
	// question repart fermée
	let hintOpenedFor = $state.raw<QuestionInstance | null>(null);
	// Verso sur la correction (bouton « Correction »), rattaché à SON instance :
	// gardé en revenant du recto (Q3c-1), une autre question repart sur la réponse
	let correctionShownFor = $state.raw<QuestionInstance | null>(null);

	// ============================================================================
	// DERIVED STATE
	// ============================================================================

	const canSubmit = $derived(interactive && !isSubmitted && hasValidInput());

	const hasReachedMaxAttempts = $derived(maxAttempts > 0 && attempts >= maxAttempts);

	const isInputDisabled = $derived(!interactive || isSubmitted || hasReachedMaxAttempts);
	// Réponse enregistrée donnée par la page (pas d'interaction)
	const recordedAnswer = $derived(interactive ? undefined : answer);
	// Recto : cases remplies et colorées (après « Valider », ou réponse enregistrée)
	const showsAnswer = $derived(isSubmitted || recordedAnswer !== undefined);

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

	// Carte de cours (#617) : recto = énoncé, verso = correction, pas de réponse
	const isCourseCard = $derived(getQuestionType(instance) === 'course_card');

	// Coup de pouce (idée 5) : version détaillée, comme une étape de correction
	const hintMarkdown = $derived(
		showHint && !isCourseCard && instance.hint ? splitCorrectionDetail(instance.hint).detailed : ''
	);
	const hintOpen = $derived(hintOpenedFor !== null && hintOpenedFor === instance);

	// Réponse de l'élève du verso : validée ici, sinon enregistrée
	const studentAnswer = $derived(
		submitted && submitted.instance === instance ? submitted.answer : recordedAnswer
	);
	const detailedVerdict = $derived.by((): DetailedVerdict | undefined => {
		if (!studentAnswer || isCourseCard) return undefined;
		return {
			...validateAnswerDetailed(instance, studentAnswer),
			// Statut global : barème de l'entraînement et de l'évaluation (Q105)
			status: trainingStatus(instance, studentAnswer)
		};
	});
	// Avec réponse : la correction simple (3a) ; sans : le résultat attendu (3b)
	const simpleCorrection = $derived(
		isCourseCard || !studentAnswer
			? null
			: buildSimpleCorrection(instance, studentAnswer, detailedVerdict)
	);
	// Sans réponse, ou correction simple vide (repli : jamais « aucune réponse » à tort)
	const expectedResult = $derived(
		isCourseCard || (simpleCorrection?.lines.length ?? 0) > 0 ? null : buildExpectedResult(instance)
	);
	const globalVerdict = $derived(detailedVerdict ? globalVerdictOf(detailedVerdict.status) : null);

	const correctionMarkdown = $derived.by(() => {
		if (!instance.correction) return '';
		const parts: string[] = [];

		if (instance.correction.steps && instance.correction.steps.length > 0) {
			parts.push(...instance.correction.steps);
		}

		if (instance.correction.feedback?.correct) {
			parts.push(instance.correction.feedback.correct);
		}

		return parts.join('\n\n');
	});

	// Correction générée (mode B) : seulement sans correction écrite (explicite > implicite)
	const generatedSteps = $derived(
		correctionMarkdown ? [] : (instance.correction?._renderedSteps ?? [])
	);
	const hasCorrection = $derived(
		!isCourseCard && (correctionMarkdown !== '' || generatedSteps.length > 0)
	);
	// Rien à montrer côté réponse (question sans case) : le verso EST la correction
	const hasAnswerView = $derived(
		(simpleCorrection?.lines.length ?? 0) > 0 || (expectedResult?.items.length ?? 0) > 0
	);
	const showCorrection = $derived(
		hasCorrection &&
			(!hasAnswerView || (correctionShownFor !== null && correctionShownFor === instance))
	);
	// Bouton « Correction » / « Réponse » : seulement s'il y a deux vues à échanger
	const showsToggle = $derived(hasCorrection && hasAnswerView);

	// ============================================================================
	// INITIALIZATION
	// ============================================================================

	$effect(() => {
		if (interactive && !startTime) {
			startTime = Date.now();
		}
	});

	$effect(() => {
		if (getQuestionType(instance) === 'fill_in_blanks' && instance.blanks) {
			fillBlankIncomplete = [];
			// Réponse enregistrée : ses valeurs dans les cases, colorées comme après « Valider »
			if (recordedAnswer?.values) {
				const values = instance.blanks.map((_, i) => recordedAnswer.values?.[i] ?? '');
				const latex = instance.blanks.map((_, i) => recordedAnswer.latex?.[i] ?? '');
				fillBlankValues = values;
				fillBlankValuesLatex = latex;
				const colors = computeBlankColors(values, instance, latex);
				blankValidationResults = colors.verdicts;
				blankUnoptimalResults = colors.unoptimal;
				blankFeedback = [];
				return;
			}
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
			blankValidationResults = instance.blanks.map(() => null);
			blankUnoptimalResults = [];
			blankFeedback = [];
		}
	});

	// ============================================================================
	// HELPER FUNCTIONS
	// ============================================================================

	function hasValidInput(): boolean {
		switch (getQuestionType(instance)) {
			// Cases vides acceptées (« Tu n'as rien répondu. »), sauf une case « figure » :
			// Valider grisé tant que rien n'est tracé (décision de David, CP-059 et CP-058) ;
			// une figure de travail, jamais notée, peut rester vide
			case 'fill_in_blanks':
				return (instance.blanks ?? []).every(
					(blank, index) =>
						!blank.construction ||
						blank.construction.work ||
						(fillBlankValues[index] ?? '').trim() !== ''
				);
			default:
				return false;
		}
	}

	function getTimeSpent(): number {
		if (!startTime) return 0;
		return Math.round((Date.now() - startTime) / 1000);
	}

	function prepareAnswerValue(): string | string[] {
		return getQuestionType(instance) === 'fill_in_blanks' ? fillBlankValues : userAnswer;
	}

	// ============================================================================
	// EVENT HANDLERS
	// ============================================================================

	/** Les cases à préparer (programme Python : il tourne d'abord), puis la validation */
	async function handleSubmit() {
		if (!canSubmit || isSubmitting) return;

		isSubmitting = true;
		// Rien à préparer (question ordinaire) : validée tout de suite, comme toujours
		if (!preparations.isEmpty()) {
			await preparations.prepareAll();
			if (isSubmitted) {
				isSubmitting = false;
				return;
			}
		}
		attempts += 1;

		const answer = prepareAnswerValue();
		const answerLatex =
			getQuestionType(instance) === 'fill_in_blanks' ? fillBlankValuesLatex : undefined;

		const validationResult = validateAnswer(answer, instance, answerLatex);
		// Réponse telle que le validateur l'a lue, pour le résultat attendu du verso
		submitted = {
			instance,
			answer: {
				values: [...fillBlankValues],
				latex: [...fillBlankValuesLatex],
				...(fillBlankIncomplete.length > 0 && { incomplete: [...fillBlankIncomplete] })
			}
		};
		isCorrect = validationResult.isCorrect;
		blankFeedback = validationResult.blankFeedback ?? [];

		const answerData: AnswerData = {
			value: answer,
			isCorrect,
			timeSpent: getTimeSpent(),
			attempts,
			submittedAt: new Date().toISOString()
		};

		answerHistory.push(answerData);

		isSubmitted = true;
		isSubmitting = false;

		onAnswerSubmit?.(answerData);

		if (getQuestionType(instance) === 'fill_in_blanks' && instance.blanks) {
			const colors = computeBlankColors(fillBlankValues, instance, fillBlankValuesLatex);
			blankValidationResults = colors.verdicts;
			blankUnoptimalResults = colors.unoptimal;
		}

		if (flipOnSubmit) {
			// Saisie : sa réponse face à la bonne, puis la correction (verso R1-R7)
			isFlipped = true;
			onFlip?.(true);
		} else if (!isCorrect && showCorrectionOnWrong) {
			setTimeout(() => {
				isFlipped = true;
				onFlip?.(true);
			}, 500);
		}

		if (isCorrect || hasReachedMaxAttempts) {
			setTimeout(() => {
				completeQuestion();
			}, 1000);
		}
	}

	/** Une case remplie par l'élève (un trou pré-rempli ne compte pas) */
	function hasStartedAnswer(): boolean {
		return fillBlankValues.some(
			(value, index) => !instance.blanks?.[index]?.prefilled && value.trim() !== ''
		);
	}

	// « Un souci ? » : cette question, la réponse commencée ou validée, et la correction si elle est
	// montrée, lues à l'ouverture du panneau.
	// Jamais une réponse enregistrée (`answer`) : ce peut être celle d'un autre.
	function reportedWork() {
		const source = reportSource;
		if (ownAnswer) {
			const { values, detail } = ownAnswer;
			return questionWork(instance, values, { source, correction: { detail } });
		}
		if (submitted && submitted.instance === instance) {
			const correction = { detail: detailedVerdict };
			return questionWork(instance, submitted.answer.values, { source, correction });
		}
		return questionWork(instance, interactive && hasStartedAnswer() ? fillBlankValues : undefined, {
			source,
			...(isFlipped && { correction: {} })
		});
	}
	provideWorkInProgress(reportedWork, () => cardElement);

	function handleHintOpen() {
		if (hintOpen) return;
		hintOpenedFor = instance;
		onHintOpen?.();
	}

	function handleVersoToggle() {
		correctionShownFor = showCorrection ? null : instance;
	}

	function handleFlip() {
		isFlipped = !isFlipped;
		onFlip?.(isFlipped);
	}

	function completeQuestion() {
		const stats: QuestionStats = {
			templateId: instance.templateId,
			timeSpent: getTimeSpent(),
			attempts,
			isCorrect: answerHistory.some((a) => a.isCorrect),
			firstAttemptCorrect: answerHistory[0]?.isCorrect || false,
			answeredAt: new Date().toISOString(),
			answerHistory
		};

		onComplete?.(stats);
	}

	const sizeClasses = {
		sm: 'max-w-md',
		md: 'max-w-2xl',
		lg: 'max-w-4xl'
	};

	// Résultat attendu : plus grand sur les grandes cartes (l'ancienne réponse seule était en 3xl)
	const expectedSizeClasses = {
		sm: 'text-base',
		md: 'text-lg',
		lg: 'text-xl'
	};
</script>

<div
	class={cn(
		'question-display-wrapper mx-auto w-full',
		sizeClasses[size],
		compactFlip && 'compact-flip'
	)}
	bind:this={cardElement}
	data-keyboard-zone
>
	<FlipCard bind:flipped={isFlipped} {height}>
		{#snippet front()}
			<div class="face relative h-full" bind:this={frontCard}>
				<!-- Recto allégé : ni titre, ni badge du type, ni sous-titre, ni encadré.
				     Hauteur imposée : la carte défile. Carte retournable : place réservée en bas au
				     bouton de retournement (frère de la carte, il ne défile pas). -->
				<Card.Root
					class={cn('face-card h-full', height && 'scrollable', flippable && 'reserve-bouton')}
				>
					<Card.Content class="space-y-6">
						<!-- Bouton « Mots du dictionnaire » (R6), avant l'énoncé dans l'ordre de tabulation -->
						<LexiconToggle class="float-right -mt-2 -mr-2 ml-2" />
						{#if instance.exerciseInstruction}
							<p class="text-base font-medium text-muted-foreground">
								{instance.exerciseInstruction}
							</p>
						{/if}
						<!-- Question Statement -->
						<div class="statement-section">
							<div class="statement-content">
								{#if getQuestionType(instance) === 'fill_in_blanks' && instance.blanks}
									<FillBlanksInput
										statement={instance.statement}
										blanks={instance.blanks}
										expressions={instance.expressions}
										bind:values={fillBlankValues}
										bind:valuesLatex={fillBlankValuesLatex}
										bind:incompleteCases={fillBlankIncomplete}
										disabled={!interactive || isInputDisabled}
										flashMode={!interactive && !recordedAnswer}
										{centerBlanks}
										validationResults={showsAnswer ? blankValidationResults : []}
										unoptimalResults={showsAnswer ? blankUnoptimalResults : []}
										blankFeedback={isSubmitted && showValidationFeedback ? blankFeedback : []}
										onSubmit={handleSubmit}
										mathModeSpace={(instance.options?.constraints?.spaces ?? 'warn') !== 'off'
											? '\\,'
											: undefined}
										capitalPairs={instance.capitalPairs}
										{genericFunctions}
										grades={instance.grades}
									/>
								{:else}
									<MarkdownRenderer content={statementMarkdown} {genericFunctions} />
								{/if}
							</div>
						</div>

						<!-- Calculatrice (K3) : réglée par le modèle ; le verso ne la montre pas (K3-E2) -->
						{#if showCalculator}
							<QuestionCalculator
								options={instance.options}
								answerArea={frontCard}
								hidden={isFlipped}
							/>
						{/if}

						<!-- Coup de pouce (idée 5) : fermé au départ, ouvert pour de bon -->
						{#if hintMarkdown}
							{#if hintOpen}
								<div class="hint" data-testid="hint">
									<p class="hint-heading">
										<Lightbulb class="h-4 w-4" aria-hidden="true" />
										Coup de pouce
									</p>
									<MarkdownRenderer content={hintMarkdown} {genericFunctions} />
								</div>
							{:else if !isSubmitted}
								<div class="flex justify-center">
									<Button
										variant="outline"
										size="sm"
										onclick={handleHintOpen}
										data-testid="hint-button"
									>
										<Lightbulb class="h-4 w-4" aria-hidden="true" />
										Coup de pouce
									</Button>
								</div>
							{/if}
						{/if}

						<!-- Interactive controls (une carte de cours n'a rien à valider) -->
						{#if interactive && !isCourseCard}
							<div class="answer-section">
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
					</Card.Content>
				</Card.Root>

				{#if flippable}
					<button
						class="flip-button"
						onclick={handleFlip}
						aria-label={isFlipped ? 'Retour à la question' : 'Voir la correction'}
						title={isFlipped ? 'Retour à la question' : 'Voir la correction'}
					>
						<RotateCw class="h-5 w-5" />
					</button>
				{/if}
			</div>
		{/snippet}

		{#snippet back()}
			<div class="face relative h-full">
				<!-- Verso : aucun mot du dictionnaire (R2, chantier mots-cliquables) -->
				<LexiconOff>
					<!-- Verso allégé : titre centré, couleur du texte (le vert dit « juste », David 2026-12-15) ; ni badge du type, ni intitulés, ni encadrés -->
					<Card.Root
						class={cn('face-card h-full', height && 'scrollable', flippable && 'reserve-bouton')}
					>
						<Card.Content class="space-y-6">
							<p class="text-center text-lg font-semibold text-foreground" data-verso-title>
								<!-- Le titre suit la vue (Q3c-3) -->
								{isCourseCard ? 'Verso' : showCorrection ? 'Correction' : 'Réponse'}
							</p>

							{#if isCourseCard}
								<!-- Carte de cours : le verso EST la correction (source unique partagée) -->
								<CourseCardBack correction={instance.correction} {genericFunctions} />
							{:else}
								{#if showCorrection}
									<div class="correction-steps">
										{#if correctionMarkdown}
											<!-- Concise par défaut, interrupteur « Voir le détail » (ADR 0017) -->
											<CorrectionView markdown={correctionMarkdown} {genericFunctions} />
										{:else}
											<GeneratedStepsCorrection steps={generatedSteps} />
										{/if}
									</div>
								{:else}
									<div class="correct-answer">
										{#if simpleCorrection && simpleCorrection.lines.length > 0}
											<!-- Correction simple : la réponse de l'élève face à la bonne (3a) -->
											<!-- Statut déjà en haut de la carte : pas répété sur la ligne -->
											<SimpleCorrectionView
												result={simpleCorrection}
												class={expectedSizeClasses[size]}
												showStatus={!globalVerdict}
												centered
											/>
										{:else if expectedResult && expectedResult.items.length > 0}
											<!-- Résultat attendu : les réponses seules (3b) -->
											<ExpectedResultView
												result={expectedResult}
												class={expectedSizeClasses[size]}
												centered
											/>
										{:else}
											<!-- Ni case ni correction : le verso ne reste pas muet -->
											<p class="text-sm text-muted-foreground">
												Aucune réponse enregistrée pour cette question.
											</p>
										{/if}
									</div>
								{/if}

								{#if showsToggle}
									<div class="flex justify-center">
										<Button
											variant="outline"
											size="sm"
											onclick={handleVersoToggle}
											data-testid="verso-toggle"
										>
											{showCorrection ? 'Réponse' : 'Correction'}
										</Button>
									</div>
								{/if}
							{/if}
						</Card.Content>
					</Card.Root>

					{#if globalVerdict && !isCourseCard}
						<!-- Statut gardé dans les deux vues (Q3c-2) : pastille dans le coin, façon
						     TinyMath (David, 2026-12-15) ; la forme de l'icône et le libellé lu
						     disent le statut, pas la couleur seule -->
						<span
							class="verdict-badge verdict-{globalVerdict.kind}"
							data-testid="global-verdict"
							data-kind={globalVerdict.kind}
							role="img"
							aria-label={globalVerdict.label}
							title={globalVerdict.label}
						>
							{#if globalVerdict.kind === 'correct'}
								<Check class="h-5 w-5" strokeWidth={3} aria-hidden="true" />
							{:else if globalVerdict.kind === 'half'}
								<TriangleAlert class="h-5 w-5" strokeWidth={2.5} aria-hidden="true" />
							{:else}
								<X class="h-5 w-5" strokeWidth={3} aria-hidden="true" />
							{/if}
							<span class="sr-only">{globalVerdict.label}</span>
						</span>
					{/if}

					{#if flippable}
						<button
							class="flip-button"
							onclick={handleFlip}
							aria-label="Retour à la question"
							title="Retour à la question"
						>
							<RotateCw class="h-5 w-5" />
						</button>
					{/if}
				</LexiconOff>
			</div>
		{/snippet}
	</FlipCard>
</div>

<style>
	/* ============================================================================
	 * HAUTEUR IMPOSÉE : la carte défile, le bouton de retournement (frère de la
	 * carte) reste fixe. En CSS du composant et non en Tailwind : c'est le
	 * comportement, pas une décoration.
	 * ============================================================================ */

	.face {
		position: relative;
		height: 100%;
	}

	.face :global(.face-card.scrollable) {
		height: 100%;
		overflow-y: auto;
	}

	/* Place du bouton de retournement sous la dernière ligne, hauteur imposée ou non */
	.face :global(.face-card.reserve-bouton) {
		padding-bottom: calc(4rem * var(--font-scale, 1));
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

	/* Coup de pouce : un filet d'accent à gauche, pas un encadré */
	.hint {
		border-left: 3px solid var(--color-primary);
		padding-left: 0.75rem;
	}
	.hint-heading {
		display: flex;
		align-items: center;
		gap: 0.375rem;
		margin-bottom: 0.25rem;
		font-size: 0.875rem;
		font-weight: 600;
		color: var(--color-muted-foreground);
	}
	/* Une longue formule défile dans sa zone au lieu d'élargir la carte (tuiles) */
	.correct-answer {
		min-width: 0;
		overflow-x: auto;
	}

	/* Statut global : pastille ronde pleine dans le coin haut droit du verso (TinyMath) ;
	   icône blanche sur les teintes foncées du mode clair, sombre sur celles du mode sombre */
	.verdict-badge {
		position: absolute;
		top: 0.625rem;
		right: 0.625rem;
		z-index: 10;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: 2.25rem;
		height: 2.25rem;
		border-radius: 9999px;
		color: light-dark(#ffffff, #1a1a1a);
		box-shadow: 0 1px 3px rgb(0 0 0 / 0.2);
	}

	.verdict-correct {
		background: var(--color-answer-correct);
	}

	.verdict-half {
		background: var(--color-answer-unoptimal);
	}

	.verdict-incorrect {
		background: var(--color-answer-incorrect);
	}

	/* Recto : une ligne faite d'une seule formule est centrée, comme une formule
	   en `$$` (David, 2026-12-15) ; le texte et les lignes mixtes restent à gauche */
	.statement-content :global(p[data-formula-only]) {
		text-align: center;
	}

	.statement-section,
	.answer-section,
	.answer-comparison,
	.correct-answer,
	.correction-steps {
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

	.question-display-wrapper {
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

	/* Tuiles (catalogue, Ma série) : bouton de 32 px, à toutes les largeurs.
	   Après la règle du téléphone, pour la remplacer aussi sous 640 px. */
	.compact-flip .flip-button {
		width: calc(2rem * var(--font-scale, 1));
		height: calc(2rem * var(--font-scale, 1));
		bottom: calc(0.5rem * var(--font-scale, 1));
		right: calc(0.5rem * var(--font-scale, 1));
	}

	.compact-flip .flip-button :global(svg) {
		width: calc(1rem * var(--font-scale, 1));
		height: calc(1rem * var(--font-scale, 1));
	}

	.compact-flip .face :global(.face-card.reserve-bouton) {
		padding-bottom: calc(2.75rem * var(--font-scale, 1));
	}
</style>
