<script lang="ts">
	/**
	 * Deck - UbuSlides container component
	 *
	 * Native Svelte 5 slide deck implementation (no reveal.js dependency).
	 * Manages scaling, navigation, and provides context to child slides.
	 *
	 * @module slides/core/Deck
	 */

	import { onMount, setContext, untrack, type Snippet } from 'svelte';
	import { mergeConfig } from './config.js';
	import { DECK_CONTEXT_KEY } from './context.js';
	import type {
		DeckConfig,
		DeckContext,
		SlideChangedEvent,
		SlideBackgroundConfig
	} from './types.js';
	import { TRANSITION_DURATIONS } from './types.js';
	import { createDeckStore } from '../stores/deckStore.svelte.js';
	import { createAutoSlideTimer, type AutoSlideInput } from '../stores/autoSlideTimer.svelte.js';
	import { createHashNavigation, parseHash, syncHashEffect } from '../navigation/hash.js';
	import { keyboard } from '../actions/keyboard.js';
	import { swipe, createSwipeHandlers } from '../actions/swipe.js';
	import SlideAnnotationToolbar from '../components/SlideAnnotationToolbar.svelte';
	import { slideAnnotationStore } from '../stores/slideAnnotationStore.svelte.js';

	// ==========================================================================
	// Types
	// ==========================================================================

	interface Props {
		/** Deck configuration */
		config?: Partial<DeckConfig>;
		/** Slides content */
		children: Snippet;
		/** Called when deck is ready */
		onready?: () => void;
		/** Called when slide changes */
		onslidechanged?: (event: SlideChangedEvent) => void;
		/** Le compte autoSlide de la dernière diapositive est arrivé à 0 */
		onend?: () => void;
		/**
		 * Compte d'une diapositive arrivé à 0 : true = le Deck se met en pause
		 * sur elle au lieu d'avancer (ni `next`, ni `onend`)
		 */
		holdOnExpire?: (position: { h: number; v: number }) => boolean;
		/**
		 * Couche rendue par-dessus les diapositives, dans l'élément du Deck
		 * (donc visible en plein écran) : minuteur, boutons… Reçoit le contexte.
		 */
		overlay?: Snippet<[DeckContext]>;
	}

	// ==========================================================================
	// Props
	// ==========================================================================

	let {
		config = {},
		children,
		onready,
		onslidechanged,
		onend,
		holdOnExpire,
		overlay
	}: Props = $props();

	// ==========================================================================
	// State
	// ==========================================================================

	let wrapperElement: HTMLDivElement | undefined = $state();
	let viewportElement: HTMLDivElement | undefined = $state();
	let scale = $state(1);
	let ready = $state(false);
	// Plein écran réel (reflète `fullscreenchange`)
	let nativeFullscreen = $state(false);
	// La PAGE entière est en plein écran (`enterBrowserFullscreen`, avant le montage du Deck)
	let pageFullscreen = $state(isPageFullscreen());

	// Create store instance for this deck
	const store = createDeckStore();

	// Merged configuration
	const mergedConfig = $derived(mergeConfig(config));

	// Minuteur du défilement automatique : à 0, diapositive suivante ;
	// retour sur une diapositive terminée : pause
	const autoSlideTimer = createAutoSlideTimer({
		onexpire: handleAutoSlideExpire,
		onrevisitfinished: () => store.setPaused(true)
	});

	// Durée de la diapositive courante : la sienne, sinon celle du deck
	const currentAutoSlide = $derived(
		store.getSlideAutoSlide(store.h, store.v) ?? mergedConfig.autoSlide ?? 0
	);

	// Track previous indices for slidechanged event
	let previousH = $state(0);
	let previousV = $state(0);

	// ==========================================================================
	// Context
	// ==========================================================================

	const context: DeckContext = {
		getStore: () => store,
		getIndices: () => store.state,
		slide: (h, v, f) => store.goTo(h, v, f),
		next: () => store.next(),
		prev: () => store.prev(),
		getScale: () => store.scale,
		isOverview: () => store.overview,
		isPaused: () => store.paused,
		pause: () => store.setPaused(true),
		resume: () => store.setPaused(false),
		togglePause: () => store.togglePause(),
		getAutoSlideRemaining: () => autoSlideTimer.remaining,
		getAutoSlideDuration: () => autoSlideTimer.duration,
		isAutoSlideRunning: () => autoSlideTimer.running,
		toggleFullscreen,
		isFullscreen: () => nativeFullscreen || pageFullscreen
	};

	setContext(DECK_CONTEXT_KEY, context);

	// ==========================================================================
	// Scale Calculation
	// ==========================================================================

	/**
	 * Calculate scale based on container size and configured dimensions
	 */
	function calculateScale(containerWidth: number, containerHeight: number): number {
		const {
			width = 1920,
			height = 1080,
			margin = 0.04,
			minScale = 0.2,
			maxScale = 2.0
		} = mergedConfig;

		// Account for margin
		const availableWidth = containerWidth * (1 - margin * 2);
		const availableHeight = containerHeight * (1 - margin * 2);

		// Calculate scale to fit
		const scaleX = availableWidth / width;
		const scaleY = availableHeight / height;
		const computedScale = Math.min(scaleX, scaleY);

		// Clamp to min/max
		return Math.max(minScale, Math.min(computedScale, maxScale));
	}

	// ==========================================================================
	// Lifecycle
	// ==========================================================================

	onMount(() => {
		if (!wrapperElement) return;

		// Set up ResizeObserver on wrapper to track container size
		const resizeObserver = new ResizeObserver((entries) => {
			for (const entry of entries) {
				const { width, height } = entry.contentRect;
				if (width > 0 && height > 0) {
					scale = calculateScale(width, height);
					store.setScale(scale);
				}
			}
		});

		resizeObserver.observe(wrapperElement);

		// Initial scale calculation
		const rect = wrapperElement.getBoundingClientRect();
		if (rect.width > 0 && rect.height > 0) {
			scale = calculateScale(rect.width, rect.height);
			store.setScale(scale);
		}

		// Hash navigation setup
		let cleanupHash: (() => void) | undefined;
		if (mergedConfig.hash) {
			// Parse initial hash and navigate if present
			const initialState = parseHash(window.location.hash, mergedConfig.hashOneBasedIndex);
			if (initialState) {
				store.goTo(initialState.h, initialState.v, initialState.f);
			}

			cleanupHash = createHashNavigation(store, {
				respondToHashChanges: mergedConfig.respondToHashChanges,
				fragmentInURL: mergedConfig.fragmentInURL,
				oneBasedIndex: mergedConfig.hashOneBasedIndex
			});
		}

		// Plein écran réel : suivre les entrées / sorties (y compris Échap)
		const handleFullscreenChange = () => {
			nativeFullscreen = document.fullscreenElement === wrapperElement;
			pageFullscreen = isPageFullscreen();
		};
		document.addEventListener('fullscreenchange', handleFullscreenChange);

		// Mark as ready
		ready = true;
		onready?.();

		return () => {
			resizeObserver.disconnect();
			cleanupHash?.();
			document.removeEventListener('fullscreenchange', handleFullscreenChange);
			autoSlideTimer.destroy();
		};
	});

	// ==========================================================================
	// Effects
	// ==========================================================================

	// Sync hash with store state when it changes
	$effect(() => {
		if (!ready || !mergedConfig.hash) return;

		syncHashEffect(store, {
			fragmentInURL: mergedConfig.fragmentInURL,
			oneBasedIndex: mergedConfig.hashOneBasedIndex
		});
	});

	// Diapositive courante, sa durée, pause et vue d'ensemble, pour le minuteur
	function readAutoSlideInput(): AutoSlideInput {
		return {
			key: `${store.h}-${store.v}`,
			duration: currentAutoSlide,
			paused: store.paused,
			overview: store.overview
		};
	}

	// Décrit au minuteur tout changement (navigation de l'utilisateur comprise)
	$effect(() => {
		const input = readAutoSlideInput();
		// untrack : le minuteur peut demander la pause (écriture dans le store)
		untrack(() => autoSlideTimer.update(input));
	});

	// Fire slidechanged event when position changes
	$effect(() => {
		const h = store.h;
		const v = store.v;
		const f = store.f;

		if (!ready) return;

		// Only fire if position actually changed
		if (h !== previousH || v !== previousV) {
			const event: SlideChangedEvent = {
				h,
				v,
				f,
				previousH,
				previousV
			};

			onslidechanged?.(event);

			previousH = h;
			previousV = v;
		}
	});

	// ==========================================================================
	// Défilement automatique et plein écran
	// ==========================================================================

	/**
	 * Compte de la diapositive courante arrivé à 0 : on avance.
	 * Un fragment restant compte comme une étape : la diapositive repart pour
	 * sa durée. Rien à montrer après (dernière diapositive) : onend, sans boucler.
	 * `holdOnExpire` peut retenir la diapositive : pause, sans avancer.
	 */
	function handleAutoSlideExpire(): void {
		const { h, v, f } = store;
		if (holdOnExpire?.({ h, v })) {
			store.setPaused(true);
			return;
		}
		store.next();
		if (store.h !== h || store.v !== v) {
			// Changement venu du minuteur : dit tel quel avant que l'effet ne le voie
			// (une diapositive terminée est alors rejouée, pas mise en pause)
			autoSlideTimer.update(readAutoSlideInput(), { automatic: true });
			return;
		}
		if (store.f !== f) {
			autoSlideTimer.restartCurrent();
		} else {
			onend?.();
		}
	}

	function isPageFullscreen(): boolean {
		return (
			typeof document !== 'undefined' && document.fullscreenElement === document.documentElement
		);
	}

	/**
	 * Plein écran réel sur l'élément du Deck (API Fullscreen) ; quitte aussi celui de la page
	 */
	async function toggleFullscreen(): Promise<void> {
		if (!wrapperElement) return;
		try {
			if (document.fullscreenElement === wrapperElement || isPageFullscreen()) {
				await document.exitFullscreen();
			} else {
				await wrapperElement.requestFullscreen();
			}
		} catch {
			// Refus du navigateur (pas de geste utilisateur, iframe sans permission) :
			// l'état reste celui que rapporte `fullscreenchange`
		}
	}

	// Touches propres au Deck, en plus des raccourcis par défaut
	const deckKeyHandlers = {
		f: () => void toggleFullscreen(),
		F: () => void toggleFullscreen()
	};

	// ==========================================================================
	// Navigation Handlers (matching reveal.js behavior)
	// ==========================================================================

	function handleLeft() {
		store.left(); // Fragment d'abord, puis horizontale (verticales sautées)
	}

	function handleRight() {
		store.right(); // Fragment d'abord, puis horizontale (verticales sautées)
	}

	function handleUp() {
		store.up(); // Vertical only
	}

	function handleDown() {
		store.down(); // Vertical only
	}

	// ==========================================================================
	// Computed Values
	// ==========================================================================

	const viewportStyle = $derived.by(() => {
		const { width = 1920, height = 1080, scaleContent = false } = mergedConfig;
		if (scaleContent) {
			return `width: ${width}px; height: ${height}px; transform: scale(${scale});`;
		}
		// No scaling - viewport fills container, uses natural font sizes
		return `width: 100%; height: 100%;`;
	});

	// Plein écran « CSS » (position: fixed), distinct du plein écran réel
	const fixedFullscreen = $derived(mergedConfig.fullscreen ?? false);
	// Pause visible (voile + assombrissement) ; false : la pause ne fait que geler
	const showPauseOverlay = $derived(mergedConfig.pauseOverlay ?? true);
	const scaleContent = $derived(mergedConfig.scaleContent ?? false);
	const showControls = $derived(mergedConfig.controls ?? true);
	const showProgress = $derived(mergedConfig.progress ?? true);
	const keyboardEnabled = $derived(mergedConfig.keyboard ?? true);
	const touchEnabled = $derived(mergedConfig.touch ?? true);

	// Swipe handlers for touch navigation
	const swipeHandlers = $derived(createSwipeHandlers(store));

	// Background transition duration (from config or default)
	const backgroundTransitionDuration = $derived(
		TRANSITION_DURATIONS[mergedConfig.transitionSpeed ?? 'default']
	);

	/**
	 * Get background state classes for a slide position
	 */
	function getBackgroundState(bg: SlideBackgroundConfig): {
		isActive: boolean;
		isPast: boolean;
		isFuture: boolean;
	} {
		const isActive = store.h === bg.h && store.v === bg.v;
		const isPast = bg.h < store.h || (bg.h === store.h && bg.v < store.v);
		const isFuture = bg.h > store.h || (bg.h === store.h && bg.v > store.v);
		return { isActive, isPast, isFuture };
	}

	/**
	 * Build inline style for a background
	 */
	function getBackgroundStyle(bg: SlideBackgroundConfig, transitionDuration: number): string {
		const styles: string[] = [];

		if (bg.background) {
			styles.push(`background: ${bg.background}`);
		}
		if (bg.backgroundImage) {
			styles.push(`background-image: url('${bg.backgroundImage}')`);
			styles.push(`background-size: ${bg.backgroundSize ?? 'cover'}`);
			styles.push(`background-position: ${bg.backgroundPosition ?? 'center'}`);
			styles.push(`background-repeat: ${bg.backgroundRepeat ?? 'no-repeat'}`);
		}
		if (bg.backgroundOpacity !== undefined && bg.backgroundOpacity !== 1) {
			styles.push(`opacity: ${bg.backgroundOpacity}`);
		}

		// Add transition
		const transition = bg.backgroundTransition ?? 'fade';
		if (transition !== 'none') {
			styles.push(
				`transition: opacity ${transitionDuration}ms ease, visibility ${transitionDuration}ms ease, transform ${transitionDuration}ms ease`
			);
		}

		return styles.join('; ');
	}

	/**
	 * La barre d'annotation disparaît quand on quitte la diapositive annotable. Si le
	 * focus était sur un de ses boutons, il tomberait sur <body> et le clavier ne
	 * piloterait plus le diaporama : on le rend au deck (et seulement dans ce cas).
	 */
	function returnFocusOnRemove(node: HTMLElement) {
		// Le focus est-il dans la barre, ou en est-il sorti vers nulle part (<body>) ?
		// Suivi pendant que la barre est montée : au démontage, elle est déjà hors du
		// document, et un bouton remplacé (bascule) perd le focus sans le donner à personne.
		let ownsFocus = false;
		const onFocusIn = () => (ownsFocus = true);
		const onFocusOut = (event: FocusEvent) => {
			ownsFocus = event.relatedTarget === null || node.contains(event.relatedTarget as Node);
		};
		node.addEventListener('focusin', onFocusIn);
		node.addEventListener('focusout', onFocusOut);
		return {
			destroy() {
				node.removeEventListener('focusin', onFocusIn);
				node.removeEventListener('focusout', onFocusOut);
				if (!ownsFocus) return;
				queueMicrotask(() => {
					if (document.activeElement === document.body) {
						wrapperElement?.focus({ preventScroll: true });
					}
				});
			}
		};
	}

	// Progress calculation
	const progressPercent = $derived.by(() => {
		const total = store.totalH;
		if (total <= 1) return 0;
		return (store.h / (total - 1)) * 100;
	});

	// Navigation state for all 4 directions (matching reveal.js behavior)
	// Left/Right: horizontal navigation only
	const canGoLeft = $derived(store.h > 0);
	const canGoRight = $derived(store.h < store.totalH - 1);
	// Up/Down: vertical navigation only
	const canGoUp = $derived(store.v > 0);
	const canGoDown = $derived(store.v < store.verticalCount - 1);
