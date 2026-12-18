/**
 * Base Python Executor
 *
 * Abstract base class for Python code execution using Pyodide Web Worker.
 * Provides common worker management, message handling, and reactive state
 * that can be shared between Playground (isolated) and Notebook (persistent) modes.
 *
 * @example
 * ```typescript
 * // Create a concrete implementation
 * class PlaygroundExecutor extends BasePythonExecutor {
 *   getContextId() { return undefined; }
 *   protected onExecutionComplete(duration: number) { }
 *   protected onExecutionError(message: string, line?: number) { }
 * }
 * ```
 */

import type {
	ToWorkerMessage,
	FromWorkerMessage,
	CompletionItem,
	WorkerBreakpoint,
	ExerciseValidationConfig,
	ExerciseValidationResult
} from '#lib/shared/python/index.ts';
// Valeurs importées de leurs fichiers, jamais du barrel `#lib/shared/python/index.ts` : il ré-exporte les
// exécuteurs qui étendent cette classe (import circulaire, cf. __tests__/import-direct.test.ts)
import { PYODIDE_CONFIG } from '../config';
import { fromWorkerMessageSchema } from '../worker/messages';
import type {
	DebugStepAction,
	DebugSnapshot,
	DebugPauseReason
} from '#lib/shared/python/debug/types.ts';
import type { PythonListReport } from '#lib/atelier/from-python.ts';

// Use a simple browser check instead of $app/env
// This avoids issues with SvelteKit runtime modules in worker-related contexts
const isBrowser = typeof window !== 'undefined';

// =============================================================================
// Types
// =============================================================================

/**
 * Executor state representing the lifecycle of Pyodide execution.
 */
export type ExecutorState =
	'initial' | 'loading-pyodide' | 'loading-packages' | 'ready' | 'executing' | 'error';

/**
 * Configuration for pending autocomplete requests
 */
interface PendingCompletion {
	resolve: (completions: CompletionItem[]) => void;
	reject: (error: Error) => void;
	timeout: ReturnType<typeof setTimeout>;
}

/**
 * Configuration for pending exercise validation requests
 */
interface PendingExerciseValidation {
	resolve: (result: ExerciseValidationResult) => void;
	reject: (error: Error) => void;
	timeout: ReturnType<typeof setTimeout> | undefined;
	/** Délai de la validation elle-même, réarmé après un chargement de paquets */
	timeoutMs: number;
}

// =============================================================================
// Constants
// =============================================================================

/** Buffer time to ensure worker timeout fires before main thread timeout (ms) */
const TIMEOUT_BUFFER_MS = 5000;

/** Default exercise validation timeout when config.timeout_ms is omitted (ms) */
const DEFAULT_EXERCISE_TIMEOUT_MS = 5000;

/**
 * Délai d'un chargement de paquets pendant une validation (V261) : le
 * téléchargement de numpy ou sympy ne compte pas dans le délai de l'exercice.
 */
const PACKAGE_LOAD_TIMEOUT_MS = 60_000;

/** Message montré quand un programme est arrêté au bout du délai (V262) */
const STOPPED_MESSAGE = `Ton programme tourne depuis plus de ${
	PYODIDE_CONFIG.TIMEOUT_MS / 1000
} secondes : il a été arrêté (boucle infinie ?). Python a redémarré : les variables précédentes sont effacées.`;

/** Message d'une exécution coupée par la relance due à une vérification bloquée (V262) */
const RESTARTED_MESSAGE =
	'Python a redémarré (une vérification ne répondait plus) : relance ton programme.';

/** Timeout for autocomplete requests (ms) */
const AUTOCOMPLETE_TIMEOUT_MS = 500;

/** Debounce delay for autocomplete requests (ms) */
const AUTOCOMPLETE_DEBOUNCE_MS = 150;

// =============================================================================
// Base Python Executor
// =============================================================================

