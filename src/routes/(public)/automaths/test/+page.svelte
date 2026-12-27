<script lang="ts">
	import { page } from '$app/state';
	import { practiceReturn, seriesAssignmentOf } from '#lib/navigation/return-links.ts';
	import {
		buildSeriesRun,
		sendSeriesRun,
		type SeriesRunOutcome,
		type SeriesRunPayload
	} from '#lib/questions/series-run.ts';
	import { goto, replaceState } from '$app/navigation';
	import { onDestroy, onMount, tick } from 'svelte';
	import { enterBrowserFullscreen, exitBrowserFullscreen } from '#lib/utils/browser-fullscreen.ts';
	import {
		KEYBOARD_CLOSE_SPACE,
		scrollAboveKeyboard,
		watchMathKeyboard
	} from '#lib/utils/series-keyboard.ts';
	import { DEFAULT_QUESTION_DELAY_SECONDS } from '#lib/questions/series-limits.ts';
	import { isCourseCard, seriesFormExcludesCourseCards } from '#lib/questions/course-card.ts';
	import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { PageData } from './$types';
	import { totalQuestions, type SeriesItem } from '#lib/validation/series.ts';
	import type { ClassroomItem, TestMode, TestSession } from '#lib/types/test.ts';
	import type { CatalogueTemplate } from '#lib/questions/types.ts';
	import { AlertCircle } from '@lucide/svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';

	// ⚠️ Ni forme de série ni moteur de maths ici : `load-series-form.ts` et `series-engine.ts` les
	// chargent pendant que l'écran de départ est déjà affiché (garde : socle-sans-moteur-de-maths)
	import {
		loadEvaluationResults,
		loadSeriesForm,
		type SeriesForms
	} from '#lib/components/test/load-series-form.ts';
	import SeriesStartScreen from '#lib/components/test/SeriesStartScreen.svelte';
	import ClassroomSettingsPanel from '#lib/components/test/ClassroomSettingsPanel.svelte';
	import { CLASSROOM_START_HINTS } from '#lib/components/test/classroom-hints.ts';
	import {
		classroomSummary,
		evaluationSummary,
		seriesSummary
	} from '#lib/components/test/series-summary.ts';
	import { classroomSettings } from '#lib/stores/classroomSettings.svelte.ts';
	import { unlockChime } from '#lib/utils/chime.ts';
	import { resolveTestLaunch } from '#lib/utils/test-launch.ts';
	import type { TestResult } from '#lib/types/test.ts';
	import {
		DEFAULT_COURSE_TIME_LIMIT_SECONDS,
		type EvaluationOverviewResponse,
		type EvaluationStartResponse,
		type EvaluationSubmitResponse
	} from '#lib/types/evaluation-attempt.ts';
	import { toSubmission, type Submission } from '#lib/questions/submission.ts';
	import {
		receiveBuddyGain,
		seriesElapsedMs,
		type BuddyGainView
	} from '#lib/components/buddy/buddy-gain.ts';
	import { fetchMathouNews } from '#lib/components/mathoux/mathou-news.ts';
	import type { MathouNews } from '#lib/mathoux/news.ts';
	import type { TraceRecorder } from '#lib/questions/series-trace.ts';

	type SeriesEngine = typeof import('#lib/questions/series-engine.ts');

	/** Formes qui s'ouvrent sur un écran de départ (les deux autres n'ont pas de chrono) */
	const START_SCREEN_TITLES: Partial<Record<TestMode, string>> = {
		display: 'En classe',
		interactive: 'Contrôle blanc',
		course: 'Course aux nombres'
	};

	let { data }: { data: PageData } = $props();

	/** Ce que demande l'adresse, lu une fois (au rendu serveur aussi) */
	const launch = resolveTestLaunch(new URL(page.url.href).searchParams);
	/** Série libre dont l'écran de départ s'affiche sans attendre ni moteur ni modèles */
	const waiting = launch.kind === 'start' && START_SCREEN_TITLES[launch.mode] ? launch : null;

	/** Page branchée : avant, un appui sur l'écran rendu par le serveur serait perdu */
	let isInteractive = $state(false);
	/** « C'est parti ! » cliqué, peut-être avant la fin du chargement */
	let hasBegun = $state(false);
	/** La forme démarre dès son montage ; plus après « Recommencer », qui montre son écran */
	let autoStart = $state(true);
	let engine = $state.raw<SeriesEngine | null>(null);
	let forms = $state.raw<SeriesForms>({});

	// State
	let testSession = $state<TestSession | null>(null);
	// « En classe » et « Contrôle blanc » : chaque question porte sa durée et son modèle
	let seriesItems = $state<ClassroomItem[]>([]);
	/**
	 * Modèles de la série SEULEMENT (`fetchSeriesTemplates`) : pris dans la liste
	 * de l'onglet si elle est lue (venue du panier), sinon lus à part. Plus
	 * jamais les 15 Mo du catalogue pour un lien ouvert directement.
	 */
	let seriesTemplates = $state<CatalogueTemplate[]>([]);
	let isLoading = $state(waiting === null && launch.kind !== 'error');
	// Origine de l'entraînement : panier, ou travail libre (`?depuis=travail-libre`)
	let practice = $derived(practiceReturn(page.url.searchParams));
	/** Série donnée à cet élève (`?don=`, chantier `donner-serie`) */
	let givenSeriesId = $derived(seriesAssignmentOf(page.url.searchParams));
	/** Passages terminés pas encore enregistrés, du plus ancien au plus récent */
	let pendingRuns: SeriesRunPayload[] = [];
	let isSavingRun = $state(false);
	let runStatus = $state<SeriesRunOutcome | null>(null);
	let error = $state<string | null>(launch.kind === 'error' ? launch.message : null);
	let assignmentId = $state<string | null>(null);
	let assessmentTitle = $state<string | null>(null);
	/**
	 * « Mêmes nombres pour tous » : graine de série lue dans le lien. Chaque tirage
	 * (Recommencer compris) repart d'elle : les mêmes questions pour tous.
	 */
	let seriesSeed = $state<number | undefined>(undefined);

	// Évaluation notée (chantier 5, ADR 0015) : le SERVEUR tire, corrige et note.
	// La page ne reçoit que des questions publiques ; la correction arrive à l'envoi.
	/** Tentative en cours (null : entraînement libre ou aperçu du prof) */
	let attemptId = $state<string | null>(null);
	/** Rang de chaque question affichée dans la tentative */
	let attemptPositions = $state<number[]>([]);
	/** Touches d'unités de chaque question (calculées par le serveur) */
	let attemptUnitKeys = $state<(string[] | undefined)[]>([]);
	/**
	 * Page d'attente d'un contrôle assigné (chantier `diaporama-reglages`, PR 2b) :
	 * lue AVANT le démarrage ; la tentative ne démarre qu'au clic.
	 */
	let evaluationOverview = $state<EvaluationOverviewResponse | null>(null);
	let isStartingEvaluation = $state(false);
	let evaluationResult = $state<EvaluationSubmitResponse | null>(null);
	/** Copie prête à (ré)envoyer si l'envoi a échoué */
	let pendingSubmission = $state<Submission | null>(null);
	let submitError = $state<string | null>(null);
	let isSubmitting = $state(false);
	/** Gain du Palotin de la dernière séance enregistrée (null : rien à montrer) */
	let buddyGain = $state<BuddyGainView | null>(null);
	/** Nouveautés de la Chatterie après la dernière séance enregistrée (null : rien à montrer) */
	let mathouNews = $state<MathouNews | null>(null);
	// Séance à qui revient la réponse attendue : une relance avant son arrivée la rend caduque
	let newsRequest = 0;
	/**
	 * Traces d'une série libre, question par question (ADR 0038, N9) : seulement
	 * pour un élève connecté hors contrôle (le serveur n'écrit rien pour un prof).
	 */
	let traceRecorder = $state.raw<TraceRecorder | null>(null);
	const seriesTraceRecorder = $derived(data.user && !assignmentId ? traceRecorder : null);

	/**
	 * Réactions du Palotin pendant le Contrôle blanc libre d'un élève connecté
	 * (chantier `palotins`, partie C) ; jamais en contrôle. La notion d'une
	 * question est celle de son modèle. Sans Palotin (prof, Palotin illisible),
	 * personne ne réagit et rien n'attend.
	 */
	const palotinReactions = $derived(
		data.user && !assignmentId
			? {
					notionOf: (templateId: string) =>
						seriesTemplates.find((template) => template.id === templateId)
							?.classification_node_id ?? null
				}
			: null
	);

	/** Questions tirées, sinon celles du lien (un modèle retiré ou une carte de cours en ôtera) */
	const waitingSummary = $derived.by(() => {
		if (!waiting) return '';
		const count = testSession ? testSession.instances.length : totalQuestions(waiting.lines);
		if (waiting.mode === 'course') {
			const limit = waiting.timeLimit ?? DEFAULT_COURSE_TIME_LIMIT_SECONDS;
			return seriesSummary(count, limit, { approximate: false });
		}
		const seconds = testSession
			? seriesItems.reduce((total, item) => total + item.delaySeconds, 0)
			: waiting.lines.reduce(
					(total, line) => total + line.quantity * (line.delay || DEFAULT_QUESTION_DELAY_SECONDS),
					0
				);
		return waiting.mode === 'display'
			? classroomSummary(count, seconds, classroomSettings.settings)
			: seriesSummary(count, seconds, { approximate: true });
	});

	/** Moteur de maths et composant de la forme : le gros du code de la page */
	async function loadSeriesCode(mode: TestMode, { withResults = false } = {}) {
		try {
			const [loadedEngine, form, results] = await Promise.all([
				import('#lib/questions/series-engine.ts'),
				loadSeriesForm(mode),
				withResults ? loadEvaluationResults() : {}
			]);
			engine = loadedEngine;
			traceRecorder ??= loadedEngine.createTraceRecorder();
			forms = { ...forms, ...form, ...results };
		} catch (err) {
			console.error('Chargement du code de la série impossible :', err);
			throw new Error(
				'La série n’a pas pu être chargée. Vérifie ta connexion et recharge la page.'
			);
		}
	}

	/** Contrôle : la forme, et l'écran de la copie notée pour ne pas dépendre du réseau à la fin */
	async function loadEvaluationCode(mode: TestMode) {
		await loadSeriesCode(mode, { withResults: true });
	}

	/**
	 * « C'est parti ! » sur l'écran de départ d'une série libre. Son et plein écran sont demandés
	 * ici, DANS le geste : si le chargement n'est pas fini, la série démarrera sans second appui.
	 */
	function handleBegin() {
		if (!waiting || hasBegun) return;
		if (waiting.mode === 'display') {
			const { chime, fullscreenOnStart } = classroomSettings.settings;
			if (chime) unlockChime();
			// Prête : le diaporama, monté dans la foulée, prend lui-même le plein écran
			if (fullscreenOnStart && !testSession) enterBrowserFullscreen();
		} else {
			enterBrowserFullscreen();
		}
		hasBegun = true;
	}

	/** Prépare la page d'après ce que demande l'adresse */
	async function initializeTest() {
		if (launch.kind === 'error') return;
		try {
			// Évaluation assignée : forme et temps limite viennent de l'ÉVALUATION,
			// le paramètre `mode` de l'URL est ignoré (B15). Jamais de flash-cards.
			// Page d'attente d'abord : rien ne démarre avant « C'est parti ! »
			if (launch.kind === 'assignment') {
				await loadEvaluationOverview(launch.assignmentId);
				return;
			}

			// Ancien lien de série sans forme : le serveur redirige déjà vers le
			// panier (Q46) ; filet pour une navigation qui ne passerait pas par lui
			if (launch.kind === 'cart') {
				await goto(launch.href, { replace: true });
				return;
			}

			seriesSeed = launch.seed;
			await Promise.all([loadSeriesCode(launch.mode), loadSeriesTemplates(launch.lines)]);
			startSeries(launch.mode, launch.lines, launch.timeLimit);
			isLoading = false;
		} catch (err) {
			console.error('Error initializing test:', err);
			error = err instanceof Error ? err.message : 'Erreur inconnue';
			isLoading = false;
		}
	}

	/** Message d'erreur d'une réponse d'API (`error` ou `message`) */
	function errorMessageOf(body: unknown, fallback: string): string {
		if (body && typeof body === 'object') {
			if ('error' in body && typeof body.error === 'string') return body.error;
			if ('message' in body && typeof body.message === 'string') return body.message;
		}
		return fallback;
	}

	/**
	 * Page d'attente d'une évaluation assignée : lecture SEULE (titre, forme,
	 * questions, temps, reprise). Un refus (date limite, tentatives) s'affiche
	 * ici, avant tout démarrage.
	 */
	async function loadEvaluationOverview(id: string) {
		assignmentId = id;

		const response = await fetch(`/api/evaluations/assignments/${encodeURIComponent(id)}`);
		const body: unknown = await response.json().catch(() => null);

		if (!response.ok) {
			throw new Error(errorMessageOf(body, "Impossible d'ouvrir le contrôle"));
		}

		evaluationOverview = body as EvaluationOverviewResponse;
		assessmentTitle = evaluationOverview.evaluation.title;
		isLoading = false;
		// D'avance, pendant la lecture de la page d'attente ; un échec se dira au clic
		loadEvaluationCode(evaluationOverview.evaluation.form).catch(() => {});
	}

	/** « C'est parti ! » : le serveur démarre (ou reprend) la tentative maintenant */
	async function handleEvaluationStart() {
		if (!assignmentId || isStartingEvaluation) return;
		// Dans le clic, avant tout `await` (geste exigé par le navigateur)
		enterBrowserFullscreen();
		isStartingEvaluation = true;
		isLoading = true;
		try {
			// Le code AVANT la tentative : son chrono part sur le serveur
			if (evaluationOverview) await loadEvaluationCode(evaluationOverview.evaluation.form);
			await startEvaluation(assignmentId);
		} catch (err) {
			// Retour à la page d'attente : « C'est parti ! » réessaie
			console.error('Error starting evaluation:', err);
			toaster.error(err instanceof Error ? err.message : "Impossible d'ouvrir le contrôle");
			isStartingEvaluation = false;
			isLoading = false;
		}
	}

	/**
	 * Ouvre une évaluation assignée : le serveur crée (ou reprend) la tentative et
	 * renvoie des questions SANS réponse (B6, B9). Aperçu du prof : questions
	 * générées ici, comme un entraînement libre, jamais rattachées.
	 */
	async function startEvaluation(id: string) {
		assignmentId = id;
		if (!engine) throw new Error("Impossible d'ouvrir le contrôle");
		const { toDisplayInstance, unitKeysOf } = engine;

		const response = await fetch(`/api/evaluations/assignments/${encodeURIComponent(id)}/start`, {
			method: 'POST'
		});
		const body: unknown = await response.json().catch(() => null);

		if (!response.ok) {
			throw new Error(errorMessageOf(body, "Impossible d'ouvrir le contrôle"));
		}

		const start = body as EvaluationStartResponse;
		assessmentTitle = start.evaluation.title;
		const form = start.evaluation.form;

		if (start.preview) {
			// Aperçu : les modèles sont chargés seulement maintenant (la page d'un
			// élève en évaluation n'en reçoit aucun)
			await loadSeriesTemplates(start.evaluation.items);
			seriesItems = generateSeriesItems(start.evaluation.items, {
				excludeCourseCards: true,
				// Comme le tirage du serveur : pas de case Python dans une évaluation (outil 49)
				excludePythonCases: true,
				choiceCases: true
			});
			testSession = {
				mode: form,
				items: start.evaluation.items,
				instances: seriesItems.map((item) => item.instance),
				userAnswers: new Map(),
				startTime: Date.now(),
				timeLimit: form === 'course' ? (start.evaluation.time_limit ?? undefined) : undefined,
				currentQuestionIndex: 0,
				isPaused: false
			};
			isLoading = false;
			return;
		}

		const { attempt } = start;
		attemptId = attempt.id;
		attemptPositions = attempt.questions.map((question) => question.position);
		attemptUnitKeys = attempt.questions.map(unitKeysOf);
		seriesItems = attempt.questions.map((question) => ({
			instance: toDisplayInstance(question),
			delaySeconds: question.delaySeconds,
			// Durée réglable par question : la tentative ne livre pas le modèle
			templateId: `position-${question.position}`,
			unitKeys: unitKeysOf(question),
			reportSource: { kind: 'assessment', id: attempt.id, position: question.position }
		}));

		testSession = {
			mode: form,
			items: [],
			instances: seriesItems.map((item) => item.instance),
			userAnswers: new Map(),
			startTime: Date.now(),
			// Course : le temps RESTANT de la tentative (reprise comprise, B9)
			timeLimit:
				form === 'course'
					? Math.max(
							1,
							attempt.remainingSeconds ??
								start.evaluation.time_limit ??
								DEFAULT_COURSE_TIME_LIMIT_SECONDS
						)
					: undefined,
			currentQuestionIndex: 0,
			isPaused: false
		};

		if (attempt.resumed) {
			toaster.info('Tu reprends ta tentative en cours : mêmes questions, réponses à retaper.');
		}
		isLoading = false;
	}

	/**
	 * Lance une série libre (panier ou lien) sous la forme choisie
	 */
	function startSeries(mode: TestMode, series: SeriesItem[], timeLimit?: number) {
		// Contrôle blanc, Course aux nombres : pas de carte de cours (non évaluable)
		const excludeCourseCards = seriesFormExcludesCourseCards(mode);
		// Variations « en QCM » (idée 4) : jamais en flash-cards, où rien ne se répond
		const items = generateSeriesItems(series, {
			excludeCourseCards,
			choiceCases: mode !== 'flash',
			otherViews: classroomOtherViews(mode)
		});
		// Série vide parce que toutes ses lignes sont des cartes : le dire (pas une panne)
		if (items.length === 0 && excludeCourseCards && onlyCourseCards(series)) {
			throw new Error(
				'Cette série ne contient que des cartes de cours, sans réponse à corriger : choisir la forme « En classe », « Flash » ou « Saisie ».'
			);
		}
		const instances = items.map((item) => item.instance);
		// « En classe », « Contrôle blanc » : chaque question garde sa durée et son modèle
		if (mode === 'display' || mode === 'interactive') seriesItems = items;

		testSession = {
			mode,
			items: series,
			instances,
			userAnswers: new Map(),
			startTime: Date.now(),
			timeLimit,
			currentQuestionIndex: 0,
			isPaused: false
		};
	}

	/**
	 * Modèles des lignes de la série. Lecture en échec (hors ligne) : le dire,
	 * rien ne démarre.
	 */
	async function loadSeriesTemplates(series: SeriesItem[]) {
		try {
			seriesTemplates = await questionTemplatesCache.fetchSeriesTemplates(
				series.map((item) => item.templateId)
			);
		} catch (err) {
			console.error('Lecture des modèles de la série impossible :', err);
			throw new Error(
				'Aucun modèle disponible. Veuillez vous reconnecter à Internet et recharger la page.'
			);
		}
		// Aucun modèle de la série n'est (plus) publié : le dire, pas une série vide
		if (seriesTemplates.length === 0) {
			throw new Error('Les modèles de cette série ne sont plus disponibles.');
		}
	}

	/** Toutes les lignes de la série sont-elles des cartes de cours ? */
	function onlyCourseCards(series: SeriesItem[]): boolean {
		const byId = new Map(seriesTemplates.map((template) => [template.id, template]));
		return series.every((item) => {
			const template = byId.get(item.templateId);
			return template !== undefined && isCourseCard(template);
		});
	}

	/**
	 * « En classe » : versions B et C de chaque question tirées d'avance, le
	 * réglage « Multivue » peut changer pendant la série (chantier `multivue`)
	 */
	function classroomOtherViews(mode: TestMode): number | undefined {
		return mode === 'display' && engine ? engine.MAX_VIEWS - 1 : undefined;
	}

	/**
	 * Questions d'une série, chacune avec sa durée et son modèle
	 * (`buildSeriesItems`) ; modèles de la série (`loadSeriesTemplates`). Avec une graine
	 * de série, les graines des questions en sont tirées, à neuf à chaque appel.
	 */
	function generateSeriesItems(
		series: SeriesItem[],
		options: {
			excludeCourseCards?: boolean;
			excludePythonCases?: boolean;
			choiceCases?: boolean;
			otherViews?: number;
		} = {}
	): ClassroomItem[] {
		if (!engine) throw new Error('Impossible de tirer de nouvelles questions');
		return engine.buildSeriesItems(series, seriesTemplates, {
			...options,
			nextSeed: seriesSeed === undefined ? undefined : engine.seriesSeedSequence(seriesSeed)
		});
	}

	/**
	 * « En classe », « Contrôle blanc », « Course aux nombres » : Recommencer tire de nouvelles questions
	 * (Contrôle blanc et évaluation : sans carte de cours) ; avec une graine de
	 * série, les mêmes questions
	 */
	function handleSeriesRestart() {
		if (!testSession) return;
		autoStart = false;
		buddyGain = null;
		mathouNews = null;
		newsRequest += 1;
		try {
			seriesItems = generateSeriesItems(testSession.items, {
				excludeCourseCards: !!assignmentId || seriesFormExcludesCourseCards(testSession.mode),
				excludePythonCases: !!assignmentId,
				choiceCases: testSession.mode !== 'flash',
				otherViews: classroomOtherViews(testSession.mode)
			});
			testSession.instances = seriesItems.map((item) => item.instance);
			testSession.startTime = Date.now();
		} catch (err) {
			// Hors ligne, cache vidé : dire pourquoi rien ne se passe
			toaster.error(
				err instanceof Error ? err.message : 'Impossible de tirer de nouvelles questions'
			);
		}
	}

	/**
	 * « C'est parti ! » sur la page d'attente (Contrôle blanc, Course aux nombres) :
	 * la durée de série envoyée à l'enregistrement part du clic, pas de l'ouverture
	 */
	function handleSeriesStarted() {
		// Écran de la forme (« Recommencer ») : appelé dans le clic, le navigateur accorde le plein
		// écran. Écran de la page : `handleBegin` l'a déjà demandé
		if (!autoStart) enterBrowserFullscreen();
		if (testSession) testSession.startTime = Date.now();
	}

	/**
	 * « Flash-cards », « Saisie » : Recommencer tire de nouvelles questions (cartes
	 * de cours comprises) ; avec une graine de série, les mêmes questions
	 */
	function handleFlashRestart() {
		if (!testSession) return;
		buddyGain = null;
		mathouNews = null;
		newsRequest += 1;
		try {
			testSession.instances = generateSeriesItems(testSession.items, {
				choiceCases: testSession.mode !== 'flash'
			}).map((item) => item.instance);
			testSession.startTime = Date.now();
		} catch (err) {
			toaster.error(
				err instanceof Error ? err.message : 'Impossible de tirer de nouvelles questions'
			);
		}
	}

	/**
	 * Retour à l'origine de l'entraînement : le panier, la page de travail
	 * libre (`?depuis=travail-libre`) ou « Mes séries » (`?depuis=series`)
	 */
	function handleBackToCart() {
		goto(practice.href).then(() => {});
	}

	/**
	 * Évaluation : on revient à « Mes évaluations », jamais au panier (une
	 * nouvelle tentative y repasse par la vérification des tentatives)
	 */
	function handleBack() {
		if (assignmentId) {
			goto('/dashboard/student/assessments').then(() => {});
		} else {
			handleBackToCart();
		}
	}

	/**
	 * Copie notée affichée : l'URL devient celle des résultats de l'élève. Sinon
	 * un rechargement relancerait `start`, donc une nouvelle tentative.
	 */
	function showGradedCopy(copy: EvaluationSubmitResponse) {
		evaluationResult = copy;
		pendingSubmission = null;
		if (assignmentId) {
			replaceState(`/dashboard/student/assessments/${assignmentId}/results`, {});
		}
	}

	/** Envoie la copie : le serveur corrige, note et renvoie la correction (C10) */
	async function submitEvaluation() {
		if (!attemptId || !pendingSubmission || isSubmitting) return;
		isSubmitting = true;
		submitError = null;
		try {
			const response = await fetch(
				`/api/evaluations/attempts/${encodeURIComponent(attemptId)}/submit`,
				{
					method: 'POST',
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify(pendingSubmission)
				}
			);
			const body: unknown = await response.json().catch(() => null);
			// Déjà terminée (un envoi précédent a abouti, sa réponse s'est perdue) :
			// la copie déjà notée, reconstruite par le serveur ; à défaut, ses résultats
			if (response.status === 409) {
				const copy =
					body && typeof body === 'object' && 'result' in body
						? (body.result as EvaluationSubmitResponse | null)
						: null;
				if (copy) {
					showGradedCopy(copy);
				} else if (assignmentId) {
					await goto(`/dashboard/student/assessments/${assignmentId}/results`);
				}
				return;
			}
			if (!response.ok) {
				submitError = errorMessageOf(body, "Ta copie n'a pas pu être envoyée.");
				return;
			}
			showGradedCopy(body as EvaluationSubmitResponse);
		} catch {
			submitError = "Ta copie n'a pas pu être envoyée. Vérifie ta connexion et réessaie.";
		} finally {
			isSubmitting = false;
		}
	}

	function handleRetrySubmit() {
		submitEvaluation().then(() => {});
	}

	/** Attend les dernières traces ; un seul message si certaines se sont perdues */
	async function warnLostTraces() {
		if (!traceRecorder) return;
		const { failed } = await traceRecorder.settle();
		if (failed > 0) {
			toaster.warning("Certaines réponses n'ont pas été enregistrées.");
		}
	}

	/**
	 * Fin de série : contrôle → envoi de la copie ; série libre → dernières
	 * traces, puis gain du Palotin
	 */
	/**
	 * Envoie les passages terminés, dans l'ordre. En échec, ils attendent « Réessayer » ou la fin
	 * du passage suivant (même identifiant : jamais comptés deux fois).
	 */
	async function saveSeriesRuns() {
		if (!givenSeriesId || isSavingRun) return;
		isSavingRun = true;
		while (pendingRuns.length > 0) {
			const outcome = await sendSeriesRun(givenSeriesId, pendingRuns[0]);
			runStatus = outcome;
			if (outcome === 'retry') break;
			if (outcome === 'gone') pendingRuns = [];
			else pendingRuns.shift();
		}
		isSavingRun = false;
	}

	async function handleTestComplete(result: TestResult) {
		// Nouvelle fin de séance : le gain précédent ne vaut plus
		buddyGain = null;
		mathouNews = null;
		newsRequest += 1;
		const request = newsRequest;
		// Évaluation notée : rien n'est corrigé ici, la copie part au serveur
		if (attemptId) {
			pendingSubmission = toSubmission(attemptPositions, result.answers);
			await submitEvaluation();
			return;
		}
		// Visiteur non connecté : rien à enregistrer (l'API répondrait 401) ; les formes
		// le disent à l'écran. Aperçu d'un contrôle par le prof : rien non plus.
		if (!data.user || assignmentId) return;

		// Série donnée par le prof : ce passage terminé la fait, quel que soit le résultat
		if (givenSeriesId && result.mode === 'typing') {
			pendingRuns.push(buildSeriesRun(result, crypto.randomUUID()));
			void saveSeriesRuns();
		}

		// Traces envoyées question par question : attendre les dernières (E1),
		// le gain et les nouvelles de la Chatterie lisent l'acquisition à jour
		await warnLostTraces();

		// Flash-cards : auto-évaluées, aucun gain (et aucune séance écrite, N13).
		// Saisie : corrigée par l'appli, gain comme le Contrôle blanc (David, 2026-11-11)
		if (result.mode !== 'interactive' && result.mode !== 'course' && result.mode !== 'typing') {
			return;
		}

		// Fin de série : le gain du Palotin seulement (plus de séance libre, N13)
		try {
			const response = await fetch('/api/tests/save', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					result,
					items: testSession?.items || [],
					// Durée de la série : le serveur en tire son début (question longtemps
					// ratée enfin réussie, fêtée une seule fois) sans lire l'heure du client
					...(testSession ? { seriesElapsedMs: seriesElapsedMs(testSession.startTime) } : {})
				})
			});

			if (response.ok) {
				// Gain du Palotin : montré sur l'écran de résultats, widget mis à jour.
				// Une série relancée entre-temps ne reçoit pas le gain de la précédente.
				const gain = await receiveBuddyGain(await response.json());
				if (request !== newsRequest) return;
				buddyGain = gain;
				// La Chatterie a-t-elle du nouveau ?
				const news = await fetchMathouNews();
				if (request === newsRequest) mathouNews = news;
			} else {
				// Les réponses sont déjà enregistrées : seul le gain manque
				console.error('Failed to compute buddy gain:', await response.text());
			}
		} catch (error) {
			console.error('Error computing buddy gain:', error);
		}
	}

	// Modèles : ceux de la série seulement, lus par `initializeTest` (évaluation
	// assignée : aucun, le serveur tire les questions ; l'aperçu du prof les lit)
	onMount(async () => {
		isInteractive = true;
		await initializeTest();
	});

	// Quitter la page (Quitter, retour au panier) : fin du plein écran du navigateur
	onDestroy(() => {
		exitBrowserFullscreen();
	});

	/**
	 * Clavier de maths ouvert (écart E102) : place réservée en bas du calque (clavier et
	 * bouton « Fermer le clavier »), 0 quand il est fermé. MathLive allonge le bas du
	 * `body`, qui ne défile pas : sans elle, « Valider » restait sous le clavier.
	 */
	let keyboardSpace = $state(0);
	let fullscreenLayer = $state<HTMLElement | null>(null);

	$effect(() =>
		watchMathKeyboard((height) => {
			keyboardSpace = height > 0 ? Math.round(height + KEYBOARD_CLOSE_SPACE) : 0;
		})
	);

	/** Fait remonter la case qui a le focus et le « Valider » de sa carte au-dessus du clavier */
	async function keepFocusedAboveKeyboard() {
		await tick();
		const focused = document.activeElement;
		if (keyboardSpace === 0 || !fullscreenLayer || !focused || !fullscreenLayer.contains(focused))
			return;
		scrollAboveKeyboard(fullscreenLayer, focused, window.innerHeight - keyboardSpace);
	}

	// Clavier ouvert ou redimensionné : la carte remonte une fois la place réservée
	$effect(() => {
		if (keyboardSpace > 0) void keepFocusedAboveKeyboard();
	});
