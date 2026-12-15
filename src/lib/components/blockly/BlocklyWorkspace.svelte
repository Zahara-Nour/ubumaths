<!--
  BlocklyWorkspace.svelte

  Reusable Blockly workspace wrapper component for Chiphre visual programming.
  Provides initialization, auto-resize, state persistence, and event forwarding.

  @example
  ```svelte
  <script lang="ts">
    import BlocklyWorkspace from '#lib/components/blockly/BlocklyWorkspace.svelte';
    import type * as Blockly from 'blockly';

    let workspace = $state<Blockly.WorkspaceSvg | null>(null);

    function handleChange(event: Blockly.Events.Abstract) {
      console.log('Workspace changed:', event.type);
    }
  </script>

  <BlocklyWorkspace
    bind:workspace
    onchange={handleChange}
  />
  ```
-->
<script lang="ts">
	import * as Blockly from 'blockly';
	import 'blockly/blocks';
	import * as BlocklyFr from 'blockly/msg/fr';
	import { onMount, onDestroy } from 'svelte';
	import {
		STANDARD_TOOLBOX,
		DEFAULT_WORKSPACE_OPTIONS,
		ERROR_MESSAGES,
		CHIPHRE_THEME,
		type ToolboxDefinition
	} from '#lib/shared/blockly/index.ts';
	import { definirBlocsTortue } from '#lib/shared/blockly/tortue/index.ts';
	import { definirBlocsCalcul, francaiserBlocsCalcul } from '#lib/shared/blockly/calcul/blocs.ts';
	import { definirBlocsProgramme } from '#lib/shared/blockly/programme/blocs.ts';

	// =============================================================================
	// Types
	// =============================================================================

	/**
	 * Component props interface
	 */
	interface Props {
		/** The Blockly workspace instance (bindable for parent access) */
		workspace?: Blockly.WorkspaceSvg | null;
		/** Toolbox definition for the workspace */
		toolbox?: ToolboxDefinition;
		/** Blockly theme for styling */
		theme?: Blockly.Theme;
		/** Whether the workspace is read-only */
		readonly?: boolean;
		/** Initial workspace state as JSON string */
		initialState?: string;
		/** Textes de blocs de Blockly remplacés pour cet espace (posés après la locale) */
		textes?: Readonly<Record<string, string>>;
		/** Callback for workspace change events */
		onchange?: (event: Blockly.Events.Abstract) => void;
	}

	// =============================================================================
	// Props
	// =============================================================================

	let {
		workspace = $bindable(null),
		toolbox = STANDARD_TOOLBOX,
		theme = undefined,
		readonly = false,
		initialState = undefined,
		textes = undefined,
		onchange = undefined
	}: Props = $props();

	// =============================================================================
	// State
	// =============================================================================

	/** Reference to the container div element */
	let containerRef: HTMLDivElement | null = $state(null);

	/** ResizeObserver for auto-resize functionality */
	let resizeObserver: ResizeObserver | null = $state(null);

	/** Track if initial state has been loaded */
	let initialStateLoaded = $state(false);

	// =============================================================================
	// Lifecycle
	// =============================================================================

	onMount(() => {
		initializeWorkspace();
	});

	onDestroy(() => {
		cleanup();
	});

	// =============================================================================
	// Workspace Initialization
	// =============================================================================

	/**
	 * Initialize the Blockly workspace with configuration
	 */
	function initializeWorkspace(): void {
		if (!containerRef) {
			console.error(ERROR_MESSAGES.WORKSPACE_NOT_INITIALIZED);
			return;
		}

		try {
			// Create workspace options
			const options: Blockly.BlocklyOptions = {
				...DEFAULT_WORKSPACE_OPTIONS,
				toolbox: toolbox as unknown as Blockly.utils.toolbox.ToolboxDefinition,
				readOnly: readonly,
				// Use custom theme with black category text, or provided theme
				theme: theme ?? CHIPHRE_THEME
			};

			// Blocs en français (« afficher », « répéter »…), avant de créer l'espace de travail
			// (on ne garde que les messages : l'espace de noms du module porte aussi `default`)
			Blockly.setLocale(
				Object.fromEntries(
					Object.entries(BlocklyFr).filter(
						(entree): entree is [string, string] => typeof entree[1] === 'string'
					)
				)
			);
			// Textes des blocs génériques des programmes de calcul (« mettre x à », « reste de… ») :
			// réglage global de Blockly, donc aussi pour la tortue (qui n'a pas ces blocs)
			francaiserBlocsCalcul();
			// Textes propres à cet espace (page « Blocs ») ; `setLocale` les remet au suivant
			if (textes) Object.assign(Blockly.Msg, textes);

			// Blocs tortue, de calcul et de la page « Blocs » (définis une seule fois), avant l'injection
			definirBlocsTortue();
			definirBlocsCalcul();
			definirBlocsProgramme();

			// Inject Blockly into the container
			workspace = Blockly.inject(containerRef, options);

			// Fix toolbox text color (dark mode inheritance issue)
			fixToolboxTextColor();

			// Setup change listener
			if (onchange) {
				workspace.addChangeListener(handleWorkspaceChange);
			}

			// Setup resize observer for auto-resize
			setupResizeObserver();

			// Load initial state if provided
			if (initialState && !initialStateLoaded) {
				loadWorkspaceState(initialState);
				initialStateLoaded = true;
			}
		} catch (error) {
			console.error('Failed to initialize Blockly workspace:', error);
			workspace = null;
		}
	}

	// =============================================================================
	// Event Handling
	// =============================================================================

	/**
	 * Handle workspace change events and forward to parent
	 * @param event - The Blockly change event
	 */
	function handleWorkspaceChange(event: Blockly.Events.Abstract): void {
		// Skip UI events that don't affect the workspace state
		if (event.isUiEvent) {
			return;
		}

		onchange?.(event);
	}

	// =============================================================================
	// Toolbox Styling
	// =============================================================================

	/**
	 * Fix toolbox text color for dark mode
	 * Blockly inherits body text color which is light in dark mode
	 * Note: CSS handles the styling now, this function is kept for edge cases
	 */
	function fixToolboxTextColor(): void {
		// CSS now handles the styling via :not(.blocklyTreeSelected) selectors
		// This function is kept as a fallback but does nothing
	}

	// =============================================================================
	// Resize Handling
	// =============================================================================

	/**
	 * Setup ResizeObserver to auto-resize workspace when container changes
	 */
	function setupResizeObserver(): void {
		if (!containerRef || !workspace) {
			return;
		}

		resizeObserver = new ResizeObserver(() => {
			if (workspace) {
				Blockly.svgResize(workspace);
			}
		});

		resizeObserver.observe(containerRef);
	}

	// =============================================================================
	// State Management
	// =============================================================================

	/**
	 * Load workspace state from JSON string
	 * @param stateJson - JSON serialized workspace state
	 */
	function loadWorkspaceState(stateJson: string): void {
		if (!workspace) {
			console.error(ERROR_MESSAGES.WORKSPACE_NOT_INITIALIZED);
			return;
		}

		try {
			const state = JSON.parse(stateJson) as object;
			Blockly.serialization.workspaces.load(state, workspace);
		} catch (error) {
			console.error(ERROR_MESSAGES.WORKSPACE_LOAD_FAILED, error);
		}
	}

	/**
	 * Serialize current workspace state to JSON string
	 * @returns JSON serialized workspace state
	 */
	export function serializeWorkspace(): string {
		if (!workspace) {
			console.error(ERROR_MESSAGES.WORKSPACE_NOT_INITIALIZED);
			return '{}';
		}

		try {
			const state = Blockly.serialization.workspaces.save(workspace);
			return JSON.stringify(state);
		} catch (error) {
			console.error('Failed to serialize workspace:', error);
			return '{}';
		}
	}

	/**
	 * Clear all blocks from the workspace
	 */
	export function clearWorkspace(): void {
		if (!workspace) {
			return;
		}

		workspace.clear();
	}

	/**
	 * Get the number of blocks in the workspace
	 * @returns Number of blocks
	 */
	export function getBlockCount(): number {
		if (!workspace) {
			return 0;
		}

		return workspace.getAllBlocks(false).length;
	}

	// =============================================================================
	// Cleanup
	// =============================================================================

	/**
	 * Clean up resources on component destroy
	 */
	function cleanup(): void {
		// Disconnect resize observer
		if (resizeObserver) {
			resizeObserver.disconnect();
			resizeObserver = null;
		}

		// Dispose Blockly workspace
		if (workspace) {
			workspace.dispose();
			workspace = null;
		}
	}

	// =============================================================================
	// Effects
	// =============================================================================

	/**
	 * Effect to handle initialState changes after initial load
	 * Allows parent to update workspace state dynamically
	 */
	$effect(() => {
		// Track initialState dependency
		const currentState = initialState;

		// Only load state if workspace exists and we've already done initial load
		if (workspace && initialStateLoaded && currentState) {
			loadWorkspaceState(currentState);
		}
	});

	/**
	 * Effect to handle readonly changes
	 * Reinitialize workspace when readonly prop changes
	 */
	$effect(() => {
		// Track readonly dependency
		const isReadonly = readonly;

		// If workspace exists and readonly changed, we need to reinitialize
		// Blockly doesn't support changing readOnly after initialization
		if (workspace && containerRef) {
			const currentReadOnly = workspace.options.readOnly;
			if (currentReadOnly !== isReadonly) {
				// Save current state before reinitializing
				const savedState = serializeWorkspace();

				// Cleanup and reinitialize
				cleanup();
				initializeWorkspace();

				// Restore state
				if (savedState !== '{}') {
					loadWorkspaceState(savedState);
				}
			}
		}
	});
</script>

<div
	bind:this={containerRef}
	class="h-full w-full"
	role="application"
	aria-label="Espace de travail Blockly"
></div>
