<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	/**
	 * NotebookView Component
	 *
	 * Main container for the Jupyter-like notebook interface
	 * Features:
	 * - Loads notebook on mount
	 * - Renders cells in order
	 * - Keyboard shortcuts (Shift+Enter, Ctrl+Enter, Alt+Enter, Ctrl+S)
	 * - Cell selection and navigation
	 * - Toolbar and status bar
	 */

	import { dndzone, type DndEvent } from 'svelte-dnd-action';
	import { cellulesApresGeste, estOmbre } from './notebook-dnd';
	import { flip } from 'svelte/animate';
	import { NotebookStore } from '#lib/stores/notebookStore.svelte.ts';
	import type { NotebookCell as NotebookCellType } from '#lib/types/notebook.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import NotebookToolbar from './NotebookToolbar.svelte';
	import NotebookStatusBar from './NotebookStatusBar.svelte';
	import NotebookCell from './NotebookCell.svelte';
	import NotebookOutline from './NotebookOutline.svelte';
	import { Alert } from '#lib/components/ui/alert/index.ts';
	import { Eye, Lock } from '@lucide/svelte';
	import { provideRestrictedRendering } from '#lib/components/markdown/restricted-rendering.ts';

	const FLIP_MS = 200;

	// Props
	let {
		notebookId = null as string | null,
		isReadonly = false,
		isTeacher = false,
		previewMode = false,
		foreignStudentNotebook = false,
		checkpointNotebookId = null
	}: {
		notebookId?: string | null;
		isReadonly?: boolean;
		/**
		 * Whether the current user has teacher privileges. Enables the
		 * "+ Checkpoint" toolbar entry and routes checkpoint cells to the
		 * editor (`CheckpointEditor`) instead of the read-only student
		 * view (`CheckpointCell`). The parent page is responsible for
		 * deriving this from `profile.role` after authorization checks.
		 */
		isTeacher?: boolean;
		/**
		 * Teacher preview mode — flips the rendering to the student view
		 * (CheckpointCell, working "Vérifier" button) and instructs the
		 * store to skip the checkpoint-run POST so the dashboard isn't
		 * polluted by the teacher's dry-runs. No-op when `!isTeacher`.
		 */
		previewMode?: boolean;
		/**
		 * Carnet d'un ÉLÈVE ouvert par quelqu'un d'autre (décision de David,
		 * 2026-10-04) : rendu restreint et aucune exécution. Calculé côté serveur
		 * par `isForeignStudentNotebook`.
		 */
		foreignStudentNotebook?: boolean;
		/**
		 * Carnet sous lequel enregistrer les vérifications : le carnet d'origine
		 * quand celui-ci est la copie d'un élève (V265). `null` : ce carnet.
		 */
		checkpointNotebookId?: string | null;
	} = $props();

	// Tout markdown rendu sous cette vue (cellules, checkpoints) est restreint
	provideRestrictedRendering(() => foreignStudentNotebook);

	// Effective teacher-view flag — preview demotes the rendering to the
	// student path so the inline "Vérifier" buttons appear and run locally.
	let effectiveIsTeacher = $derived(isTeacher && !previewMode);

	// Create notebook store instance
	const notebook = new NotebookStore();

	// Mirror the prop onto the store so runCheckpoint sees it without an
	// extra wiring step (the store also exposes previewMode for tests).
	$effect(() => {
		notebook.previewMode = previewMode;
	});

	// State
	let isInitialized = $state(false);
	let containerRef: HTMLDivElement | null = $state(null);

	// Outline (Colab-style sommaire) — collapsed by default to preserve
	// horizontal real estate on smaller screens.
	let outlineOpen = $state(false);

	function handleJumpToCell(cellId: string): void {
		notebook.setActiveCell(cellId);
	}

	// Load notebook
	async function loadNotebook(): Promise<void> {
		if (!notebookId) {
			toaster.error('Aucun ID de notebook fourni');
			return;
		}

		// Verrou AVANT le chargement : le store ne crée alors aucun worker
		if (foreignStudentNotebook) notebook.lockExecution();
		// Avant le chargement : `loadNotebook` lit déjà les vérifications.
		notebook.checkpointNotebookId = checkpointNotebookId;

		const loaded = await notebook.loadNotebook(notebookId);
		if (loaded) {
			// Initialize Pyodide after loading
			notebook.initPyodide();
			isInitialized = true;

			// Set first cell as active if no active cell
			if (!notebook.activeCell && notebook.cells.length > 0) {
				notebook.setActiveCell(notebook.cells[0].id);
			}

			// Load the latest checkpoint run statuses so the student sees the
			// last verdict per checkpoint cell on initial render. Best-effort:
			// failure here doesn't block the notebook (the UI just shows
			// "Non vérifié" until the next run).
			void notebook.loadCheckpointRuns();
		} else {
			toaster.error(notebook.cloudError ?? 'Erreur lors du chargement du notebook');
		}
	}

	// Toolbar actions
	async function handleSave(): Promise<void> {
		const success = await notebook.saveNotebook();
		if (success) {
			toaster.success('Notebook enregistré');
		} else {
			toaster.error(notebook.cloudError ?? 'Erreur lors de la sauvegarde');
		}
	}

	// Empreinte des cellules, et le carnet auquel elle appartient. Pas de $state :
	// ce sont des mémoires de l'effet, pas des dépendances.
	let previousCellsHash = '';
	let previousNotebookId: string | null = null;

	// Setup autosave effect - watches for cell changes and schedules debounced save
	$effect(() => {
		// Create a snapshot of current cell content
		const cellsHash = notebook.cells.map((c) => `${c.id}:${c.source}`).join('|');
		const notebookId = notebook.notebook?.id ?? null;

		// Carnet qu'on vient de charger : son contenu est la référence, pas un
		// changement (V316 : sinon « Non enregistré » dès l'ouverture, et un
		// enregistrement 5 s plus tard sans que rien n'ait bougé).
		if (notebookId !== previousNotebookId) {
			previousNotebookId = notebookId;
			previousCellsHash = cellsHash;
			return;
		}

		// Detect if cells have changed
		if (cellsHash !== previousCellsHash) {
			previousCellsHash = cellsHash;

			// Mark as modified and schedule autosave only if not readonly
			if (!isReadonly) {
				notebook.markModified();
				notebook.scheduleAutoSave();
			}
		}
	});

	function handleAddCodeCell(): void {
		const activeIndex = notebook.activeCell
			? notebook.getCellIndex(notebook.activeCell)
			: notebook.cells.length - 1;

		const newCellId = notebook.addCell({
			type: 'code',
			index: activeIndex + 1
		});

		if (newCellId) {
			notebook.setActiveCell(newCellId);
		}
	}

	function handleAddMarkdownCell(): void {
		const activeIndex = notebook.activeCell
			? notebook.getCellIndex(notebook.activeCell)
			: notebook.cells.length - 1;

		const newCellId = notebook.addCell({
			type: 'markdown',
			index: activeIndex + 1
		});

		if (newCellId) {
			notebook.setActiveCell(newCellId);
		}
	}

	function handleAddCheckpointCell(): void {
		const activeIndex = notebook.activeCell
			? notebook.getCellIndex(notebook.activeCell)
			: notebook.cells.length - 1;

		// Default V1 = assert mode with empty body — the teacher fills it
		// in immediately via the inline CheckpointEditor.
		const newCellId = notebook.addCell({
			type: 'checkpoint',
			index: activeIndex + 1,
			checkpoint: { mode: 'assert', code: '' }
		});

		if (newCellId) {
			notebook.setActiveCell(newCellId);
		}
	}

	async function handleRunAll(): Promise<void> {
		if (notebook.executionLocked) return;
		await notebook.executeAllCells();
	}

	function handleStop(): void {
		notebook.stopExecution();
	}

	function handleResetKernel(): void {
		notebook.resetKernel();
		toaster.info('Noyau réinitialisé');
	}

	// Cell actions
	function handleSelectCell(cellId: string): void {
		notebook.setActiveCell(cellId);
	}

	function handleDeleteCell(cellId: string): void {
		// Snapshot the cell + its index BEFORE deleting so we can re-insert
		// on undo. `$state.snapshot` deep-clones the reactive proxy into a
		// plain object, decoupling the undo payload from later mutations.
		const cellLive = notebook.cells.find((c) => c.id === cellId);
		const cellIndex = notebook.getCellIndex(cellId);
		const cellSnapshot = cellLive ? ($state.snapshot(cellLive) as NotebookCellType) : null;

		const success = notebook.deleteCell(cellId);
		if (!success) {
			toaster.warning('Impossible de supprimer la dernière cellule');
			return;
		}
		if (!cellSnapshot || cellIndex < 0) {
			// Belt-and-suspenders — deleteCell already succeeded, so undo
			// just isn't available. Acknowledge the action without offering it.
			toaster.info('Cellule supprimée');
			return;
		}

		toaster.info('Cellule supprimée', {
			duration: 8000,
			action: {
				label: 'Annuler',
				onClick: () => {
					notebook.insertCell(cellSnapshot, cellIndex);
					// Reset the autosave timer so the restored content is the
					// one that lands on the server (not the deletion).
					notebook.scheduleAutoSave();
				}
			}
		});
	}

	async function handleExecuteCell(cellId: string): Promise<void> {
		if (notebook.executionLocked) return;
		await notebook.executeCell(cellId);
	}

	// ===== Drag-and-drop cell reordering =====
	//
	// svelte-dnd-action operates by mutating a local items array on every
	// pointer move (`onconsider`) and once at drop (`onfinalize`). We
	// forward both writes straight to `notebook.notebook.content.cells`
	// so the existing reactive renderers and the autosave effect both see
	// the new order. The lib injects shadow placeholders during the drag;
	// they're harmless to render (they look like a faded cell), but we
	// keep the existing notebook.cells API as the read source so the rest
	// of the component stays uncoupled.

	// ⚠️ `cellulesApresGeste` rend son identifiant à la cellule tirée : la
	// bibliothèque la remplace par une ombre qui porte une SENTINELLE, et ce
	// tableau-ci est celui que l'autosave sérialise. Voir `notebook-dnd.ts`.
	function applyDndItems(items: NotebookCellType[], tireeId: string): void {
		if (!notebook.notebook) return;
		notebook.notebook.content.cells = cellulesApresGeste(items, tireeId);
	}

	function handleCellsConsider(event: CustomEvent<DndEvent<NotebookCellType>>): void {
		applyDndItems(event.detail.items, event.detail.info.id);
	}

	function handleCellsFinalize(event: CustomEvent<DndEvent<NotebookCellType>>): void {
		applyDndItems(event.detail.items, event.detail.info.id);
		// Reorder doesn't change source/id hash for our autosave canary, so
		// also explicitly schedule a save — the new ordering is content
		// and the user expects "Enregistré" to follow.
		notebook.markModified();
		notebook.scheduleAutoSave();
	}

	// La cellule en cours de glisser, grisée pour montrer où la dépose
	// atterrira. ⚠️ Reconnue à son MARQUEUR et non à son identifiant : celui-ci
	// est désormais le vrai (cf. `cellulesApresGeste`).
	function isShadow(cellule: NotebookCellType): boolean {
		return estOmbre(cellule);
	}

	// Keyboard shortcuts
	function handleKeydown(e: KeyboardEvent): void {
		// Ctrl+S / Cmd+S: Save (always available, even in readonly mode)
		if ((e.ctrlKey || e.metaKey) && e.key === 's') {
			e.preventDefault();
			handleSave();
			return;
		}

		// Disable all other shortcuts in readonly mode (a foreign student
		// notebook is always readonly; checked explicitly all the same)
		if (isReadonly || notebook.executionLocked) return;

		// Only handle cell execution shortcuts if there's an active cell
		if (!notebook.activeCell) {
			// Handle Arrow Up/Down for navigation even without active cell
			if (e.key === 'ArrowUp' && notebook.cells.length > 0) {
				e.preventDefault();
				notebook.setActiveCell(notebook.cells[0].id);
			} else if (e.key === 'ArrowDown' && notebook.cells.length > 0) {
				e.preventDefault();
				notebook.setActiveCell(notebook.cells[0].id);
			}
			return;
		}

		const currentIndex = notebook.getCellIndex(notebook.activeCell);

		// Arrow Up: Navigate to previous cell
		if (e.key === 'ArrowUp' && currentIndex > 0) {
			// Only navigate if not in edit mode (check if event target is editor)
			const target = e.target as HTMLElement;
			const isInEditor = target.closest('[data-editor="true"]');

			if (!isInEditor) {
				e.preventDefault();
				notebook.setActiveCell(notebook.cells[currentIndex - 1].id);
			}
			return;
		}

		// Arrow Down: Navigate to next cell
		if (e.key === 'ArrowDown' && currentIndex < notebook.cells.length - 1) {
			// Only navigate if not in edit mode
			const target = e.target as HTMLElement;
			const isInEditor = target.closest('[data-editor="true"]');

			if (!isInEditor) {
				e.preventDefault();
				notebook.setActiveCell(notebook.cells[currentIndex + 1].id);
			}
			return;
		}

		// Escape: Exit edit mode / deselect (dispatch custom event to cells)
		if (e.key === 'Escape') {
			e.preventDefault();
			// Dispatch custom event for cells to exit edit mode
			const event = new CustomEvent('notebook:escape', { bubbles: true });
			containerRef?.dispatchEvent(event);
			return;
		}

		// Shift+Enter: Run cell and move to next
		if (e.shiftKey && e.key === 'Enter') {
			e.preventDefault();
			handleExecuteCell(notebook.activeCell).then(() => {
				// Move to next cell or create new one
				if (currentIndex < notebook.cells.length - 1) {
					notebook.setActiveCell(notebook.cells[currentIndex + 1].id);
				} else {
					handleAddCodeCell();
				}
			});
			return;
		}

		// Ctrl+Enter / Cmd+Enter: Run cell
		if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
			e.preventDefault();
			handleExecuteCell(notebook.activeCell);
			return;
		}

		// Alt+Enter: Run cell and insert below
		if (e.altKey && e.key === 'Enter') {
			e.preventDefault();
			handleExecuteCell(notebook.activeCell).then(() => {
				handleAddCodeCell();
			});
			return;
		}

		// Enter on selected cell: Enter edit mode (dispatch custom event)
		if (e.key === 'Enter') {
			const target = e.target as HTMLElement;
			const isInEditor = target.closest('[data-editor="true"]');

			if (!isInEditor) {
				e.preventDefault();
				// Dispatch custom event for cell to enter edit mode
				const event = new CustomEvent('notebook:enter-edit', { bubbles: true });
				containerRef?.dispatchEvent(event);
			}
		}
	}

	// Lifecycle - Load notebook on mount
	$effect(() => {
		loadNotebook();
	});

	// Lifecycle - Keyboard listener with cleanup
	$effect(() => {
		const container = containerRef;
		if (container) {
			container.addEventListener('keydown', handleKeydown);

			return () => {
				container.removeEventListener('keydown', handleKeydown);
			};
		}
	});

	// Lifecycle - Notebook cleanup
	$effect(() => {
		return () => {
			notebook.destroy();
		};
	});