</script>

<svelte:head>
	<title>Test - Automaths | Chiphre</title>
</svelte:head>

<!-- Plein écran « niveau 2 » (panier-test-ux, décision 3) : la série couvre l'en-tête et
     le menu du site, toutes formes confondues, comme l'Atelier en plein écran -->
<div
	class="series-fullscreen"
	data-testid="series-fullscreen"
	bind:this={fullscreenLayer}
	style:--keyboard-space="{keyboardSpace}px"
	onfocusin={keepFocusedAboveKeyboard}
>
	<div class="container mx-auto max-w-6xl px-4 py-8">
		<!-- Écrans de départ : leur titre visible est de niveau 2, la série lancée porte son propre h1 -->
		{#snippet pageTitle()}
			<h1 class="sr-only">Série de questions</h1>
		{/snippet}
		{#if isLoading}
			<!-- Loading state -->
			<Card.Root>
				<Card.Content class="flex min-h-96 items-center justify-center p-12">
					<div class="text-center">
						<div class="mb-4 animate-spin text-primary">
							<svg
								class="mx-auto h-12 w-12"
								xmlns="http://www.w3.org/2000/svg"
								fill="none"
								viewBox="0 0 24 24"
							>
								<circle
									class="opacity-25"
									cx="12"
									cy="12"
									r="10"
									stroke="currentColor"
									stroke-width="4"
								></circle>
								<path
									class="opacity-75"
									fill="currentColor"
									d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
								></path>
							</svg>
						</div>
						<h2 class="text-xl font-semibold">Préparation du test...</h2>
						<p class="mt-2 text-sm text-muted-foreground">Génération des questions en cours</p>
					</div>
				</Card.Content>
			</Card.Root>
		{:else if error}
			<!-- Error state -->
			<Card.Root class="border-destructive">
				<Card.Content class="flex min-h-96 items-center justify-center p-12">
					<div class="text-center">
						<AlertCircle class="mx-auto mb-4 h-16 w-16 text-destructive" />
						<h2 class="text-xl font-semibold text-destructive">Erreur</h2>
						<p class="mt-2 text-sm text-muted-foreground">{error}</p>
						<Button onclick={handleBack} class="mt-6">
							{assignmentId ? 'Mes contrôles' : practice.label}
						</Button>
					</div>
				</Card.Content>
			</Card.Root>
		{:else if waiting && !(hasBegun && testSession)}
			<!-- Série libre : écran de départ, rendu par le serveur, avant le moteur de maths -->
			{#snippet classroomPanel()}
				<ClassroomSettingsPanel />
			{/snippet}
			{@render pageTitle()}
			<SeriesStartScreen
				title={START_SCREEN_TITLES[waiting.mode] ?? ''}
				summary={waitingSummary}
				hints={waiting.mode === 'display' ? CLASSROOM_START_HINTS : []}
				quitHref={practice.href}
				startLabel={isInteractive && !hasBegun ? undefined : 'Préparation…'}
				starting={!isInteractive || hasBegun}
				onstart={handleBegin}
				settings={waiting.mode === 'display' ? classroomPanel : undefined}
			/>
		{:else if evaluationResult && forms.results}
			<!-- Évaluation envoyée : correction, points et note du SERVEUR -->
			<forms.results result={evaluationResult} title={assessmentTitle ?? undefined} />
		{:else if submitError}
			<Card.Root class="border-destructive">
				<Card.Content class="flex min-h-64 items-center justify-center p-12">
					<div class="text-center" role="alert">
						<AlertCircle class="mx-auto mb-4 h-12 w-12 text-destructive" />
						<p class="font-semibold">{submitError}</p>
						<p class="mt-2 text-sm text-muted-foreground">
							Tes réponses sont gardées sur cette page tant que tu ne la quittes pas.
						</p>
						<div class="mt-6 flex justify-center gap-3">
							<Button onclick={handleRetrySubmit} disabled={isSubmitting}>Réessayer l'envoi</Button>
							<Button variant="outline" onclick={handleBack}>Mes contrôles</Button>
						</div>
					</div>
				</Card.Content>
			</Card.Root>
		{:else if evaluationOverview && !testSession}
			<!-- Contrôle assigné : page d'attente, la tentative démarre au clic -->
			{@render pageTitle()}
			<SeriesStartScreen
				title={evaluationOverview.evaluation.title}
				summary={evaluationSummary(evaluationOverview)}
				hints={[]}
				quitHref={evaluationOverview.preview
					? '/dashboard/teacher/assessments'
					: '/dashboard/student/assessments'}
				startLabel={evaluationOverview.resumed ? 'Reprendre' : undefined}
				starting={isStartingEvaluation}
				onstart={handleEvaluationStart}
			/>
		{:else if testSession}
			<!-- Test content -->
			{#if testSession.mode === 'display' && forms.display}
				<!-- Forme « En classe » -->
				<forms.display
					items={seriesItems}
					{autoStart}
					onBack={handleBackToCart}
					onRestart={handleSeriesRestart}
					{practice}
				/>
			{:else if testSession.mode === 'interactive' && forms.interactive}
				<!-- Forme « Contrôle blanc » : nouvelles questions = nouveau composant -->
				{#key seriesItems}
					<forms.interactive
						items={seriesItems}
						autoStart={autoStart && !assignmentId}
						isLoggedIn={!!data.user}
						onComplete={handleTestComplete}
						sameQuestions={seriesSeed !== undefined}
						onRestart={handleSeriesRestart}
						onStart={handleSeriesStarted}
						onBack={handleBack}
						{practice}
						assessmentTitle={assignmentId ? assessmentTitle || undefined : undefined}
						inEvaluation={!!assignmentId}
						collectOnly={!!attemptId}
						showResults={!attemptId}
						{buddyGain}
						{mathouNews}
						{palotinReactions}
						traceRecorder={seriesTraceRecorder}
					/>
				{/key}
			{:else if testSession.mode === 'course' && forms.course}
				<!-- Course mode : nouvelles questions = nouveau composant (chrono à neuf) -->
				{#key testSession.instances}
					<forms.course
						session={testSession}
						autoStart={autoStart && !assignmentId}
						onComplete={handleTestComplete}
						onBack={handleBack}
						onRestart={handleSeriesRestart}
						onStart={handleSeriesStarted}
						{practice}
						sameQuestions={seriesSeed !== undefined}
						inEvaluation={!!assignmentId}
						collectOnly={!!attemptId}
						showResults={!attemptId}
						unitKeys={attemptUnitKeys}
						reportSources={seriesItems.map((item) => item.reportSource)}
						{buddyGain}
						{mathouNews}
						traceRecorder={seriesTraceRecorder}
					/>
				{/key}
			{:else if testSession.mode === 'flash' && !assignmentId && forms.flash}
				<!-- Forme « Flash-cards » : nouvelles questions = nouveau composant -->
				{#key testSession.instances}
					<forms.flash
						instances={testSession.instances}
						isLoggedIn={!!data.user}
						onComplete={handleTestComplete}
						onReviewed={warnLostTraces}
						sameQuestions={seriesSeed !== undefined}
						onRestart={handleFlashRestart}
						onBack={handleBackToCart}
						{practice}
						traceRecorder={seriesTraceRecorder}
					/>
				{/key}
			{:else if testSession.mode === 'typing' && !assignmentId && forms.typing}
				{#if runStatus === 'gone'}
					<p class="mx-auto mb-4 max-w-4xl rounded-lg border p-4 text-sm" role="alert">
						Ton professeur t’a retiré cette série : ce passage n’y compte pas, mais tes réponses
						sont gardées pour tes révisions.
					</p>
				{:else if runStatus === 'retry'}
					<div
						class="mx-auto mb-4 flex max-w-4xl flex-wrap items-center gap-3 rounded-lg border border-destructive p-4 text-sm"
						role="alert"
					>
						<p class="flex-1">
							La série que tu as terminée n’est pas encore enregistrée. Reste sur cette page et
							réessaie.
						</p>
						<Button size="sm" onclick={saveSeriesRuns} disabled={isSavingRun}>Réessayer</Button>
					</div>
				{/if}
				<!-- Forme « Saisie » : nouvelles questions = nouveau composant -->
				{#key testSession.instances}
					<forms.typing
						instances={testSession.instances}
						isLoggedIn={!!data.user}
						onComplete={handleTestComplete}
						onReviewed={warnLostTraces}
						sameQuestions={seriesSeed !== undefined}
						onRestart={handleFlashRestart}
						onBack={handleBackToCart}
						{practice}
						allowHint={!(launch.kind === 'start' && launch.noHint)}
						traceRecorder={seriesTraceRecorder}
						{buddyGain}
						{mathouNews}
					/>
				{/key}
			{/if}
		{/if}
	</div>
</div>

<style>
	/* Par-dessus l'en-tête et le menu (z-index 50, comme `.atelier.plein-ecran`) ; les
	   menus, fenêtres et toasts, rendus à la fin du `body`, passent encore devant.
	   La série défile dans le calque ; marges de l'encoche de l'iPhone respectées, et en
	   bas la place du clavier de maths quand il est ouvert (E102) */
	.series-fullscreen {
		position: fixed;
		inset: 0;
		z-index: 50;
		overflow-y: auto;
		background: var(--color-background);
		padding: env(safe-area-inset-top) env(safe-area-inset-right)
			calc(env(safe-area-inset-bottom) + var(--keyboard-space, 0px)) env(safe-area-inset-left);
	}
</style>