/**
 * Abstract base class for Python code execution.
 *
 * Handles:
 * - Worker lifecycle (init, message handling, destroy)
 * - Reactive state management using Svelte 5 runes
 * - Code execution with timeout handling
 * - Autocompletion support
 *
 * Subclasses must implement abstract methods to customize behavior.
 */
export abstract class BasePythonExecutor {
	// ===========================================================================
	// Reactive State (Svelte 5 runes)
	// ===========================================================================

	/** Current execution state */
	state = $state<ExecutorState>('initial');

	/** Loading progress percentage (0-100) */
	loadingProgress = $state(0);

	/** Current loading stage description */
	loadingStage = $state('');

	/** Standard output from execution */
	stdout = $state('');

	/** Standard error from execution */
	stderr = $state('');

	/** Plot output as base64 PNG data URL */
	plotData = $state<string | null>(null);

	/** LaTeX output from sympy expressions */
	latexOutput = $state<string | null>(null);

	/** Plotly JSON spec for interactive charts */
	plotlyData = $state<string | null>(null);

	/** « Ouvrir dans l'atelier » : les listes affectées par la dernière exécution réussie */
	atelierLists = $state<PythonListReport[]>([]);

	/** Error line number for highlighting */
	errorLine = $state<number | null>(null);

	/** Last execution time in milliseconds */
	executionTime = $state(0);

	/** Packages currently being loaded (lazy loading) */
	packagesLoading = $state<string[]>([]);

	/** Packages that have been loaded during this session */
	loadedPackages = $state<string[]>([]);

	// ===========================================================================
	// Derived State
	// ===========================================================================

	/** Whether Pyodide is ready for execution */
	isReady = $derived(this.state === 'ready');

	/** Whether code is currently executing */
	isExecuting = $derived(this.state === 'executing');

	/** Whether Pyodide is currently loading */
	isLoading = $derived(this.state === 'loading-pyodide' || this.state === 'loading-packages');

	/** Whether there is an error state */
	hasError = $derived(this.state === 'error');

	/** Whether there is any output to display */
	hasOutput = $derived(
		this.stdout.length > 0 ||
			this.stderr.length > 0 ||
			this.plotData !== null ||
			this.latexOutput !== null ||
			this.plotlyData !== null
	);

	/** Whether packages are currently being loaded */
	isLoadingPackages = $derived(this.packagesLoading.length > 0);

	// ===========================================================================
	// Private State
	// ===========================================================================

	/** Web Worker instance */
	private worker: Worker | null = null;

	/** Current execution ID */
	private currentExecutionId: string | null = null;

	/** Timeout for main thread timeout tracking */
	private executionTimeout: ReturnType<typeof setTimeout> | null = null;

	/** Whether worker is supported in this browser */
	private workerSupported = true;

	/** Pending autocomplete requests */
	private pendingCompletions = new Map<string, PendingCompletion>();

	/** Debounce timeout for autocomplete */
	private autocompleteDebounceTimeout: ReturnType<typeof setTimeout> | null = null;

	/** Last autocomplete request ID for cancellation */
	private lastAutocompleteRequestId: string | null = null;

	/** Pending exercise validation requests, keyed by request id */
	private pendingExerciseValidations = new Map<string, PendingExerciseValidation>();

	// ===========================================================================
	// Debug State
	// ===========================================================================

	/** Current debug execution ID (null when not in debug session) */
	private debugExecutionId: string | null = null;

	/** Debug session start time for duration tracking */
	private debugStartTime: number = 0;

	// ===========================================================================
	// Abstract Methods - Must be implemented by subclasses
	// ===========================================================================

	/**
	 * Get the context ID for execution.
	 * Return undefined for isolated execution (playground mode).
	 * Return a string for persistent execution (notebook mode).
	 */
	abstract getContextId(): string | undefined;

	/**
	 * Hook called when execution completes successfully.
	 * @param duration - Execution time in milliseconds
	 */
	protected abstract onExecutionComplete(duration: number): void;