</script>

<div
	bind:this={containerRef}
	class="flex h-full flex-col overflow-hidden bg-background"
	tabindex="-1"
>
	{#if isInitialized}
		<!-- Toolbar -->
		<NotebookToolbar
			{notebook}
			{isReadonly}
			isTeacher={effectiveIsTeacher}
			executionLocked={notebook.executionLocked}
			{outlineOpen}
			onToggleOutline={() => (outlineOpen = !outlineOpen)}
			onSave={handleSave}
			onAddCodeCell={handleAddCodeCell}
			onAddMarkdownCell={handleAddMarkdownCell}
			onAddCheckpointCell={handleAddCheckpointCell}
			onRunAll={handleRunAll}
			onStop={handleStop}
			onResetKernel={handleResetKernel}
		/>

		<!-- Preview mode banner — visible only when the teacher has clicked
		     "Vue élève". Makes the dry-run state unmissable so they don't
		     wonder why their checkpoints don't appear in the dashboard. -->
		{#if previewMode}
			<div class="border-b border-amber-500/40 bg-amber-50/50 px-4 py-2 dark:bg-amber-950/20">
				<p class="text-center text-xs text-amber-800 dark:text-amber-200">
					<strong>Vue {lore.entities.student} (dry-run)</strong>
					— les vérifications de checkpoint sont exécutées localement et ne sont pas enregistrées dans
					le tableau des résultats.
				</p>
			</div>
		{/if}

		<!-- Readonly mode banner -->
		{#if notebook.executionLocked}
			<div class="border-b border-border bg-muted/50 px-4 py-3">
				<Alert class="border-primary/50 bg-primary/10">
					<Lock class="size-4 text-primary" />
					<div class="ml-2">
						<p class="text-sm font-medium text-foreground">
							Lecture seule : ce carnet n'est pas le vôtre, il ne peut pas être exécuté.
						</p>
						<p class="text-xs text-muted-foreground">
							Vous voyez le code et les sorties enregistrées par son auteur.
						</p>
					</div>
				</Alert>
			</div>
		{:else if isReadonly}
			<div class="border-b border-border bg-muted/50 px-4 py-3">
				<Alert class="border-primary/50 bg-primary/10">
					<Eye class="size-4 text-primary" />
					<div class="ml-2">
						<p class="text-sm font-medium text-foreground">Mode lecture seule</p>
						<p class="text-xs text-muted-foreground">
							Vous consultez ce notebook. Vous ne pouvez pas modifier ou exécuter les cellules.
						</p>
					</div>
				</Alert>
			</div>
		{/if}

		<!-- Outline sidebar + cells container -->
		<div class="flex flex-1 overflow-hidden">
			<NotebookOutline cells={notebook.cells} bind:open={outlineOpen} onJumpTo={handleJumpToCell} />

			<!-- Cells container -->
			<div class="flex-1 overflow-y-auto">
				{#if notebook.cells.length === 0}
					<!-- Empty state -->
					<div class="flex h-full flex-col items-center justify-center gap-4 p-8 text-center">
						<p class="text-lg font-medium text-muted-foreground">Notebook vide</p>
						<p class="text-sm text-muted-foreground">
							Commencez par ajouter une cellule de code ou markdown
						</p>
					</div>
				{:else}
					<!-- Render cells inside an svelte-dnd-action zone so the user
					     can reorder them by drag. The outer `<div id="notebook-cell-...">`
					     is also the scroll anchor used by the outline's
					     `scrollIntoView`. Drag is disabled in readonly mode. -->
					<div
						class="mx-auto max-w-6xl py-4"
						use:dndzone={{
							items: notebook.cells,
							type: 'notebook-cells',
							flipDurationMs: FLIP_MS,
							dragDisabled: isReadonly,
							dropTargetStyle: { outline: '2px dashed var(--color-ring)' }
						}}
						onconsider={handleCellsConsider}
						onfinalize={handleCellsFinalize}
					>
						{#each notebook.cells as _, index (notebook.cells[index].id)}
							{@const cellId = notebook.cells[index].id}
							<div
								id="notebook-cell-{cellId}"
								animate:flip={{ duration: FLIP_MS }}
								class={isShadow(notebook.cells[index]) ? 'opacity-40' : ''}
							>
								<NotebookCell
									bind:cell={notebook.cells[index]}
									isActive={notebook.activeCell === cellId}
									{isReadonly}
									isTeacher={effectiveIsTeacher}
									restricted={foreignStudentNotebook}
									executionLocked={notebook.executionLocked}
									{notebook}
									onSelect={() => handleSelectCell(cellId)}
									onDelete={() => handleDeleteCell(cellId)}
									onExecute={() => handleExecuteCell(cellId)}
								/>
							</div>
						{/each}
					</div>
				{/if}
			</div>
		</div>

		<!-- Status bar -->
		<NotebookStatusBar {notebook} />
	{:else if notebook.isLoading}
		<!-- Loading state -->
		<div class="flex h-full flex-col items-center justify-center gap-4">
			<div
				class="size-8 animate-spin rounded-full border-4 border-primary border-t-transparent"
			></div>
			<p class="text-sm text-muted-foreground">Chargement du notebook...</p>
		</div>
	{:else if notebook.cloudError}
		<!-- Error state -->
		<div class="flex h-full flex-col items-center justify-center gap-4 p-8 text-center">
			<p class="text-lg font-medium text-destructive">Erreur</p>
			<p class="text-sm text-muted-foreground">{notebook.cloudError}</p>
		</div>
	{/if}
</div>