</script>

<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
<div
	class="deck-wrapper"
	class:fullscreen={fixedFullscreen}
	class:native-fullscreen={nativeFullscreen}
	class:overview={store.overview}
	class:paused={store.paused && showPauseOverlay}
	bind:this={wrapperElement}
	tabindex="0"
	role="application"
	aria-label="Presentation slides"
	use:keyboard={{ store, enabled: keyboardEnabled, customHandlers: deckKeyHandlers }}
	use:swipe={touchEnabled ? swipeHandlers : undefined}
>
	<!-- Backgrounds container (separate from slides for independent transitions) -->
	<div class="backgrounds-viewport" class:no-scale={!scaleContent} style={viewportStyle}>
		<div class="backgrounds-container">
			{#each store.backgrounds as bg (`${bg.h}-${bg.v}`)}
				{@const state = getBackgroundState(bg)}
				{@const transition = bg.backgroundTransition ?? 'fade'}
				<div
					class="slide-background transition-{transition}"
					class:active={state.isActive}
					class:past={state.isPast}
					class:future={state.isFuture}
					style={getBackgroundStyle(bg, backgroundTransitionDuration)}
				>
					{#if bg.backgroundVideo}
						<video
							class="slide-background-video"
							src={bg.backgroundVideo}
							autoplay
							loop
							muted
							playsinline
						></video>
					{/if}
					{#if bg.backgroundIframe}
						<iframe
							class="slide-background-iframe"
							class:interactive={bg.backgroundInteractive}
							src={bg.backgroundIframe}
							title="Background"
							frameborder="0"
						></iframe>
					{/if}
				</div>
			{/each}
		</div>
	</div>

	<div
		class="slides-viewport"
		class:no-scale={!scaleContent}
		bind:this={viewportElement}
		style={viewportStyle}
	>
		<div class="slides-container" class:centered={mergedConfig.center}>
			{@render children()}
		</div>
	</div>

	<!-- Navigation controls (reveal.js style cross layout) -->
	{#if showControls}
		<div class="controls" class:edges={mergedConfig.controlsLayout === 'edges'}>
			<!-- Left arrow (horizontal navigation only) -->
			<button
				type="button"
				class="control-btn navigate-left"
				class:enabled={canGoLeft}
				class:faded={mergedConfig.controlsBackArrows === 'faded' && !canGoLeft}
				onclick={handleLeft}
				disabled={!canGoLeft}
				aria-label="Diapositive horizontale précédente"
			>
				<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
					<polyline points="15,18 9,12 15,6" />
				</svg>
			</button>

			<!-- Up arrow -->
			<button
				type="button"
				class="control-btn navigate-up"
				class:enabled={canGoUp}
				onclick={handleUp}
				disabled={!canGoUp}
				aria-label="Diapositive verticale précédente"
			>
				<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
					<polyline points="18,15 12,9 6,15" />
				</svg>
			</button>

			<!-- Down arrow -->
			<button
				type="button"
				class="control-btn navigate-down"
				class:enabled={canGoDown}
				onclick={handleDown}
				disabled={!canGoDown}
				aria-label="Diapositive verticale suivante"
			>
				<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
					<polyline points="6,9 12,15 18,9" />
				</svg>
			</button>

			<!-- Right arrow (horizontal navigation only) -->
			<button
				type="button"
				class="control-btn navigate-right"
				class:enabled={canGoRight}
				onclick={handleRight}
				disabled={!canGoRight}
				aria-label="Diapositive horizontale suivante"
			>
				<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
					<polyline points="9,6 15,12 9,18" />
				</svg>
			</button>
		</div>
	{/if}

	<!-- Progress bar -->
	{#if showProgress}
		<div
			class="progress-bar"
			role="progressbar"
			aria-valuenow={progressPercent}
			aria-valuemin={0}
			aria-valuemax={100}
		>
			<div class="progress-fill" style="width: {progressPercent}%"></div>
		</div>
	{/if}

	<!-- Slide number -->
	{#if mergedConfig.slideNumber}
		<div class="slide-number" aria-live="polite">
			{store.h + 1}{store.v > 0 ? `.${store.v + 1}` : ''} / {store.totalH}
		</div>
	{/if}

	<!-- Pause overlay -->
	{#if store.paused && showPauseOverlay}
		<div class="pause-overlay" aria-label="Présentation en pause">
			<span class="pause-text">Pause</span>
		</div>
	{/if}

	<!-- Couche fournie par le parent (minuteur…), hors des transformations du viewport -->
	{@render overlay?.(context)}

	<!-- Annotation toolbar rendered outside viewport transforms -->
	{#if slideAnnotationStore.available}
		<div class="contents" use:returnFocusOnRemove>
			<SlideAnnotationToolbar
				tool={slideAnnotationStore.tool}
				style={slideAnnotationStore.style}
				enabled={slideAnnotationStore.enabled}
				canUndo={slideAnnotationStore.canUndo}
				canRedo={slideAnnotationStore.canRedo}
				ontoolchange={(tool) => slideAnnotationStore.setTool(tool)}
				onstylechange={(style) => slideAnnotationStore.setStyle(style)}
				ontoggle={() => slideAnnotationStore.toggle()}
				onclear={() => slideAnnotationStore.clear()}
				onundo={() => slideAnnotationStore.undo()}
				onredo={() => slideAnnotationStore.redo()}
			/>
		</div>
	{/if}
</div>

<style>
	/* =========================================================================
	 * Deck Wrapper
	 * ========================================================================= */

	.deck-wrapper {
		position: relative;
		width: 100%;
		height: 100%;
		overflow: hidden;
		background-color: var(--color-background, #1e1e2e);
		outline: none;
	}

	.deck-wrapper:focus {
		outline: 2px solid var(--color-primary, #3b82f6);
		outline-offset: -2px;
	}

	.deck-wrapper.fullscreen {
		position: fixed;
		inset: 0;
		z-index: 9999;
	}

	.deck-wrapper.paused {
		filter: brightness(0.3);
	}

	/* =========================================================================
	 * Slides Viewport
	 * ========================================================================= */

	.slides-viewport {
		position: absolute;
		top: 50%;
		left: 50%;
		transform-origin: center center;
		/* Scale transform applied via inline style */
		translate: -50% -50%;
	}

	.slides-container {
		position: relative;
		width: 100%;
		height: 100%;
	}

	.slides-container.centered {
		display: flex;
		align-items: center;
		justify-content: center;
	}

	/* No-scale mode: viewport fills container without transform */
	.slides-viewport.no-scale {
		position: relative;
		top: 0;
		left: 0;
		translate: none;
	}

	/* =========================================================================
	 * Backgrounds Viewport (separate layer for independent transitions)
	 * ========================================================================= */

	.backgrounds-viewport {
		position: absolute;
		top: 50%;
		left: 50%;
		transform-origin: center center;
		translate: -50% -50%;
		z-index: 0;
		pointer-events: none;
	}

	.backgrounds-container {
		position: relative;
		width: 100%;
		height: 100%;
	}

	/* No-scale mode for backgrounds */
	.backgrounds-viewport.no-scale {
		position: absolute;
		top: 0;
		left: 0;
		translate: none;
	}

	.slide-background {
		position: absolute;
		top: 0;
		left: 0;
		width: 100%;
		height: 100%;

		/* Inactive state */
		opacity: 0;
		visibility: hidden;
		z-index: 1;
	}

	.slide-background.active {
		opacity: 1;
		visibility: visible;
		z-index: 2;
		transform: none;
	}

	/* Background transitions */
	.slide-background.transition-slide.past {
		transform: translateX(-100%);
	}
	.slide-background.transition-slide.future {
		transform: translateX(100%);
	}

	.slide-background.transition-zoom.past {
		transform: scale(0.5);
	}
	.slide-background.transition-zoom.future {
		transform: scale(2);
	}

	.slide-background.transition-convex.past {
		transform: perspective(1000px) rotateY(-90deg) translateZ(300px);
	}
	.slide-background.transition-convex.future {
		transform: perspective(1000px) rotateY(90deg) translateZ(300px);
	}

	.slide-background.transition-concave.past {
		transform: perspective(1000px) rotateY(90deg) translateZ(300px);
	}
	.slide-background.transition-concave.future {
		transform: perspective(1000px) rotateY(-90deg) translateZ(300px);
	}

	.slide-background.transition-fade.past,
	.slide-background.transition-fade.future {
		transform: none;
	}

	.slide-background.transition-none {
		transition: none !important;
	}

	/* Background media */
	.slide-background-video,
	.slide-background-iframe {
		position: absolute;
		top: 0;
		left: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
		z-index: 0;
		pointer-events: none;
	}

	.slide-background-iframe {
		border: none;
	}

	.slide-background-iframe.interactive {
		pointer-events: auto;
	}

	/* =========================================================================
	 * Navigation Controls
	 * ========================================================================= */

	/* =========================================================================
	 * Navigation Controls - Cross Layout (like reveal.js)
	 * ========================================================================= */

	.controls {
		--control-size: 44px;
		--control-spacing: 8px;

		position: absolute;
		bottom: 16px;
		right: 16px;
		z-index: 100;
		pointer-events: none;
	}

	.control-btn {
		position: absolute;
		width: var(--control-size);
		height: var(--control-size);
		border-radius: 50%;
		border: none;
		/* Couleurs du thème, sur une pastille du fond du thème : la flèche reste visible
		   sur le fond clair du thème (carnets, séries) comme sur une diapositive sombre */
		background: color-mix(in srgb, var(--color-background) 70%, transparent);
		color: color-mix(in srgb, var(--color-foreground) 70%, transparent);
		cursor: pointer;
		display: flex;
		align-items: center;
		justify-content: center;
		transition:
			color 0.2s,
			opacity 0.2s,
			visibility 0.2s,
			transform 0.2s;
		pointer-events: auto;

		/* Hidden by default */
		visibility: hidden;
		opacity: 0;
		transform: scale(0.9);
	}

	.control-btn.enabled {
		visibility: visible;
		opacity: 1;
		transform: scale(1);
	}

	.control-btn.enabled:hover {
		color: var(--color-foreground);
	}

	.control-btn.enabled:active {
		transform: scale(0.95);
	}

	.control-btn.faded {
		opacity: 0.3;
	}

	.control-btn svg {
		width: 24px;
		height: 24px;
	}

	/* Cross layout positioning */
	.navigate-left {
		right: calc(var(--control-size) + var(--control-spacing) * 2);
		bottom: calc(var(--control-spacing) + var(--control-size) * 0.5);
	}

	.navigate-right {
		right: 0;
		bottom: calc(var(--control-spacing) + var(--control-size) * 0.5);
	}

	.navigate-up {
		right: calc(var(--control-spacing) + var(--control-size) * 0.5);
		bottom: calc(var(--control-spacing) * 2 + var(--control-size));
	}

	.navigate-down {
		right: calc(var(--control-spacing) + var(--control-size) * 0.5);
		bottom: 0;
	}

	/* Edge layout (arrows at screen edges) */
	.controls.edges {
		top: 0;
		right: 0;
		bottom: 0;
		left: 0;
	}

	.controls.edges .navigate-left,
	.controls.edges .navigate-right,
	.controls.edges .navigate-up,
	.controls.edges .navigate-down {
		bottom: auto;
		right: auto;
	}

	.controls.edges .navigate-left {
		top: 50%;
		left: 16px;
		transform: translateY(-50%);
	}

	.controls.edges .navigate-left.enabled {
		transform: translateY(-50%) scale(1);
	}

	.controls.edges .navigate-right {
		top: 50%;
		right: 16px;
		transform: translateY(-50%);
	}

	.controls.edges .navigate-right.enabled {
		transform: translateY(-50%) scale(1);
	}

	.controls.edges .navigate-up {
		top: 16px;
		left: 50%;
		transform: translateX(-50%);
	}

	.controls.edges .navigate-up.enabled {
		transform: translateX(-50%) scale(1);
	}

	.controls.edges .navigate-down {
		bottom: 16px;
		left: 50%;
		transform: translateX(-50%);
	}

	.controls.edges .navigate-down.enabled {
		transform: translateX(-50%) scale(1);
	}

	/* =========================================================================
	 * Progress Bar
	 * ========================================================================= */

	.progress-bar {
		position: absolute;
		bottom: 0;
		left: 0;
		right: 0;
		height: 4px;
		background: rgba(255, 255, 255, 0.1);
		z-index: 100;
	}

	.progress-fill {
		height: 100%;
		background: var(--color-primary, #3b82f6);
		transition: width 0.3s ease-out;
	}

	/* =========================================================================
	 * Slide Number
	 * ========================================================================= */

	.slide-number {
		position: absolute;
		bottom: 16px;
		left: 16px;
		font-size: 14px;
		font-family: system-ui, sans-serif;
		color: rgba(255, 255, 255, 0.5);
		z-index: 100;
		user-select: none;
	}

	/* =========================================================================
	 * Pause Overlay
	 * ========================================================================= */

	.pause-overlay {
		position: absolute;
		inset: 0;
		background: rgba(0, 0, 0, 0.8);
		display: flex;
		align-items: center;
		justify-content: center;
		z-index: 200;
	}

	.pause-text {
		font-size: 48px;
		font-weight: bold;
		color: white;
		text-transform: uppercase;
		letter-spacing: 0.2em;
	}

	/* =========================================================================
	 * Overview Mode
	 * ========================================================================= */

	.deck-wrapper.overview {
		cursor: pointer;
		overflow: auto;
	}

	.deck-wrapper.overview .slides-viewport {
		position: relative;
		top: 0;
		left: 0;
		width: 100%;
		height: auto;
		min-height: 100%;
		transform: none !important;
		translate: none;
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
		gap: 20px;
		padding: 40px;
		box-sizing: border-box;
	}

	.deck-wrapper.overview .slides-container {
		display: contents;
	}

	/* In overview mode, each slide becomes a grid item */
	.deck-wrapper.overview :global(.slide) {
		position: relative !important;
		width: 100% !important;
		height: auto !important;
		aspect-ratio: 16 / 9;
		border-radius: 8px;
		box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
		transition:
			transform 0.2s,
			box-shadow 0.2s;
		visibility: visible !important;
		opacity: 1 !important;
	}

	.deck-wrapper.overview :global(.slide:hover) {
		transform: scale(1.05);
		box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
		z-index: 10;
	}

	.deck-wrapper.overview :global(.slide.active) {
		outline: 3px solid var(--color-primary, #3b82f6);
		outline-offset: 2px;
	}

	.deck-wrapper.overview :global(.vertical-stack) {
		display: flex;
		flex-direction: column;
		gap: 10px;
	}

	.deck-wrapper.overview :global(.vertical-stack .slide) {
		aspect-ratio: 16 / 9;
	}

	/* =========================================================================
	 * Print Styles
	 * ========================================================================= */

	@media print {
		.deck-wrapper {
			position: static;
			overflow: visible;
		}

		.slides-viewport {
			position: static;
			transform: none !important;
			translate: none;
		}

		.controls,
		.progress-bar,
		.slide-number,
		.pause-overlay {
			display: none;
		}
	}
</style>