	/**
	 * Hook called when execution encounters an error.
	 * @param message - Error message
	 * @param line - Optional line number where error occurred
	 */
	protected abstract onExecutionError(message: string, line?: number): void;

	// ===========================================================================
	// Constructor
	// ===========================================================================

	constructor() {
		if (isBrowser) {
			this.checkWorkerSupport();
		}
	}

	// ===========================================================================
	// Worker Lifecycle
	// ===========================================================================

	/**
	 * Check if Web Workers are supported
	 */
	private checkWorkerSupport(): void {
		this.workerSupported = typeof Worker !== 'undefined';
		if (!this.workerSupported) {
			console.warn('[BasePythonExecutor] Web Workers are not supported in this browser');
		}
	}

	/**
	 * Initialize Pyodide by creating and initializing the Web Worker.
	 * Should be called when the component mounts.
	 */
	initPyodide(): void {
		if (!isBrowser) return;

		if (!this.workerSupported) {
			this.state = 'error';
			this.stderr = 'Les Web Workers ne sont pas supportes dans ce navigateur.';
			return;
		}

		// Prevent multiple initializations
		if (this.worker || this.state !== 'initial') {
			return;
		}

		this.state = 'loading-pyodide';
		this.loadingProgress = 0;
		this.loadingStage = 'Initialisation...';

		try {
			// Create the worker using Vite's URL pattern
			// Path is relative from this file (src/lib/shared/python/execution/) to worker (src/lib/workers/)
			this.worker = new Worker(new URL('../../../workers/pyodide.worker.ts', import.meta.url), {
				type: 'module'
			});

			// Set up message handler with Zod validation
			this.worker.onmessage = (event: MessageEvent<unknown>) => {
				const validation = fromWorkerMessageSchema.safeParse(event.data);
				if (!validation.success) {
					console.warn(
						'[BasePythonExecutor] Invalid worker message:',
						event.data,
						validation.error.issues
					);
					return;
				}
				// heapObjectSchema.type is validated by regex at runtime to match HeapObjectType,
				// but Zod infers it as `string`. Cast is safe at this validated worker boundary.
				this.handleWorkerMessage(validation.data as FromWorkerMessage);
			};

			// Set up error handler
			this.worker.onerror = (event: ErrorEvent) => {
				console.error('[BasePythonExecutor] Worker error:', event);
				this.state = 'error';
				this.stderr = `Erreur du worker: ${event.message}`;
				// Clean up on worker error
				this.clearExecutionTimeout();
				this.currentExecutionId = null;
			};

			// Send init message to worker
			this.postToWorker({ type: 'init' });
		} catch (error) {
			console.error('[BasePythonExecutor] Failed to create worker:', error);
			this.state = 'error';
			this.stderr =
				error instanceof Error
					? `Echec de creation du worker: ${error.message}`
					: 'Echec de creation du worker';
		}
	}

	/**
	 * Terminate the worker and clean up resources.
	 * Call this when the component unmounts.
	 */
	destroy(): void {
		if (this.worker) {
			this.worker.terminate();
			this.worker = null;
		}
		this.clearExecutionTimeout();

		// Clean up autocomplete resources
		if (this.autocompleteDebounceTimeout) {
			clearTimeout(this.autocompleteDebounceTimeout);
			this.autocompleteDebounceTimeout = null;
		}

		// Reject all pending autocomplete requests
		for (const [, pending] of this.pendingCompletions) {
			clearTimeout(pending.timeout);
			pending.reject(new Error('Worker destroyed'));
		}
		this.pendingCompletions.clear();

		// Reject all pending exercise validation requests
		for (const [, pending] of this.pendingExerciseValidations) {
			clearTimeout(pending.timeout);
			pending.reject(new Error('Worker destroyed'));
		}
		this.pendingExerciseValidations.clear();

		// Clean up debug session state
		this.debugExecutionId = null;
		this.debugStartTime = 0;

		this.state = 'initial';
		this.currentExecutionId = null;
	}

	// ===========================================================================
	// Message Handling
	// ===========================================================================

