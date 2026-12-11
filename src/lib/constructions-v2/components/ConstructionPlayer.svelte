<script lang="ts">
	import { onDestroy, untrack } from 'svelte';
	import { parseDsl } from '#lib/geometry-core/dsl/index.ts';
	import { DslRuntimeError } from '#lib/geometry-core/dsl/errors.ts';
	import type { DslRuntimeErrorDetails } from '#lib/geometry-core/dsl/errors.ts';
	import { Figure } from '#lib/geometry-core/graph/figure.ts';
	import { ConstructionExecutor } from '../core/executor';
	import { scriptWantsRepere } from '../core/repere';
	import type {
		InstrumentType,
		InstrumentState,
		InstrumentMove,
		InstrumentPose,
		DrawAnimationState
	} from '../types';
	import { Timeline, createInitialTimelineState } from '../core/timeline.svelte';
	import type { TimelineState } from '../core/timeline.svelte';
	import ConstructionCanvas from './ConstructionCanvas.svelte';
	import PlayerControls from './PlayerControls.svelte';
	import TimelineSlider from './TimelineSlider.svelte';
	import SpeedControl from './SpeedControl.svelte';
	import { fitCanvas } from '../core/fit-canvas';

	interface RuntimeErrorInfo {
		message: string;
		line: number | null;
		stepIndex: number | null;
		details: DslRuntimeErrorDetails | null;
	}

	interface Props {
		script: string;
		title?: string;
		width?: number;
		height?: number;
		autoPlay?: boolean;
		/** Seek to end on load (show final figure without animation). */
		seekToEnd?: boolean;
		/** Grille et axes toujours affichés (éditeur). Sinon, seulement si le script écrit `@repere`. */
		showGrid?: boolean;
		showControls?: boolean;
		class?: string;
		/** Notified when a runtime error occurs (or null when cleared). */
		onRuntimeError?: (err: RuntimeErrorInfo | null) => void;
		/**
		 * Allow dragging points / labels on the canvas. Disabled by default
		 * (player is in playback mode). Drag is auto-suspended while the
		 * timeline is playing, even when this is true.
		 */
		interactive?: boolean;
	}

	let {
		script,
		title = '',
		width = 800,
		height = 600,
		autoPlay = false,
		seekToEnd = false,
		showGrid = true,
		showControls = true,
		class: className = '',
		onRuntimeError,
		interactive = false
	}: Props = $props();

	// Reactive state owned by this component
	let tl = $state<TimelineState>(createInitialTimelineState());
	let figureVersion = $state(0);
	let currentInstruction = $state<string | null>(null);
	// Consigne de la sous-étape chorégraphiée en cours (`SubStep.instruction`)
	let currentSubStepInstruction = $state<string | null>(null);
	let currentFigure = $state<Figure>(new Figure());
	let currentInstrumentStates = $state(new Map<string, InstrumentState>());
	let animatingIds = $state<string[]>([]);
	let animatingPointIds = $state<string[]>([]);
	let animatingLineIds = $state<string[]>([]);
	let autoInstruments = $state(new Set<InstrumentType>());
	let instrumentMoves = $state(new Map<InstrumentType, InstrumentMove>());
	let heldInstruments = $state(new Set<InstrumentType>());
	let instrumentEndPoses = $state(new Map<InstrumentType, InstrumentPose>());
	let movePhaseEnd = $state(0);
	let drawPhaseStart = $state(0);
	let drawPhaseEnd = $state(1);
	let pausePhaseStart = $state(1);
	let moveDurationMs = $state(0);
	let compassPrevRadius = $state(0);
	let compassCurRadius = $state(0);

	// Runtime errors raised during executor.load() or .step()
	let runtimeError = $state<RuntimeErrorInfo | null>(null);

	// Pre-compute Sets once when arrays change (not every frame)
	const EMPTY_IDS = new Set<string>();
	let animatingIdsSet = $derived(animatingIds.length > 0 ? new Set(animatingIds) : EMPTY_IDS);
	let animatingPointIdsSet = $derived(
		animatingPointIds.length > 0 ? new Set(animatingPointIds) : EMPTY_IDS
	);
	let animatingLineIdsSet = $derived(
		animatingLineIds.length > 0 ? new Set(animatingLineIds) : EMPTY_IDS
	);

	// Derived animation state — only drawProgress changes every RAF frame.
	let animation = $derived<DrawAnimationState>({
		animatingIds: tl.stepProgress < 1 ? animatingIdsSet : EMPTY_IDS,
		animatingPointIds: tl.stepProgress < 1 ? animatingPointIdsSet : EMPTY_IDS,
		animatingLineIds: tl.stepProgress < 1 ? animatingLineIdsSet : EMPTY_IDS,
		drawProgress: tl.stepProgress,
		autoInstruments,
		heldInstruments,
		instrumentEndPoses,
		// Fin de toute la construction : figure finale sans instrument
		// automatique, sauf arrêt sur une erreur (les instruments de la
		// dernière étape jouée restent au-dessus du message d'arrêt).
		constructionFinished: tl.stepCount > 0 && tl.progress >= 1 && runtimeError === null,
		instrumentMoves,
		movePhaseEnd,
		drawPhaseStart,
		drawPhaseEnd,
		pausePhaseStart,
		moveDurationMs,
		compassPrevRadius,
		compassCurRadius
	});

	// Plain JS objects (not reactive)
	const executor = new ConstructionExecutor();
	let timeline: Timeline | null = null;

	// Arrêt d'exécution signalé sous les consignes, au dernier pas de la frise
	// seulement : l'instruction fautive n'a aucune sous-étape (erreur levée
	// avant), donc la consigne du dernier pas joué reste et cette ligne dit
	// pourquoi la construction s'arrête là.
	let executionStop = $derived.by(() => {
		if (!runtimeError || runtimeError.stepIndex === null) return null;
		if (tl.currentStepIndex !== tl.stepCount - 1) return null;
		const reason = runtimeError.message.replace(/^Ligne\s+\d+\s*:\s*/i, '');
		return runtimeError.line === null
			? `⚠ Arrêt : ${reason}`
			: `⚠ Arrêt à la ligne ${runtimeError.line} : ${reason}`;
	});

	// Grille, axes et projections d'un point libre : demandés par le lecteur ou par `@repere`
	let gridShown = $derived(showGrid || scriptWantsRepere(script));

	// Largeur disponible pour la toile, mesurée : la toile s'y ajuste (`fitCanvas`)
	let availableWidth = $state(0);
	let fit = $derived(fitCanvas(availableWidth, width, height));

	// Parse script — $derived for pure computation
	let parseResult = $derived.by(() => {
		try {
			parseDsl(script);
			return { valid: true as const, error: null };
		} catch (e) {
			return { valid: false as const, error: e instanceof Error ? e.message : String(e) };
		}
	});

	function extractLineNumber(msg: string): number | null {
		const m = msg.match(/Ligne\s+(\d+)/i);
		return m ? parseInt(m[1], 10) : null;
	}

	function setRuntimeError(err: RuntimeErrorInfo | null) {
		runtimeError = err;
		onRuntimeError?.(err);
	}

	// ─── Event handlers (UI event → handler → update $state → DOM) ───

	function syncState() {
		currentFigure = executor.figure;
		currentInstrumentStates = new Map(executor.instrumentStates);
		currentInstruction = executor.currentInstruction;
		currentSubStepInstruction = executor.currentSubStep?.instruction ?? null;
		figureVersion++;
	}

	/**
	 * Pas de fin de lecture : applique la visibilité finale laissée en attente
	 * par la dernière sous-étape chorégraphiée. Ce pas vide `currentSubStep` :
	 * la consigne de la dernière sous-étape jouée reste affichée.
	 */
	function drainFinalVisibility() {
		const lastSubStepInstruction = currentSubStepInstruction;
		executor.step();
		syncState();
		currentSubStepInstruction = lastSubStepInstruction;
	}

	function handleStepChange(stepIndex: number) {
		try {
			executor.seekTo(stepIndex);
			animatingIds = executor.lastStepNewElementIds;
			animatingPointIds = executor.lastStepNewPointIds;
			animatingLineIds = executor.lastStepNewLineIds;
			autoInstruments = new Set(executor.autoInstruments);
			instrumentMoves = new Map(executor.instrumentMoves);
			heldInstruments = new Set(executor.heldInstruments);
			instrumentEndPoses = new Map(executor.instrumentEndPoses);
			movePhaseEnd = executor.movePhaseEnd;
			drawPhaseStart = executor.drawPhaseStart;
			drawPhaseEnd = executor.drawPhaseEnd;
			pausePhaseStart = executor.pausePhaseStart;
			moveDurationMs = executor.moveDurationMs;
			compassPrevRadius = executor.compassPrevRadius;
			compassCurRadius = executor.compassCurRadius;
			syncState();
			// Preserve the runtime error if it was captured at load() time
			// (the timeline only contains valid steps, so this branch always succeeds
			// even when the script as a whole is broken).
			if (!executor.loadError) {
				setRuntimeError(null);
			}
		} catch (e) {
			// Show the partial figure (everything built before the failing step).
			animatingIds = [];
			animatingPointIds = [];
			animatingLineIds = [];
			syncState();
			const message = e instanceof Error ? e.message : String(e);
			const details = e instanceof DslRuntimeError ? e.details : null;
			setRuntimeError({
				message,
				line: extractLineNumber(message),
				stepIndex,
				details
			});
		}
	}

	function handleTimelineUpdate(state: TimelineState) {
		// Detect any transition to "timeline at end" (play reaches the end,
		// step-forward to the last step, or scrub to end). Trigger one extra
		// `executor.step()` to drain any pending final visibility scheduled
		// by the last chorégraphié sub-step (e.g. `mediatrice @euclide` is
		// where `@squelette` / `@epure` / `@complet` get applied).
		// `executor.step()` is idempotent : it's a no-op if no pending
		// visibility is set.
		const justReachedEnd = tl.progress < 1 && state.progress >= 1 && state.stepCount > 0;
		tl = state;
		if (justReachedEnd) {
			drainFinalVisibility();
		}
	}

	function handleToggle() {
		timeline?.toggle();
	}

	function handleStepForward() {
		timeline?.stepForward();
	}

	function handlePlayOneStep() {
		timeline?.playOneStep();
	}

	function handleStepBackward() {
		timeline?.stepBackward();
	}

	function handleReset() {
		executor.reset();
		timeline?.reset();
		animatingIds = [];
		animatingPointIds = [];
		animatingLineIds = [];
		syncState();
	}

	function handleScrub(progress: number) {
		timeline?.scrubByProgress(progress);
		// When scrubbing to the very end, drain any pending visibility
		// (final reveal of the principal line for chorégraphié statements).
		if (progress >= 1) {
			drainFinalVisibility();
		}
	}

	function handleSetPlaybackRate(rate: number) {
		timeline?.setPlaybackRate(rate);
	}

	function handleSpeedUp() {
		timeline?.speedUp();
	}

	function handleSlowDown() {
		timeline?.slowDown();
	}

	function handleResetSpeed() {
		timeline?.resetSpeed();
	}

	function loadScript(scriptText: string): boolean {
		try {
			executor.load(scriptText);
		} catch (e) {
			// parseDsl threw (syntactic error). The timeline cannot be built at all.
			const message = e instanceof Error ? e.message : String(e);
			const details = e instanceof DslRuntimeError ? e.details : null;
			setRuntimeError({
				message,
				line: extractLineNumber(message),
				stepIndex: null,
				details
			});
			return false;
		}
		// executor.load() succeeded structurally, but the pre-execution pass may have
		// caught a runtime error mid-way. The timeline still has the durations of all
		// the steps that DID succeed before the failure.
		const loadErr = executor.loadError;
		if (loadErr) {
			setRuntimeError({
				message: loadErr.message,
				line: loadErr.line,
				stepIndex: loadErr.stepIndex,
				details: loadErr.details
			});
		} else {
			setRuntimeError(null);
		}
		syncState();
		timeline?.destroy();
		timeline = new Timeline(handleTimelineUpdate, handleStepChange);
		timeline.load(executor.stepDurations);
		return true;
	}

	// Reload when script changes. $effect tracks only `script` (prop) and
	// `parseResult` (derived). untrack prevents loadScript's state writes
	// from being tracked as dependencies (side effect, not reactive derivation).
	$effect(() => {
		if (parseResult.valid) {
			untrack(() => {
				if (!loadScript(script)) return;
				if (seekToEnd) {
					timeline?.scrubByProgress(1);
					// Hide auto-instruments so the final figure shows clean
					executor.hideAutoInstruments();
					// Drain any pending visibility from the last chorégraphié
					// sub-step so the principal line is revealed at end.
					drainFinalVisibility();
				} else if (autoPlay) {
					timeline?.play();
				}
			});
		}
	});

	onDestroy(() => {
		timeline?.destroy();
	});
