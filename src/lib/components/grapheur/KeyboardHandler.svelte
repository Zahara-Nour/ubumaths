<script lang="ts">
	/**
	 * KeyboardHandler Component
	 *
	 * Handles keyboard shortcuts for the grapheur.
	 * Uses <svelte:window> to capture key events globally.
	 *
	 * Shortcuts:
	 * - +/= : Zoom in
	 * - - : Zoom out
	 * - Arrow keys : Pan
	 * - Escape : Reset viewport
	 * - G : Toggle grid
	 * - 0 : Center on origin
	 *
	 * Ignorés : une touche déjà prise (`defaultPrevented`), une frappe dans un
	 * champ, et toute touche venue d'une zone marquée `data-own-keys`.
	 *
	 * @component
	 */

	import { useGrapheurStore } from '#lib/stores/grapheur-context.ts';

	// L'instance de l'atelier qui nous contient (aucun repli : grapheur-context.ts).
	const grapheurStore = useGrapheurStore();

	// ==========================================================================
	// Constants
	// ==========================================================================

	/** Pan factor as percentage of viewport (10%) */
	const PAN_FACTOR = 0.1;

	/** Zoom in factor (shrink viewport) */
	const ZOOM_IN_FACTOR = 0.8;

	/** Zoom out factor (expand viewport) */
	const ZOOM_OUT_FACTOR = 1.25;

	/** Touches de zoom et de déplacement, traitées en geste bref */
	const BRIEF_KEYS = new Set(['+', '=', '-', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown']);

	/** Throttle time in milliseconds for held keys */
	const THROTTLE_MS = 50;

	// ==========================================================================
	// State
	// ==========================================================================

	/** Last key event time for throttling */
	let lastKeyTime = $state(0);

	// ==========================================================================
	// Handlers
	// ==========================================================================

	/**
	 * Handle keydown events for shortcuts
	 */
	function handleKeydown(event: KeyboardEvent): void {
		// Une touche déjà prise ailleurs (poignée, Échap de la console…) n'est
		// pas pour le graphe
		if (event.defaultPrevented) return;

		// Ignore if user is typing in an input field
		const target = event.target as HTMLElement;
		// Une zone posée PAR-DESSUS le graphe garde ses touches (`data-own-keys`,
		// la console de l'atelier) : sans cela, une flèche sur l'un de ses boutons
		// déplaçait le graphe caché dessous
		if (target instanceof Element && target.closest('[data-own-keys]') !== null) return;
		if (
			target.tagName === 'INPUT' ||
			target.tagName === 'TEXTAREA' ||
			target.isContentEditable ||
			target.tagName === 'MATH-FIELD'
		) {
			return;
		}

		// Throttle rapid key presses
		const now = performance.now();
		if (now - lastKeyTime < THROTTLE_MS) {
			return;
		}

		const { viewportMetrics } = grapheurStore;
		let handled = false;

		switch (event.key) {
			case '+':
			case '=':
				grapheurStore.zoom(ZOOM_IN_FACTOR);
				handled = true;
				break;

			case '-':
				grapheurStore.zoom(ZOOM_OUT_FACTOR);
				handled = true;
				break;

			case 'ArrowLeft':
				grapheurStore.pan(-viewportMetrics.width * PAN_FACTOR, 0);
				handled = true;
				break;

			case 'ArrowRight':
				grapheurStore.pan(viewportMetrics.width * PAN_FACTOR, 0);
				handled = true;
				break;

			case 'ArrowUp':
				grapheurStore.pan(0, viewportMetrics.height * PAN_FACTOR);
				handled = true;
				break;

			case 'ArrowDown':
				grapheurStore.pan(0, -viewportMetrics.height * PAN_FACTOR);
				handled = true;
				break;

			case 'Escape':
				grapheurStore.resetViewport();
				handled = true;
				break;

			case 'g':
			case 'G':
				// Only toggle if no modifier keys
				if (!event.ctrlKey && !event.metaKey && !event.altKey) {
					grapheurStore.toggleGrid();
					handled = true;
				}
				break;

			case '0':
				// Center on origin (no modifier keys)
				if (!event.ctrlKey && !event.metaKey && !event.altKey) {
					const { width, height } = viewportMetrics;
					grapheurStore.setViewport({
						xMin: -width / 2,
						xMax: width / 2,
						yMin: -height / 2,
						yMax: height / 2
					});
					handled = true;
				}
				break;
		}

		if (handled) {
			// Zoom et flèches sont des gestes brefs : une touche tenue ou des appuis
			// enchaînés ne relancent les analyses (points remarquables,
			// intersections) qu'une fois, après le dernier.
			if (BRIEF_KEYS.has(event.key)) grapheurStore.briefGesture();
			event.preventDefault();
			lastKeyTime = now;
		}
	}
</script>

<svelte:window onkeydown={handleKeydown} />