	/**
	 * Send a message to the worker
	 */
	protected postToWorker(message: ToWorkerMessage): void {
		if (this.worker) {
			this.worker.postMessage(message);
		}
	}

	/**
	 * Handle messages from the Web Worker
	 */
	private handleWorkerMessage(message: FromWorkerMessage): void {
		switch (message.type) {
			case 'loading-progress':
				this.loadingProgress = message.percent;
				this.loadingStage = message.stage;
				// Update state based on progress
				if (message.percent > 20 && message.percent < 100) {
					this.state = 'loading-packages';
				}
				break;

			case 'pyodide-ready':
				this.state = 'ready';
				this.loadingProgress = 100;
				this.loadingStage = 'Prêt !';
				// Hook for subclasses (e.g. NotebookExecutor sends `create-context`
				// here so its persistent namespace exists before the first cell runs).
				this.onPyodideReady();
				break;

			case 'stdout':
				if (message.id === this.currentExecutionId) {
					this.stdout += message.data;
				}
				break;

			case 'stderr':
				if (message.id === this.currentExecutionId) {
					this.stderr += message.data;
				}
				break;

			case 'plot':
				if (message.id === this.currentExecutionId) {
					// Convert base64 to data URL
					this.plotData = `data:image/png;base64,${message.imageData}`;
				}
				break;

			case 'latex':
				if (message.id === this.currentExecutionId) {
					this.latexOutput = message.latex;
				}
				break;

			case 'packages-loading':
				if (this.pendingExerciseValidations.has(message.id)) {
					this.armValidationTimeout(message.id, PACKAGE_LOAD_TIMEOUT_MS);
				}
				if (message.id === this.currentExecutionId) {
					this.packagesLoading = message.packages;
					this.loadingStage = `Chargement de ${message.packages.join(', ')}...`;
				}
				break;

			case 'packages-loaded': {
				const pendingValidation = this.pendingExerciseValidations.get(message.id);
				if (pendingValidation) {
					this.armValidationTimeout(message.id, pendingValidation.timeoutMs);
				}
				if (message.id === this.currentExecutionId) {
					this.packagesLoading = [];
					this.loadedPackages = [...new Set([...this.loadedPackages, ...message.packages])];
				}
				break;
			}

			case 'plotly':
				if (message.id === this.currentExecutionId) {
					this.plotlyData = message.jsonSpec;
				}
				break;

			case 'atelier-lists':
				if (message.id === this.currentExecutionId) {
					this.atelierLists = message.lists;
				}
				break;

			case 'error':
				if (message.id === this.currentExecutionId || message.id === '') {
					this.stderr = message.message;
					if (message.line !== undefined) {
						this.errorLine = message.line;
					}
					// Only set error state if it was a loading error (id = '')
					if (message.id === '') {
						this.state = 'error';
					} else {
						// Execution error, return to ready state
						this.state = 'ready';
						this.currentExecutionId = null;
						// Notify subclass of error
						this.onExecutionError(message.message, message.line);
					}
					this.clearExecutionTimeout();
				}
				break;

			case 'complete':
				if (message.id === this.currentExecutionId) {
					this.executionTime = message.duration;
					this.state = 'ready';
					this.clearExecutionTimeout();
					this.currentExecutionId = null;
					// Notify subclass of completion
					this.onExecutionComplete(message.duration);
				}
				break;

			case 'timeout':
				if (message.id === this.currentExecutionId) {
					this.stopRunawayExecution();
				}
				break;

			case 'autocomplete-result':
				this.handleAutocompleteResult(message.id, message.completions);
				break;

			// Debug-related messages
			case 'debug-snapshot':
				if (message.id === this.debugExecutionId) {
					this.onDebugSnapshot(message.snapshot);
				}
				break;

			case 'debug-paused':
				if (message.id === this.debugExecutionId) {
					this.onDebugPaused(message.reason);
				}
				break;

			case 'debug-finished':
				if (message.id === this.debugExecutionId) {
					const duration = message.duration;
					this.debugExecutionId = null;
					this.debugStartTime = 0;
					this.onDebugFinished(duration);
				}
				break;

			case 'validation-exercise-result':
				this.handleExerciseValidationResult(message.id, message.result);
				break;

			// Context-related messages (for notebook mode)
			case 'context-created':
			case 'context-destroyed':
			case 'context-reset':
			case 'validation-result':
				// These are handled by subclasses if needed
				break;
		}
	}