</script>

<!-- E3 : le lecteur garde la largeur de sa figure ; une longue consigne ou un
     message d'arrêt passe à la ligne au lieu de l'étirer -->
<div class="construction-player {className}" style="max-width: {width}px">
	{#if parseResult.error}
		<!-- Parse errors are fatal: the script is unparsable, we cannot show anything. -->
		<div
			class="flex items-center justify-center rounded-md border border-destructive/30 bg-destructive/5 text-sm text-destructive/70"
			style="width: {width}px; max-width: 100%; height: {height}px"
		>
			<div class="px-4 text-center">
				<p class="font-medium">Script non parsable</p>
				<p class="mt-1 text-xs opacity-80">Voir le détail sous l'éditeur.</p>
			</div>
		</div>
	{:else}
		{#if title}
			<h3 class="mb-2 text-sm font-medium">{title}</h3>
		{/if}

		<!-- Avant la mesure (et sous jsdom, qui mesure 0), la toile a sa taille
		     pleine ; un autre ratio la remonte, car GeometryCanvas ne lit son
		     échelle qu'au montage. -->
		<div class="relative w-full" bind:clientWidth={availableWidth}>
			{#key fit.ratio}
				<ConstructionCanvas
					figure={currentFigure}
					instrumentStates={currentInstrumentStates}
					{animation}
					{figureVersion}
					width={fit.width}
					height={fit.height}
					initialPixelsPerUnit={fit.pixelsPerUnit}
					showGrid={gridShown}
					interactive={interactive && !tl.isPlaying}
				/>
			{/key}

			{#if runtimeError}
				<!-- Subtle in-canvas badge: signals the figure is partial without hiding it. -->
				<div
					class="pointer-events-none absolute top-2 right-2 rounded-md border border-destructive/50 bg-destructive/10 px-2 py-1 text-xs font-medium text-destructive backdrop-blur-sm"
				>
					⚠ Exécution interrompue
				</div>
			{/if}
		</div>

		{#if currentInstruction || currentSubStepInstruction || executionStop}
			<div class="mt-2 rounded-md bg-muted p-2 text-sm text-muted-foreground">
				{#if currentInstruction}
					<p data-testid="consigne-auteur">{currentInstruction}</p>
				{/if}
				{#if currentSubStepInstruction}
					<p class="text-xs" class:mt-1={currentInstruction}>
						<span aria-hidden="true">↳</span>
						<span data-testid="consigne-sous-etape">{currentSubStepInstruction}</span>
					</p>
				{/if}
				{#if executionStop}
					<p
						class="text-xs break-words text-destructive"
						class:mt-1={currentInstruction || currentSubStepInstruction}
						data-testid="arret-execution"
					>
						{executionStop}
					</p>
				{/if}
			</div>
		{/if}

		{#if showControls}
			<!-- Sur un écran étroit, la frise passe à la ligne plutôt que de s'écraser -->
			<div class="mt-2 flex flex-wrap items-center gap-2">
				<PlayerControls
					{tl}
					onToggle={handleToggle}
					onStepForward={handleStepForward}
					onPlayOneStep={handlePlayOneStep}
					onStepBackward={handleStepBackward}
					onReset={handleReset}
				/>
				<TimelineSlider {tl} onScrub={handleScrub} class="min-w-48 flex-1" />
				<SpeedControl
					{tl}
					onSetRate={handleSetPlaybackRate}
					onSpeedUp={handleSpeedUp}
					onSlowDown={handleSlowDown}
					onResetSpeed={handleResetSpeed}
					mode="compact"
				/>
			</div>
			<div class="mt-1 text-center text-xs text-muted-foreground">
				Etape {tl.currentStepIndex + 1} / {tl.stepCount}
			</div>
		{/if}
	{/if}
</div>