	/**
	 * Clear the execution timeout
	 */
	/**
	 * Un programme qui dépasse le délai est arrêté (V262) : message à l'élève,
	 * hook d'erreur de la sous-classe, puis worker relancé.
	 */
	private stopRunawayExecution(): void {
		this.clearExecutionTimeout();
		this.currentExecutionId = null;
		this.stderr = STOPPED_MESSAGE;
		this.onExecutionError(STOPPED_MESSAGE);
		this.restartWorker();
	}

	/**
	 * Arrête le worker et en lance un neuf (V262). Pendant `runPythonAsync`, un
	 * programme qui ne rend pas la main (boucle infinie) bloque le worker : ni son
	 * propre setTimeout ni le message `cancel` ne passent. Seul `terminate()`
	 * l'arrête. Prix : les variables (contextes des carnets) sont perdues et
	 * Python se recharge ; `onPyodideReady` recrée le contexte d'un carnet.
	 * `stderr` est gardé, pour que l'élève lise pourquoi.
	 */
	private restartWorker(): void {
		if (!this.worker) return;
		// Plus aucun message de l'ancien worker ne doit être traité
		this.worker.onmessage = null;
		this.worker.onerror = null;
		this.worker.terminate();
		this.worker = null;
		this.clearExecutionTimeout();

		// Une exécution ordinaire coupée par la relance (relance due à une
		// vérification bloquée) : l'élève doit le savoir.
		if (this.currentExecutionId !== null) {
			this.currentExecutionId = null;
			this.stderr = RESTARTED_MESSAGE;
			this.onExecutionError(RESTARTED_MESSAGE);
		}

		for (const [, pending] of this.pendingCompletions) {
			clearTimeout(pending.timeout);
			pending.reject(new Error('Python relancé'));
		}
		this.pendingCompletions.clear();

		for (const [, pending] of this.pendingExerciseValidations) {
			clearTimeout(pending.timeout);
			pending.reject(new Error('Python relancé'));
		}
		this.pendingExerciseValidations.clear();

		this.debugExecutionId = null;
		this.debugStartTime = 0;
		this.packagesLoading = [];
		this.loadedPackages = [];

		this.state = 'initial';
		this.initPyodide();
	}

	private clearExecutionTimeout(): void {
		if (this.executionTimeout) {
			clearTimeout(this.executionTimeout);
			this.executionTimeout = null;
		}
	}

	// ===========================================================================
	// Execution Methods
	// ===========================================================================

	/**
	 * Execute Python code.
	 *
	 * @param code - The Python code to execute
	 */
	execute(code: string): void {
		if (!this.isReady) {
			console.warn('[BasePythonExecutor] Pyodide is not ready yet');
			return;
		}

		if (!this.worker) {
			console.warn('[BasePythonExecutor] Worker not initialized');
			return;
		}

		const trimmedCode = code.trim();
		if (!trimmedCode) return;

		// Generate unique execution ID
		const executionId = `exec-${Date.now()}-${Math.random().toString(36).slice(2)}`;
		this.currentExecutionId = executionId;

		// Update state and clear previous output
		this.state = 'executing';
		this.clearOutput();

		// Set up main thread timeout as backup
		this.executionTimeout = setTimeout(() => {
			if (this.currentExecutionId === executionId && this.state === 'executing') {
				this.stopRunawayExecution();
			}
		}, PYODIDE_CONFIG.TIMEOUT_MS + TIMEOUT_BUFFER_MS);

		// Send execute message to worker with optional context ID
		this.postToWorker({
			type: 'execute',
			code: trimmedCode,
			id: executionId,
			contextId: this.getContextId()
		});
	}

	/**
	 * Cancel the current execution.
	 */
	cancel(): void {
		if (this.currentExecutionId && this.state === 'executing') {
			this.postToWorker({ type: 'cancel', id: this.currentExecutionId });
			this.state = 'ready';
			this.clearExecutionTimeout();
			this.currentExecutionId = null;
		}
	}

	/**
	 * Clear all output (stdout, stderr, plotData, latexOutput, plotlyData).
	 */
	clearOutput(): void {
		this.stdout = '';
		this.stderr = '';
		this.plotData = null;
		this.latexOutput = null;
		this.plotlyData = null;
		this.atelierLists = [];
		this.executionTime = 0;
		this.errorLine = null;
	}

	// ===========================================================================
	// Exercise Validation
	// ===========================================================================

	/**
	 * Validate Python code against an exercise validation config.
	 *
	 * Runs the validation in the Pyodide worker via the `validate-exercise` message.
	 * The config is the new AST + behavior shape (`ExerciseValidationConfig`).
	 *
	 * The executor's reactive state (stdout, stderr, plotData, state...) is **not**
	 * touched by this method. The result is only delivered through the returned
	 * promise. Calling this while a normal `execute()` is in flight is allowed —
	 * the executor's `state` stays `'executing'` and the validation runs in
	 * parallel from the main-thread point of view (the worker serializes them).
	 *
	 * @param code - Python code to validate (top-level student code in exercise
	 *   mode; ignored when `contextId` is set since the namespace is already
	 *   populated by the notebook's prior cell executions).
	 * @param config - Validation config (ast_requirements + behavior)
	 * @param contextId - Optional context ID. When provided, the validation runs
	 *   against the persistent namespace of that context (notebook checkpoint
	 *   mode) instead of a fresh isolated dict. Pass `this.getContextId()` from
	 *   a `NotebookExecutor` to test against the notebook's state.
	 * @returns Promise resolving to the validation result. Failed validations
	 *   resolve normally (with `valid: false`) — the promise only rejects when
	 *   Pyodide is not ready, the worker is destroyed, or the safety-net timeout
	 *   fires.
	 */
	validateExercise(
		code: string,
		config: ExerciseValidationConfig,
		contextId?: string
	): Promise<ExerciseValidationResult> {
		return new Promise((resolve, reject) => {
			// Pyodide must be loaded; ready OR executing both qualify since the
			// worker can route a `validate-exercise` message in parallel with an
			// in-flight `execute` (distinct ids, single-threaded worker queue).
			const pyodideLoaded = this.state === 'ready' || this.state === 'executing';
			if (!pyodideLoaded || !this.worker) {
				reject(new Error("Pyodide n'est pas prêt"));
				return;
			}

			const id = `validate-${Date.now()}-${Math.random().toString(36).slice(2)}`;
			const timeoutMs = (config.timeout_ms ?? DEFAULT_EXERCISE_TIMEOUT_MS) + TIMEOUT_BUFFER_MS;

			this.pendingExerciseValidations.set(id, { resolve, reject, timeout: undefined, timeoutMs });
			this.armValidationTimeout(id, timeoutMs);

			this.postToWorker({
				type: 'validate-exercise',
				code,
				config,
				id,
				...(contextId !== undefined ? { contextId } : {})
			});
		});
	}

	/**
	 * (Ré)arme le délai d'une validation en attente : à l'envoi, pendant un
	 * chargement de paquets (PACKAGE_LOAD_TIMEOUT_MS), puis après (délai de
	 * l'exercice, compté de nouveau en entier).
	 */
	private armValidationTimeout(id: string, ms: number): void {
		const pending = this.pendingExerciseValidations.get(id);
		if (!pending) return;
		clearTimeout(pending.timeout);
		pending.timeout = setTimeout(() => {
			if (this.pendingExerciseValidations.has(id)) {
				this.pendingExerciseValidations.delete(id);
				pending.reject(new Error("Délai d'exécution dépassé"));
				// Le code validé tourne peut-être encore (boucle infinie) : V262
				this.restartWorker();
			}
		}, ms);
	}

	/**
	 * Handle exercise validation result from worker.
	 * Looks up the pending request by id and resolves its promise.
	 */
	private handleExerciseValidationResult(id: string, result: ExerciseValidationResult): void {
		const pending = this.pendingExerciseValidations.get(id);
		if (!pending) {
			console.warn('[BasePythonExecutor] Received validation-exercise-result for unknown id:', id);
			return;
		}
		clearTimeout(pending.timeout);
		this.pendingExerciseValidations.delete(id);
		pending.resolve(result);
	}

	// ===========================================================================
	// Autocompletion
	// ===========================================================================

	/**
	 * Handle autocomplete result from worker
	 */
	private handleAutocompleteResult(id: string, completions: CompletionItem[]): void {
		const pending = this.pendingCompletions.get(id);
		if (pending) {
			clearTimeout(pending.timeout);
			pending.resolve(completions);
			this.pendingCompletions.delete(id);
		}
	}

	/**
	 * Request Python autocompletion for code at cursor position.
	 * Uses debouncing to avoid flooding the worker with requests.
	 *
	 * @param code - The full Python code
	 * @param cursor - The cursor position (character offset)
	 * @returns Promise resolving to an array of completion items
	 */
	requestCompletion(code: string, cursor: number): Promise<CompletionItem[]> {
		return new Promise((resolve) => {
			// Validate cursor position
			if (cursor < 0 || cursor > code.length) {
				resolve([]);
				return;
			}

			// Clear previous debounce timeout
			if (this.autocompleteDebounceTimeout) {
				clearTimeout(this.autocompleteDebounceTimeout);
			}

			// Cancel previous pending request if it exists (prevents memory leak)
			if (this.lastAutocompleteRequestId) {
				const oldPending = this.pendingCompletions.get(this.lastAutocompleteRequestId);
				if (oldPending) {
					clearTimeout(oldPending.timeout);
					oldPending.resolve([]); // Resolve with empty array to avoid hanging promises
					this.pendingCompletions.delete(this.lastAutocompleteRequestId);
				}
			}

			// Debounce the request
			this.autocompleteDebounceTimeout = setTimeout(() => {
				this.autocompleteDebounceTimeout = null;

				// Check if Pyodide is ready
				if (!this.isReady || !this.worker) {
					resolve([]);
					return;
				}

				// Generate unique request ID
				const requestId = `ac-${Date.now()}-${Math.random().toString(36).slice(2)}`;
				this.lastAutocompleteRequestId = requestId;

				// Set up timeout for the request
				const timeout = setTimeout(() => {
					const pending = this.pendingCompletions.get(requestId);
					if (pending) {
						this.pendingCompletions.delete(requestId);
						if (this.lastAutocompleteRequestId === requestId) {
							this.lastAutocompleteRequestId = null;
						}
						// Resolve with empty array on timeout (don't reject to avoid UI errors)
						resolve([]);
					}
				}, AUTOCOMPLETE_TIMEOUT_MS);

				// Store the pending request
				this.pendingCompletions.set(requestId, { resolve, reject: () => {}, timeout });

				// Send request to worker with optional context ID
				this.postToWorker({
					type: 'autocomplete',
					code,
					cursor,
					id: requestId,
					contextId: this.getContextId()
				});
			}, AUTOCOMPLETE_DEBOUNCE_MS);
		});
	}

	// ===========================================================================
	// Debug Execution Methods
	// ===========================================================================

	/**
	 * Start a debug session with the given code and breakpoints.
	 * The session will pause at the first line or first breakpoint.
	 *
	 * @param code - The Python code to debug
	 * @param breakpoints - Array of breakpoints to set
	 */
	startDebugSession(code: string, breakpoints: WorkerBreakpoint[]): void {
		if (!this.isReady) {
			console.warn('[BasePythonExecutor] Pyodide is not ready yet');
			return;
		}

		if (!this.worker) {
			console.warn('[BasePythonExecutor] Worker not initialized');
			return;
		}

		const trimmedCode = code.trim();
		if (!trimmedCode) return;

		// Generate unique debug execution ID
		const executionId = `debug-${Date.now()}-${Math.random().toString(36).slice(2)}`;
		this.debugExecutionId = executionId;
		this.debugStartTime = performance.now();

		// Clear previous output
		this.clearOutput();

		// Send debug-start message to worker
		this.postToWorker({
			type: 'debug-start',
			code: trimmedCode,
			id: executionId,
			breakpoints
		});
	}

	/**
	 * Send a step command during an active debug session.
	 *
	 * @param action - The step action to perform
	 */
	debugStep(action: DebugStepAction): void {
		if (!this.debugExecutionId) {
			console.warn('[BasePythonExecutor] No active debug session');
			return;
		}

		if (!this.worker) {
			console.warn('[BasePythonExecutor] Worker not initialized');
			return;
		}

		this.postToWorker({
			type: 'debug-step',
			id: this.debugExecutionId,
			action
		});
	}

	/**
	 * Stop the current debug session.
	 */
	stopDebugSession(): void {
		if (!this.debugExecutionId) {
			return;
		}

		if (this.worker) {
			this.postToWorker({
				type: 'debug-stop',
				id: this.debugExecutionId
			});
		}

		this.debugExecutionId = null;
		this.debugStartTime = 0;
	}

	/**
	 * Check if a debug session is currently active.
	 *
	 * @returns true if a debug session is active
	 */
	isDebugSessionActive(): boolean {
		return this.debugExecutionId !== null;
	}

	/**
	 * Get the current debug execution ID.
	 *
	 * @returns The debug execution ID or null
	 */
	getDebugExecutionId(): string | null {
		return this.debugExecutionId;
	}

	// ===========================================================================
	// Lifecycle Hooks (for subclasses to override)
	// ===========================================================================

	/**
	 * Hook called once Pyodide is fully loaded and the executor's state has
	 * transitioned to `'ready'`. Override in subclasses that need to perform
	 * one-shot setup against the worker — typically `NotebookExecutor`
	 * sending `create-context` so its persistent namespace exists before
	 * the first `execute()` call.
	 */
	protected onPyodideReady(): void {
		// Default: no-op, subclasses override
	}

	// ===========================================================================
	// Debug Hooks (for subclasses to override)
	// ===========================================================================

	/**
	 * Hook called when a debug snapshot is received.
	 * Override in subclasses to handle snapshots.
	 *
	 * @param snapshot - The execution snapshot
	 */
	protected onDebugSnapshot(snapshot: DebugSnapshot): void {
		// Default: no-op, subclasses override
		void snapshot;
	}

	/**
	 * Hook called when debug execution pauses.
	 * Override in subclasses to handle pause events.
	 *
	 * @param reason - Why execution paused
	 */
	protected onDebugPaused(reason: DebugPauseReason): void {
		// Default: no-op, subclasses override
		void reason;
	}

	/**
	 * Hook called when debug session finishes.
	 * Override in subclasses to handle session completion.
	 *
	 * @param duration - Total debug session duration in milliseconds
	 */
	protected onDebugFinished(duration: number): void {
		// Default: no-op, subclasses override
		void duration;
	}

	// ===========================================================================
	// State Accessors (for read-only access from store)
	// ===========================================================================

	/**
	 * Get the current execution ID (for debugging/tracking)
	 */
	getCurrentExecutionId(): string | null {
		return this.currentExecutionId;
	}

	/**
	 * Check if worker is initialized
	 */
	hasWorker(): boolean {
		return this.worker !== null;
	}
}
